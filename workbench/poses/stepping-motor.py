S = "stepping-motor"
PARTS = {n: (S, n) for n in ("stator", "core", "coil", "rotor", "magnet")}
STEPS, SHOW = 24, [0.0]
JOINED = [("stator", "core"), ("rotor", "magnet")]
def pose(t):
    a = loc(rz=360 * t); return {"stator": loc(), "core": loc(), "coil": loc(), "rotor": a, "magnet": a}
