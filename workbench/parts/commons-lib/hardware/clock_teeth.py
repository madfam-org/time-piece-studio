# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires:
"""commons-lib/hardware/clock_teeth.py — the outlines clock wheels are cut to.

Pure arithmetic: every function returns a closed outline as a list of (x, y) points,
anticlockwise, about the origin, so an outline can be tested without a CAD kernel.

A clock's train gears up, eight turns of a pinion for one of its wheel, and that is why it
does not use the involute. The working flank of a wheel tooth is the epicycloid traced by a
circle half the size of the pinion rolling round the wheel's pitch circle, and the flank of a
pinion leaf is a plain radius: the pair the clockmaker's cutters approximate. A wheel is
therefore cut for one pinion, and both functions ask for the two counts.
"""

import math


def polar(radius, degrees):
    """The point `radius` from the origin, `degrees` anticlockwise from +x."""
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def turn(points, degrees, about=(0.0, 0.0)):
    """The points turned anticlockwise about a centre."""
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    x0, y0 = about
    return [(x0 + (x - x0) * c - (y - y0) * s, y0 + (x - x0) * s + (y - y0) * c) for x, y in points]


def repeat(points, count):
    """One tooth's points, repeated `count` times round the origin."""
    out = []
    for k in range(count):
        out.extend(turn(points, 360.0 * k / count))
    return out


def epicycloid(teeth, module, leaves):
    """(roll angle at the tip, point at a roll angle) of the wheel tooth's flank.

    The point is (radius, angle in radians from where the flank leaves the pitch circle). The
    two flanks of a tooth meet at the roll angle returned."""
    pitch = module * teeth / 2.0
    roller = module * leaves / 4.0

    def point(roll):
        spin = (pitch + roller) / roller * roll
        x = (pitch + roller) * math.cos(roll) - roller * math.cos(spin)
        y = (pitch + roller) * math.sin(roll) - roller * math.sin(spin)
        return math.hypot(x, y), math.atan2(y, x)

    half = math.pi / (2.0 * teeth)
    low, high = 0.0, math.pi * roller / (pitch + roller)
    for _ in range(60):
        middle = (low + high) / 2.0
        if point(middle)[1] < half:
            low = middle
        else:
            high = middle
    return low, point


def wheel_addendum(teeth, module, leaves):
    """How far a wheel tooth stands above the pitch circle: 95 % of the full ogive."""
    tip, point = epicycloid(teeth, module, leaves)
    return 0.95 * (point(tip)[0] - module * teeth / 2.0)


def clock_wheel_outline(teeth, module, leaves, samples=6):
    """A wheel of `teeth` that meshes with a pinion of `leaves` of the same module."""
    pitch = module * teeth / 2.0
    root = pitch - 1.57 * module
    tip, point = epicycloid(teeth, module, leaves)
    end = pitch + wheel_addendum(teeth, module, leaves)
    low, high = 0.0, tip
    for _ in range(50):
        middle = (low + high) / 2.0
        if point(middle)[0] < end:
            low = middle
        else:
            high = middle
    half = math.pi / (2.0 * teeth)
    lower = [(root, -half)]
    for i in range(samples + 1):
        radius, angle = point(low * i / samples)
        lower.append((radius, angle - half))
    both = lower + [(radius, -angle) for radius, angle in reversed(lower)]
    return repeat([(r * math.cos(a), r * math.sin(a)) for r, a in both], teeth)


def pinion_root(leaves, module, teeth):
    """Radius at the foot of a pinion's leaves: deep enough for the wheel's teeth."""
    return module * leaves / 2.0 - wheel_addendum(teeth, module, leaves) - 0.4 * module


def clock_pinion_outline(leaves, module, teeth, samples=6):
    """A pinion of `leaves` that meshes with a wheel of `teeth` of the same module.

    The leaves have radial flanks and round tips. Up to ten leaves a leaf takes a third of the
    pitch, and from eleven two fifths, which is the usual rule."""
    pitch = module * leaves / 2.0
    width = (1.05 if leaves <= 10 else 1.25) * module
    half = width / (2.0 * pitch)
    root = pinion_root(leaves, module, teeth)
    tip = pitch * math.sin(half)
    centre = pitch * math.cos(half)
    leaf = [(root * math.cos(half), -root * math.sin(half))]
    for i in range(samples + 1):
        a = -math.pi / 2.0 + math.pi * i / samples
        leaf.append((centre + tip * math.cos(a), tip * math.sin(a)))
    leaf.append((root * math.cos(half), root * math.sin(half)))
    return repeat(leaf, leaves)


def saw_outline(teeth, tip, root, direction=1, land=0.12):
    """A saw-toothed (ratchet) wheel. With `direction` 1 the steep faces look anticlockwise."""
    step = 360.0 / teeth
    tooth = [polar(root, 0.0), polar(tip, step * (1.0 - land)), polar(tip, step * 0.999)]
    points = repeat(tooth, teeth)
    return points if direction > 0 else [(x, -y) for x, y in reversed(points)]


def star_outline(points, tip, root):
    """A star wheel: straight flanks from the points down to the corners between them."""
    step = 360.0 / points
    return repeat([polar(tip, 0.0), polar(root, step / 2.0)], points)
