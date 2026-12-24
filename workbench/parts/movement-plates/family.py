"""
Movement Plates — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What holds a movement together and every arbor at its true distance from the next. For a watch, a
round main plate with a train bridge and a balance cock; for a clock, two upright plates held
apart by pillars. The holes are not placed by hand: each one follows from the teeth and the module
of the wheels it must keep in mesh.

Parts:
  - main_plate: round, for a watch: barrel, four wheels, lever and balance
  - train_bridge: holds the upper pivots of barrel and train
  - balance_cock: one foot, one arm, one jewel: the balance hangs under it
  - lever_bridge: the small bridge over the lever
  - clock_plate: upright, for a clock: great wheel at the bottom, escape wheel at the top
  - pillar: keeps the two clock plates apart

Model frame: millimetres, +z toward the viewer. The watch's parts share one frame: the centre
wheel's arbor at the origin, the main plate's upper face on z = 0 and the bridges over it, where
they work. The clock's parts share another: the centre arbor at the origin, the first wheel
straight below and the train straight up; the plate and the pillar both stand on z = 0.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write movement-plates`.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import math

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "main_plate"))
module = int(PARAM(lambda: module, 1))
barrel_teeth = int(PARAM(lambda: barrel_teeth, 80))
centre_leaves = int(PARAM(lambda: centre_leaves, 10))
centre_teeth = int(PARAM(lambda: centre_teeth, 80))
third_leaves = int(PARAM(lambda: third_leaves, 10))
third_teeth = int(PARAM(lambda: third_teeth, 75))
fourth_leaves = int(PARAM(lambda: fourth_leaves, 10))
fourth_teeth = int(PARAM(lambda: fourth_teeth, 80))
escape_leaves = int(PARAM(lambda: escape_leaves, 8))
lever_distance = float(PARAM(lambda: lever_distance, 46.2))
balance_distance = int(PARAM(lambda: balance_distance, 66))
balance_dia = int(PARAM(lambda: balance_dia, 74))
thickness = int(PARAM(lambda: thickness, 5))
bridge = int(PARAM(lambda: bridge, 4))
between = int(PARAM(lambda: between, 26))
pivot_dia = int(PARAM(lambda: pivot_dia, 2))
jewel_dia = int(PARAM(lambda: jewel_dia, 10))
screw_dia = float(PARAM(lambda: screw_dia, 3.5))

# inline-parts: clock_teeth clock_wheels

D1 = module * (barrel_teeth + centre_leaves) / 2.0
D2 = module * (centre_teeth + third_leaves) / 2.0
D3 = module * (third_teeth + fourth_leaves) / 2.0
D4 = module * (fourth_teeth + escape_leaves) / 2.0
ROOM = between


def step_from(point, distance, degrees):
    a = math.radians(degrees)
    return (point[0] + distance * math.cos(a), point[1] + distance * math.sin(a))


def meet(a, ra, b, rb, left):
    """The point at `ra` from a and `rb` from b, on the left or the right of the way from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = math.hypot(dx, dy)
    far_ = max(abs(ra - rb) + 0.01, min(far, ra + rb - 0.01))
    along = (ra * ra - rb * rb + far_ * far_) / (2.0 * far_)
    up = math.sqrt(max(0.0, ra * ra - along * along)) * (1.0 if left else -1.0)
    return (a[0] + (along * dx - up * dy) / far, a[1] + (along * dy + up * dx) / far)


# The watch: centre at the origin, barrel up and to the right, the train going round to the left and down.
CENTRE = (0.0, 0.0)
BARREL = step_from(CENTRE, D1, 60.0)
THIRD = step_from(CENTRE, D2, 172.0)
FOURTH = step_from(THIRD, D3, -58.0)
ESCAPE = step_from(FOURTH, D4, -8.0)
LEVER = step_from(ESCAPE, lever_distance, 28.0)
BALANCE = step_from(LEVER, balance_distance, 62.0)
HOLES = [CENTRE, THIRD, FOURTH]
JEWELS = [ESCAPE, LEVER, BALANCE]
WIDE = max(3.0 * screw_dia, 2.4 * pivot_dia + 6.0)


def around_all():
    """The smallest circle, by steps, that keeps every wheel inside the plate."""
    spots = [(BARREL, 0.5 * module * barrel_teeth + 2.0 * module), (THIRD, 0.5 * module * third_teeth), (FOURTH, 0.5 * module * fourth_teeth), (BALANCE, balance_dia / 2.0 + 2.0), (ESCAPE, lever_distance)]
    x = y = 0.0
    for i in range(400):
        far = max(spots, key=lambda s: math.hypot(s[0][0] - x, s[0][1] - y) + s[1])
        x, y = x + (far[0][0] - x) / (i + 2.0), y + (far[0][1] - y) / (i + 2.0)
    return (x, y), max(math.hypot(s[0][0] - x, s[0][1] - y) + s[1] for s in spots) + 1.5 * WIDE


MIDDLE, RADIUS = around_all()


