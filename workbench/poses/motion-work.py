S = "motion-work"
PARTS = {n: (S, n) for n in ("cannon_pinion", "minute_wheel", "hour_wheel")}
STEPS, SHOW, EPS = 36, [0.0], 0.05
f = run(S, "hour_wheel"); c, m, C, H, D = f["cannon_leaves"], f["minute_leaves"], f["MINUTE_TEETH"], f["HOUR_TEETH"], f["APART"]
def pose(t):
    a = 360 / c * t                       # the minute hand, one leaf on, clockwise
    b = a * c / C; h = b * m / H
    # the minute wheel shows the cannon a space; its pinion leaf then falls where it falls, and the hour wheel is turned to suit
    base = 180 + 180 / C
    lean = (base - 180) % (360 / m)       # nearest leaf past the line of centres
    return {"cannon_pinion": loc(rz=-a), "minute_wheel": loc(D, 0, 0, base + b), "hour_wheel": loc(rz=180 / H - lean * m / H - h)}
