from t_chro import story
S = "chronograph-works"
run = story(); STEPS, SHOW, VIEWS = len(run), [0.0, 0.34, 0.8], ["iso", "front", "back"]
PARTS = {n: (S, n) for n in ("chrono_wheel", "minute_wheel", "minute_jumper", "clutch_lever", "brake_lever", "reset_hammer", "column_wheel", "column_jumper", "push_lever", "push_pawl")}
PARTS["drive"] = PARTS["join"] = (S, "clutch_wheel")
JOINED = [("minute_wheel", "minute_jumper"), ("column_wheel", "column_jumper")]      # the springs give way
D = None
def pose(t):
    p = run[min(len(run) - 1, round(t * STEPS))]; out = {}
    for n in PARTS:
        if n in ("drive", "join"):
            x, y, z, a = p[n]; q = math.radians(a); X, Y = HOME; out[n] = loc(x - X * math.cos(q) + Y * math.sin(q), y - X * math.sin(q) - Y * math.cos(q), 0, a)
        else: out[n] = loc(*p[n]) if n in p else loc()
    return out
from flat25 import parts as plane
HOME = plane(S)["DRIVE"]
