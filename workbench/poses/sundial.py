S = "sundial"
SUR = dict(latitude=35, southern=1, plate_dia=240, plate=8, style_thick=6)
PARTS = {n: (S, n) for n in ("flat_dial", "flat_style", "wall_dial", "wall_style")}
PARTS.update(dial2=(S, "flat_dial", SUR), style2=(S, "flat_style", SUR))
STEPS, SHOW = 2, [0.0]
def pose(t):
    out = {n: loc() for n in PARTS}
    out["wall_dial"] = out["wall_style"] = loc(200); out["dial2"] = out["style2"] = loc(0, -230)
    return out
