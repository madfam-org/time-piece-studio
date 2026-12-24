NAME = ("Grasshopper Escapement", "Escape de saltamontes")
DESC = ("The escapement John Harrison devised around 1722 so that a clock would need no oil. Two hinged legs take turns: each one hooks the tip of a tooth, moves with it without sliding, and leaps clear the moment the other takes over. The kick of the leaving leg gave it its name.",
        "El escape que John Harrison ideó hacia 1722 para que un reloj no necesitara aceite. Dos patas con bisagra se turnan: cada una engancha la punta de un diente, se mueve con él sin resbalar y salta en cuanto la otra la releva. La patada de la que se va le dio el nombre.")
BENEFIT = ("The liveliest escapement there is to watch, and the clearest lesson in how a hinge can take the place of a sliding face.",
           "El escape más vivo de mirar, y la lección más clara de cómo una bisagra puede tomar el lugar de una cara que resbala.")
TAGS = ["grasshopper-escapement", "escapement", "harrison", "low-friction", "clock", "horology"]
MODES = """
wheel | Escape wheel | Rueda de escape | #c9a24a | Leaning teeth whose tips the legs hook | Dientes inclinados cuyas puntas enganchan las patas
frame | Frame | Marco | #8f8a80 | Rocks with the pendulum and carries the hinge | Oscila con el péndulo y lleva la bisagra
entry_leg | Pushed leg | Pata que empuja | #8fa7c4 | The tooth pushes it toward the hinge | El diente la empuja hacia la bisagra
exit_leg | Pulled leg | Pata que jala | #6f86a8 | The tooth pulls it away from the hinge | El diente la jala desde la bisagra
entry_rest | Rest for the pushed leg | Descanso de la pata que empuja | #d8b866 | A light weight that brings the leg back to its place | Un peso ligero que regresa la pata a su lugar
exit_rest | Rest for the pulled leg | Descanso de la pata que jala | #b98f3e | The same for the other leg | Lo mismo para la otra pata
"""
PARAMS = """
#size | Size | Tamaño
outer_dia | 120 | 60..240/1 | Wheel diameter | Diámetro de la rueda | Over the tips of the teeth | Sobre las puntas de los dientes
teeth | 30# | 24..60/1 | Teeth | Dientes | Thirty with a seconds pendulum turn once a minute | Treinta con un péndulo de segundos dan una vuelta por minuto
#act | How it acts | Cómo actúa
span | 7# | 4..16/1 | Teeth embraced | Dientes que abraza | Plus one half, between the two legs | Más uno y medio espacio entre las dos patas
swing | 16° | 7..26/0.5 | Swing | Oscilación | Turn of the frame while one leg pushes; the pendulum must go a little beyond | Giro del marco mientras empuja una pata; el péndulo debe pasar un poco más allá
#body | Bodies | Cuerpos
arm_width | 5 | 2..12/0.5 | Arm width | Ancho de los brazos | Of the legs and the frame | De las patas y del marco
hinge_dia | 3 | 1.2..8/0.1 | Hinge pin | Perno de la bisagra | Both legs turn on it | Las dos patas giran en él
play | 0.3 | 0.1..0.6/0.05 | Clearance | Holgura | Around the hinge pin | Alrededor del perno de la bisagra
bore | 4 | 1..12/0.1 | Bores | Barrenos | Holes for the wheel's and the frame's arbors | Orificios para los ejes de la rueda y del marco
thickness | 2.5 | 1..6/0.1 | Thickness | Espesor | Of each of the six layers | De cada una de las seis capas
"""
RULES = """
(span + 0.5) * 180 / teeth >= 40 ;; The legs embrace too few teeth ;; Las patas abrazan muy pocos dientes
(span + 0.5) * 180 / teeth <= 52 ;; The legs embrace too many teeth ;; Las patas abrazan demasiados dientes
teeth * swing >= 360 ;; Too little swing for this many teeth: the hinge would sit too far from the frame's arbor ;; Muy poca oscilación para tantos dientes: la bisagra quedaría muy lejos del eje del marco
teeth * swing <= 680 ;; Too much swing for this many teeth: the hinge would sit too close to the frame's arbor ;; Demasiada oscilación para tantos dientes: la bisagra quedaría muy cerca del eje del marco
arm_width >= hinge_dia + 2 * play + 1.2 ;; The arms are too narrow around the hinge ;; Los brazos son muy angostos alrededor de la bisagra
arm_width <= 0.06 * outer_dia ;; The arms are too wide for this wheel ;; Los brazos son muy anchos para esta rueda
bore <= 0.06 * outer_dia ;; The bores are too large for these parts ;; Los barrenos son muy grandes para estas piezas
"""
PRESETS = """
regulator | wheel | Long-case regulator | Regulador de caja larga | outer_dia=200, teeth=60, span=15, swing=9, arm_width=7, hinge_dia=4
"""
IFACES = """
teeth | Teeth | Dientes | spline | outer_dia, teeth
hinge | Hinge | Bisagra | hinge | hinge_dia, play
arbor_bore | Arbor bores | Barrenos de los ejes | socket | bore
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, every part where it works, the frame in the middle of its swing, the pushed leg on its tooth and the pulled leg waiting: the wheel's axis at the origin, its back face on z = 0. The wheel turns clockwise seen from +z.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja, con el marco a media oscilación, la pata que empuja en su diente y la que jala en espera: el eje de la rueda en el origen, su cara de atrás en z = 0. La rueda gira en el sentido del reloj vista desde +z.")
FIT = ("""
All six parts share the wheel's frame, so they go together as they come. From the back: the wheel, the pushed leg, the pulled leg, their two rests, the frame. The hinge pin is part of the frame and carries the four parts in between.

