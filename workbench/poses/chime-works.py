from t_chime import *
S = "chime-works"; f = parts(S); G_ = {n: f[n]() for n in ("chime_barrel", "chime_hammer")}
PARTS = {n: (S, n) for n in ("chime_barrel", "chime_rods", "quarter_wheel", "music_drum", "music_comb")}; PARTS.update({f"hammer{k}": (S, "chime_hammer") for k in range(4)})
TUNE = [turn(f, G_, k)[0] for k in range(4)]
STEPS, SHOW, VIEWS = 46, [0.0, 0.13], ["iso", "front", "side"]
JOINED = [("music_drum", "music_comb")]      # the pins bend the teeth
def spin(p, a, z=0): return loc(p[0], p[1], z, a) * loc(-p[0], -p[1])
def pose(t):
    k = min(len(TUNE[0]) - 1, int(t * 360)); out = {n: loc() for n in PARTS}; w = TUNE[0][k][0]
    out["chime_barrel"] = loc(rz=w); out["quarter_wheel"] = loc(rz=w / 2); out["music_drum"] = spin(f["DRUM"], w)
    for r in range(4): q = TUNE[r][k][1]; out[f"hammer{r}"] = spin(f["POST"], q + (0.05 if q else 0), r * f["rows"])
    return out
