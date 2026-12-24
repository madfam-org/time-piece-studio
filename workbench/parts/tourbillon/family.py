"""
Tourbillon — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A cage that carries balance, lever and escape wheel round and round, so that no position lasts
long enough to spoil the rate. The escape wheel's pinion rolls on a wheel that stands still, and
that is what drives it. With a toothed cage for a carousel, and an outer cage that turns the whole
thing about a second axis.

Parts:
  - cage_base: three pillars, an arm for the escapement and the pinion that turns it all
  - cage_bridge: closes the cage from above
  - escape_pinion: rolls round the fixed wheel
  - fixed_wheel: screwed down on three feet; it never turns
  - tourbillon_bridge: holds the cage's upper pivot
  - carousel_base: the same base with teeth round its rim
  - outer_cage: turns the tourbillon about a second axis
  - still_crown: as the outer cage turns, the inner one rolls on it

Model frame: millimetres, +z toward the viewer, the balance's axis at the origin, the upper face
of the fixed wheel a gap below z = 0, where the cage's base begins. The escape wheel's arbor lies
toward -y, the lever's on the same line. The outer cage turns about an axis along x.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write tourbillon`.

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


target_part = str(PARAM(lambda: target_part, "cage_base"))
escape_at = float(PARAM(lambda: escape_at, 71.2))
lever_at = float(PARAM(lambda: lever_at, 42.3))
cage_height = float(PARAM(lambda: cage_height, 34))
fixed_teeth = int(PARAM(lambda: fixed_teeth, 80))
leaves = int(PARAM(lambda: leaves, 8))
drive_leaves = int(PARAM(lambda: drive_leaves, 14))
rim_teeth = int(PARAM(lambda: rim_teeth, 132))
thickness = float(PARAM(lambda: thickness, 3))
gap = float(PARAM(lambda: gap, 0.6))
post_dia = float(PARAM(lambda: post_dia, 2))
play = float(PARAM(lambda: play, 0.15))

# inline-parts: clock_teeth clock_wheels clock_drives

E = escape_at
T, G, H = thickness, gap, cage_height
HOLE = post_dia + play
M = 2.0 * E / (fixed_teeth + leaves)          # the module, so that pinion and fixed wheel meet
NECK = 2.2 * post_dia + 2.0                   # diameter of the cage's own axis
PIVOT = 0.8 * NECK
BOSS = 0.06 * E + HOLE                        # radius round a pivot hole
FLOOR = -2.0 * T - 3.0 * G                    # the plate that carries the fixed wheel's feet begins here, going down
UP = T + H                                    # the cage bridge begins here
OVER = UP + T + G                             # and here the tourbillon's own bridge
PILLARS = (90.0, 210.0, 330.0)
FEET = 0.62 * M * fixed_teeth / 2.0


def spider(z, ring):
    """Hub, three arms for the pillars and one for lever and escape wheel."""
    body = disc(0.36 * E, T, z).union(disc(2.0 * BOSS, T, z, 0.0, -lever_at)).union(disc(2.0 * BOSS, T, z, 0.0, -E))
    for a in PILLARS + (270.0,):
        body = body.union(capsule((0.0, 0.0), polar(E, a), 0.14 * E, T, z))
        if a != 270.0:
            body = body.union(disc(0.2 * E, T, z, *polar(E, a)))
    return body.union(tube(2.0 * E + 0.14 * E, 2.0 * E - 0.02 * E, T, z)) if ring else body


def bores(body):
    """Holes for the three pivots."""
    return drill(drill(drill(body, HOLE), HOLE, 0.0, -lever_at), HOLE, 0.0, -E)


def base(body, low):
    """Adds the pillars above and the cage's axis below, and drills the holes."""
    for a in PILLARS:
        x, y = polar(E, a)
        body = body.union(disc(0.12 * E, H + 0.5 * T, 0.5 * T, x, y)).union(disc(0.07 * E, 1.5 * T, UP - 0.5 * T, x, y))
    body = body.union(disc(NECK, 1.0 * T - low, low)).union(disc(PIVOT, T - (FLOOR - T), FLOOR - T))
    return bores(body)


def cage_base():
    low = -2.0 * T - 2.0 * G
    third = int(round(6.0 * drive_leaves))
    return base(spider(0.0, True).union(flat(clock_pinion_outline(drive_leaves, M, third), T, low)), low)


def carousel_base():
    """A crown of `crown_count()` teeth, or any clock pinion of the module, drives the rim."""
    rim = flat(clock_wheel_outline(rim_teeth, M, crown_count()), T).cut(disc(2.0 * E + 0.1 * E, T + 2.0, -1.0))
    body = spider(0.0, True).union(rim)
    return base(body, -T - 2.0 * G)


def cage_bridge():
    body = spider(UP, False).union(disc(NECK, 2.0 * T + G, UP))
    for a in PILLARS:
        body = drill(body, 0.07 * E + play, *polar(E, a))
    return bores(body)


SEAT = T + 0.2 * H                            # the escape wheel sits at this height


