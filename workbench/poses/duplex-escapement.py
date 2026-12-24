import law
from t_dup import parts
S = "duplex-escapement"
PARTS = {"wheel": (S, "wheel"), "staff": (S, "staff")}
STEPS, SHOW, TOUCH, VIEWS = 90, [0.0, 0.34], [("wheel", "staff")], ["iso", "front"]
f = law.family(S); W, AT = parts(f); seq = law.swing(110, 90); T = law.cycle(W, AT, seq, step=0.1, back=4.0, far=40)
def pose(t):
    q, a = T[2 * (round(t * STEPS) % STEPS)]
    return {"wheel": loc(rz=-a), "staff": loc(0, f["CENTRE"], 0, q)}
