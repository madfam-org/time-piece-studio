from t_rep import *
S = "repeater-works"; W = Rep(); f = W.f; HOUR, MIN = 3, 32
PARTS = {n: (S, n) for n in ("quarter_snail", "minute_snail", "hour_rack", "quarter_rack", "minute_rack", "drive_arbor", "push_lever", "low_hammer", "high_hammer", "low_gong", "high_gong", "governor_rotor", "governor_cup")}; PARTS["hour_snail"] = ("striking-works", "hour_snail", dict(snail_dia=2 * f["R"], post_dia=f["post_dia"], play=f["play"], thickness=f["thickness"], gap=f["gap"]))
STEPS, SHOW, VIEWS = 44, [0.0, 0.25, 0.7], ["iso", "front", "back"]
low = {n: x[0] for n, x in W.fall(HOUR, MIN).items()}; blows, hist = W.ring(HOUR, MIN, 0.25, True)
def spin(p, a, z=0): return loc(p[0], p[1], z, a) * loc(-p[0], -p[1])
def pose(t):
    if t < 0.2: psi = f["HOME"] + (f["BACK"] - f["HOME"]) * t / 0.2; at = {n: max(low[n], psi - f["HOME"]) for n in RACKS}; lift = dict(low_hammer=0.0, high_hammer=0.0)
    else: psi, at, lift = hist[min(len(hist) - 1, int((t - 0.2) / 0.8 * len(hist)))]
    a = psi - f["HOME"]; out = {n: loc() for n in PARTS}; P = f["POST"]
    if t < 0.2:                                       # the noses give way as the racks fall past them
        for ham in lift:
            q = 0.0
            while q > -25 and any(area(rot(nz, q, f["HAMMERS"]), rot(row, at[n], P)) > 1e-4 for (n, row), nz in zip(W.rows[ham], W.nose[ham])): q -= 0.05
            lift[ham] = q
    out.update({n: spin(P, at[n] + (0.02 if at[n] < 0 else 0)) for n in RACKS}); out["drive_arbor"] = out["push_lever"] = spin(P, a - 0.02)
    out.update({n: spin(f["HAMMERS"], lift[n] - (0.03 if lift[n] else 0)) for n in lift}); w = -6.0 * MIN
    out["quarter_snail"] = out["minute_snail"] = loc(rz=w); out["hour_snail"] = spin(P, f["FAR_HOUR"], -W.LV - 0.2) * loc(rz=-30.0 * (HOUR - 12)); out["governor_rotor"] = spin(f["GOVERNOR"], 9.0 * psi)
    return out