def escape_pinion():
    """Pinion below the base, a shoulder for the wheel, a pivot at the top. It is drawn in mesh."""
    phase = 270.0 + 180.0 + 180.0 / leaves + 270.0 * fixed_teeth / leaves
    body = flat(turn(clock_pinion_outline(leaves, M, fixed_teeth), phase), T, -G - T)
    body = body.union(disc(post_dia, UP + T + 0.5 * T, -0.5 * T - G)).union(disc(2.0 * post_dia, SEAT - T - 0.2, T + 0.2))
    return body.translate((0, -E, 0))


def fixed_wheel():
    rim = M * fixed_teeth / 2.0 - 1.9 * M
    hub = NECK / 2.0 + 0.6 + play
    body = flat(clock_wheel_outline(fixed_teeth, M, leaves), T, -G - T).cut(crossings(hub + 0.05 * E, rim - 0.07 * E, 3, 0.16 * E, T + 2.0, -G - T - 1.0))
    body = body.cut(disc(2.0 * hub, T + 2.0, -G - T - 1.0))
    for a in (0.0, 120.0, 240.0):
        x, y = polar(FEET, a)
        body = drill(body.union(disc(0.15 * E, -G - FLOOR, FLOOR, x, y)), HOLE, x, y)
    return body


WIDE = 1.5 * E                                # from the axis to the bridge's columns


def tourbillon_bridge():
    body = capsule((-WIDE, 0.0), (WIDE, 0.0), 0.2 * E, T, OVER).union(disc(0.34 * E, T, OVER))
    for s in (-1.0, 1.0):
        body = body.union(disc(0.2 * E, OVER - FLOOR + 0.5 * T, FLOOR, s * WIDE, 0.0))
        body = drill(body, 1.4 * HOLE, s * WIDE, 0.0)
    return drill(body, NECK + play)


def crown_count():
    """As many teeth as bring the second axis to the middle of the cage."""
    return int(round((H + T) / M))


CROWN = M * int(round((H + T) / M)) / 2.0     # its pitch radius
AXIS = T / 2.0 + CROWN                        # height of the second axis
RIM = M * rim_teeth / 2.0
BACK = RIM + 1.45 * M                         # the crown's teeth stand on this plane, pointing to the cage
PLATE = 1.2 * T                               # thickness behind them
TUBE = NECK + 3.0                             # the crown's tube, which passes through the upright
OUTER = BACK + PLATE + G                      # inner face of the uprights
CEILING = max(OVER, AXIS + CROWN + T / 2.0 + 1.0 + G)


def along_x(diameter, long, x):
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(long).translate((x, 0, AXIS))


def still_crown():
    """A tooth looks straight down at the rim, which has a gap there when the cage is as drawn."""
    n = crown_count()
    body = crown_teeth(n, CROWN - T / 2.0, CROWN + T / 2.0, 2.25 * M, 1.0 * M, 0.0, 0.4)
    body = body.union(disc(2.0 * CROWN + T + 2.0, PLATE, -PLATE)).union(disc(TUBE, PLATE + G + 4.0 * T, -PLATE - G - 4.0 * T))
    body = drill(body, PIVOT + play).rotate((0, 0, 0), (0, 1, 0), -90.0)
    first = 180.0 / n if n % 2 else 0.0
    return body.rotate((0, 0, 0), (1, 0, 0), 270.0 + first).translate((BACK, 0, AXIS))


def outer_cage():
    """A floor, a ceiling and two uprights; an axle on the left, a bore for the crown's tube on the right."""
    wall, wide = 1.5 * T, 0.36 * E
    span = 2.0 * (OUTER + wall)
    body = cq.Workplane("XY").box(span, wide, T, centered=(True, True, False)).translate((0, 0, FLOOR - T)).union(disc(2.0 * FEET + 0.24 * E, T, FLOOR - T))
    body = body.union(cq.Workplane("XY").box(span, 0.2 * E, T, centered=(True, True, False)).translate((0, 0, CEILING))).union(disc(0.34 * E, CEILING + T - OVER, OVER))
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("XY").box(wall, wide, CEILING + T - (FLOOR - T), centered=(True, True, False)).translate((s * (OUTER + wall / 2.0), 0, FLOOR - T)))
    body = body.union(along_x(TUBE + play + 0.16 * E, wall, OUTER)).cut(along_x(TUBE + play, wall + 2.0, OUTER - 1.0))
    body = body.union(along_x(TUBE, wall + 4.0 * T, -OUTER - wall - 4.0 * T))
    for a in (0.0, 120.0, 240.0):
        body = body.cut(disc(HOLE, T + 2.0, FLOOR - T - 1.0, *polar(FEET, a)))
    return body.cut(disc(NECK + play, CEILING + T, OVER - 1.0)).cut(disc(PIVOT + play, T + 2.0, FLOOR - T - 1.0))


MAKERS = {"cage_base": cage_base, "cage_bridge": cage_bridge, "escape_pinion": escape_pinion, "fixed_wheel": fixed_wheel, "tourbillon_bridge": tourbillon_bridge, "carousel_base": carousel_base, "outer_cage": outer_cage, "still_crown": still_crown}
result = MAKERS.get(target_part, cage_base)()
