S = "jewel-bearing"
PARTS = {n: (S, n) for n in ("hole_jewel", "cap_jewel", "setting", "block", "spring")}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front", "cut"]
JOINED = [("hole_jewel", "setting"), ("cap_jewel", "setting"), ("setting", "block")]
def pose(t): return {n: loc() for n in PARTS}
