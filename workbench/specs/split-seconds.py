NAME = ("Split-Seconds Works", "Mecanismo de doble segundero")
DESC = ("A second stopwatch hand that can be stopped while the first one runs on, and then catches it up in one jump. Pincers seize its wheel by the edge. When they let go, a small roller slides down the side of a heart-shaped piece on the first hand's axis and brings the two hands together.",
        "Una segunda aguja de cronómetro que se detiene mientras la primera sigue, y luego la alcanza de un salto. Unas pinzas toman su rueda por el borde. Cuando la sueltan, un rodillo baja por el costado de una pieza en forma de corazón, puesta en el eje de la primera aguja, y vuelve a juntar las dos.")
BENEFIT = ("Two runners or two laps can be timed with one watch.",
           "Se puede medir a dos corredores o dos vueltas con un solo reloj.")
TAGS = ["split-seconds", "rattrapante", "chronograph", "pincers", "clamp", "heart-cam", "roller", "stopwatch", "watch"]
MODES = """
split_wheel | Split wheel | Rueda del doble segundero | #d1a24a | Carries the second hand; its thick rim is what the pincers hold | Lleva la segunda aguja; las pinzas toman su borde grueso
heart_piece | Heart | Corazón | #c0504d | Turns with the first hand; a hollow in its foot holds the roller | Gira con la primera aguja; un hueco en su pie recibe el rodillo
roller_lever | Roller lever | Palanca del rodillo | #5a7ba6 | Rides on the split wheel; its thin tail is its own spring | Va sobre la rueda; su cola delgada es su propio resorte
left_clamp | Left pincer | Pinza izquierda | #6f8f76 | Lower arm: its tail stands at the right of the switch | Brazo de abajo: su cola queda a la derecha del mando
right_clamp | Right pincer | Pinza derecha | #7c6a9c | Upper arm, the other way round | Brazo de arriba, al revés
"""
PARAMS = """
#size | Size | Tamaño
wheel_dia | 90 | 70..200/1 | Wheel | Rueda | Outside of the split wheel. Make it equal to the seconds wheel of chronograph-works | Diámetro exterior de la rueda. Hazlo igual a la rueda de los segundos de chronograph-works
ridges | 120# | 60..180/2 | Ridges | Estrías | On the rim, for the grip | En el borde, para el agarre
roller | 5 | 3..12/0.1 | Roller | Rodillo | Its diameter | Su diámetro
spring | 1 | 0.5..2.5/0.1 | Spring | Resorte | Thickness of the lever's tail | Grueso de la cola de la palanca
#make | Making | Fabricación
thickness | 3 | 1.6..8/0.1 | Thickness | Espesor | Of the levers | De las palancas
gap | 0.6 | 0.3..2/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
post_dia | 3 | 1.5..8/0.1 | Posts | Postes | What wheel and levers turn on | Donde giran la rueda y las palancas
play | 0.2 | 0.1..0.5/0.05 | Play | Juego | Of posts and faces | De postes y caras
"""
RULES = """
0.055 * wheel_dia >= post_dia / 2 + play / 2 + 0.8 ;; The posts are too thick for the heart of this wheel ;; Los postes son muy gruesos para el corazón de esta rueda
0.02 * wheel_dia >= 0.5 * post_dia ;; The posts are too thick for the levers ;; Los postes son muy gruesos para las palancas
0.07 * wheel_dia >= roller ;; The roller is too large for this wheel ;; El rodillo es muy grande para esta rueda
roller >= 0.035 * wheel_dia ;; The roller is too small for this wheel ;; El rodillo es muy chico para esta rueda
0.0075 * wheel_dia >= 2 * play ;; The play is too large for this wheel ;; El juego es muy grande para esta rueda
0.02 * wheel_dia >= spring ;; The spring is too thick to give way ;; El resorte es muy grueso para ceder
"""
PRESETS = """
bench | split_wheel | Workbench size | Tamaño de banco | wheel_dia=160, ridges=150, roller=9, spring=1.8, thickness=5, gap=1, post_dia=5, play=0.3
"""
IFACES = """
arbor | First hand's axis | Eje de la primera aguja | hinge | post_dia | chronograph-works
switch | Switch | Mando | custom | wheel_dia, thickness, gap | chronograph-works
hand | Second hand | Segunda aguja | hinge | post_dia | watch-hands
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, the two hands' axis at the origin and the lower face of the split wheel on z = 0. Drawn with the hands together and the pincers closed. The pincers turn on one post below, and the switch stands below that.",
         "milímetros, +z hacia quien mira, el eje de las dos agujas en el origen y la cara de abajo de la rueda en z = 0. Dibujado con las agujas juntas y las pinzas cerradas. Las pinzas giran en un mismo poste, abajo, y el mando queda más abajo.")
FIT = ("""
The switch is a second `column_wheel` from `chronograph-works`, with its jumper, lever and pawl, printed with the same wheel, thickness, gap and posts. Its middle stands two and one twentieth radii of the wheel below the hands.

