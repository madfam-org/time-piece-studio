S = "clock-gears"
PARTS = {"wheel": (S, "wheel"), "pinion": (S, "pinion"), "lantern_wheel": (S, "lantern_wheel"), "lantern_pinion": (S, "lantern_pinion")}
STEPS, SHOW, EPS = 24, [0.0], 0.05
f = run(S, "wheel"); N, L, M = f["wheel_teeth"], f["pinion_leaves"], f["module"]; D = M * (N + L) / 2
def pose(t):
    a = 360 / N * t; b = a * N / L; Y = -M * (N + 8)
    return {"wheel": loc(rz=-a), "pinion": loc(D, 0, -2, 180 + 180 / L + b), "lantern_wheel": loc(0, Y, 0, -a), "lantern_pinion": loc(D, Y, -4, 180 + b)}
