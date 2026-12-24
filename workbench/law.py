"""law.py: run an escapement in the plane, from the family's own outlines, with no CAD kernel.

The wheel is always pushed forward (clockwise). At each position of the other part it goes as far as it can without
overlap, so locks, pushes and drops come out of the shapes themselves and are not put in.
"""
import json, math, re, sys, random
from pathlib import Path
from shapely import affinity
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely.prepared import prep
HERE = Path(__file__).resolve().parent


class Stub:
    """Swallows every CadQuery call: only the outlines matter here."""
    def __getattr__(self, _): return self
    def __call__(self, *a, **k): return self
    def vals(self): return []
    def __iter__(self): return iter(())


def family(slug, over=None):
    m = json.loads((HERE / f"parts/{slug}/project.json").read_text())
    ns = {p["id"]: p["default"] for p in m["parameters"]}; ns.update(over or {})
    ns.update(cq=Stub(), math=math, target_part="none", __name__="law")
    src = (HERE / f"parts/{slug}/main.py").read_text().replace("import cadquery as cq", "").split("\nMAKERS = ")[0]
    exec(compile(src, slug, "exec"), ns); return ns


def poly(points):
    p = Polygon(points); return p if p.is_valid else p.buffer(0)


def touching(wheel, stops, a, eps=2e-4):
    """Do they overlap with the wheel turned by `a`? Lists are levels: each layer of the wheel meets its own stops."""
    if not isinstance(wheel, (list, tuple)): wheel, stops = [wheel], [stops]
    return sum(affinity.rotate(w, -a, origin=(0, 0)).intersection(s).area for w, s in zip(wheel, stops)) > eps


def advance(wheel, stops, start, step=0.05, back=6.0, far=60.0, eps=2e-4):
    """Largest turn (degrees, clockwise) from about `start` that the wheel reaches before `stops`."""
    hit = lambda a: touching(wheel, stops, a, eps)
    a = start
    if hit(a):
        lo = a
        while hit(lo):
            lo -= step
            if start - lo > back: return None
        hi = lo + step
        for _ in range(14):
            mid = (lo + hi) / 2; lo, hi = (lo, mid) if hit(mid) else (mid, hi)
        return lo
    while not hit(a + step):
        a += step
        if a - start > far: return None
    lo, hi = a, a + step
    for _ in range(14):
        mid = (lo + hi) / 2; lo, hi = (lo, mid) if hit(mid) else (mid, hi)
    return lo


def cycle(wheel, stops_at, angles, start=0.0, **k):
    """[(angle of the other part, turn of the wheel)] through one whole swing, after a settling one."""
    out = []; a = None; k = dict(k); back = k.pop("back", 3.0)
    for i in range(24):   # find a place where the wheel is free to begin with
        first = stops_at(angles[0])
        if not touching(wheel, first, start + i * 1.3):
            a = advance(wheel, first, start + i * 1.3, **k); break
    if a is None: return None
    k["back"] = back
    for turn in range(2):
        for th in angles:
            a = advance(wheel, stops_at(th), a, **k)
            if a is None: return None
            if turn: out.append((th, a))
    return out


def swing(half, n=60):
    up = [-half + 2 * half * i / n for i in range(n + 1)]
    return up + up[-2:0:-1]


def rules(slug):
    m = json.loads((HERE / f"parts/{slug}/project.json").read_text()); base = {p["id"]: p["default"] for p in m["parameters"]}
    def ok(v):
        env = {**base, **v}
        return all(eval(re.sub(r"!(?!=)", " not ", c["expression"].replace("&&", " and ").replace("||", " or ")), {"__builtins__": {}}, env) for c in m["constraints"])
    return m, base, ok


def samples(slug, n, seed=1, wide=0.4):
    m, base, ok = rules(slug); rnd = random.Random(seed); got = tries = 0
    while got < n and tries < 400000:
        tries += 1; v = {}; w = rnd.random() < wide
        for p in m["parameters"]:
            k = round((p["max"] - p["min"]) / p["step"]); d = round((p["default"] - p["min"]) / p["step"])
            i = rnd.randint(0, k) if w else max(0, min(k, d + round(rnd.gauss(0, .15) * k)))
            x = p["min"] + i * p["step"]; v[p["id"]] = int(round(x)) if isinstance(p["default"], int) else round(x, 4)
        if ok(v): got += 1; yield v
    print("  accepted", got, "of", tries)


def jumps(table, limit=0.6):
    """Drops: places where the wheel ran on by itself."""
    return [(round(th, 2), round(b - a, 2)) for (_, a), (th, b) in zip(table, table[1:]) if b - a > limit]


def picture(shapes, path, size=900):
    from PIL import Image, ImageDraw
    allp = unary_union([s for s, _ in shapes]); x0, y0, x1, y1 = allp.bounds; k = (size - 40) / max(x1 - x0, y1 - y0)
    im = Image.new("RGB", (size, size), "white"); d = ImageDraw.Draw(im, "RGBA"); f = lambda p: (20 + (p[0] - x0) * k, size - 20 - (p[1] - y0) * k)
    for s, c in shapes:
        for g in getattr(s, "geoms", [s]):
            if g.is_empty or g.geom_type != "Polygon": continue
            d.polygon([f(p) for p in g.exterior.coords], fill=c, outline=(30, 30, 40, 255))
            for h in g.interiors: d.polygon([f(p) for p in h.coords], fill=(255, 255, 255, 255), outline=(30, 30, 40, 255))
    im.save(path)


def follow(wheel, stops_at, steps, **k):
    """{step: turn of the wheel} for a wheel pushed on while its stops go through one period."""
    out, a = {}, None
    for i in range(-steps, steps):
        s = stops_at((i % steps) / steps)
        if a is None:
            a = next(x * 0.7 for x in range(90) if not touching(wheel, s, x * 0.7))
        a = advance(wheel, s, a, **k)
        if a is None: raise ValueError(f"the wheel jams at step {i % steps}")
        out[i % steps] = a
    return out