Watch the pushed leg first. A tooth sits in its notch and pushes it toward the hinge, and the frame turns with it. Nothing slides: leg and tooth move together. At the end of the swing the other leg's notch meets a tooth. The pendulum still has a little way to go, and in going it drives the wheel back by a hair. That frees the first leg, whose heavy tail throws it clear until its rest stops it.

Each rest is a small weight on the same hinge. It lies on a pin of the frame, and there it holds the waiting leg at the height where it will meet its tooth. When a tooth lifts the leg past that height the rest simply rides up with it, so the leg is never trapped.

The two lines of push pass at the same distance on either side of the frame's arbor, so both legs push equally.
""", """
Las seis piezas comparten el marco de la rueda, así que van juntas tal como salen. De atrás hacia adelante: la rueda, la pata que empuja, la pata que jala, sus dos descansos y el marco. El perno de la bisagra es parte del marco y lleva las cuatro piezas de en medio.

Mira primero la pata que empuja. Un diente se asienta en su muesca y la empuja hacia la bisagra, y el marco gira con ella. Nada resbala: pata y diente se mueven juntos. Al final de la oscilación, la muesca de la otra pata encuentra un diente. Al péndulo todavía le falta un poco de camino, y al recorrerlo hace retroceder la rueda un pelo. Eso suelta a la primera pata, y su cola pesada la lanza lejos hasta que su descanso la detiene.

Cada descanso es un peso pequeño en la misma bisagra. Se apoya en una clavija del marco, y ahí sostiene la pata en espera a la altura en que encontrará su diente. Cuando un diente levanta la pata más allá, el descanso sube con ella, así que la pata nunca queda atrapada.

