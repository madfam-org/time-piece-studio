S = "nixie-tube"
PARTS = {"grid": (S, "tube_grid"), "base": (S, "tube_base"), "glass": (S, "tube_glass")}
for k in range(10): PARTS[f"figure{k}"] = (S, "tube_figure", {"figure": k})
COLOURS = {f"figure{k}": "#ff8a3c" if k == 5 else "#8a8f98" for k in range(10)}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "side", "cut"]
def pose(t): return {n: loc() for n in PARTS}
