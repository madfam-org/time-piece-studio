from flat25 import parts as plane
from t_chro import at_level, rot, area
S = "alarm-works"
PARTS = {n: (S, n) for n in ("set_disc", "hour_ring", "release_lever", "alarm_wheel", "alarm_hammer", "buzzer_disc", "buzzer_cup")}
STEPS, SHOW, VIEWS = 36, [0.0, 0.5], ["iso", "front", "side"]
f = plane(S); T, LV, D = f["T"], f["LEVEL"], f["drop"]
pins, wheel = at_level(f["alarm_hammer"](), T / 2 - LV), at_level(f["alarm_wheel"](), T / 2 - LV)
def swing():
    a, out = 0.0, []
    for k in range(161):
        w = -f["PITCH"] * k / 80
        hits = lambda x: area(rot(pins, x, f["HAMMER"]), rot(wheel, w, f["WHEEL"])) > 1e-4
        if hits(a): a = next(x for d in range(1, 400) for x in (a + d * 0.05, a - d * 0.05) if not hits(x) and not hits(x + (0.05 if x > a else -0.05)))
        out.append((w, a))
    return out
run = swing()
def spin(p, a): return loc(p[0], p[1], 0, a) * loc(-p[0], -p[1])
def pose(t):
    x = 22.0 - 26.0 * t                                                              # the nose comes from the left, clockwise
    ahead = max(0, min(5, math.ceil(x / 2.4 - 1e-9))); high = D * (1.0 - ahead / 5.0) if x < 12.0 else D
    up = f["RISE"] if 12.0 <= x <= 13.9 else (0.0 if x > 13.9 else max(0.0, min(f["RISE"], D - high - 0.02)))
    X, Z = f["ROCK"]; dx, dz = f["UNDER"] - X, -f["PAD"] - Z; q = math.degrees(math.asin((up - 0.02 - f["PAD"] - Z) / math.hypot(dx, dz)) - math.atan2(dz, dx))
    free = 0.0 < 13.9 - x < 9.0; w, a = run[min(160, int((13.9 - x) / 9.0 * 160))] if free else (0.0, 0.0)
    if not free and x < 5: w, a = 0.0, 0.0
    y = -3.2 * f["R"]
    return dict(set_disc=loc(), hour_ring=loc(0, 0, up - 0.01, x - 60.0), release_lever=loc(X, 0, Z) * loc(ry=-q) * loc(-X, 0, -Z), alarm_wheel=spin(f["WHEEL"], w), alarm_hammer=spin(f["HAMMER"], a), buzzer_disc=loc(0, y, 0.01), buzzer_cup=loc(0, y, 0))