Las dos líneas de empuje pasan a la misma distancia a cada lado del eje del marco, así que las dos patas empujan igual.
""")
CODE = '''
R = outer_dia / 2.0
PITCH = 360.0 / teeth
HALF = swing / 2.0
APART = (span + 0.5) * PITCH / 2.0            # each leg's tooth, from +y, in the middle of its push
LEAN = 16.0                                   # between a line of push and the tooth's own way
DEEP = 0.5 * math.pi * outer_dia / teeth      # height of a tooth
NOTCH = 0.62 * DEEP                           # lips of the notches
LAYER = thickness + 0.4


def rim_point(clock, radius=None):
    """`clock` degrees clockwise from +y, on the circle of the tips."""
    return polar(R if radius is None else radius, 90.0 - clock)


def linkage():
    """Hinge and arbor so that each tooth turns the frame through the swing while it moves half a pitch.

    The hinge stands where the two lines of push cross. How far it must rise is a pair of linear equations: each leg
    keeps its length from the first moment of its push to the last.
    """
    sa, ca = math.sin(math.radians(APART)), math.cos(math.radians(APART))
    steep, flat_ = math.tan(math.radians(APART + LEAN)), math.tan(math.radians(APART - LEAN))
    x = R * sa * (flat_ - steep) / (flat_ + steep)
    middle = (x, R * ca + (x + R * sa) * steep)
    q = PITCH / 4.0
    ends = [(rim_point(-APART - q), rim_point(-APART + q)), (rim_point(APART - q), rim_point(APART + q))]
    rows = []
    for (a, b), sign in zip(ends, (-1.0, 1.0)):
        rows.append((a[0] + b[0] - 2.0 * middle[0], a[1] + b[1] - 2.0 * middle[1],
                     sign * (middle[0] * (b[0] - a[0]) + middle[1] * (b[1] - a[1]))))
    (a, b, e), (c, d, f) = rows
    rise = ((e * d - b * f) / (a * d - b * c), (a * f - e * c) / (a * d - b * c))
    s, c = math.sin(math.radians(HALF)), math.cos(math.radians(HALF))
    arm = (-rise[1] / s, rise[0] / s)         # from the arbor to the hinge, in the middle of the swing
    return (middle[0] - c * arm[0], middle[1] - c * arm[1]), arm


ARBOR, ARM = linkage()


def hinge_at(turned_):
    """The hinge when the frame has turned `turned_` degrees clockwise from the middle."""
    x, y = turn([ARM], -turned_)[0]
    return (ARBOR[0] + x, ARBOR[1] + y)


def far(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


# Each leg's length: from its notch to the hinge at the moment it takes its tooth.
REACH = {-1: far(rim_point(-APART - PITCH / 4.0), hinge_at(-HALF)), 1: far(rim_point(APART - PITCH / 4.0), hinge_at(HALF))}


def tooth_at(side, turned_):
    """Where the tooth held by the left (-1) or right (1) leg is, clockwise from +y, for this turn of the frame."""
    hinge, low, high = hinge_at(turned_), side * APART - 0.9 * PITCH, side * APART + 0.9 * PITCH
    rising = far(rim_point(high), hinge) > far(rim_point(low), hinge)
    for _ in range(40):
        mid = (low + high) / 2.0
        if (far(rim_point(mid), hinge) > REACH[side]) == rising:
            high = mid
        else:
            low = mid
    return (low + high) / 2.0


def heading(side, turned_):
    """Direction of a working leg, from the hinge to its notch, in degrees."""
    hinge, tip = hinge_at(turned_), rim_point(tooth_at(side, turned_))
    return math.degrees(math.atan2(tip[1] - hinge[1], tip[0] - hinge[0]))


def resting(side, turned_):
    """The same while it waits: it keeps, on the frame, the place where it will meet its tooth."""
    take = side * HALF
    return heading(side, take) + take - turned_


def tooth():
    """One tooth, its tip on +y, leaning the way it turns."""
    ahead, behind = DEEP / math.tan(math.radians(54.0)), DEEP / math.tan(math.radians(31.0))
    return [(0.0, R), (-0.06 * DEEP, R), (-behind, R - DEEP), (-behind, R - 1.4 * DEEP), (-ahead, R - 1.4 * DEEP), (-ahead, R - DEEP)]


def notch_block(side):
    """The end of a leg, hinge at the origin and the leg along +x; the tooth's tip sits at (REACH, 0)."""
    way = 1.0 if side > 0 else -1.0           # the push goes away from the hinge on the right, toward it on the left
    up = 1.0                                  # away from the wheel, across the leg
    def at(along, out):
        return (REACH[side] + way * along, side * up * out)
    s, c = math.sin(math.radians(48.0)), math.cos(math.radians(48.0))
    low, wide = 0.4 * NOTCH, 0.5 * NOTCH + 0.35 * arm_width
    return [at(0.0, 0.0), at(-NOTCH * c, NOTCH * s), at(-NOTCH * c, NOTCH * s + 0.4 * wide), at(wide, NOTCH * s + 0.4 * wide),
            at(wide, -0.3 * low), at(-0.35 * low, -0.94 * low)]


