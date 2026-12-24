S = "long-clock-case"
PARTS = {n: (S, n) for n in ("base", "trunk", "trunk_door", "seat_board", "hood", "hood_door", "hood_glass", "finial")}
PARTS["dial"] = ("watch-dial", "dial")
JOINED = [("hood", "finial")]
STEPS, SHOW = 16, [0.0, 0.25, 0.75]
f = run(S, "none"); P, PINS = f["PIN"], {"trunk_door": (f["TW"] - f["PIN"], -(f["FACE"] - 0.6 * f["PIN"])), "hood_door": (f["HW"] - f["PIN"], -(f["HOOD"] - 0.6 * f["PIN"]))}
def swing(n, a): x, z = PINS[n]; return loc(x, 0, z) * loc(ry=a) * loc(-x, 0, -z)
def pose(t):
    out = {n: loc() for n in PARTS}; s = 0.5 - 0.5 * math.cos(2 * math.pi * min(1, 2 * t)); off = 150 * max(0.0, 2 * t - 1)
    out["trunk_door"] = swing("trunk_door", 100 * s); slide = loc(0, 0, off)
    for n in ("hood", "finial"): out[n] = slide
    out["hood_door"] = slide * swing("hood_door", 100 * s); out["hood_glass"] = slide * swing("hood_door", 100 * s)
    out["dial"] = loc(0, 0, -2.0)
    return out
