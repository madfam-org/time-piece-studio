S = "carriage-clock-case"
PARTS = {n: (S, n) for n in ("base", "top_frame", "front_glass", "side_glass", "top_glass", "rear_door", "handle", "handle_screw")}
PARTS.update(side2=(S, "side_glass"), screw2=(S, "handle_screw"), **{f"post{k}": (S, "corner_post") for k in range(4)})
JOINED = [("top_frame", "handle_screw"), ("top_frame", "screw2")]
STEPS, SHOW, VIEWS = 14, [0.0, 0.3, 0.6], ["iso", "front", "back"]
f = run(S, "none"); M, H = -f["MIDDLE"], f["PIN_Z"]; (hx, hy), C = f["HINGE"], f["centres"]()
def pose(t):
    s = 0.5 - 0.5 * math.cos(2 * math.pi * t); out = {n: loc() for n in PARTS}; half = loc(0, 0, 2 * M) * loc(ry=180)
    out["side2"] = out["screw2"] = half
    x0, y0 = C[0]
    for k, (x, y, a) in enumerate([(C[0][0], C[0][1], 0), (C[2][0], C[2][1], 90), (C[3][0], C[3][1], 180), (C[1][0], C[1][1], 270)]):
        out[f"post{k}"] = loc(x, 0, -y) * loc(ry=a) * loc(-x0, 0, y0)
    out["rear_door"] = loc(hx, 0, -hy) * loc(ry=-110 * s) * loc(-hx, 0, hy); out["handle"] = loc(0, H, M) * loc(rx=-f["FOLD"] * s) * loc(0, -H, -M)
    return out
