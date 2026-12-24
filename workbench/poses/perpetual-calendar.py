S = "perpetual-calendar"
PARTS = {n: (S, n) for n in ("date_star", "month_wheel", "grand_lever", "month_pawl", "night_wheel", "date_jumper", "month_jumper")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front"]
def pose(t): return {n: loc() for n in PARTS}
