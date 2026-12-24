from t_chro import about, at_level, rot, area
from flat25 import parts as plane
S, W = "split-seconds", "chronograph-works"
f = plane(S); C0 = plane(W)["SWITCH"]; C, X, OPEN, P = f["SWITCH"], f["CROSS"], f["OPEN"], f["PIVOT"]
PARTS = {n: (S, n) for n in ("split_wheel", "heart_piece", "roller_lever", "left_clamp", "right_clamp")}; PARTS["switch"] = (W, "column_wheel")
JOINED = [("roller_lever", "split_wheel")]      # its thin tail bends against the peg
STEPS, SHOW, VIEWS = 16, [0.0, 0.5], ["iso", "front", "back"]
g = {n: f[n]() for n in ("heart_piece", "roller_lever")}; z = f["TOP"] + f["T"] / 2
def ride(a):
    d = 0.0
    while area(rot(at_level(g["heart_piece"], z), a), rot(at_level(g["roller_lever"], z), -d, P)) > 1e-3: d += .05
    return d + .05
def pose(t):
    held = t < 0.5; a = -44.0 * t * 2 * 8 / 7 * 2 if held else -(1.0 - t) * 2 * 90.0          # held: the first hand runs on; let go: the second one catches up
    o = 0.0 if held else OPEN + 0.05; q = about(C, -55.0 if held else -25.0); c, s = math.cos(math.radians(q[3])), math.sin(math.radians(q[3]))
    return dict(split_wheel=loc(), heart_piece=loc(rz=a), roller_lever=loc(*about(P, -ride(a))), left_clamp=loc(*about(X, o)), right_clamp=loc(*about(X, -o)),
                switch=loc(C[0] - C0[0] * c + C0[1] * s, C[1] - C0[0] * s - C0[1] * c, 0, q[3]))
