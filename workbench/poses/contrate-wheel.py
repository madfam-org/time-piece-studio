S = "contrate-wheel"
PLAT = dict(teeth=64, module=1.4, face=5, leaves=7, arbor_dia=3)
PARTS = {"wheel": (S, "contrate_wheel"), "pinion": (S, "cross_pinion"), "wheel2": (S, "contrate_wheel", PLAT), "pinion2": (S, "cross_pinion", PLAT)}
STEPS, SHOW, TOUCH = 26, [0.0, 0.5], [("wheel", "pinion"), ("wheel2", "pinion2")]
CLOSE = 0.3
def mesh(teeth, leaves, module, t, x):
    a = 360.0 / teeth * 2 * t; h = module * leaves / 2
    return loc(x, 0, 0, a), loc(x, 0, h) * loc(rx=a * teeth / leaves) * loc(0, 0, -h)
def pose(t):
    w, p = mesh(48, 8, 2.0, t, 0); w2, p2 = mesh(64, 7, 1.4, t, 200)
    return {"wheel": w, "pinion": p, "wheel2": w2, "pinion2": p2}
