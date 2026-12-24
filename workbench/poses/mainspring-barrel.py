S = "mainspring-barrel"
PARTS = {n: (S, n) for n in ("barrel", "cover", "core", "spring_wound", "spring_down")}
STEPS, SHOW, VIEWS = 2, [0.0, 0.5], ["front"]
f = run(S, "cover")
def pose(t):
    s = "spring_wound" if t < 0.4 else "spring_down"
    return {"barrel": loc(), "core": loc(), s: loc()} if t < 0.4 else {"barrel": loc(), "core": loc(), s: loc()}
def report():
    c = common(solid(S, "cover"), solid(S, "barrel")) + common(solid(S, "cover"), solid(S, "core"))
    w = cq.Workplane(obj=solid(S, "spring_wound").val()).val().Volume(); d = solid(S, "spring_down").val().Volume()
    return [f"{'FAIL ' if c > .05 else ''}cover meets the rest by {c:.3f} mm3", f"ribbon {w:.0f} mm3 wound, {d:.0f} run down; {f['WOUND'] / 2:.0f} turns round the core, {f['DOWN'] / 2:.0f} against the wall"]
