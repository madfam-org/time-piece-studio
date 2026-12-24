#!/usr/bin/env python3
"""Build the files of the parts a page shows, from one clean checkout of the Commons.

    python3 scripts/build-parts.py <commons checkout> escape-wheel escapement-pallets

Writes `packages/studio/assets/parts/<slug>/<slug>.step`, `.3mf` and `.stl`, each at the numbers its manifest gives by
default, and `packages/studio/assets/parts/parts.json`: the commit, and for each part its numbers, its size, its
outline as an SVG path (for the drawings, y down) and the digest of every file. Nothing here draws a shape: the
Commons' own `main.py` does. Needs what `scripts/build-parts.txt` pins; the parts workflow runs it on every change and
refuses files that differ from the ones it builds.
"""
import hashlib
import json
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


def ring(wire):
    """A closed wire of a flat face as the points of a polygon."""
    lines = []
    for edge in wire.Edges():
        n = 2 if edge.geomType() == "LINE" else 24
        points = (edge.positionAt(i / (n - 1)) for i in range(n))
        lines.append(LineString([(round(p.x, 6), round(p.y, 6)) for p in points]))
    return max(polygonize(unary_union(lines)), key=lambda polygon: polygon.area)


def outline(solid):
    """The plan outline of the lower face, holes included, as an SVG path."""
    path = []
    for face in solid.faces("<Z").vals():
        for wire in (face.outerWire(), *face.innerWires()):
            points = list(ring(wire).simplify(0.02).exterior.coords)[:-1]
            path.append("M" + "L".join(f"{x:.2f} {-y:.2f}" for x, y in points) + "Z")
    return "".join(path)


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


def build(commons: Path, slug: str):
    manifest = json.loads((commons / slug / "project.json").read_text())
    numbers = {p["id"]: p["default"] for p in manifest["parameters"]}
    solid = runpy.run_path(str(commons / slug / "main.py"), init_globals=dict(numbers))["result"]
    if not solid.val().isValid() or len(solid.solids().vals()) != 1:
        raise SystemExit(f"{slug}: not one valid solid")
    folder = OUT / slug
    folder.mkdir(parents=True, exist_ok=True)
    files = {}
    for kind in ("step", "3mf", "stl"):
        file = folder / f"{slug}.{kind}"
        if kind == "step":
            cq.exporters.export(solid, str(file))
            steady(file)
        else:
            cq.exporters.export(solid, str(file), tolerance=TOLERANCE, angularTolerance=ANGULAR)
        if kind == "3mf":
            steady_3mf(file, slug)
        data = file.read_bytes()
        files[kind] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    box = solid.val().BoundingBox()
    return {
        "name": manifest["parts"][0]["label"],
        "numbers": [
            {"id": p["id"], "value": p["default"], "unit": p.get("unit"), "label": p["label"], "what": p["tooltip"]}
            for p in manifest["parameters"]
        ],
        "size": [round(v, 2) for v in (box.xlen, box.ylen, box.zlen)],
        "volume": round(solid.val().Volume(), 1),
        "outline": outline(solid),
        "files": files,
    }


def main(commons: Path, slugs):
    def git(*args):
        return subprocess.run(["git", "-C", str(commons), *args], check=True, capture_output=True, text=True).stdout.strip()

    if git("status", "--porcelain"):
        raise SystemExit("the checkout has changes: the commit would not say what was built")
    pack = {
        "from": "https://github.com/madfam-org/solid-hyperobjects",
        "commit": git("rev-parse", "HEAD"),
        "licence": "CERN-OHL-W-2.0",
        "tolerance": TOLERANCE,
        "parts": {slug: build(commons, slug) for slug in slugs},
    }
    (OUT / "parts.json").write_text(json.dumps(pack, indent=1, ensure_ascii=False) + "\n")
    for slug, part in pack["parts"].items():
        print(slug, part["size"], {k: f["bytes"] for k, f in part["files"].items()}, len(part["outline"]))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]).resolve(), sys.argv[2:])
