S = "balance-and-spring"
PARTS = {"balance": (S, "balance"), "staff": (S, "staff"), "hairspring": (S, "hairspring"), "index": (S, "index")}
f = run(S, "staff"); UP = f["SEAT"] + 0.3
def pose(t):
    return {"balance": loc(), "staff": loc(), "hairspring": loc(0, 0, UP), "index": loc(0, 0, UP + f["strip_height"] + 0.8)}
