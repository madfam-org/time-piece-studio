S = "big-date"
PARTS = {n: (S, n) for n in ('program_wheel', 'units_disc', 'tens_disc', 'units_jumper', 'tens_jumper', 'program_jumper', 'day_finger', 'date_window')}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "back"]
def pose(t): return {n: loc() for n in PARTS}
