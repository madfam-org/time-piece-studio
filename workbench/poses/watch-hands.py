H, D, M = "watch-hands", "watch-dial", "motion-work"
PARTS = {"dial": (D, "dial"), "cannon": (M, "cannon_pinion"), "hour_wheel": (M, "hour_wheel"), "minute_wheel": (M, "minute_wheel"), "hour": (H, "hour"), "minute": (H, "minute"), "seconds": (H, "seconds")}
f = run(M, "hour_wheel"); g = run(D, "dial"); h = run(H, "hour")
base = f["UP"] + f["thickness"] + 0.6
def pose(t):
    top = f["TOP"]; T = h["thickness"]
    return {"dial": loc(0, 0, base), "cannon": loc(), "hour_wheel": loc(), "minute_wheel": loc(f["APART"], 0, 0, 180 + 180 / f["MINUTE_TEETH"]),
            "hour": loc(0, 0, top - 1.9 * T, -304), "minute": loc(0, 0, top + 0.6, 90 - 54 - 90), "seconds": loc(0, 0, top + f["minute_seat"] + 0.3, -180)}
JOINED = [("minute_wheel", "hour_wheel")]
