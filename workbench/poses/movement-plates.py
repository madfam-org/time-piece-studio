S = "movement-plates"
PARTS = {n: (S, n) for n in ("main_plate", "train_bridge", "balance_cock", "lever_bridge")}
COLOURS = {"train_bridge": "#d8b866", "lever_bridge": "#8fa6c0"}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front"]
def pose(t): return {n: loc() for n in PARTS}
