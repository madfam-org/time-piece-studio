from t_cuckoo import *
S = "cuckoo-works"; f = parts(S); G_ = {n: f[n]() for n in ("call_wheel", "call_lever")}; F, B = turn(f, G_, True)[0], turn(f, G_, False)[0]
PARTS = {n: (S, n) for n in ("high_pipe", "low_pipe", "call_wheel", "cuckoo_bird", "bird_arm", "bird_door", "door_frame")}
for k in "12": PARTS.update({n + k: (S, n) for n in ("bellows_lid", "bellows_skin", "call_lever", "push_rod")})
JOINED = [(f"bellows_skin{k}", f"bellows_lid{k}") for k in "12"]      # the skin folds
STEPS, SHOW, VIEWS = 40, [0.0, 0.45, 0.6], ["iso", "front"]
def spin(p, a, z=0): return loc(p[0], p[1], z, a) * loc(-p[0], -p[1])
def swung(x, z, a): return loc(x, 0, z) * loc(ry=-a) * loc(-x, 0, -z)
def bellows(q):
    P, X, R, Y = f["LEVER"], f["ROD_X"], f["ROD"], f["HINGE"][1] + f["LOW_LID"]; h = f["ARM"] / 2 + 0.04 * f["C"]; t = math.tan(math.radians(q))
    up = (P[0] - X + R / 2) * t + h / math.cos(math.radians(q)) - h
    rod = Y + (f["LONG"] - R / 2) * math.tan(math.radians(f["REST"])) + up
    return up, math.degrees(math.atan2(rod - Y, f["LONG"] - R / 2))
Q = f["Q"]; IN, DOOR = f["INSIDE"], f["SWING"]
body = [(0.1 + z * 0.951, r) for r, z in [(0.075, 0.04), (0.125, 0.12), (0.16, 0.24), (0.17, 0.36), (0.155, 0.46), (0.12, 0.54), (0.06, 0.6)]]
head = [(0.44 + z, r - 0.03) for r, z in [(0.075, 0.025), (0.11, 0.08), (0.115, 0.125), (0.1, 0.18), (0.055, 0.225), (0.035, 0.235), (0.008, 0.345)]]
rim = [(x * Q, y * Q) for x, y in body + head + [(0.0, 0.09), (0.42, 0.09), (0.51, 0.02)]]
def door(a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); b = 0.0; d = DOOR[1] - f["FRONT"] - 0.4
    for x, y in rim + [(x, -y) for x, y in rim]:
        px, pz = IN[0] + x * c - y * s - DOOR[0], IN[1] + x * s + y * c - DOOR[1]; far = math.hypot(px, pz)
        if far > d and pz > -d: b = max(b, math.degrees(math.atan2(pz, px)) + math.degrees(math.asin(d / far)))
    return min(b + 3.0, 100.0) if b else 0.0
def pose(t):
    k = min(359, int(t * 90)) if t < 1 else 0; w, q1 = F[k]; q2 = B[k][1]; back = -2.0 * f["SIDE"]; out = dict(high_pipe=loc(), low_pipe=loc(), call_wheel=loc(rz=w), door_frame=loc())
    for n, q, z in (("1", q1, 0.0), ("2", q2, back)):
        q = q + 0.03 if q else 0.0; up, a = bellows(q); H = (f["HINGE"][0], f["HINGE"][1] + f["LOW_LID"])
        out["call_lever" + n] = spin(f["LEVER"], -q, z); out["push_rod" + n] = loc(0, up, z); out["bellows_lid" + n] = spin(H, f["OPEN"] - a - 0.03, z); out["bellows_skin" + n] = loc(0, 0, z)
    a = 90.0 * min(1.0, t / 0.55); out["cuckoo_bird"] = out["bird_arm"] = swung(*IN, a); out["bird_door"] = swung(*DOOR, door(a)); return out