def leg(side, level):
    body = capsule((0, 0), (REACH[side], side * (0.5 * NOTCH + 0.25 * arm_width)), arm_width, thickness, level)
    tail = 0.42 * R
    body = body.union(capsule((0, 0), (-tail, 0), arm_width, thickness, level)).union(disc(2.4 * arm_width, thickness, level, -tail))
    body = body.union(flat(notch_block(side), level + thickness))
    body = drill(body, hinge_dia + 2.0 * play)
    hinge = hinge_at(0.0)
    angle = heading(side, 0.0) if side < 0 else resting(side, 0.0)
    return body.rotate((0, 0, 0), (0, 0, 1), angle).translate((hinge[0], hinge[1], 0))


PEG = max(1.6, 0.4 * arm_width)               # the feet of the rests and the pins they lie on


def rest_foot(side):
    """Where a rest touches the outer side of its waiting leg, along and across the leg."""
    along = 0.45 * REACH[side]
    slope = (0.5 * NOTCH + 0.25 * arm_width) / REACH[side]
    return (along, side * (slope * along + 0.5 * arm_width / math.cos(math.atan(slope)) + 0.5 * PEG))


def rest_pin(side):
    """The frame's pin under a rest, along and across the waiting leg."""
    along, across = rest_foot(side)
    return (0.62 * along, across * 0.62 - side * (0.4 * arm_width + 0.5 * PEG + 0.06))


def rest(side, level, foot_level):
    foot = rest_foot(side)
    tip = (1.35 * foot[0], 1.35 * foot[1])
    body = capsule((0, 0), tip, 0.8 * arm_width, thickness, level).union(disc(1.6 * arm_width, thickness, level, *tip))
    body = body.union(disc(1.0 * arm_width + 0.8, thickness, level)).union(disc(PEG, level + thickness - foot_level, foot_level, *foot))
    body = drill(body, hinge_dia + 2.0 * play)
    hinge = hinge_at(0.0)
    return body.rotate((0, 0, 0), (0, 0, 1), resting(side, 0.0)).translate((hinge[0], hinge[1], 0))


def wheel():
    body = disc(2.0 * (R - 1.3 * DEEP), thickness)
    if R > 4.0 * bore + 4.0 * DEEP:
        body = cut_all(body, crossings(1.1 * bore + 2.0, R - 2.6 * DEEP, 5, max(2.0, 0.05 * R), thickness))
    first = tooth_at(-1, 0.0)
    one = flat(tooth(), thickness)
    for k in range(teeth):
        body = body.union(one.rotate((0, 0, 0), (0, 0, 1), -first - PITCH * k))
    return drill(body, bore)


def frame():
    level = 5.0 * LAYER
    hinge = hinge_at(0.0)
    body = capsule(ARBOR, hinge, 1.2 * arm_width, thickness, level).union(disc(bore + 0.9 * arm_width, thickness, level, *ARBOR))
    for side, down in ((-1, 3.0 * LAYER), (1, 4.0 * LAYER)):
        x, y = turn([rest_pin(side)], resting(side, 0.0))[0]
        spot = (hinge[0] + x, hinge[1] + y)
        body = body.union(capsule(hinge, spot, arm_width, thickness, level)).union(disc(PEG, level + 0.5 * thickness - down, down, *spot))
    body = body.union(disc(hinge_dia, level + 0.5 * thickness - LAYER, LAYER, *hinge))
    return drill(body, bore, *ARBOR)


def entry_leg():
    return leg(-1, LAYER)


def exit_leg():
    return leg(1, 2.0 * LAYER)


def entry_rest():
    return rest(-1, 3.0 * LAYER, LAYER)


def exit_rest():
    return rest(1, 4.0 * LAYER, 2.0 * LAYER)
'''
