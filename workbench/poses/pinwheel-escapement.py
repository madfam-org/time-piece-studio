import law
S = "pinwheel-escapement"
PARTS = {"wheel": (S, "wheel"), "pallets": (S, "pallets")}
STEPS, SHOW, TOUCH = 48, [0.0], [("wheel", "pallets")]
f = law.family(S); R, N = f["R"], f["pins"]
pin = law.Point(R, 0).buffer(f["pin_dia"] / 2, 32).intersection(law.poly([(R - 9, -9), (R + 9, -9), (R + 9, 0), (R - 9, 0)]))
W = law.unary_union([law.affinity.rotate(pin, 360 * k / N, origin=(0, 0)) for k in range(N)])
B = law.unary_union([law.poly(f["toe_points"](s)) for s in (-1, 1)])
turn = lambda t: (f["lift"] / 2 + 0.8) * math.sin(2 * math.pi * t)
T = law.follow(W, lambda t: law.affinity.translate(law.affinity.rotate(B, turn(t), origin=(0, 0)), R, f["arm"]), STEPS)
def pose(t):
    i = round(t * STEPS) % STEPS
    return {"wheel": loc(rz=-T[i]), "pallets": loc(R, f["arm"], 0, turn(i / STEPS))}
