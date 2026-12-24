S = "caesium-beam-tube"
PARTS = {n: (S, n) for n in ("tube_shell", "caesium_oven", "state_magnet", "wave_guide", "beam_detector")}; PARTS["second_magnet"] = (S, "state_magnet")
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front"]
def pose(t): return {**{n: loc() for n in PARTS}, "second_magnet": loc(2 * (45 + 7.5 + 6.4 + 14), 0)}
