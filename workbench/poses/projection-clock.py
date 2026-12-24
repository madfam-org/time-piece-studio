S = "projection-clock"
PARTS = {n: (S, n) for n in ("lamp_house", "dial_slide", "hour_slide", "minute_slide", "focus_tube", "lens", "swivel_foot")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "side", "cut"]
def pose(t): return {n: loc() for n in PARTS}
