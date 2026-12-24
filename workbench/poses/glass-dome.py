S = "glass-dome"
PARTS = {n: (S, n) for n in ("dome", "plinth", "cushion", "bed", "bun_foot")}
PARTS.update(foot2=(S, "bun_foot"), foot3=(S, "bun_foot"), pendulum=("torsion-pendulum", "ball_pendulum"))
STEPS, SHOW, VIEWS = 6, [0.0, 0.8], ["room", "front"]
f = run(S, "none")
def pose(t):
    out = {n: loc() for n in PARTS}; out["dome"] = loc(0, 120 * t, 0); out["foot2"], out["foot3"] = loc(ry=120), loc(ry=240)
    out["pendulum"] = loc(0, 60, 0) * loc(rx=-90) * loc(rz=300 * t)
    return out
