S = "watch-bezel"
PARTS = {n: (S, n) for n in ("bezel_ring", "click_spring", "case_seat", "rule_insert", "rule_scale")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "back", "cut"]
def pose(t): return {n: loc() for n in PARTS}
