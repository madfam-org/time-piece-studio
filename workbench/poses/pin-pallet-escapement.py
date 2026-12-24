import law
S = "pin-pallet-escapement"
f = law.family(S); k = f["fork_sizes"](f["FORK"]); A = f["swing"] / 2
PARTS = {"wheel": (S, "wheel"), "lever": (S, "lever"),
         "roller": ("lever-escapement", "roller", {"fork_length": f["fork_length"], "swing": f["swing"], "balance_lift": f["balance_lift"], "pin_dia": f["impulse_pin"], "play": f["play"], "thickness": f["thickness"], "bore": f["bore"]})}
STEPS, SHOW, TOUCH = 48, [0.0, 0.29], [("wheel", "lever")]
W = law.poly(f["wheel_points"]()); ST = law.unary_union([law.Point(c).buffer(f["PIN"], 64) for c in f["pins"]()])
at = lambda th: law.affinity.translate(law.affinity.rotate(ST, -th, origin=(0, 0)), 0, f["D"])
def angles(t):
    phi = 70 * math.sin(2 * math.pi * t); a = math.radians(phi)
    if abs(phi) >= f["balance_lift"] / 2: return phi, math.copysign(A, phi)
    return phi, math.degrees(math.atan2(k["reach"] * math.sin(a), k["centre"] - k["reach"] * math.cos(a)))
T = law.follow(W, lambda t: at(angles(t)[1]), STEPS)
def pose(t):
    phi, th = angles(t); up = f["thickness"] + f["play"]
    return {"wheel": loc(rz=-T[round(t * STEPS) % STEPS]), "lever": loc(0, f["D"], up, -th), "roller": loc(0, f["D"] + k["centre"], up, phi)}
