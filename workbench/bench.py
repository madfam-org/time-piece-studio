#!/usr/bin/env python3
"""bench.py <out> <slug ...>: build every part of a cartridge, at random settings too, pose the parts together, draw them.

Runs in CI. For each cartridge it prints one line a part and one a pose, and writes <out>/<slug>.png.
"""
import json, math, random, re, signal, subprocess, sys, time, traceback, zlib
from pathlib import Path

import cadquery as cq
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PARTS = HERE / "parts"
FUZZ = 14
_cache = {}


class Late(Exception):
    pass


def alarm(*_):
    raise Late("took over 90 s")


signal.signal(signal.SIGALRM, alarm)


def manifest(slug):
    return json.loads((PARTS / slug / "project.json").read_text())


def run(slug, mode, over=None):
    """The namespace main.py leaves behind for one part at one set of parameters."""
    m = manifest(slug)
    ns = {p["id"]: p["default"] for p in m["parameters"]}
    ns.update(over or {}); ns.update(target_part=mode, cq=cq, math=math, __name__="cartridge")
    signal.alarm(90)
    try:
        exec(compile((PARTS / slug / "main.py").read_text(), f"{slug}/main.py", "exec"), ns)
    finally:
        signal.alarm(0)
    return ns


def solid(slug, mode, over=None):
    key = (slug, mode, json.dumps(over or {}, sort_keys=True))
    if key not in _cache:
        _cache[key] = run(slug, mode, over)["result"]
    return _cache[key]


def holds(e, env):
    e = re.sub(r"!(?!=)", " not ", e.replace("&&", " and ").replace("||", " or "))
    return bool(eval(e, {"__builtins__": {}}, env))


def verdict(shape, want):
    s = shape.vals(); n = sum(len(x.Solids()) for x in s); v = sum(x.Volume() for x in s)
    bad = []
    if n != want: bad.append(f"{n} bodies, not {want}")
    if v <= 0: bad.append(f"volume {v:.2f}")
    if not all(x.isValid() for x in s): bad.append("not valid")
    return bad, v


# ---- pictures ----
def draw(items, size, view, zoom=1.0, focus=None):
    """items: [(cq object, colour)]; view: 'iso' | 'front' | 'top'."""
    import vtkmodules.vtkRenderingOpenGL2, vtkmodules.vtkInteractionStyle  # noqa: F401
    from vtkmodules.vtkCommonCore import vtkPoints
    from vtkmodules.vtkCommonDataModel import vtkCellArray, vtkPolyData, vtkTriangle
    from vtkmodules.vtkFiltersCore import vtkPolyDataNormals, vtkFeatureEdges
    from vtkmodules.vtkRenderingCore import vtkActor, vtkPolyDataMapper, vtkRenderer, vtkRenderWindow, vtkWindowToImageFilter
    from vtkmodules.util.numpy_support import vtk_to_numpy
    if view == "cut":      # the half behind y = 0, seen from the front
        half = cq.Workplane("XY").box(4000, 2000, 4000).translate((0, 1000, 0)); items = [(c.intersect(half), col) for c, col in items]; view = "side"
    ren = vtkRenderer(); ren.SetBackground(1, 1, 1)
    for shape, colour in items:
        for val in shape.vals():
            vs, ts = val.tessellate(0.08, 0.2)
            pts = vtkPoints(); [pts.InsertNextPoint(v.x, v.y, v.z) for v in vs]
            cells = vtkCellArray()
            for t in ts:
                tri = vtkTriangle(); [tri.GetPointIds().SetId(i, t[i]) for i in range(3)]; cells.InsertNextCell(tri)
            pd = vtkPolyData(); pd.SetPoints(pts); pd.SetPolys(cells)
            nm = vtkPolyDataNormals(); nm.SetInputData(pd); nm.SplittingOn(); nm.SetFeatureAngle(25); nm.Update()
            mp = vtkPolyDataMapper(); mp.SetInputConnection(nm.GetOutputPort()); mp.ScalarVisibilityOff()
            a = vtkActor(); a.SetMapper(mp); c = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            a.GetProperty().SetColor(*c); a.GetProperty().SetOpacity(0.35 if c[2] > 0.84 and c[2] - c[0] > 0.12 else 1.0); a.GetProperty().SetAmbient(0.35); a.GetProperty().SetDiffuse(0.75); ren.AddActor(a)
            fe = vtkFeatureEdges(); fe.SetInputData(pd); fe.BoundaryEdgesOff(); fe.SetFeatureAngle(25); fe.NonManifoldEdgesOff()
            em = vtkPolyDataMapper(); em.SetInputConnection(fe.GetOutputPort()); em.ScalarVisibilityOff()
            ea = vtkActor(); ea.SetMapper(em); ea.GetProperty().SetColor(0.12, 0.12, 0.14); ea.GetProperty().SetLineWidth(1.2); ren.AddActor(ea)
    win = vtkRenderWindow(); win.SetOffScreenRendering(1); win.SetMultiSamples(4); win.SetSize(size, size); win.AddRenderer(ren)
    cam = ren.GetActiveCamera(); cam.ParallelProjectionOn()
    pos, up = {"iso": ((0.55, -0.8, 0.85), (0, 0, 1)), "front": ((0, 0, 1), (0, 1, 0)), "side": ((0, -1, 0), (0, 0, 1)), "back": ((0.55, -0.8, -0.85), (0, 0, 1)), "room": ((0.5, 0.35, 0.9), (0, 1, 0)), "rear": ((-0.5, 0.35, -0.9), (0, 1, 0))}[view]
    cam.SetPosition(*pos); cam.SetFocalPoint(0, 0, 0); cam.SetViewUp(*up); ren.ResetCamera(); cam.Zoom(1.18 * zoom)
    ren.ResetCameraClippingRange(); win.Render()
    g = vtkWindowToImageFilter(); g.SetInput(win); g.ReadFrontBufferOff(); g.Update(); im = g.GetOutput(); w, h, _ = im.GetDimensions()
    arr = vtk_to_numpy(im.GetPointData().GetScalars()).reshape(h, w, -1)[::-1, :, :3]
    return Image.fromarray(arr.copy())


