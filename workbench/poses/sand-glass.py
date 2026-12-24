S = "sand-glass"
LATE = dict(passed=0.85)
PARTS = {n: (S, n) for n in ("bulb", "neck_plate", "neck_ring", "end_board", "sand_above", "sand_below")}
PARTS.update(bulb2=(S, "bulb"), ring2=(S, "neck_ring"), board2=(S, "end_board"), **{f"post{k}": (S, "post") for k in range(4)}, late=(S, "bulb"), late2=(S, "bulb"), latep=(S, "neck_plate"), above2=(S, "sand_above", LATE), below2=(S, "sand_below", LATE))
CLOSE = 0.0
STEPS, SHOW, VIEWS = 2, [0.0], ["room", "front"]
f = run(S, "none")
def pose(t):
    out = {n: loc() for n in PARTS}; far = loc(95)
    out["bulb2"] = out["board2"] = loc(rx=180); out["ring2"] = loc(ry=180); out["sand_below"] = loc(0, 0, 0)
    for k in range(4): out[f"post{k}"] = loc(ry=90 * k)
    out["late"] = out["latep"] = out["above2"] = out["below2"] = far; out["late2"] = far * loc(rx=180)
    return out
