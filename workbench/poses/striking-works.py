from t_strike import *
S = "striking-works"; HOUR = 5
PARTS = {n: (S, n) for n in (*NAMES, "strike_bell")}
F = parts(S); G_ = {n: F[n]() for n in NAMES}; (_n, *_x), run = strike(F, G_, HOUR, keep=True)
STEPS, SHOW, VIEWS = 48, [0.0, 0.3, 0.75], ["iso", "front", "back"]
JOINED = []; D = None
sp3 = lambda o, a: loc(o[0] - o[0] * math.cos(math.radians(a)) + o[1] * math.sin(math.radians(a)), o[1] - o[0] * math.sin(math.radians(a)) - o[1] * math.cos(math.radians(a)), 0, a)
pw, ha = at_level(G_["pin_wheel"], F["T"] / 2), at_level(G_["strike_hammer"], F["T"] / 2)
def lifted(w):
    q, a = rot(pw, w, F["WHEEL"]), 0.0
    while a < 40 and area(q, rot(ha, a, F["HAMMER"])) > 1e-4: a += 0.05
    return a + (0.02 if a else 0.0)
def pose(t):
    r, h, w = run[min(len(run) - 1, int(t * len(run)))]
    p = -w / F["pins"]
    return dict(hour_snail=loc(0, 0, 0, -30.0 * (HOUR - 12)), strike_rack=sp3(F["POST"], r - 0.004), rack_hook=sp3(F["HOOK_POST"], h + 0.02), gathering_pallet=sp3(F["PALLET"], -w),
                pin_wheel=sp3(F["WHEEL"], p), strike_hammer=sp3(F["HAMMER"], lifted(p)), fly=loc(), strike_bell=loc())
