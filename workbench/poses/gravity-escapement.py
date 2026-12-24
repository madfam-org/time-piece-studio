import law
from t_grav import M
S = "gravity-escapement"
PARTS = {n: (S, n) for n in ("wheel", "right_arm", "left_arm", "fly")}
STEPS, SHOW, VIEWS, TOUCH = 48, [0.0, 0.27], ["iso", "front"], [("wheel", "right_arm"), ("wheel", "left_arm")]
m = M(); T = m.run(2.2, STEPS // 2); f = m.f
JOINED = [("wheel", "fly")]
def pose(t):
    q, w, a, b = T[round(t * STEPS) % len(T)]
    about = lambda s, turn: loc(m.P[s][0], m.P[s][1], 0, turn) * loc(-m.P[s][0], -m.P[s][1], 0)
    return {"wheel": loc(rz=-w), "right_arm": about(1, a), "left_arm": about(-1, -b), "fly": loc(0, 0, 3 * f["thickness"] + 3, -w)}