**Held.** The two tails fall into gaps on opposite sides of the switch, and a rubber band round the pincers closes them on the rim. The first hand goes on, and its heart turns under the roller.

**Let go.** One more step puts a column under each tail. The arms cross like scissors, so both pads leave the rim together. The roller slides down the heart to its hollow and turns the wheel until the hands agree.

**The price.** While the wheel is held, the roller rubs on the turning heart and slows the watch a little. Good makers add a part that lifts it off; this model leaves it.
""", """
El mando es una segunda `column_wheel` de `chronograph-works`, con su muelle, su palanca y su trinquete, impresa con la misma rueda, espesor, separación y postes. Su centro queda a dos radios y un vigésimo de la rueda por debajo de las agujas.

**Detenida.** Las dos colas caen en huecos opuestos del mando, y una liga alrededor de las pinzas las cierra sobre el borde. La primera aguja sigue, y su corazón gira bajo el rodillo.

**Suelta.** Un paso más pone un pilar bajo cada cola. Los brazos se cruzan como tijeras, así que las dos zapatas dejan el borde al mismo tiempo. El rodillo baja por el corazón hasta su hueco y gira la rueda hasta que las agujas coinciden.

**El precio.** Mientras la rueda está detenida, el rodillo roza el corazón que gira y atrasa un poco el reloj. Los buenos relojeros agregan una pieza que lo levanta; este modelo no la lleva.
""")
CODE = '''
R = wheel_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
ARM = 0.1 * R
HOLE = post_dia + play
CROSS = (0.0, -1.3 * R)                       # the pincers' post
SWITCH = (0.0, -2.05 * R)
RC = 0.4 * R                                  # the columns, as in chronograph-works
ON = RC + 0.5 * play
OPEN = 6.5                                    # degrees from closed to open
PAD = 0.07 * R
LOW, PULL = 0.11 * R, 0.071 * R               # the heart: its foot, and the leverage on its side
HOLLOW = 0.16 * roller
RIDE = LOW + roller / 2.0 - HOLLOW            # the roller's middle, seen from the axis
PIVOT = (0.55 * R, RIDE + 0.12 * R)
STOP = (0.2 * R, 0.72 * R)                    # the peg that the spring leans on
TOP = 2.0 * LEVEL                             # level of the heart


def swing(point, about, degrees):
    a = math.radians(degrees)
    x, y = point[0] - about[0], point[1] - about[1]
    return (about[0] + x * math.cos(a) - y * math.sin(a), about[1] + x * math.sin(a) + y * math.cos(a))


def solve(enough, top):
    """The smallest angle up to `top` for which `enough` holds."""
    low, high = 0.0, top
    for _ in range(40):
        middle = (low + high) / 2.0
        low, high = (low, middle) if enough(middle) else (middle, high)
    return high


def rod(points, z, width):
    out = None
    for a, b in zip(points, points[1:]):
        piece = capsule(a, b, width, T, z)
        out = piece if out is None else out.union(piece)
    return out


def split_wheel():
    """One thick wheel for both pincers, with two pegs for the roller lever."""
    deep = 0.35 * math.pi * wheel_dia / ridges
    body = flat(star_outline(ridges, R, R - deep), LEVEL + T, 0.0)
    body = body.cut(crossings(0.34 * R, 0.84 * R, 3, 0.3 * R, LEVEL + T + 2.0, -1.0).rotate((0, 0, 0), (0, 0, 1), 30.0))
    for x, y in (PIVOT, STOP):
        body = body.union(disc(2.4 * post_dia, LEVEL + T, 0.0, x, y)).union(capsule((x, y), (0.9 * R * x / math.hypot(x, y), 0.9 * R * y / math.hypot(x, y)), 1.6 * post_dia, LEVEL + T, 0.0))
        body = body.union(disc(post_dia, TOP + T - 0.5 * T, 0.5 * T, x, y))
    return drill(body, HOLE)


def heart_piece():
    """Its foot looks to +y; the edge is the involute of a circle."""
    end = solve(lambda d: math.radians(d) + math.atan2(PULL, LOW + PULL * math.radians(d)) >= math.pi, 180.0)
    half = []
    for i in range(33):
        d = end * i / 32.0
        a, h = math.radians(d), LOW + PULL * math.radians(d)
        half.append((h * math.sin(a) + PULL * math.cos(a), h * math.cos(a) - PULL * math.sin(a)))
    half[-1] = (0.0, half[-1][1])
    body = flat(half + [(-x, y) for x, y in reversed(half[:-1])], T, TOP)
    return drill(body.cut(disc(roller, T + 2.0, TOP - 1.0, 0.0, RIDE)), post_dia)


def roller_lever():
    """Drawn with the roller home. The roller is a pin in one piece with the arm."""
    body = disc(roller, T, TOP, 0.0, RIDE + 0.04).union(rod([(0.0, RIDE + 0.04), (0.2 * R, RIDE + 0.24 * R), PIVOT], TOP, 0.06 * R)).union(disc(2.2 * post_dia, T, TOP, *PIVOT))
    reach = math.hypot(PIVOT[0] - STOP[0], PIVOT[1] - STOP[1])
    along = ((STOP[0] - PIVOT[0]) / reach, (STOP[1] - PIVOT[1]) / reach)
    aside = ((post_dia + spring) / 2.0 + 0.06) * (1.0 + 0.9 * post_dia / reach)
    tip = (STOP[0] + 0.8 * post_dia * along[0] - aside * along[1], STOP[1] + 0.8 * post_dia * along[1] + aside * along[0])
    return drill(body.union(capsule(PIVOT, tip, spring, T, TOP)), HOLE, *PIVOT)


def pincer(z):
    """Its pad at the left and its tail at the right of the switch, drawn closed."""
    tip = swing((SWITCH[0] + ON, SWITCH[1]), CROSS, -OPEN)
    a = math.radians(-OPEN)
    out, side = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    place = lambda far, wide: (tip[0] + far * R * out[0] + wide * R * side[0], tip[1] + far * R * out[1] + wide * R * side[1])
    pad = (-(R + PAD + 0.05), 0.0)
    body = rod([pad, (-1.1 * R, -0.74 * R), CROSS, place(0.3, 0.12), place(0.27, 0.0)], z, ARM).union(disc(2.0 * PAD, T, z, *pad)).union(disc(2.0 * ARM, T, z, *CROSS))
    beak = flat([place(0.0, -0.025), place(0.18, -0.075), place(0.3, -0.075), place(0.3, 0.075), place(0.18, 0.075), place(0.0, 0.025)], T, z)
    return drill(body.union(beak), HOLE, *CROSS)


def left_clamp():
    return pincer(0.0)


def right_clamp():
    return pincer(0.0).mirror("YZ").translate((0, 0, LEVEL))
'''
