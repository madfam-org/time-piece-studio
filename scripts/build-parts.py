#!/usr/bin/env python3
"""Build the files of the parts a page shows, from one clean checkout of the Commons.

    python3 scripts/build-parts.py <commons checkout> escape-wheel lever-escapement:roller

A part is named by its cartridge, or by its cartridge and one of its modes. Writes
`packages/studio/assets/parts/<id>/<id>.step`, `.3mf` and `.stl`, each at the numbers its manifest gives by default, or at
those that its name changes, as in `watch-hands:seconds,seconds_length=20`, and
`packages/studio/assets/parts/parts.json`: the commit, and for each part its numbers, its size, its outline as an SVG
path (for the drawings, y down) and the digest of every file. A part that is not the same at every height also gives
the outline of each of its levels, from the lowest. Nothing here draws a shape: the
Commons' own `main.py` does. Needs what `scripts/build-parts.txt` pins; the parts workflow runs it on every change and
refuses files that differ from the ones it builds.
"""
import hashlib
import json
import math
import re
import runpy
import subprocess
import sys
import zipfile
from pathlib import Path

import cadquery as cq
from shapely.geometry import LineString
from shapely.ops import polygonize, unary_union

OUT = Path(__file__).resolve().parents[1] / "packages/studio/assets/parts"
TOLERANCE, ANGULAR = 0.02, 0.1  # mm and radians: finer than a printer lays down


def steps(edge):
    """How many points draw an edge. An arc is never more than 0.015 mm from its chords, so that a circle looks like one."""
    if edge.geomType() == "LINE":
        return 2
    if edge.geomType() != "CIRCLE":
        return 24
    return max(24, 1 + math.ceil(edge.Length() / edge.radius() / (2 * math.acos(1 - 0.015 / edge.radius()))))


def ring(wire):
    """A closed wire of a flat face as the points of a polygon."""
    lines = []
    for edge in wire.Edges():
        n = steps(edge)
        points = (edge.positionAt(i / (n - 1)) for i in range(n))
        lines.append(LineString([(round(p.x, 6), round(p.y, 6)) for p in points]))
    return max(polygonize(unary_union(lines)), key=lambda polygon: polygon.area)


def written(points):
    """A ring of points as a piece of an SVG path."""
    return "M" + "L".join(f"{x:.2f} {-y:.2f}" for x, y in points[:-1]) + "Z"


def outline(solid):
    """The plan outline of the lower face, holes included, as an SVG path."""
    path = []
    for face in solid.faces("<Z").vals():
        for wire in (face.outerWire(), *face.innerWires()):
            path.append(written(list(ring(wire).simplify(0.02).exterior.coords)))
    return "".join(path)


def drawn(shape):
    """A flat shape, holes included, as an SVG path."""
    path = []
    for polygon in sorted(getattr(shape, "geoms", [shape]), key=lambda polygon: polygon.bounds):
        polygon = polygon.simplify(0.02)
        path += [written(list(line.coords)) for line in (polygon.exterior, *polygon.interiors)]
    return "".join(path)


def levels(solid):
    """What a plane shows between each height where the part changes and the next: [(from, to, shape)], lowest first.

    A level that lies inside both the one below it and the one above shows nothing of its own, so it is left out."""
    heights = sorted({round(face.Center().z, 4) for face in solid.faces("|Z").vals()})
    found = []
    for low, high in zip(heights, heights[1:]):
        plane = cq.Face.makePlane(1e3, 1e3, (0, 0, (low + high) / 2), (0, 0, 1))
        shapes = []
        for face in solid.val().intersect(plane).Faces():
            shape = ring(face.outerWire())
            for hole in face.innerWires():
                shape = shape.difference(ring(hole))
            shapes.append(shape)
        found.append((low, high, unary_union(shapes)))
    return [
        level for i, level in enumerate(found)
        if not 0 < i < len(found) - 1 or not all(level[2].difference(found[k][2].buffer(0.01)).is_empty for k in (i - 1, i + 1))
    ]


def steady(path: Path):
    """Take out of a STEP file the moment it was written, so that the same shape gives the same bytes."""
    text, found = re.subn(r"(FILE_NAME\('[^']*',')[^']*'", r"\g<1>1970-01-01T00:00:00'", path.read_text(), count=1)
    if found != 1:
        raise SystemExit(f"{path.name}: no header to steady")
    path.write_text(text)


