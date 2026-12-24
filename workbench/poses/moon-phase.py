S = "moon-phase"
PARTS = {n: (S, n) for n in ("moon_disc", "moon_cover", "moon_jumper", "moon_driver")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front"]
def pose(t): return {n: loc() for n in PARTS}
