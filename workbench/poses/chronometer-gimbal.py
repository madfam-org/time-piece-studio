S = "chronometer-gimbal"
PARTS = {"bowl": (S, "bowl"), "ring": (S, "gimbal_ring"), "bowl_pin": (S, "bowl_pin"), "bowl_pin2": (S, "bowl_pin"), "ring_pin": (S, "ring_pin"), "ring_pin2": (S, "ring_pin"),
         "box": (S, "box"), "lid": (S, "box_lid"), "stay": (S, "stay")}
JOINED = [("ring", "bowl_pin"), ("ring", "bowl_pin2"), ("box", "ring_pin"), ("box", "ring_pin2")]
STEPS, SHOW = 40, [0.0, 0.225, 0.425, 0.975]
f = run(S, "none"); P = f["POST"]
def pose(t):
    if t < 0.7:
        b, a, s = 360 * t / 0.7, 540 * t / 0.7, 54.0
    else:
        b, a, s = 0.0, 0.0, 54.0 * (1 - t) / 0.3
    r = loc(ry=b)
    return {"bowl": r * loc(rx=a), "ring": r, "bowl_pin": r, "bowl_pin2": r * loc(rz=180), "ring_pin": loc(), "ring_pin2": loc(rz=180),
            "box": loc(), "lid": loc(0, 0, 400.0 * (round(t * STEPS) % 2)), "stay": loc(P, P) * loc(rz=s) * loc(-P, -P)}
