import law
S = "lever-escapement"
PARTS = {"wheel": (S, "wheel"), "lever": (S, "lever"), "roller": (S, "roller"),
         "wheel2": (S, "wheel"), "lever2": (S, "lever", {"bend": 90}), "roller2": (S, "roller")}         # the same escapement with a bent lever
STEPS, SHOW, TOUCH = 48, [0.0, 0.29], [("wheel", "lever"), ("wheel2", "lever2")]
f = law.family(S); k = f["fork_sizes"](f["FORK"]); A = f["swing"] / 2
W = law.poly(f["wheel_points"]()); ST = law.unary_union([law.poly(s) for s in f["stones"]()])
at = lambda th: law.affinity.translate(law.affinity.rotate(ST, -th, origin=(0, 0)), 0, f["D"])
def angles(t):
    phi = 70 * math.sin(2 * math.pi * t); a = math.radians(phi)
    if abs(phi) >= f["balance_lift"] / 2: return phi, math.copysign(A, phi)
    return phi, math.degrees(math.atan2(k["reach"] * math.sin(a), k["centre"] - k["reach"] * math.cos(a)))
T = {}; a = None
for i in range(-STEPS, STEPS):
    th = angles((i % STEPS) / STEPS)[1]
    if a is None:
        a = next(x * 1.3 for x in range(24) if law.affinity.rotate(W, -x * 1.3, origin=(0, 0)).intersection(at(th)).area < 2e-4)
    a = law.advance(W, at(th), a); T[i % STEPS] = a
def pose(t):
    phi, th = angles(t)
    w, l, r = loc(rz=-T[round(t * STEPS) % STEPS]), loc(0, f["D"], 0, -th), loc(0, f["D"] + k["centre"], 0, phi)
    there = loc(150, 0)
    return {"wheel": w, "lever": l, "roller": r, "wheel2": there * w, "lever2": there * l, "roller2": there * loc(0, f["D"], 0, 90) * loc(0, -f["D"]) * r}
