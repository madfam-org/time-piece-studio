from flat25 import parts as plane
S = "sun-cams"
PARTS = {"cam": (S, "equation_cam"), "sun_lever": (S, "sun_lever"), "scale": (S, "minute_scale")}
F = plane(S); X, Y = F["PIVOT"]
STEPS, SHOW, VIEWS, TOUCH = 12, [0.0, 0.84], ["iso", "front"], [("cam", "sun_lever")]
def pose(t):
    a = F["level"](F["share"](0, 365 * t))
    return {"cam": loc(0, 0, 0, -360 * t), "sun_lever": loc(X, Y, 0, a) * loc(-X, -Y, 0), "scale": loc()}
