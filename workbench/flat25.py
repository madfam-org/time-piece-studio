"""flat25.py: the families' solids as stacks of flat layers, so that parts can be posed together with no CAD kernel.

Each solid is a list of (polygon, low, high). Enough for plates, arms, wheels, pins and turned parts whose axis is z.
"""
import math, sys
from shapely import affinity
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from law import family, samples, poly, HERE


class L25:
    def __init__(s, layers=()): s.l = [(p, a, b) for p, a, b in layers if not p.is_empty and b - a > 1e-9]
    def union(s, o, **k): return L25(s.l + o.l)
    add = union
    def _split(s, o, op):
        out = []
        for p, a, b in s.l:
            cuts = sorted({a, b, *[z for _, c, d in o.l for z in (c, d) if a < z < b]})
            for lo, hi in zip(cuts, cuts[1:]):
                m = (lo + hi) / 2; q = unary_union([g for g, c, d in o.l if c < m < d]); out.append((op(p, q), lo, hi))
        return L25(out)
    def cut(s, o, **k): return s._split(o, lambda p, q: p.difference(q))
    def intersect(s, o, **k): return s._split(o, lambda p, q: p.intersection(q))
    def translate(s, v): return L25([(affinity.translate(p, v[0], v[1]), a + v[2], b + v[2]) for p, a, b in s.l])
    def mirror(s, plane="XY", *k):
        if plane == "XY": return L25([(p, -b, -a) for p, a, b in s.l])
        return L25([(affinity.scale(p, -1 if plane == "YZ" else 1, -1 if plane == "XZ" else 1, origin=(0, 0)), a, b) for p, a, b in s.l])
    def rotate(s, o, e, deg):
        d = (e[0] - o[0], e[1] - o[1], e[2] - o[2])
        if abs(d[0]) + abs(d[1]) < 1e-9: return L25([(affinity.rotate(p, deg * (1 if d[2] > 0 else -1), origin=(o[0], o[1])), a, b) for p, a, b in s.l])
        if abs(abs(deg) - 180) < 1e-9 and abs(d[2]) < 1e-9:
            ang = math.degrees(math.atan2(d[1], d[0]))
            return L25([(affinity.rotate(affinity.scale(affinity.rotate(p, -ang, origin=(0, 0)), 1, -1, origin=(0, 0)), ang, origin=(0, 0)), -b, -a) for p, a, b in s.l])
        raise NotImplementedError("tilted")
    def edges(s, *a): return s
    faces = workplane = edges
    def fillet(s, *a): return s
    chamfer = fillet
    def vals(s): return [s]
    def val(s): return s
    def combine(s, *a, **k): return s
    clean = combine
    def at(s, x=0, y=0, a=0, z=0): return L25([(affinity.translate(affinity.rotate(p, a, origin=(0, 0)), x, y), c + z, d + z) for p, c, d in s.l])
    def top(s): return max(b for _, _, b in s.l)
    def low(s): return min(a for _, a, _ in s.l)
    def reach(s): return max(math.hypot(*q) for p, _, _ in s.l for g in getattr(p, "geoms", [p]) for q in g.exterior.coords)
    def shadow(s): return unary_union([p for p, _, _ in s.l])


