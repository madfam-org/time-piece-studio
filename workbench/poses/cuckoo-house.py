S = "cuckoo-house"
PARTS = {n: (S, n) for n in ("house", "roof_board", "back_board", "leaf_crest", "hour_ring", "cone_weight", "leaf_pendulum")}
PARTS.update(roof2=(S, "roof_board"), cone2=(S, "cone_weight"), frame=("cuckoo-works", "door_frame"))
STEPS, SHOW, VIEWS = 8, [0.0, 0.3], ["room", "front", "rear"]
f, g = run(S, "none"), run("cuckoo-works", "none")
def pose(t):
    out = {n: loc() for n in PARTS}; M = -f["MIDDLE"]
    out["roof2"] = loc(0, 0, 2 * M) * loc(ry=180)
    edge = 0.12 * g["Q"]; left = g["SWING"][0] - g["TUBE"] / 2 - 0.04 * g["Q"]   # the frame, set into the opening
    out["frame"] = loc(-(left + g["RIGHT"] + edge) / 2, f["SILL"] + f["door_high"] / 2 - (g["BOTTOM"] + g["TOP"] - edge) / 2, -g["FRONT"])
    y = f["LOW"] - 30; out["cone_weight"] = loc(-0.2 * f["wide"], y - 40 * t, -0.62 * f["deep"]); out["cone2"] = loc(0.2 * f["wide"], y - 60 + 30 * t, -0.62 * f["deep"])
    out["leaf_pendulum"] = loc(0, f["LOW"] + 24, -0.3 * f["deep"]) * loc(rz=5 * math.sin(2 * math.pi * t))
    return out
