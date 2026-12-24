S = "pocket-watch-case"
PARTS = {n: (S, n) for n in ("middle", "bow", "crown", "bezel", "glass", "front_cover", "back_cover", "hinge_pin")}
PARTS.update(pin2=(S, "hinge_pin"), dial=("watch-dial", "dial"))
STEPS, SHOW, VIEWS = 12, [0.0, 0.5], ["room", "iso", "back"]
f = run(S, "none"); A, T, Z = -f["AXIS"], f["T"], f["ZB"]
def pose(t):
    s = 0.5 - 0.5 * math.cos(2 * math.pi * t); out = {n: loc() for n in PARTS}
    out["front_cover"] = out["hinge_pin"] = loc(0, A, T) * loc(rx=115 * s) * loc(0, -A, -T)
    out["back_cover"] = loc(0, A, Z) * loc(rx=-115 * s) * loc(0, -A, -Z); out["pin2"] = loc(0, 0, Z - T)
    out["bow"] = loc(0, f["PIVOT"], f["MID"]) * loc(rx=60 * math.sin(2 * math.pi * t)) * loc(0, -f["PIVOT"], -f["MID"])
    out["bezel"] = out["glass"] = loc(0, 0, 0)
    return out