class WP:
    """The handful of Workplane calls the families make on the XY plane."""
    def __init__(s, plane="XY", *a, **k): s.plane, s.path, s.shapes, s.o = plane, [], [], (0, 0); s.spots = [(0, 0)]
    def _need(s):
        if s.plane != "XY": raise NotImplementedError(s.plane)
    def center(s, x, y): s.o = (s.o[0] + x, s.o[1] + y); s.spots = [(0, 0)]; return s
    def pushPoints(s, p): s.spots = [(q[0], q[1]) for q in p]; return s
    def workplane(s, offset=0, **k): s.off = offset; return s
    def _put(s, g): s.shapes += [affinity.translate(g, x + s.o[0], y + s.o[1]) for x, y in s.spots]; return s
    def rect(s, w, h, **k): return s._put(sbox(-w / 2, -h / 2, w / 2, h / 2))
    def circle(s, r): return s._put(Point(0, 0).buffer(r, 48))
    def polyline(s, pts, **k): s.path = list(map(tuple, pts)); return s
    def moveTo(s, x, y): s.path = [(x, y)]; return s
    def lineTo(s, x, y): s.path.append((x, y)); return s
    def threePointArc(s, m, e):
        (ax, ay), (bx, by), (cx, cy) = s.path[-1], m, e; d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        if abs(d) < 1e-12: s.path.append(e); return s
        ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
        uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
        r = math.hypot(ax - ux, ay - uy); t0, t1, t2 = (math.atan2(y - uy, x - ux) for x, y in ((ax, ay), (bx, by), (cx, cy)))
        sweep = (t2 - t0) % (2 * math.pi)
        if (t1 - t0) % (2 * math.pi) > sweep: sweep -= 2 * math.pi
        s.path += [(ux + r * math.cos(t0 + sweep * i / 24), uy + r * math.sin(t0 + sweep * i / 24)) for i in range(1, 25)]; return s
    def text(s, *a, **k): return L25()
    def close(s): s.shapes.append(poly([(x + s.o[0], y + s.o[1]) for x, y in s.path])); return s
    def extrude(s, h, **k):
        s._need(); z = getattr(s, "off", 0); g = None                     # nested outlines are holes, as in CadQuery
        for q in sorted(s.shapes, key=lambda q: -q.area): g = q if g is None else (g.difference(q) if g.contains(q.buffer(-1e-6)) else g.union(q))
        return L25([(g, min(z, z + h), max(z, z + h))])
    def box(s, x, y, z, centered=True):
        c = (centered,) * 3 if isinstance(centered, bool) else centered
        g = sbox(-x / 2 if c[0] else 0, -y / 2 if c[1] else 0, x / 2 if c[0] else x, y / 2 if c[1] else y); a = -z / 2 if c[2] else 0
        s._need(); return L25([(g, a, a + z)])


def ring_of(r, x=0, y=0): return Point(x, y).buffer(r, 48)


def turned(outline, slices=10):
    g = poly(outline); zs = sorted({z for _, z in outline}); out = []
    for lo, hi in zip(zs, zs[1:]):
        if hi - lo < 1e-9: continue
        straight = len({round(g.intersection(LineString([(0, q), (1e4, q)])).length, 6) for q in (lo + 1e-6, hi - 1e-6)}) == 1; n = 1 if straight else slices
        for i in range(n):
            a, b = lo + (hi - lo) * i / n, lo + (hi - lo) * (i + 1) / n; cutline = g.intersection(LineString([(0, (a + b) / 2), (1e4, (a + b) / 2)]))
            for q in getattr(cutline, "geoms", [cutline]):
                if q.is_empty or q.length < 1e-9: continue
                x0, x1 = q.bounds[0], q.bounds[2]; p = ring_of(x1); out.append((p.difference(ring_of(x0)) if x0 > 1e-9 else p, a, b))
    return L25(out)


def crossings(hub, rim, spokes, width, height, z=0.0):
    g = ring_of(rim / 2).difference(ring_of(hub / 2)); arms = unary_union([affinity.rotate(sbox(0, -width / 2, rim, width / 2), 360 * k / spokes, origin=(0, 0)) for k in range(spokes)])
    return L25([(g.difference(arms), z, z + height)])


def fan(inner, outer, a, b):
    n = max(2, int(abs(b - a) / 3)); p = [math.radians(a + (b - a) * i / n) for i in range(n + 1)]
    return poly([(outer * math.cos(t), outer * math.sin(t)) for t in p] + [(inner * math.cos(t), inner * math.sin(t)) for t in reversed(p)])