def label(im, text):
    d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("LiberationSans-Regular.ttf", 15)
    except OSError: f = ImageFont.load_default()
    d.text((8, 6), text, fill=(20, 20, 30), font=f); return im


def loc(x=0, y=0, z=0, rz=0, rx=0, ry=0):
    """Placement: turned about its own x, then y, then z, then moved."""
    L = cq.Location
    return L(cq.Vector(x, y, z)) * L(cq.Vector(), cq.Vector(0, 0, 1), rz) * L(cq.Vector(), cq.Vector(0, 1, 0), ry) * L(cq.Vector(), cq.Vector(1, 0, 0), rx)


def moved(shape, where):
    return cq.Workplane(obj=cq.Compound.makeCompound(shape.vals()).moved(where))


def common(a, b):
    ba, bb = a.val().BoundingBox(), b.val().BoundingBox()
    if ba.xmin > bb.xmax or bb.xmin > ba.xmax or ba.ymin > bb.ymax or bb.ymin > ba.ymax or ba.zmin > bb.zmax or bb.zmin > ba.zmax: return 0.0
    try: return sum(x.Volume() for x in a.intersect(b).vals() if hasattr(x, "Volume"))
    except Exception: return 0.0


def gap(a, b):
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    d = BRepExtrema_DistShapeShape(a.val().wrapped, b.val().wrapped); return d.Value()


def drive(part, place, stops, at, steps, start=0.0, stride=0.8, eps=0.004):
    """{step: turn} for a part pushed on (`place(turn)`) as far as solid stops let it, with `stops` posed by `at(t)`.

    One settling period, then one that counts. Solids, not outlines: slow, so only for what a plane cannot show."""
    lo = lambda q, others: sum(common(moved(part, place(q)), o) for o in others) > eps
    out, a = {}, start
    for i in range(-steps, steps):
        where = at((i % steps) / steps); others = [moved(stops[n], where[n]) for n in stops]
        if lo(a, others):
            hit = a
            for _ in range(40):
                a -= stride
                if not lo(a, others): break
                hit = a
            else: raise ValueError(f"jammed at step {i % steps}")
        else:
            hit = a + stride
            for _ in range(80):
                if lo(hit, others): break
                a, hit = hit, hit + stride
            else: raise ValueError(f"runs free at step {i % steps}")
        for _ in range(5):
            mid = (a + hit) / 2; a, hit = (a, mid) if lo(mid, others) else (mid, hit)
        out[i % steps] = a
    return out


