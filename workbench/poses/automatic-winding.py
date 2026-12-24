S = "automatic-winding"
PARTS = {n: (S, n) for n in ("winding_rotor", "pawl_lever", "pawl_wheel")}
PARTS.update(rim=(S, "oneway_rim"), hub=(S, "oneway_hub"))
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "back"]
def pose(t): return {**{n: loc() for n in ("winding_rotor", "pawl_lever", "pawl_wheel")}, "rim": loc(70, -80), "hub": loc(70, -80)}
