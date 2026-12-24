# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires:
"""commons-lib/hardware/clock_springs.py — flat spiral springs, drawn with true arcs.

A spiral of even pitch is drawn here as a chain of half circles about two centres half a pitch
apart: each half circle meets the next with the same tangent, and a strip of even width stays
even all the way. Two faces a half turn, instead of hundreds of flats.
"""

import cadquery as cq


def spiral_end(inner, pitch, halves):
    """(x, y, outward) of the middle of the strip where a spiral of `halves` half turns ends.

    `outward` is +1 or -1: the side of the origin, along x, the end lies on."""
    centre = 0.0 if halves % 2 else pitch / 2.0
    side = -1.0 if halves % 2 else 1.0
    return centre + side * (inner + (halves - 1) * pitch / 2.0), 0.0, side


def spiral(inner, pitch, halves, width, height, z=0.0):
    """A flat strip `width` thick, wound anticlockwise outward from (`inner`, 0).

    `inner` is the radius at the middle of the strip where it starts, `pitch` the distance
    between one turn and the next, `halves` the number of half turns."""
    def arcs(offset):
        out = []
        for i in range(halves):
            centre = 0.0 if i % 2 == 0 else pitch / 2.0
            radius = inner + i * pitch / 2.0 + offset
            side = 1.0 if i % 2 == 0 else -1.0
            out.append(((centre + side * radius, 0.0), (centre, side * radius), (centre - side * radius, 0.0)))
        return out
    outer, inside = arcs(width / 2.0), arcs(-width / 2.0)
    path = cq.Workplane("XY").moveTo(*outer[0][0])
    for _, middle, end in outer:
        path = path.threePointArc(middle, end)
    path = path.lineTo(*inside[-1][2])
    for start, middle, _ in reversed(inside):
        path = path.threePointArc(middle, start)
    return path.close().extrude(height).translate((0, 0, z))
