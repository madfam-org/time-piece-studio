import law
from t_det import model, drive as swing_of
S = "detent-escapement"
PARTS = {n: (S, n) for n in ("wheel", "staff", "detent", "passing_spring")}
STEPS, SHOW, TOUCH, VIEWS = 100, [0.0, 0.33], [("wheel", "staff"), ("wheel", "detent"), ("staff", "passing_spring")], ["iso", "front"]
f = law.family(S); (W, place, stone, roll, lift, up, piv, jewel, bar), seq = swing_of(f, 100, STEPS // 2)
rot, a, T = law.affinity.rotate, 0.0, []
for _ in range(2):
    T = []
    for q, d in seq:
        a = law.advance(W, law.unary_union([place(rot(stone, -d, piv)), up(roll, q)]), a, step=0.1, back=2.0, far=30); T.append(a)
al = math.radians(f["AT"]); R = f["R"]
PX, PY = R * math.sin(al) + piv[0] * math.cos(al) + piv[1] * math.sin(al), R * math.cos(al) - piv[0] * math.sin(al) + piv[1] * math.cos(al)
fat = law.poly([(-f["END"] - f["OVER"], f["LINE"] - f["strip"]), (0, f["LINE"] - f["strip"]), (0, f["LINE"]), (-f["END"] - f["OVER"], f["LINE"])])
def bent(q):
    """On the way back the small pallet bends only the passing spring, toward the wheel; here it turns about its pad."""
    j = up(jewel, q); d = 0.0; at = (0.16 * R, f["LINE"])
    if abs(q) > 40: return 0.0
    while d < 12 and place(rot(fat, d, at)).intersection(j).area > 1e-3: d += 0.05
    return d
def about(x, y, turn): return loc(x, y, 0, turn) * loc(-x, -y, 0)
SX, SY = R * math.sin(al) + 0.16 * R * math.cos(al) + f["LINE"] * math.sin(al), R * math.cos(al) - 0.16 * R * math.sin(al) + f["LINE"] * math.cos(al)
def pose(t):
    i = round(t * STEPS) % STEPS; q, d = seq[i % len(seq)]; back = bent(q) if i > STEPS // 2 else 0.0
    return {"wheel": loc(rz=-T[i % len(seq)]), "staff": loc(0, f["CENTRE"], 0, q), "detent": about(PX, PY, -d),
            "passing_spring": about(PX, PY, -d) * about(SX, SY, back)}
JOINED = [("detent", "passing_spring")]
