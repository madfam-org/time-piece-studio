import law
S, L, B = "tourbillon", "lever-escapement", "balance-and-spring"
SMALL = dict(teeth=15, outer_dia=50, tooth_height=7, rim_width=2.5, hub_dia=5, bore=2, arm_width=4, stone_length=10, fork_length=36, pin_dia=2, play=.24)
RIM = dict(rim_dia=100, rim_height=5, staff_length=39, pivot_dia=2)
PARTS = {"base": (S, "cage_base"), "bridge": (S, "cage_bridge"), "pinion": (S, "escape_pinion"), "fixed": (S, "fixed_wheel"), "top": (S, "tourbillon_bridge"),
         "wheel": (L, "wheel", SMALL), "lever": (L, "lever", SMALL), "roller": (L, "roller", {**SMALL, "bore": 3}),
         "balance": (B, "balance", RIM), "staff": (B, "staff", RIM), "hairspring": (B, "hairspring", RIM),
         "carousel": (S, "carousel_base"), "fixed2": (S, "fixed_wheel"), "outer": (S, "outer_cage"), "crown": (S, "still_crown")}
STEPS, SHOW = 40, [0.0, 0.2, 0.55]
JOINED = [("pinion", "wheel"), ("base", "bridge"), ("staff", "roller"), ("staff", "balance"), ("staff", "hairspring"), ("outer", "fixed2")]
TOUCH, TOUCH_EVERY = [("pinion", "fixed"), ("carousel", "crown")], 8
g = run(S, "none"); E, ACROSS = g["E"], 330.0
f = law.family(L, SMALL); k = f["fork_sizes"](f["FORK"]); A = f["swing"] / 2; PH = 48
W = law.poly(f["wheel_points"]()); ST = law.unary_union([law.poly(s) for s in f["stones"]()])
at = lambda th: law.affinity.translate(law.affinity.rotate(ST, -th, origin=(0, 0)), 0, f["D"])
def angles(p):
    phi = 70 * math.sin(2 * math.pi * p); a = math.radians(phi)
    if abs(phi) >= f["balance_lift"] / 2: return phi, math.copysign(A, phi)
    return phi, math.degrees(math.atan2(k["reach"] * math.sin(a), k["centre"] - k["reach"] * math.cos(a)))
T, a = {}, None
for i in range(-PH, PH):
    th = angles((i % PH) / PH)[1]
    if a is None:
        a = next(x * 1.3 for x in range(24) if law.affinity.rotate(W, -x * 1.3, origin=(0, 0)).intersection(at(th)).area < 2e-4)
    a = law.advance(W, at(th), a); T[i % PH] = a
s = run(B, "none", RIM); SPRUNG = 0.5 + 4.0 + 0.4 * 31.0 + 0.04 * 31.0
def pose(t):
    i = round(t * STEPS); p = 7 * i % PH; phi, th = angles(p / PH)
    turned = 24.0 * round(150 * t) + T[p]; c = loc(rz=-turned * g["leaves"] / g["fixed_teeth"])
    out = loc(ACROSS, 0, g["AXIS"]) * loc(rx=360.0 * t) * loc(0, 0, -g["AXIS"])
    return {"base": c, "bridge": c, "fixed": loc(), "top": loc(), "pinion": c * loc(0, -E) * loc(rz=-turned) * loc(0, E),
            "wheel": c * loc(0, -E, g["SEAT"], -turned), "lever": c * loc(0, f["D"] - E, g["SEAT"], -th), "roller": c * loc(0, 0, g["SEAT"], phi),
            "balance": c * loc(0, 0, SPRUNG, phi), "staff": c * loc(0, 0, SPRUNG, phi), "hairspring": c * loc(0, 0, SPRUNG + s["SEAT"] + 0.3),
            "outer": out, "fixed2": out, "carousel": out * loc(rz=-360.0 * t * g["crown_count"]() / g["rim_teeth"]), "crown": loc(ACROSS)}
