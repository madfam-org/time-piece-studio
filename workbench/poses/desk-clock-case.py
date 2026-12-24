S, N = "desk-clock-case", "nixie-tube"
PARTS = {n: (S, n) for n in ("shell", "window", "back_plate", "push_button", "snooze_bar", "set_knob", "tube_box", "tube_floor")}
PARTS.update({f"{n}{k}": (N, n) for k in range(4) for n in ("tube_base", "tube_glass")}, **{f"button{k}": (S, "push_button") for k in range(1, 4)})
STEPS, SHOW, VIEWS = 8, [0.0], ["room", "front", "rear"]
f = run(S, "none"); AWAY = f["H"] + 90.0
JOINED = [(f"tube_base{k}", f"tube_glass{k}") for k in range(4)]
def pose(t):
    s = f["press"] * (0.5 - 0.5 * math.cos(2 * math.pi * t)); out = {n: loc() for n in PARTS}
    out["push_button"] = loc(0, -s, 0); out["snooze_bar"] = loc(0, s - f["press"], 0)
    for k in range(1, 4): out[f"button{k}"] = loc(k * f["STEP"], -s if k % 2 else 0, 0)
    x, y, z = 0, 0, f["KNOB_Z"]; out["set_knob"] = loc(0, y, z) * loc(rx=360 * t) * loc(0, -y, -z)
    box = loc(0, -AWAY, 0); out["tube_box"] = out["tube_floor"] = box
    for k in range(4):
        for n in ("tube_base", "tube_glass"): out[f"{n}{k}"] = box * loc((k - 1.5) * f["SPAN"], 0, 0) * loc(rx=-90)
    return out
