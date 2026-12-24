from flat25 import parts as plane, affinity
from law import cycle
S = "remontoire"
f = plane(S); fk, wh = (f[k]().shadow() for k in ("stop_fork", "stop_wheel")); cam = f["cam_outline"]()
P, W = -f["fork_arm"], -f["fork_arm"] - f["AWAY"]
def swung(turn):
    """The angle of the fork: its jaws stand evenly round the cam."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn)); xy = [(x * c - y * s - P, x * s + y * c) for x, y in cam]
    lo, hi = -20.0, 20.0
    for _ in range(40):
        m = (lo + hi) / 2; u = [y * math.cos(math.radians(m)) - x * math.sin(math.radians(m)) for x, y in xy]
        lo, hi = (m, hi) if max(u) + min(u) > 0 else (lo, m)
    return lo
STEPS, SHOW, VIEWS = 24, [0.0, 0.25, 0.5], ["iso", "front"]
turns = [120.0 * k / STEPS for k in range(STEPS + 1)]
went = [w - 0.12 for _, w in cycle(affinity.translate(wh, -W, 0), lambda q: affinity.translate(affinity.rotate(fk, q, origin=(P, 0)), -W, 0), [swung(a) for a in turns], step=.1)]
PARTS = {n: (S, n) for n in ("rounded_cam", "stop_fork", "stop_wheel", "spring_wheel")}
def pose(t):
    k = min(STEPS, round(t * STEPS)); wheel = went[k]
    return dict(rounded_cam=loc(rz=turns[k]), stop_fork=about(P, swung(turns[k])), stop_wheel=about(W, wheel), spring_wheel=loc(rz=(wheel - went[0]) * 120.0 / f["STEP"]))
def about(x, a): return loc(x - x * math.cos(math.radians(a)), -x * math.sin(math.radians(a)), 0, a)
