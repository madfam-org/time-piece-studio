NAME = ("Torsion Pendulum", "Péndulo de torsión")
DESC = ("The pendulum of the clocks that run a year on one winding. Four balls hang from a thin ribbon and turn slowly one way and back: it is the twist of the ribbon that returns them, not gravity. A fork near the top of the ribbon tells the escapement when to let a tooth go. Turning the balls inward makes it quicker.",
        "El péndulo de los relojes que caminan un año con una sola cuerda. Cuatro bolas cuelgan de una cinta delgada y giran despacio de un lado al otro: lo que las regresa es la torsión de la cinta, no la gravedad. Una horquilla cerca de lo alto de la cinta le avisa al escape cuándo soltar un diente. Acercar las bolas al centro lo hace más rápido.")
BENEFIT = ("A beat of several seconds that can be watched and touched, and that needs almost no strength.",
           "Un latido de varios segundos que se puede mirar y tocar, y que casi no necesita fuerza.")
TAGS = ["torsion-pendulum", "anniversary-clock", "four-hundred-day", "suspension-spring", "clock"]
MODES = """
ball_pendulum | Pendulum | Péndulo | #d0a94a | A hub with its arms and balls | Un centro con sus brazos y sus bolas
ribbon | Ribbon | Cinta | #8fa7c4 | The thin strip that twists, with a block at each end | La tira delgada que se tuerce, con un bloque en cada extremo
ribbon_fork | Fork | Horquilla | #5f7698 | It clips on the ribbon and holds the pin of the pallets between its tines | Se prende de la cinta y lleva el perno de las paletas entre sus puntas
ribbon_hanger | Hanger | Colgante | #b98a3a | It holds the top block, and turns on its screw to set the beat | Sostiene el bloque de arriba, y gira en su tornillo para ajustar el latido
"""
PARAMS = """
#balls | Balls | Bolas
balls | 4# | 3..6/1 | Balls | Bolas | How many | Cuántas
ball_dia | 22 | 6..60/0.5 | Ball | Bola | Diameter of each | Diámetro de cada una
swing_dia | 58 | 20..200/1 | Circle of the balls | Círculo de las bolas | Through the middle of all of them: smaller is quicker | Por el centro de todas: más chico es más rápido
#ribbon | Ribbon | Cinta
strip_long | 120 | 30..300/1 | Ribbon length | Largo de la cinta | Between its two blocks | Entre sus dos bloques
strip_wide | 3 | 1..12/0.1 | Ribbon width | Ancho de la cinta | Real ones measure less than a millimetre | Las de verdad miden menos de un milímetro
strip | 0.6 | 0.2..2/0.1 | Ribbon thickness | Espesor de la cinta | Half as thick is eight times softer | Con la mitad de espesor es ocho veces más suave
#fork | Fork | Horquilla
pin_dia | 1.6 | 0.6..5/0.1 | Pin | Perno | Of the pallets, and those that hold the blocks | De las paletas, y los que sujetan los bloques
tine | 14 | 5..40/0.5 | Tines | Puntas | How far they reach from the ribbon | Cuánto salen de la cinta
play | 0.2 | 0.1..0.6/0.05 | Play | Juego | Round pins and blocks | Alrededor de pernos y bloques
"""
RULES = """
0.5 * swing_dia * balls >= 0.62 * balls * ball_dia + 0.5 * balls * strip_wide + 4 ;; The balls touch the hub: use a wider circle or smaller balls ;; Las bolas tocan el centro: usa un círculo mayor o bolas más chicas
3.14 * swing_dia >= 1.15 * balls * ball_dia ;; The balls touch one another ;; Las bolas se tocan entre sí
strip_wide >= 2.5 * strip ;; A ribbon must be much wider than it is thick ;; Una cinta debe ser mucho más ancha que gruesa
strip_long >= 5 * strip_wide + 10 * pin_dia ;; The ribbon is too short for its fork ;; La cinta es muy corta para su horquilla
"""
PRESETS = """
glass-dome | ball_pendulum | Under a glass dome | Bajo una cúpula de vidrio | ball_dia=30, swing_dia=76, strip_long=180
"""
IFACES = """
upper_block | Upper block | Bloque de arriba | hinge | pin_dia, strip_wide
fork_tines | Fork tines | Puntas de la horquilla | socket | pin_dia, play | pin-pallet-escapement, escapement-pallets
hanger_screw | Hanger screw | Tornillo del colgante | bolt_pattern | pin_dia | movement-plates
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, every part hanging where it works on the z axis, z up: the middle of the balls lies on z = 0. The ribbon's flat side faces ±y, and the fork reaches along +x.",
         "milímetros, cada pieza colgada donde trabaja sobre el eje z, z hacia arriba: el centro de las bolas queda en z = 0. La cara plana de la cinta mira hacia ±y, y la horquilla sale por +x.")
FIT = ("""
**Hanging it.** The ribbon's lower block drops into the slot on top of the hub and a pin goes through both. The upper block hangs from a pin in the hanger. The fork slides onto the ribbon from the side, a little under the upper block, and a screw closes it.

