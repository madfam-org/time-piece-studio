S, G, B, K = "clock-arbors", "clock-gears", "mainspring-barrel", "keyless-works"
GEAR = dict(module=1, wheel_teeth=75, pinion_leaves=10, bore=3, pinion_bore=3, thickness=2, face=6, hub_dia=9, rim_width=3, spoke_width=3)
PARTS = {n: (S, n) for n in ("train_arbor", "long_arbor", "minute_post", "ratchet_wheel", "click", "click_spring", "click_post")}
PARTS.update(wheel=(G, "wheel", GEAR), pinion=(G, "pinion", GEAR), wheel2=(G, "wheel", GEAR), pinion2=(G, "pinion", GEAR), core=(B, "core"), crown_wheel=(K, "crown_wheel"))
JOINED = [("train_arbor", "wheel"), ("train_arbor", "pinion"), ("long_arbor", "wheel2"), ("long_arbor", "pinion2"), ("click", "click_spring")]     # the blade gives when the click lifts
STEPS, SHOW, VIEWS = 12, [0.0, 0.5], ["iso", "front"]
f, k, b = run(S, "none"), run(K, "none"), run(B, "none")
from shapely.geometry import Polygon
from shapely import affinity
W = affinity.rotate(Polygon(f["WHEEL"]), f["STEP"] / 2, origin=(0, 0)); C = Polygon(f["nose_points"]()); P = f["PIVOT"]
def lift(w):
    a = 0.0; w = affinity.rotate(W, w, origin=(0, 0)).buffer(0.02)
    while affinity.rotate(C, -a, origin=P).intersects(w): a += 0.05
    return a
def pose(t):
    w = 2 * f["STEP"] * t; out = {n: loc() for n in PARTS}
    out["ratchet_wheel"] = loc(rz=w); out["core"] = loc(0, 0, -b["height"] - 1.5 * b["wall"] - 0.0, w); a = lift(w % f["STEP"])
    out["click"] = loc(*P) * loc(rz=-a) * loc(-P[0], -P[1])
    out["crown_wheel"] = crown(w)
    z = f["collar_at"]
    out["train_arbor"] = loc(-120, 0, 0, 360 * t); out["wheel"] = loc(-120, 0, z, 360 * t); out["pinion"] = loc(-120, 0, z + 8, 360 * t)
    out["long_arbor"] = loc(-120, -80, 0); out["wheel2"] = loc(-120, -80, z); out["pinion2"] = loc(-120, -80, z + 8); out["minute_post"] = loc(-90, -80, 0)
    return out
def crown(w):
    """The crown wheel of keyless-works, moved beside the ratchet wheel, above the click's reach."""
    m, n, c = f["module"], f["ratchet_teeth"], k["crown_wheel_teeth"]
    first = 180.0 / c if k["winding_teeth"] % 2 == 0 else 0.0
    # a tooth of the ratchet wheel stands at STEP/2 + j*STEP: find what it shows the crown wheel, straight up
    shows = (90.0 - f["STEP"] / 2) / f["STEP"] % 1.0            # 0: a tooth, 0.5: a space
    turn_ = 270.0 - first + 360.0 / c * (0.5 + shows) - w * n / c
    return loc(0, m * (n + c) / 2, 0, turn_) * loc(-k["CROWN_X"], 0, -(k["WIND_R"] - 0.1 * k["plate"]))
def report():
    c = common(solid(S, "click"), solid(S, "click_spring"))
    return [f"{'FAIL ' if c > .01 else ''}click at rest and its spring share {c:.3f} mm3", f"the click lifts {max(lift(f['STEP'] * q / 40) for q in range(40)):.1f} degrees to let a tooth past"]
