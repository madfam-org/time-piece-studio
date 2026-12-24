S = "flip-display"
N, R, H = 12, 24.0, 32.0
PARTS = {"drum": (S, "flip_drum"), "frame": (S, "flip_frame")}
for k in range(1, N + 1): PARTS[f"leaf{k}"] = (S, "flip_leaf", {"figure": k})
COLOURS = {f"leaf{k}": "#e9e4d6" for k in range(1, N + 1)}
STEPS, SHOW, VIEWS = 5, [0.0, 0.8], ["iso", "front", "side"]
turnx = lambda a: cq.Location(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), a)
def pose(t):
    """Leaf 7 waits in the window with 6 hanging under it, its hinge goes down, and in the last step it falls."""
    first = 25.0 - 18.0 * t; falls = t > 0.75
    at = {"drum": turnx(-first), "frame": loc()}
    for k in range(1, N + 1):
        a = (first + 30.0 * (k - 7) + 180.0) % 360.0 - 180.0; b = math.radians(a)     # the hinge, upward from the front
        if k == 7: way = 100.0 if falls else math.degrees(math.asin((R + 0.05 - R * math.cos(b)) / H))
        elif a > 0: way = -a                                                          # still on the back of the drum
        else: way = 180.0                                                             # hangs
        at[f"leaf{k}"] = loc(0, R * math.sin(b), R * math.cos(b)) * turnx(way)
    return at