def steady_3mf(path: Path, slug: str):
    """The same for a 3MF file, a zip of XML. Its ids also move up by one, because the format has no object 0."""
    with zipfile.ZipFile(path) as old:
        entries = [(name, old.read(name).decode()) for name in old.namelist()]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as new:
        for name, text in entries:
            if name == "3D/3dmodel.model":
                text, dates = re.subn(r'(<metadata name="CreationDate">)[^<]*', r"\g<1>1970-01-01T00:00:00", text)
                text, ids = re.subn(r'\b(id|objectid)="(\d+)"', lambda m: f'{m[1]}="{int(m[2]) + 1}"', text)
                text, names = re.subn(r'name="CadQuery (Shape 0|Component)"', f'name="{slug}"', text)
                if (dates, ids, names) != (1, 4, 2):
                    raise SystemExit(f"{path.name}: not the 3MF this script knows ({dates}, {ids}, {names})")
            new.writestr(zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0)), text, zipfile.ZIP_DEFLATED)


def build(commons: Path, name: str):
    """One part's files and what the pages say of it, with the id it goes by."""
    name, *changes = name.split(",")
    slug, _, mode = name.partition(":")
    part = f"{slug}-{mode}" if mode else slug
    manifest = json.loads((commons / slug / "project.json").read_text())
    mode = mode or manifest["modes"][0]["id"]
    if mode not in (m["id"] for m in manifest["modes"]):
        raise SystemExit(f"{slug} has no {mode}")
    numbers = {p["id"]: p["default"] for p in manifest["parameters"]}
    for change in changes:
        key, _, value = change.partition("=")
        if key not in numbers:
            raise SystemExit(f"{part} has no {key}")
        numbers[key] = type(numbers[key])(value)
    for rule in manifest["constraints"]:
        if not eval(rule["expression"].replace("&&", " and ").replace("||", " or "), {"__builtins__": {}}, dict(numbers)):
            raise SystemExit(f"{part}: {rule['message']['en']}")
    solid = runpy.run_path(str(commons / slug / "main.py"), init_globals={**numbers, "target_part": mode})["result"]
    if not solid.val().isValid() or len(solid.solids().vals()) != 1:
        raise SystemExit(f"{part}: not one valid solid")
    folder = OUT / part
    folder.mkdir(parents=True, exist_ok=True)
    files = {}
    for kind in ("step", "3mf", "stl"):
        file = folder / f"{part}.{kind}"
        if kind == "step":
            cq.exporters.export(solid, str(file))
            steady(file)
        else:
            cq.exporters.export(solid, str(file), tolerance=TOLERANCE, angularTolerance=ANGULAR)
        if kind == "3mf":
            steady_3mf(file, part)
        data = file.read_bytes()
        files[kind] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    box = solid.val().BoundingBox()
    heights = levels(solid)
    several = {
        "outline": drawn(unary_union([shape for _, _, shape in heights])),
        "levels": [{"from": low, "to": high, "outline": drawn(shape)} for low, high, shape in heights],
    }
    return part, {
        "name": next(p["label"] for p in manifest["parts"] if p["id"] == mode),
        "numbers": [
            {"id": p["id"], "value": numbers[p["id"]], "unit": p.get("unit"), "label": p["label"], "what": p["tooltip"]}
            for p in manifest["parameters"] if mode in (p.get("visible_in_modes") or [mode])
        ],
        "size": [round(v, 2) for v in (box.xlen, box.ylen, box.zlen)],
        "volume": round(solid.val().Volume(), 1),
        **(several if len(heights) > 1 else {"outline": outline(solid)}),
        "files": files,
    }


def main(commons: Path, names):
    def git(*args):
        return subprocess.run(["git", "-C", str(commons), *args], check=True, capture_output=True, text=True).stdout.strip()

    if git("status", "--porcelain"):
        raise SystemExit("the checkout has changes: the commit would not say what was built")
    pack = {
        "from": "https://github.com/madfam-org/solid-hyperobjects",
        "commit": git("rev-parse", "HEAD"),
        "licence": "CERN-OHL-W-2.0",
        "tolerance": TOLERANCE,
        "parts": dict(build(commons, name) for name in names),
    }
    (OUT / "parts.json").write_text(json.dumps(pack, indent=1, ensure_ascii=False) + "\n")
    for name, part in pack["parts"].items():
        print(name, part["size"], {k: f["bytes"] for k, f in part["files"].items()}, len(part["outline"]))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]).resolve(), sys.argv[2:])
