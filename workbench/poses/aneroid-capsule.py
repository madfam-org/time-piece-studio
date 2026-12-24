S = "aneroid-capsule"
seam = lambda: 2.5 + 5 + 0.8 + 1.2
PARTS = dict(cup=(S, "capsule_cup"), lower=(S, "diaphragm"), upper=(S, "diaphragm"), rod=(S, "push_rod"), spring=(S, "return_spring"), lid=(S, "cup_lid"))
STEPS, SHOW, VIEWS = 1, [0.0], ["iso", "cut"]
def pose(t):
    up = cq.Location(cq.Vector(0, 0, seam())); down = up * cq.Location(cq.Vector(), cq.Vector(1, 0, 0), 180)
    return dict(cup=loc(), lower=down, upper=up, rod=loc(), spring=loc(), lid=loc())
