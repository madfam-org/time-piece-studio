S = "calendar-works"
PARTS = {n: (S, n) for n in ("date_ring", "day_disc", "date_wheel", "date_jumper", "day_jumper", "corrector")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "back"]
def pose(t): return {n: loc() for n in PARTS}
