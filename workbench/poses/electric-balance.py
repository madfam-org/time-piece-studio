from flat25 import parts as plane, affinity
from t_elec import run_
S = "electric-balance"
f = plane(S); run = run_(f, 24); W = -f["AWAY"]; Y = f["STAFF"]; half = f["swing"] / 2.0; lift = f["lift"] / 2.0
STEPS, SHOW, VIEWS = 48, [0.0, 0.25, 0.5], ["iso", "front", "side"]
PARTS = {n: (S, n) for n in ("coil_balance", "drive_roller", "index_lever", "index_wheel", "field_yoke", "contact_spring")}
def about(y, a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return loc(y * s, y - y * c, 0, a)
def pose(t):
    lever, wheel = run[min(len(run) - 1, round(t * STEPS))]
    # the pin carries the slot: solve the balance's angle from the lever's
    r, L = f["SIZES"]["reach"], f["fork_length"]; x = Y * math.sin(math.radians(lever)) / r
    b = lever - math.degrees(math.asin(x)) if abs(x) < 1 else math.copysign(lift, -lever)
    return dict(coil_balance=about(Y, b), drive_roller=about(Y, b), index_lever=loc(rz=lever), index_wheel=about(W, -wheel), field_yoke=loc(), contact_spring=loc())
