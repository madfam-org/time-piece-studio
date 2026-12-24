from flat25 import parts as plane
S = "mystery-dial"
PARTS = {n: (S, "mystery_" + n) for n in ("rim", "glass", "pinion", "frame", "cover")}
F = plane(S); D = F["AWAY"]; N, L = F["teeth"], F["pinion_teeth"]
STEPS, SHOW, VIEWS = 12, [0.0], ["iso", "front", "cut"]
JOINED = [("rim", "glass")]
def pose(t):
    a = 360 / N * t; b = a * N / L
    return {"rim": loc(0, 0, 0, a), "glass": loc(0, 0, 0, a), "pinion": loc(0, -D, 0, -b) * loc(0, D, 0), "frame": loc(), "cover": loc()}
