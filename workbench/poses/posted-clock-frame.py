S = "posted-clock-frame"
PARTS = {"plate": (S, "end_plate"), "plate2": (S, "end_plate"), "arch": (S, "bell_arch"), "arch2": (S, "bell_arch"), "fret": (S, "fret"), "door": (S, "side_door")}
for k in range(4): PARTS.update({f"post{k}": (S, "corner_post"), f"foot{k}": (S, "foot"), f"finial{k}": (S, "finial")})
for k in range(3): PARTS.update({f"bar{k}": (S, "upright_bar"), f"wedge{k}": (S, "bar_wedge")})
STEPS, SHOW, VIEWS = 6, [0.0, 0.5], ["iso", "front", "back"]
f = run(S, "none"); X, Y, H = f["X"], f["Y"], f["H"]
def pose(t):
    s = 0.5 - 0.5 * math.cos(2 * math.pi * t); up = 0.35 * f["plate"] + 0.05
    out = {"plate": loc(), "plate2": loc(0, -2 * H - f["plate"], 0), "arch": loc(), "arch2": loc(0, up, 0) * loc(ry=180 - 2 * math.degrees(math.atan2(Y, X))), "fret": loc()}
    for k, (x, z) in enumerate([(0, 0), (2 * X, 0), (2 * X, -2 * Y), (0, -2 * Y)]):
        for n in ("post", "foot", "finial"): out[f"{n}{k}"] = loc(x, 0, z)
    for k, y in enumerate(f["BARS"]): out[f"bar{k}"] = out[f"wedge{k}"] = loc(0, 0, -y)
    hx, hz = -X + 0.2 * f["plate"], -(Y - 1.9 * f["R"]); out["door"] = loc(hx, 0, hz) * loc(ry=-95 * s) * loc(-hx, 0, -hz)
    return out
