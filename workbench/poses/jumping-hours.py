S = "jumping-hours"
PARTS = {n: (S, n) for n in ("hour_disc", "hour_finger", "hour_jumper", "hour_plate")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "back"]
def pose(t): return {n: loc() for n in PARTS}