HELPERS = {
    "flat": lambda pts, height, z=0.0: L25([(poly(pts), z, z + height)]),
    "disc": lambda d, height, z=0.0, x=0.0, y=0.0: L25([(ring_of(d / 2, x, y), z, z + height)]),
    "tube": lambda o, i, height, z=0.0: L25([(ring_of(o / 2).difference(ring_of(i / 2)), z, z + height)]),
    "turned": turned,
    "capsule": lambda a, b, w, height, z=0.0: L25([(LineString([a, b]).buffer(w / 2, 24), z, z + height)]),
    "sector": lambda i, o, a, b, height, z=0.0: L25([(fan(i, o, a, b), z, z + height)]),
    "crossings": crossings,
    "cut_all": lambda body, tools: body.cut(tools),
    "drill": lambda body, d, x=0.0, y=0.0: body.cut(L25([(ring_of(d / 2, x, y), -1e4, 1e4)])),
    "around": lambda shape, n, start=0.0: L25([(affinity.rotate(p, start + 360 * k / n, origin=(0, 0)), a, b) for k in range(n) for p, a, b in shape.l]),
    "dial_marks": lambda *a, **k: L25(), "dial_figures": lambda *a, **k: L25(), "words": lambda *a, **k: L25(),
}


def _own(module):
    """The functions of a shared module, over the layer helpers."""
    import re as _re
    src = (HERE / f"parts/commons-lib/hardware/{module}.py").read_text().replace("import cadquery as cq", ""); ns = dict(HELPERS); exec(src, ns); return ns


def arbor(steps, z=0.0):
    out = []
    for d, h in steps: out.append((ring_of(d / 2), z, z + h)); z += h
    return L25(out)


HELPERS["arbor"] = arbor


class CQ: Workplane = WP; Vector = staticmethod(lambda *a: a)


def parts(slug, over=None):
    """{name: function} of a family, its solids being layers."""
    ns = family(slug, over)
    for k, f in HELPERS.items():
        if k in ns: ns[k] = f
    ns["cq"] = CQ; return ns


def common(a, b, eps=1e-3):
    """Volume two stacks share."""
    v = 0.0
    for p, z0, z1 in a.l:
        for q, w0, w1 in b.l:
            h = min(z1, w1) - max(z0, w0)
            if h > 1e-6 and p.intersects(q): v += p.intersection(q).area * h
    return v if v > eps else 0.0


def clashes(at, ok=()):
    """[(names, volume)] of the posed parts that share space, but for the pairs in `ok`."""
    names, ok, out = list(at), set(map(frozenset, ok)), []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if frozenset((a, b)) in ok: continue
            v = common(at[a], at[b])
            if v > 0.02: out.append((a + " + " + b, round(v, 2)))
    return out


def show(at, path, size=900, colours=None):
    from law import picture
    tint = [(201, 162, 74), (90, 120, 160), (200, 70, 60), (90, 150, 100), (150, 110, 170), (110, 110, 120), (220, 140, 60), (70, 160, 170)]
    picture([(p, (*(colours or tint)[i % len(tint)], 110)) for i, s in enumerate(at.values()) for p, _, _ in s.l], path, size)


def jumps(star, rest, driver, angles, pitch, way=-1, fine=80):
    """A star wheel held by a jumper and pushed by a driver: its place after each of `angles`, or None if it jams.

    `star(a)`, `driver(b)` give plane shapes. The jumper pulls to the nearest rest (`rest` + k * pitch); the driver
    wins, and pushes the way it goes (`way`)."""
    a, out, k = rest, [], pitch / fine
    hit = lambda x, d: star(x).intersection(d).area > 2e-4
    for b in angles:
        d = driver(b); goal = rest + pitch * round((a - rest) / pitch)
        if hit(a, d):
            for n in range(1, int(1.4 * fine)):
                if not hit(a + way * n * k, d): a += way * n * k; break
            else: return out + [None]
        else:
            while abs(goal - a) > 1e-9:
                t = a + max(-k, min(k, goal - a))
                if hit(t, d): break
                a = t
        out.append(a)
    return out


def sweep_(middle, half, reach, width, sense=1):
    """Driver angles from before to after its meeting with the star, fine enough for its width."""
    n = max(40, int(2 * math.radians(half) * reach / (width / 6)))
    return [middle + sense * (-half + 2 * half * i / n) for i in range(n + 1)]
