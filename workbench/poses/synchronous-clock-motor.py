S = "synchronous-clock-motor"
PARTS = {n: (S, n) for n in ("claw_plate", "coil_bobbin", "pole_rotor", "motor_cup", "motor_lid")}; PARTS["upper_plate"] = (S, "claw_plate")
STEPS, SHOW, VIEWS = 4, [0.0], ["iso", "front", "cut"]
def pose(t):
    up = cq.Location(cq.Vector(0, 0, 2 * 1.6 + 16), cq.Vector(0, 0, 1), 15) * cq.Location(cq.Vector(), cq.Vector(1, 0, 0), 180)
    return {**{n: loc() for n in PARTS}, "pole_rotor": loc(rz=15 * t), "upper_plate": up}
