S = "tuning-fork"
A, B = ("crystal", "can", "header"), ("steel_fork", "drive_coil", "index_wheel", "index_finger")
PARTS = {n: (S, n) for n in A + B}
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "front"]
JOINED = [("can", "header"), ("steel_fork", "index_finger"), ("crystal", "header")]
def pose(t): return {**{n: loc(-90, 0, 0) for n in A}, **{n: loc() for n in B}}
