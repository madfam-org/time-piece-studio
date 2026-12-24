from flat25 import parts as plane, affinity
from t_imp import cycle_
S = "impulse-clock"
f = plane(S); run = cycle_(f, 12); run = run[len(run) // 2:]; P, Q = f["PIN"], f["AXIS"]
c = f["holding_pawl"]().shadow().interiors[0].centroid; H = (c.x, c.y)
STEPS, SHOW, VIEWS = len(run), [0.0, 0.48], ["iso", "front"]
PARTS = {n: (S, n) for n in ("minute_wheel", "armature_lever", "driving_pawl", "holding_pawl", "coil_yoke", "contact_cam", "contact_blades")}
def about(p, a, dx=0.0, dy=0.0):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return loc(p[0] - p[0] * c + p[1] * s + dx, p[1] - p[0] * s - p[1] * c + dy, 0, a)
def pose(t):
    l, a, h, w = run[min(len(run) - 1, round(t * STEPS))]; x, y = P[0] - Q[0], P[1] - Q[1]; r = math.radians(l)
    dx, dy = x * math.cos(r) - y * math.sin(r) - x, x * math.sin(r) + y * math.cos(r) - y
    return dict(minute_wheel=loc(rz=-w), armature_lever=about(Q, l), driving_pawl=about(P, a, dx, dy), holding_pawl=about(H, h), coil_yoke=loc(), contact_cam=loc(), contact_blades=loc())
