S = "water-clock"
PARTS = {n: (S, n) for n in ("bowl", "bowl_jet", "tank", "tank_jet", "pedestal", "jar", "jar_lid", "water_float", "float_rod", "hour_scale")}
JOINED = [("bowl", "bowl_jet"), ("tank", "tank_jet"), ("water_float", "float_rod")]
STEPS, SHOW, VIEWS = 10, [0.0, 0.7], ["iso", "front", "right"]
f = run(S, "none")
def pose(t):
    out = {n: loc() for n in PARTS}; out["bowl"] = out["bowl_jet"] = loc(-170)
    out["water_float"] = out["float_rod"] = loc(0, f["TRAVEL"] * t, 0)
    return out
