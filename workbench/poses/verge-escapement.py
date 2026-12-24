S = "verge-escapement"
PARTS = {n: (S, n) for n in ("crown_wheel", "verge", "foliot", "weight")}
f = run(S, "verge"); RING = f["RING"]; MID = f["flag_angle"] / 2
TOP = f["band"] + f["tooth_height"] + f["ABOVE"]
STEPS, SHOW, TOUCH, VIEWS, EPS = 24, [0.0, 0.5], [("crown_wheel", "verge")], ["iso", "side"], 0.05
psi = lambda t: MID + 28 * math.sin(2 * math.pi * t)
lay = lambda t: loc(-RING, 0, TOP, ry=90) * loc(rz=psi(t))
T = drive(solid(S, "crown_wheel"), lambda a: loc(rz=-a), {"verge": solid(S, "verge")}, lambda t: {"verge": lay(t)}, STEPS, start=3.0)
END = 2 * RING + f["flag_width"] / 2 + 1.5 * f["staff_dia"]
def pose(t):
    return {"crown_wheel": loc(rz=-T[round(t * STEPS) % STEPS]), "verge": lay(t), "foliot": lay(t) * loc(0, 0, END, 90),
            "weight": loc(-RING + END + f["thickness"] / 2, f["bar_length"] / 2 - 4, TOP - f["BAR"] / 2 - 3.6)}
def report():
    turn = [T[i] for i in range(STEPS)]; tooth = 360 / f["teeth"]
    return [f"the wheel passes {max(turn) - min(turn):.1f} degrees within one swing; a tooth is {tooth:.1f}"]
