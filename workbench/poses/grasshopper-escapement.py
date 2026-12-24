import law
S = "grasshopper-escapement"
PARTS = {n: (S, n) for n in ("wheel", "frame", "entry_leg", "exit_leg", "entry_rest", "exit_rest")}
f = law.family(S); A, OVER = f["HALF"], 1.2
STEPS, SHOW, VIEWS = 48, [0.0, 0.3], ["iso", "front"]
TOUCH = [("wheel", "entry_leg"), ("wheel", "exit_leg"), ("entry_leg", "entry_rest"), ("exit_leg", "exit_rest"), ("frame", "entry_rest"), ("frame", "exit_rest")]
zero = {-1: f["heading"](-1, 0.0), 1: f["resting"](1, 0.0)}
w0 = f["tooth_at"](-1, 0.0); hx, hy = f["hinge_at"](0.0)
def about(turn, dx, dy): return loc(hx + dx, hy + dy, 0, turn) * loc(-hx, -hy, 0)
def pose(t):
    """The frame rocks; a leg takes its tooth at one end of the push and leaves it a little past the other."""
    q = (A + OVER) * -math.cos(2 * math.pi * t); up = t < 0.5            # up: the frame turns clockwise
    side = -1 if (up and q < A) or (not up and q < -A) else 1            # which leg holds a tooth
    held = f["tooth_at"](side, q); w = held if side < 0 else held - (f["span"] + 0.5) * f["PITCH"] + f["PITCH"] / 2 * 0
    way = {side: f["heading"](side, q), -side: f["resting"](-side, q)}
    x, y = f["hinge_at"](q); d = (x - hx, y - hy); out = {-1: min, 1: max}
    r = {s: out[s](way[s], f["resting"](s, q)) - f["resting"](s, 0.0) for s in (-1, 1)}
    ax, ay = f["ARBOR"]
    return {"wheel": loc(rz=-(held - w0)), "frame": loc(ax, ay, 0, -q) * loc(-ax, -ay, 0),
            "entry_leg": about(way[-1] - zero[-1], *d), "exit_leg": about(way[1] - zero[1], *d),
            "entry_rest": about(r[-1], *d), "exit_rest": about(r[1], *d)}
