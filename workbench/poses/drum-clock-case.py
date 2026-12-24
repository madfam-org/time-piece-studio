S = "drum-clock-case"
STA = dict(dial_dia=220, deep=40, front=20, keys=0, wall=3, stud_dia=9)
PARTS = {n: (S, n) for n in ("drum", "glass", "bezel", "leg", "bell", "bell_post", "carry_handle")}
PARTS.update(leg2=(S, "leg"), bell2=(S, "bell"), post2=(S, "bell_post"), arm=(S, "wall_arm", STA), **{f"{n}{k}": (S, n, STA) for n in ("drum", "glass", "bezel") for k in (3, 4)})
JOINED = [("drum", "leg"), ("drum", "leg2"), ("drum", "bell_post"), ("drum", "post2")]
STEPS, SHOW, VIEWS = 4, [0.0, 0.5], ["iso", "front", "back"]
f, g = run(S, "none"), run(S, "none", STA)
def pose(t):
    out = {n: loc() for n in PARTS}; a = 2 * f["SLOPE"]; out["leg2"] = loc(rz=-a); out["bell2"] = out["post2"] = loc(rz=a); out["bezel"] = loc(0, 0, 90 * t)
    out["glass"] = loc(0, 0, 60 * t)
    at = loc(330, 0, 0); mid = g["BACK"] - g["wall"] - 0.1 - max(3.0, g["wall"]) - 0.06 * g["dial_dia"]; out["arm"] = at
    for n in ("drum", "glass", "bezel"): out[n + "3"] = at; out[n + "4"] = at * loc(0, 0, 2 * mid) * loc(ry=180)
    return out
