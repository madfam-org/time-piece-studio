S = "torsion-pendulum"
PARTS = {n: (S, n) for n in ("ball_pendulum", "ribbon", "ribbon_fork", "ribbon_hanger")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "side"]
def pose(t): return {n: loc() for n in PARTS}