def outward(point, far):
    """From `point` away from the middle of the plate, out to the radius `far`."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0])
    return (MIDDLE[0] + far * math.cos(a), MIDDLE[1] + far * math.sin(a))


EDGE = RADIUS - 0.62 * WIDE
FEET = [outward(BARREL, EDGE), outward(THIRD, EDGE), outward(FOURTH, EDGE)]
FOOT = outward(BALANCE, EDGE)


def beside(point, way):
    """Two screws in a foot, one on each side along the plate's edge."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0]) + way * 0.75 * WIDE / EDGE
    return (MIDDLE[0] + EDGE * math.cos(a), MIDDLE[1] + EDGE * math.sin(a))


def pierced(body, points, diameter):
    for x, y in points:
        body = drill(body, diameter, x, y)
    return body


def main_plate():
    body = disc(2.0 * RADIUS, thickness, -thickness, *MIDDLE)
    body = pierced(body, HOLES, pivot_dia)
    body = drill(body, 2.2 * pivot_dia, *BARREL)
    body = pierced(body, JEWELS, jewel_dia)
    small = 0.8 * screw_dia
    for foot in FEET + [FOOT]:
        body = pierced(body, [beside(foot, -1.0), beside(foot, 1.0)], small)
    return pierced(body, LEVER_FEET, small)


def foot_block(foot):
    """A foot from the plate up through the bridge, long enough for two screws."""
    return capsule(beside(foot, -1.0), beside(foot, 1.0), 1.15 * WIDE, ROOM + bridge)


def train_bridge():
    web = 1.2 * WIDE
    paths = [(FEET[0], BARREL), (BARREL, CENTRE), (CENTRE, THIRD), (THIRD, FEET[1]), (THIRD, FOURTH), (FOURTH, FEET[2])]
    body = disc(1.5 * WIDE, bridge, ROOM, *BARREL)
    for a, b in paths:
        body = body.union(capsule(a, b, web, bridge, ROOM))
    for foot in FEET:
        body = body.union(foot_block(foot))
        body = pierced(body, [beside(foot, -1.0), beside(foot, 1.0)], screw_dia)
    return drill(pierced(body, HOLES, pivot_dia), 2.2 * pivot_dia, *BARREL)


def balance_cock():
    body = capsule(FOOT, BALANCE, 1.3 * WIDE, bridge, ROOM).union(disc(jewel_dia + 1.1 * WIDE, bridge, ROOM, *BALANCE)).union(foot_block(FOOT))
    body = pierced(body, [beside(FOOT, -1.0), beside(FOOT, 1.0)], screw_dia)
    return drill(body, jewel_dia, *BALANCE)


LOW = 0.42 * between                          # the lever's bridge is lower: the balance swings over it
LEVER_WAY = math.degrees(math.atan2(BALANCE[1] - LEVER[1], BALANCE[0] - LEVER[0])) - 90.0
LEVER_FEET = [step_from(LEVER, 0.5 * jewel_dia + 1.5 * screw_dia + 0.36 * lever_distance, LEVER_WAY)]


def lever_bridge():
    foot = LEVER_FEET[0]
    body = capsule(LEVER, foot, 2.2 * screw_dia, 0.75 * bridge, LOW).union(disc(jewel_dia + 5.0, 0.75 * bridge, LOW, *LEVER))
    body = body.union(disc(2.2 * screw_dia, LOW + 0.75 * bridge, 0.0, *foot))
    return drill(drill(body, screw_dia, *foot), jewel_dia, *LEVER)


# The clock: the same distances, straight up.
HEIGHTS = [-D1, 0.0, D2, D2 + D3, D2 + D3 + D4]
CORNER = 1.6 * WIDE
HALF_WIDE = 0.34 * (HEIGHTS[-1] - HEIGHTS[0])
LOWEST, HIGHEST = HEIGHTS[0] - 1.8 * WIDE - 0.18 * module * barrel_teeth, HEIGHTS[-1] + 0.5 * module * fourth_teeth


def clock_plate():
    body = (cq.Workplane("XY").rect(2.0 * HALF_WIDE, HIGHEST - LOWEST).extrude(thickness).edges("|Z").fillet(0.5 * CORNER)
            .translate((0, (HIGHEST + LOWEST) / 2.0, 0)))
    body = drill(body, 2.5 * pivot_dia, 0.0, HEIGHTS[0])
    body = drill(body, 1.6 * pivot_dia, 0.0, 0.0)
    body = pierced(body, [(0.0, y) for y in HEIGHTS[2:]], pivot_dia)
    for x in (-1.0, 1.0):
        for y in (LOWEST + 0.6 * CORNER, HIGHEST - 0.6 * CORNER):
            body = drill(body, screw_dia, x * (HALF_WIDE - 0.6 * CORNER), y)
    return body


def pillar():
    r = 1.15 * screw_dia
    waist = 0.72 * r
    ring = 0.06 * between
    body = turned([(0.0, 0.0), (r, 0.0), (r, 2.0 * ring), (waist, 3.0 * ring), (0.8 * r, 0.5 * between), (waist, between - 3.0 * ring), (r, between - 2.0 * ring), (r, between), (0.0, between)])
    return drill(body, 0.8 * screw_dia)


MAKERS = {"main_plate": main_plate, "train_bridge": train_bridge, "balance_cock": balance_cock, "lever_bridge": lever_bridge, "clock_plate": clock_plate, "pillar": pillar}
result = MAKERS.get(target_part, main_plate)()
