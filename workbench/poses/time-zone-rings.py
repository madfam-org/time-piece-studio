S = "time-zone-rings"
PARTS = {n: (S, n) for n in ("city_ring", "day_ring", "zone_wheel", "zone_star")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front"]
def pose(t): return {n: loc() if "ring" in n else loc(0, 0, 0) for n in PARTS}
