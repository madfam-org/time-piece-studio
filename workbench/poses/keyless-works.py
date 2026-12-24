import t_key
S = "keyless-works"
N = ("crown", "stem", "winding_pinion", "sliding_pinion", "crown_wheel", "setting_wheel", "setting_lever", "yoke", "lever_spring", "hack_lever")
PARTS = {n: (S, n) for n in N}
STEPS, SHOW, VIEWS = 16, [0.0, 0.5], ["iso", "back", "front"]
JOINED = [("crown", "stem")]
f, lever, yo, hack = t_key.levers(); lean = t_key.yoke_turn(f, lever, yo, 1.0); stop = t_key.hack_turn(f, yo, hack, lean)
spin = lambda a, x=0.0: cq.Location(cq.Vector(x, 0, 0), cq.Vector(1, 0, 0), a)
def about(p, a): return loc(p[0], p[1], 0, a) * loc(-p[0], -p[1], 0)
def own(x, a): return loc(x, 0, 0, a) * loc(-x, 0, 0)
XC = 0.62 * f["WIND_LONG"] - f["module"] * f["crown_wheel_teeth"] / 2
XS = f["LEFT"] - f["END"] - 0.35 * f["module"] - f["wheel_tip"](f["setting_wheel_teeth"], f["sliding_teeth"])
def pose(t):
    i = round(t * STEPS) % STEPS; out = i >= STEPS // 2; a = 5.0 * (i % 8)
    at = {n: loc() for n in N}
    if not out:
        at.update(crown=spin(a), stem=spin(a), winding_pinion=spin(a), sliding_pinion=spin(a), crown_wheel=own(XC, -a * f["winding_teeth"] / f["crown_wheel_teeth"]))
    else:
        at.update(crown=spin(a, f["pull"]), stem=spin(a, f["pull"]), sliding_pinion=spin(a, -f["slide"]), setting_wheel=own(XS, a * f["sliding_teeth"] / f["setting_wheel_teeth"]),
                  setting_lever=about(f["LEVER_AT"], -f["SWING"]), yoke=about(f["YOKE_AT"], lean), hack_lever=about(f["STOP_AT"], stop))
    return at
