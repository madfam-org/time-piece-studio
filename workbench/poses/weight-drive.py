S = "weight-drive"
PARTS = {n: (S, n) for n in ("pulley", "stirrup", "weight")}
VIEWS = ["iso", "front", "side"]; EPS = 0.05
f = run(S, "stirrup"); r = 2 * f["strap"]; y = -(f["CHEEK"] + 2 * f["cord_dia"]) - 1.2 * f["strap"] - r
def pose(t):
    # the weight's eye hangs on the lowest point of the hook's ring, a quarter turn round; up in the weight is +y here
    return {"pulley": loc(), "stirrup": loc(), "weight": loc(0, y - r - 0.7 * f["strap"], f["WIDE"] / 2, rx=-90, ry=90)}
