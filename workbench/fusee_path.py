"""Where every link of the chain lies when `on` turns of the fusee are covered: on the cone, in the air, on the barrel."""
import math
from law import family
import re, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
def numbers(over={}):
    m = json.loads((HERE / "parts/fusee-and-chain/project.json").read_text()); ns = {"math": math}
    ns.update({p["id"]: float(p["default"]) if p.get("unit") else p["default"] for p in m["parameters"]}); ns.update(over)
    code = (HERE / "specs/fusee-and-chain.py").read_text().split("CODE = '''")[1].split("def groove")[0]; exec(code, ns); return ns
def path(on, over={}, count=44, before=22):
    """The fusee's turn, and (x, y, z, turn, tilt) of `count` links, `before` of them still on the cone."""
    n = numbers(over); r, R, A, p = n["reach"](on), n["ROUND"], n["APART"], n["link_pitch"]
    # The cone turns so that the place `on` stands at `lift`, where the straight run to the barrel begins.
    dip = math.degrees(math.asin((R - r) / A)); lift = 90.0 - dip; turned = lift - 360.0 * on     # both circles touch the run from above
    pts, t = [], 0.0
    while t < on:
        a = math.radians(turned + 360.0 * t); q = n["reach"](t); pts.append((q * math.cos(a), q * math.sin(a), n["level"](t))); t += 0.002
    slope = n["RISE"] / (2 * math.pi)
    def z_after(s):   # a link keeps the height it has in the groove
        t, done = on, 0.0
        while done < s: d = min(0.5, s - done); t += d / (2 * math.pi * n["reach"](t)); done += d
        return n["level"](t)
    a = math.radians(lift); B = (-A + R * math.cos(a), R * math.sin(a)); C = (r * math.cos(a), r * math.sin(a)); L = math.dist(B, C); s = 0.0; k0 = len(pts)
    while s < L + p * count:
        if s < L: x, y = C[0] + (B[0] - C[0]) * s / L, C[1] + (B[1] - C[1]) * s / L
        else: b = a + (s - L) / R; x, y = -A + R * math.cos(b), R * math.sin(b)
        pts.append((x, y, s)); s += 0.25
    pts = pts[:k0] + [(x, y, z_after(s)) for x, y, s in pts[k0:]]
    # pins one chord apart, going both ways from the lift
    def march(i, way, num):
        out, at = [], pts[i]
        while len(out) < num:
            j = i
            while math.dist(pts[j], at) < p:
                j += way
                if not 0 <= j < len(pts): return out
            u, v = pts[j - way], pts[j]; lo, hi = 0.0, 1.0
            for _ in range(30):
                m = (lo + hi) / 2; w = tuple(a + (b - a) * m for a, b in zip(u, v)); lo, hi = (m, hi) if math.dist(w, at) < p else (lo, m)
            at = w; out.append(at); i = j - way if way > 0 else j - way
        return out
    pins = march(k0, -1, before)[::-1] + [pts[k0]] + march(k0, 1, count - before); links = []
    for u, v in zip(pins, pins[1:]):
        links.append(((u[0] + v[0]) / 2, (u[1] + v[1]) / 2, (u[2] + v[2]) / 2, math.degrees(math.atan2(v[1] - u[1], v[0] - u[0])), math.degrees(math.asin((v[2] - u[2]) / p))))
    return turned, links
if __name__ == "__main__":
    for on in (0.5, 1.6, 3.4, 4.9):
        t, l = path(on); print(on, round(t, 1), len(l), [tuple(round(q, 2) for q in l[i]) for i in (0, len(l) // 2, -1)])
    n = numbers(); print({k: round(n[k], 2) for k in ("TALL", "RISE", "TOP", "LINKS", "APART", "ROUND")})
