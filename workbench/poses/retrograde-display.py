from flat25 import parts as plane
S = "retrograde-display"
PARTS = {n: (S, "retro_" + n) for n in ("snail", "lever", "pinion", "spring", "scale")}
F = plane(S); (X, Y), (U, V) = F["PIVOT"], F["HAND"]
STEPS, SHOW, VIEWS, TOUCH = 12, [0.0, 0.67], ["iso", "front"], [("snail", "lever")]
JOINED = [("lever", "spring")]
def pose(t):
    a = F["SWING"] * t
    return {"snail": loc(0, 0, 0, -360 * t), "lever": loc(X, Y, 0, a) * loc(-X, -Y, 0), "pinion": loc(U, V, 0, -F["span"] * t) * loc(-U, -V, 0), "spring": loc(), "scale": loc()}
