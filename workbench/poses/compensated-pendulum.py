S = "compensated-pendulum"
G, J = ("outer_down", "outer_up", "inner_down", "inner_up", "centre_rod"), ("jar", "jar_stirrup")
PARTS = {n: (S, n) for n in G + J}
STEPS, SHOW, VIEWS = 1, [0.0], ["front", "iso"]
def pose(t): return {**{n: loc() for n in G}, **{n: loc(120, 0) for n in J}}
