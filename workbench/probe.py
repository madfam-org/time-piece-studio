"""How true are the volumes of a bent bar?"""
import math, sys, time
sys.path.insert(0, "workbench")
import cadquery as cq
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
src = open("workbench/parts/commons-lib/hardware/clock_bars.py").read()
ns = {}; exec(src, ns)

def mesh_volume(shape, tol):
    v, t = shape.tessellate(tol, 0.1); s = 0.0
    for a, b, c in t:
        p, q, r = v[a], v[b], v[c]
        s += p.dot(q.cross(r))
    return s / 6.0

def exact(shape, eps):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(shape.wrapped, g, eps, True, False); return g.Mass()

for turns, pitch, near, far in ((4, 5.0, 20.0, 20.0), (5, 4.8, 24.0, 14.0), (3, 5.0, 20.0, 20.0)):
    for per in (16, 24):
        count = per * turns
        st = [ns["bar_corners"](near + (far - near) * k / count, 360.0 * turns * k / count, pitch * turns * k / count, 2.0, 3.0) for k in range(count + 1)]
        s = ns["bent_bar"](st).val(); t0 = time.time()
        print("PROBE", turns, per, "valid", s.isValid(), "said %.1f" % s.Volume(), "mesh %.1f" % mesh_volume(s, 0.02), "adaptive %.1f" % exact(s, 1e-4), "wanted %.1f" % (6 * 2 * math.pi * turns * (near + far) / 2), "%.1f s" % (time.time() - t0), flush=True)
