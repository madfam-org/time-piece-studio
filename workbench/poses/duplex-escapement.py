import law
from t_dup import parts
S = "duplex-escapement"
PARTS = {"wheel": (S, "wheel"), "staff": (S, "staff")}
STEPS, SHOW, TOUCH, VIEWS = 72, [0.0, 0.125], [("wheel", "staff")], ["iso", "front"]
f = law.family(S); W, AT = parts(f); turn = lambda t: 110 * math.sin(2 * math.pi * t)
T = law.follow(W, lambda t: AT(turn(t)), STEPS, back=4.0)
def pose(t):
    i = round(t * STEPS) % STEPS
    return {"wheel": loc(rz=-T[i]), "staff": loc(0, f["CENTRE"], 0, turn(i / STEPS))}