**Setting it.** Turn the hanger until the ticks on both sides come after the same turn of the balls. Raising the fork gives the pallets a longer swing.

**The time it takes.** Slower with heavy balls far from the axis, quicker with a short, thick ribbon. The thickness counts by its cube, so a ribbon is thinned by a hair to regulate the clock.

**Heat.** A steel ribbon grows softer when it warms and the clock loses. That is why later ones use an alloy whose stiffness hardly changes.
""", """
**Cómo se cuelga.** El bloque de abajo de la cinta entra en la ranura de arriba del centro y un perno atraviesa los dos. El bloque de arriba cuelga de un perno en el colgante. La horquilla entra en la cinta de lado, un poco debajo del bloque de arriba, y un tornillo la cierra.

**Cómo se ajusta.** Gira el colgante hasta que el tic de cada lado llegue después de la misma vuelta de las bolas. Subir la horquilla da más recorrido a las paletas.

**Cuánto tarda.** Más despacio con bolas pesadas y lejos del eje, más rápido con una cinta corta y gruesa. El espesor cuenta por su cubo, así que la cinta se adelgaza un pelo para regular el reloj.

**El calor.** Una cinta de acero se ablanda cuando se calienta y el reloj se atrasa. Por eso las más nuevas son de una aleación cuya rigidez casi no cambia.
""")
CODE = '''
HUB = 0.24 * ball_dia + strip_wide + 2.0               # of the hub, radius
BLOCK = (strip_wide + 2.0 * pin_dia, strip + 2.0 * max(1.0, pin_dia), 3.2 * pin_dia + 2.0)      # wide, thick, high
STEM = BLOCK[1] / 2.0 + 0.6 * pin_dia + 1.5            # the column over the hub, radius
FOOT = 0.42 * ball_dia + 2.0                           # underside of the lower block
LOW = FOOT + BLOCK[2]                                  # where the ribbon begins
HIGH = LOW + strip_long
FORK = HIGH - 0.16 * strip_long - 2.0 * pin_dia        # height of the fork


def across(x, z, diameter, long, y=0.0):
    """A pin or a hole along y."""
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(long).translate((x, y + long / 2.0, z))


def ball_pendulum():
    r = ball_dia / 2.0
    flat_, steps = 0.12 * r, 14
    a0 = math.acos(math.sqrt(1.0 - 0.0144))
    lat = [-math.pi / 2.0 + a0 + (math.pi - 2.0 * a0) * k / steps for k in range(steps + 1)]
    ball = turned([(0.0, r * math.sin(lat[0]))] + [(r * math.cos(a), r * math.sin(a)) for a in lat] + [(0.0, r * math.sin(lat[-1]))])
    body = disc(2.0 * HUB, 0.5 * ball_dia, -0.25 * ball_dia)
    for k in range(balls):
        a = 360.0 * k / balls + 180.0 / balls
        x, y = swing_dia / 2.0 * math.cos(math.radians(a)), swing_dia / 2.0 * math.sin(math.radians(a))
        rod = cq.Workplane("YZ").circle(0.11 * ball_dia).extrude(swing_dia / 2.0 - 0.6 * r - 0.3 * HUB).translate((0.3 * HUB, 0, 0)).rotate((0, 0, 0), (0, 0, 1), a)
        body = body.union(rod).union(ball.translate((x, y, 0)))
    wide = BLOCK[0] + 2.0 * play
    column = cq.Workplane("XY").box(wide + 3.0, 2.0 * STEM, LOW, centered=(True, True, False)).intersect(disc(2.0 * max(HUB, 0.62 * wide + 1.5), LOW))
    slot = cq.Workplane("XY").box(wide, BLOCK[1] + 2.0 * play, BLOCK[2] + 1.0, centered=(True, True, False)).translate((0, 0, FOOT - play))
    return body.union(column).cut(slot).cut(across(0.0, FOOT + BLOCK[2] / 2.0, pin_dia, 6.0 * STEM))


def block(z):
    body = cq.Workplane("XY").box(BLOCK[0], BLOCK[1], BLOCK[2], centered=(True, True, False)).translate((0, 0, z))
    return body.cut(across(0.0, z + BLOCK[2] / 2.0, pin_dia + 0.2, 2.0 * BLOCK[1]))


def ribbon():
    strip_ = cq.Workplane("XY").box(strip_wide, strip, strip_long + 2.0, centered=(True, True, False)).translate((0, 0, LOW - 1.0))
    return strip_.union(block(FOOT)).union(block(HIGH))


def ribbon_fork():
    """It goes on from the -x side; the screw that closes it stands beside the ribbon."""
    thick = strip + 2.0 * max(1.4, pin_dia)
    back, front = strip_wide / 2.0 + 2.8 * pin_dia, strip_wide / 2.0 + 2.0
    high = 2.4 * pin_dia + 1.0
    body = cq.Workplane("XY").box(back + front, thick, high, centered=(False, True, True)).translate((-back, 0, FORK))
    body = body.cut(cq.Workplane("XY").box(back + strip_wide / 2.0 + 0.1, strip + 0.1, high + 2.0, centered=(False, True, True)).translate((-back, 0, FORK)))
    gap, wide = pin_dia + 2.0 * play, max(1.0, 0.8 * pin_dia)
    root = cq.Workplane("XY").box(wide + 1.0, gap + 2.0 * wide, wide, centered=(False, True, True)).translate((front - 1.0, 0, FORK))
    body = body.union(root)
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("XY").box(tine - front + 1.0, wide, wide, centered=(False, True, True)).translate((front - 1.0, s * (gap + wide) / 2.0, FORK)))
    return body.cut(across(-strip_wide / 2.0 - 1.4 * pin_dia, FORK, pin_dia, 3.0 * thick))


def ribbon_hanger():
    wide, thick = BLOCK[0] + 2.0, BLOCK[1] + 2.0 * play
    cheek = max(1.6, pin_dia)
    top = HIGH + BLOCK[2] + 1.0
    body = cq.Workplane("XY").box(wide, thick + 2.0 * cheek, BLOCK[2] + 1.0 + 2.0 * cheek, centered=(True, True, False)).translate((0, 0, HIGH))
    body = body.cut(cq.Workplane("XY").box(wide + 2.0, thick, BLOCK[2] + 2.0, centered=(True, True, False)).translate((0, 0, HIGH - 1.0)))
    body = body.cut(across(0.0, HIGH + BLOCK[2] / 2.0, pin_dia, 4.0 * thick + 4.0 * cheek))
    reach = thick / 2.0 + cheek + 2.6 * pin_dia + 2.0  # the ear at the back, with the screw on which it turns
    ear = cq.Workplane("XY").box(2.6 * pin_dia + 2.0, reach, cheek, centered=(True, False, False)).translate((0, 0, top + cheek))
    ear = ear.union(disc(2.6 * pin_dia + 2.0, cheek, top + cheek, 0.0, reach))
    return body.union(ear).cut(disc(1.25 * pin_dia, 4.0 * cheek, top, 0.0, reach))
'''
NOTIME = False
