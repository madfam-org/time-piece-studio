S = "word-clock"
PARTS = {n: (S, n) for n in ("letter_face", "light_grid", "lamp_plate", "wall_frame")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "back", "cut"]
def pose(t): return {n: loc() for n in PARTS}
