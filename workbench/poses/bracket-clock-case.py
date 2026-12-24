S = "bracket-clock-case"
PARTS = {n: (S, n) for n in ("body", "front_door", "back_door", "top", "handle", "handle_post", "foot")}
PARTS.update(glass=(S, "door_glass"), post2=(S, "handle_post"), foot2=(S, "foot"), foot3=(S, "foot"), foot4=(S, "foot"))
JOINED = [("top", "handle_post"), ("top", "post2"), ("top", "body")]
STEPS, SHOW, VIEWS = 14, [0.0, 0.3, 0.7], ["iso", "front", "back"]
f = run(S, "none"); X, H = f["HW"] - f["PIN"], f["AXLE"]
MID = -f["MIDDLE"]
def swing(x, z, a): return loc(x, 0, z) * loc(ry=a) * loc(-x, 0, -z)
def pose(t):
    s = 0.5 - 0.5 * math.cos(2 * math.pi * t); out = {n: loc() for n in PARTS}
    out["front_door"] = out["glass"] = swing(X, -(f["FACE"] - 0.6 * f["PIN"]), 105 * s); out["back_door"] = swing(X, -(f["REAR"] + 0.6 * f["PIN"]), -105 * s)
    out["handle"] = loc(0, H, MID) * loc(rx=75 * math.sin(2 * math.pi * t)) * loc(0, -H, -MID); out["post2"] = loc(0, 0, 2 * MID) * loc(ry=180)
    out["foot2"] = loc(0, 0, 2 * MID) * loc(ry=180)
    r = 0.9 * f["foot_high"]; dx = 2 * (f["HW"] - 0.8 * r); out["foot3"] = loc(dx); out["foot4"] = loc(-dx) * out["foot2"]
    return out