def posing(slug):
    """What poses/<slug>.py says, and its parts."""
    P = {"run": run, "solid": solid, "loc": loc, "math": math, "cq": cq, "drive": drive, "common": common, "moved": moved, "gap": gap}
    exec((HERE / f"poses/{slug}.py").read_text(), P); return P, {n: solid(*spec) for n, spec in P["PARTS"].items()}


def some_steps(slug, k, share):
    """What meets, and how near the named pairs come, at every `share`-th step from step k. Pairs that keep their place against each other are cut once."""
    P, parts = posing(slug); steps = P.get("STEPS", 1); ok = set(map(frozenset, P.get("JOINED", []))); seen = {}; out = []
    for i in range(k, steps, share):
        t = i / max(1, steps); where = P["pose"](t); at = {n: moved(parts[n], w) for n, w in where.items()}; names = list(at); worst, nearest = [], []
        for a in range(len(names)):
            for b in range(a + 1, len(names)):
                x, y = names[a], names[b]
                if frozenset((x, y)) in ok: continue
                rel = (where[x].inverse * where[y]).toTuple(); key = (x, y, tuple(round(q, 5) % 360 for q in rel[0] + rel[1]))
                if key not in seen:
                    t0 = time.time(); seen[key] = common(at[x], at[y])
                    if time.time() - t0 > 15: print(f"slow: {x} + {y} {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
                if seen[key] > 0: worst.append((x, y, seen[key], t))
        for a, b in P.get("TOUCH", []):
            if i % P.get("TOUCH_EVERY", 1) == 0:
                t0 = time.time(); nearest.append((a, b, gap(at[a], at[b]), t))
                if time.time() - t0 > 15: print(f"slow: gap {a} - {b} {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
        out.append((worst, nearest))
    return out


def main(out, slugs):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); fails = 0
    for slug in slugs:
        t0 = time.time(); m = manifest(slug); print(f"::group::{slug}")
        defaults = {p["id"]: p["default"] for p in m["parameters"]}; colours = {p["id"]: p["color"] for p in m["parts"]}; tiles = []
        over = m["verification"].get("mode_overrides", {}); sp = {}; exec((HERE / f"specs/{slug}.py").read_text(), sp); under = sp.get("UNDER", [])
        for mode in m["modes"]:
            k = mode["id"]; want = 1
            if k in over: want = over[k]["part_overrides"][k]["geometry.body_count"]["expected"]
            want = want if isinstance(want, int) else None
            cases = [("defaults", {})] + [(q["id"], q["values"]) for q in m["presets"] if q["mode"] == k]
            mine = [p for p in m["parameters"] if k in p.get("visible_in_modes", [k])]
            rnd = random.Random(zlib.crc32(f"{slug}/{k}".encode())); tries = got = 0
            while got < FUZZ and tries < 60000:
                tries += 1; wide = rnd.random() < 0.4; v = {}
                for p in mine:
                    n = round((p["max"] - p["min"]) / p["step"]); d = round((p["default"] - p["min"]) / p["step"])
                    i = rnd.randint(0, n) if wide else max(0, min(n, d + round(rnd.gauss(0, 0.18) * n)))
                    x = p["min"] + i * p["step"]; v[p["id"]] = round(x, 4) if p.get("unit") else int(round(x))
                if all(holds(c["expression"], {**defaults, **v}) for c in m["constraints"]): cases.append((f"random {got}", v)); got += 1
            worst = 0
            for name, v in cases:
                t = time.time()
                try:
                    shape = solid(slug, k, v); bad, vol = verdict(shape, want if want else sum(len(x.Solids()) for x in shape.vals()))
                except Exception as e:  # noqa: BLE001
                    bad, vol = [f"{type(e).__name__}: {str(e)[:120]}"], 0
                worst = max(worst, time.time() - t)
                if name == "defaults":
                    if bad: tiles.append(None)
                    else:
                        b = shape.val().BoundingBox() if len(shape.vals()) == 1 else cq.Compound.makeCompound(shape.vals()).BoundingBox()
                        print(f"  {k}: {vol:.0f} mm3, {b.xlen:.1f} x {b.ylen:.1f} x {b.zlen:.1f}, {len(shape.faces().vals())} faces, {got} random of {tries}")
                        tiles.append(label(draw([(shape, colours[k])], 430, "back" if k in under else "iso"), f"{slug} / {k}"))
                if bad:
                    fails += 1; diff = {a: b for a, b in v.items() if b != defaults[a]}
                    print(f"  FAIL {k} {name}: {'; '.join(bad)} {diff}")
            if got < FUZZ: print(f"  NOTE {k}: the rules accept only {got} of {tries} random settings")
            if worst > 12: print(f"  NOTE {k}: slowest build {worst:.0f} s")
        pf = HERE / f"poses/{slug}.py"
        if pf.exists():
            try:
                P, parts = posing(slug); cl = P.get("COLOURS", {})
                shades = {n: cl.get(n) or (manifest(sp[0])["parts"][[x["id"] for x in manifest(sp[0])["parts"]].index(sp[1])]["color"]) for n, sp in P["PARTS"].items()}
                steps = P.get("STEPS", 1); worst = {}; nearest = {}; share = min(4, steps)
                crew = [subprocess.Popen([sys.executable, __file__, "--steps", slug, str(k), str(share)], stdout=subprocess.PIPE, text=True) for k in range(share)]
                for one in crew:                                   # the steps do not depend on each other
                    told = one.communicate(timeout=1200)[0]
                    if one.returncode: raise RuntimeError("a share of the steps failed")
                    for w, n in json.loads(told.strip().split("\n")[-1]):
                        for x, y, v, t in w:
                            if v > worst.get(frozenset((x, y)), (0, 0))[0]: worst[frozenset((x, y))] = (v, t)
                        for x, y, g, t in n:
                            if g < nearest.get((x, y), (9e9, 0))[0]: nearest[x, y] = (g, t)
                for i in sorted({round(steps * q) for q in P.get("SHOW", [0])}):
                    if i >= steps: continue
                    t = i / max(1, steps); at = {n: (moved(parts[n], w), shades[n]) for n, w in P["pose"](t).items()}
                    for v in P.get("VIEWS", ["iso", "front"]):              # a view may leave some parts out: (view, their names, what to call it)
                        v, out_, said = v if isinstance(v, tuple) else (v, (), v)
                        tiles.append(label(draw([x for n, x in at.items() if n not in out_], P.get("TILE", 430), v).resize((430, 430)), f"{slug} together, {said}, t={t:.2f}"))
                        if P.get("TILE"): draw([x for n, x in at.items() if n not in out_], P["TILE"], v).save(out / f"{slug}-{said.replace(' ', '-')}.png")
                eps = P.get("EPS", 0.05)
                for pair, (v, t) in sorted(worst.items(), key=lambda x: -x[1][0]):
                    if v > eps: fails += 1; print(f"  FAIL pose {' + '.join(sorted(pair))}: {v:.3f} mm3 in common at t={t:.3f}")
                for (a, b), (g, t) in nearest.items():
                    good = g <= P.get("CLOSE", 0.15); fails += not good
                    print(f"  {'touch' if good else 'FAIL gap'} {a} - {b}: {g:.3f} mm at t={t:.3f}")
                print(f"  posed {len(parts)} parts, {steps} steps, {len(worst)} pairs met")
                for line in P.get("report", lambda: [])(): print("  " + line); fails += line.startswith("FAIL")
            except Exception:  # noqa: BLE001
                fails += 1; print("  FAIL pose:\n" + traceback.format_exc()[-1500:])
        tiles = [x or label(Image.new("RGB", (430, 430), "#fdd"), "failed") for x in tiles]; cols = 4
        sheet = Image.new("RGB", (cols * 430, 430 * math.ceil(len(tiles) / cols)), "white")
        for i, x in enumerate(tiles): sheet.paste(x, ((i % cols) * 430, (i // cols) * 430))
        sheet.save(out / f"{slug}.png"); print(f"  {time.time() - t0:.0f} s"); print("::endgroup::")
    print("FAILS", fails); return fails


if __name__ == "__main__":
    if sys.argv[1] == "--steps":
        print(json.dumps(some_steps(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))); sys.exit()
    sys.exit(1 if main(sys.argv[1], sys.argv[2:]) else 0)
