import law
S = "verge-escapement"
PARTS = {n: (S, n) for n in ("crown_wheel", "verge", "foliot", "weight")}
f = law.family(S); L, H, P, RING = f["flag_length"](), f["ABOVE"], f["PITCH"], f["RING"]; dl = math.radians(f["flag_angle"])
TOP = f["thickness"] * 0 + f["band"] + f["tooth_height"] + H
STEPS, SHOW, TOUCH, VIEWS, EPS = 40, [0.0, 0.5], [("crown_wheel", "verge")], ["iso", "side"], 0.6
# The crown wheel's tips as points, pushed on by hand: a tip at height -H under the axis rests on a flag at angle psi.
def tip(k, a):
    b = 2 * math.pi * k / f["teeth"] - a; return RING * math.cos(b), RING * math.sin(b)
def free(a, psi):
    for k in range(f["teeth"]):
        x, y = tip(k, a)
        for side, ang in ((-1, psi), (1, dl - psi)):
            if side * x < RING * 0.75: continue
            along = -side * y          # how far the tip has gone in its own direction on this side
            if ang < -1.2 or ang > math.pi / 2: continue
            reach = H * math.tan(ang)
            if math.hypot(reach, H) <= L and reach < along < reach + 0.35 * P: return False
    return True
T = {}; a = None
mid = dl / 2; amp = math.radians(28)
psi = lambda t: mid + amp * math.sin(2 * math.pi * t)
for i in range(-STEPS, STEPS):
    q = psi((i % STEPS) / STEPS)
    if a is None: a = next(x / 200 for x in range(400) if free(x / 200, q))
    if not free(a, q):
        while not free(a, q): a -= 0.0005
    else:
        while free(a + 0.0005, q): a += 0.0005
    T[i % STEPS] = a
def pose(t):
    q = math.degrees(psi(t)); z = TOP
    lay = loc(-RING, 0, z, ry=90) * loc(rz=q)
    top = 2 * RING + f["flag_width"] / 2 + 1.5 * f["staff_dia"]
    return {"crown_wheel": loc(rz=-math.degrees(T[round(t * STEPS) % STEPS])), "verge": lay, "foliot": lay * loc(0, 0, top, 90),
            "weight": loc(-RING + top + f["thickness"] / 2, f["bar_length"] / 2 - 4, z - f["BAR"] / 2 - 3.6)}
