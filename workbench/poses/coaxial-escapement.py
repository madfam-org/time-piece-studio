import law
from t_coax import model
S = "coaxial-escapement"
PARTS = {n: (S, n) for n in ("wheel", "lever", "roller")}
STEPS, SHOW, TOUCH, VIEWS = 72, [0.0, 0.52], [("wheel", "lever"), ("wheel", "roller")], ["iso", "front"]
f = law.family(S); W, AT, theta, mid, lev, R_ = model(f); turn = lambda t: 70 * math.sin(2 * math.pi * t)
T = law.follow(W, lambda t: AT(turn(t)), STEPS, back=2.5)
def pose(t):
    i = round(t * STEPS) % STEPS; q = turn(i / STEPS)
    return {"wheel": loc(rz=-T[i]), "lever": loc(*f["PIVOT"], 0, f["TILT"] + theta(q)), "roller": loc(0, f["CENTRE"], 0, q + mid)}
