# the wheel follows the plane simulation of its own teeth against the shell
from law import family, poly, follow
from shapely import affinity
import math
F = family("cylinder-escapement")
SWING = F["lift"] / 2.0 + 18.0
tooth = poly(F["tooth_points"]())
from shapely.ops import unary_union
WHEEL = unary_union([affinity.rotate(tooth, 360.0 * k / F["teeth"], origin=(0, 0)) for k in range(F["teeth"])])
SHELL = poly(F["shell_points"](F["shell"]))
turn = lambda t: SWING * math.sin(2 * math.pi * t)
stops = lambda t: affinity.translate(affinity.rotate(SHELL, turn(t), origin=(0, 0)), 0, F["CENTRE"])
STEPS = 48
TABLE = follow(WHEEL, stops, STEPS, back=4.0)
PARTS = {"wheel": ("cylinder-escapement", "wheel"), "cylinder": ("cylinder-escapement", "cylinder")}
def pose(t):
    i = round(t * STEPS) % STEPS
    return {"wheel": loc(0, 0, 0, -TABLE[i]), "cylinder": loc(0, F["CENTRE"], 0, turn(i / STEPS))}
TOUCH = [("wheel", "cylinder")]
