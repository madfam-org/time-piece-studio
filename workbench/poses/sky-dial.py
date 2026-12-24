S = "sky-dial"
PARTS = {n: (S, n) for n in ("star_disc", "horizon_plate")}
STEPS, SHOW, VIEWS = 8, [0.0, 0.5], ["iso", "front"]
def pose(t): return {"star_disc": loc(0, 0, 0, 360 * t), "horizon_plate": loc()}
