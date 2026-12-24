NAME = ("Perpetual Calendar", "Calendario perpetuo")
DESC = ("A calendar that knows how long each month is, and which February has twenty-nine days. A wheel that turns once in four years has an edge cut in forty-eight steps, one for each month. A lever feels that edge every day; the deeper it falls, the farther its pawl reaches back, and on the last evening of a short month it carries the date wheel over the missing days.",
        "Un calendario que sabe cuánto dura cada mes y qué febrero tiene veintinueve días. Una rueda que da una vuelta en cuatro años tiene el canto cortado en cuarenta y ocho escalones, uno por mes. Una palanca toca ese canto cada día; mientras más cae, más atrás alcanza su trinquete, y la última tarde de un mes corto lleva la rueda de la fecha por encima de los días que faltan.")
BENEFIT = ("Four years of the calendar are cut into the edge of one wheel. A class can turn it by hand and find its leap year.",
           "Cuatro años del calendario están cortados en el canto de una rueda. Un grupo puede girarla a mano y encontrar su año bisiesto.")
TAGS = ["perpetual-calendar", "annual-calendar", "leap-year", "cam", "grand-lever", "star-wheel", "watch"]
MODES = """
date_star | Date wheel | Rueda de la fecha | #c9a24a | Thirty-one points, the snail the pawl works on, and the finger that moves the months | Treinta y una puntas, el caracol donde trabaja el trinquete y el dedo que mueve los meses
month_wheel | Four-year wheel | Rueda de cuatro años | #8fa7c4 | Forty-eight months: the depth of each step is the days it lacks | Cuarenta y ocho meses: lo hondo de cada escalón son los días que le faltan
annual_wheel | Annual wheel | Rueda anual | #a9b7c6 | The simpler sort: every February counts as thirty days, to be corrected once a year | La versión sencilla: todo febrero cuenta como de treinta días y se corrige una vez al año
grand_lever | Lever | Palanca | #9aa2ab | Its peg feels the month, its tail is driven at night | Su clavija toca el mes y su cola se mueve de noche
month_pawl | Pawl | Trinquete | #c0504d | Slips over the snail going back and pushes its step going forward | Resbala sobre el caracol al volver y empuja su escalón al avanzar
night_wheel | Night wheel | Rueda de la noche | #b98f3e | One turn a day: a cam for the lever, then a finger for the date | Una vuelta por día: una leva para la palanca y luego un dedo para la fecha
date_jumper | Date jumper | Muelle de la fecha | #97a3b0 | Holds the date wheel | Sujeta la rueda de la fecha
month_jumper | Month jumper | Muelle de los meses | #8794a3 | Holds the four-year wheel | Sujeta la rueda de cuatro años
"""
PARAMS = """
#size | Size | Tamaño
star_dia | 64 | 48..140/1 | Date wheel | Rueda de la fecha | Over its points; everything else follows in proportion | Sobre sus puntas; todo lo demás sale en proporción
thickness | 2 | 1..5/0.1 | Thickness | Espesor | Of each level | De cada nivel
gap | 0.4 | 0.2..1.5/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
#holes | Holes | Orificios
bore | 4 | 1..12/0.5 | Bores | Orificios | Of wheels and lever | De las ruedas y la palanca
play | 0.2 | 0.1..0.6/0.05 | Running play | Juego | Of the pawl on its pin | Del trinquete en su clavija
blade | 1.1 | 0.6..3/0.1 | Blades | Hojas | Thickness of the springs | Grueso de los muelles
screw_dia | 3 | 1.5..6/0.5 | Screws | Tornillos | Of the springs | De los muelles
"""
RULES = """
bore <= 0.1 * star_dia ;; The bores are too large for these wheels ;; Los orificios son muy grandes para estas ruedas
blade <= 0.028 * star_dia ;; The springs are too thick for these points ;; Los muelles son muy gruesos para estas puntas
play <= 0.005 * star_dia ;; Too much play for parts of this size ;; Demasiado juego para piezas de este tamaño
screw_dia <= 0.08 * star_dia ;; The screws are too large ;; Los tornillos son muy grandes
"""
PRESETS = """
wall | date_star | Large | Grande | star_dia=128, thickness=4, gap=0.8, bore=8, blade=2.2, screw_dia=5, play=0.4
"""
IFACES = """
date_points | Date points | Puntas de la fecha | spline | star_dia | calendar-works
arbors | Arbors | Ejes | hinge | bore
spring_screws | Spring screws | Tornillos de los muelles | bolt_pattern | screw_dia
"""
PARTS = "clock_wheels clock_jumps clock_cams"
FRAME = ("millimetres, +z toward the viewer, every part where it works at noon on the first of a month: the date wheel's axis at the origin and its points on z = 0, the four-year wheel to its right, the night wheel above it. The lever is drawn at the end of its stroke, with the pawl behind the snail's step where it leaves it on the thirty-first.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja al mediodía del día primero: el eje de la rueda de la fecha en el origen y sus puntas en z = 0, la rueda de cuatro años a su derecha y la de la noche arriba. La palanca está dibujada al final de su carrera, con el trinquete atrás del escalón del caracol, donde lo deja el día treinta y uno.")
FIT = ("""
All the parts share one frame. Use the four-year wheel or the annual one, not both.

**An evening at the end of February.** All month the peg has lain in the deepest step, so the lever stands far back. Each evening the night wheel's cam carries it forward and lets it fall again, and the pawl slides over the snail without moving it. On the twenty-eighth the snail's step has come round in front of the pawl. This time the lever takes it along: twenty-nine, thirty, thirty-one. An hour later the night wheel's finger gives its usual step, and it is the first of March. That same step moves the four-year wheel to its next month.

**The steps.** A month of thirty-one days is the full edge; thirty is one step down, twenty-nine two, twenty-eight three. How deep each one is follows from the pawl's reach, and the part computes it. The first month of the four years is January and the leap year is the last.

**Where it ends.** The years 2100, 2200 and 2300 are not leap years, and this wheel does not know it. On the first of March 2100 somebody has to move it on by one day.

The springs that press the lever on the month wheel and the pawl on the snail are not drawn.
""", """
Todas las piezas comparten un marco. Usa la rueda de cuatro años o la anual, no las dos.

**Una tarde al final de febrero.** Todo el mes la clavija ha estado en el escalón más hondo, así que la palanca está muy atrás. Cada tarde la leva de la rueda de la noche la lleva hacia adelante y la deja caer, y el trinquete resbala sobre el caracol sin moverlo. El día veintiocho el escalón del caracol ya quedó delante del trinquete. Esta vez la palanca se lo lleva: veintinueve, treinta, treinta y uno. Una hora después el dedo de la rueda de la noche da su paso de siempre, y es primero de marzo. Ese mismo paso mueve la rueda de cuatro años al mes siguiente.

**Los escalones.** Un mes de treinta y un días es el canto completo; treinta es un escalón abajo, veintinueve dos y veintiocho tres. Lo hondo de cada uno sale del alcance del trinquete, y la pieza lo calcula. El primer mes de los cuatro años es enero y el año bisiesto es el último.

**Dónde termina.** Los años 2100, 2200 y 2300 no son bisiestos, y esta rueda no lo sabe. El primero de marzo de 2100 alguien tendrá que adelantarla un día.

No están dibujados los resortes que aprietan la palanca contra la rueda de los meses y el trinquete contra el caracol.
""")
CODE = '''
U = star_dia / 64.0                           # the drawing was made for a date wheel of 64
PITCH = 360.0 / 31.0
LEVEL = thickness + gap
Z = [0.0, LEVEL, 2.0 * LEVEL, 3.0 * LEVEL]    # date points; months' points; snail and cams; the lever


def spot(radius, degrees, centre=(0.0, 0.0)):
    a = math.radians(degrees)
    return (centre[0] + radius * math.cos(a), centre[1] + radius * math.sin(a))


def swung(point, degrees):
    """A point of the lever when it has turned about its pivot."""
    a = math.radians(degrees)
    x, y = point[0] - PIVOT[0], point[1] - PIVOT[1]
    return (PIVOT[0] + x * math.cos(a) - y * math.sin(a), PIVOT[1] + x * math.sin(a) + y * math.cos(a))


# The date wheel and what turns it.
TIP = 32.0 * U
STEP = 2.0 * math.pi * TIP / 31.0
ROOT = TIP - 0.5 * STEP
NIGHT_REACH = 18.0 * U
NIGHT_ANGLE = 100.0
NIGHT = spot(finger_axis(31, TIP, NIGHT_REACH, 0.7), NIGHT_ANGLE)

# The four-year wheel.
MONTH_TIP = 36.0 * U
MONTH_ROOT = MONTH_TIP - 0.5 * 2.0 * math.pi * MONTH_TIP / 48.0
MONTH_REACH = 40.0 * U
MONTH = (finger_axis(48, MONTH_TIP, MONTH_REACH, 0.7), 0.0)
FULL = 32.0 * U

# The snail, the pawl and the lever.
LOW, HIGH = 13.0 * U, 18.5 * U
NOSE = 2.4 * U
END_ANGLE = 47.5                              # where the snail's step stands on the thirty-first
LAG = math.degrees(math.asin(0.5 * NOSE / (LOW + 0.5 * NOSE)))
PIVOT = (56.0 * U, 72.0 * U)
PAWL = 28.0 * U
PEG = 2.2 * U


def nose_at(steps):
    """The pawl's nose, resting on the snail's low side, `steps` days behind its last place."""
    return spot(LOW + 0.5 * NOSE, END_ANGLE + LAG + steps * PITCH)


def over_step(steps):
    """The nose where it has just cleared the top of the step, `steps` days back, and can fall behind it."""
    return spot(HIGH, END_ANGLE + math.degrees(math.asin(0.5 * NOSE / HIGH)) + (steps + 0.12) * PITCH)


def hinge_start():
    x, y = nose_at(0.0)
    a = math.radians(END_ANGLE + LAG)
    along, out = (math.sin(a), -math.cos(a)), (math.cos(a), math.sin(a))
    return (x + PAWL * (-0.2 * out[0] - 0.98 * along[0]), y + PAWL * (-0.2 * out[1] - 0.98 * along[1]))


HINGE = hinge_start()


def back_for(steps):
    """How far the lever must turn back (degrees, negative) for the nose to pass a step `steps` days behind."""
    goal, low, high = over_step(steps), -30.0, 0.0
    for _ in range(50):
        middle = (low + high) / 2.0
        hx, hy = swung(HINGE, middle)
        if math.hypot(hx - goal[0], hy - goal[1]) > PAWL:
            low = middle
        else:
            high = middle
    return (low + high) / 2.0


BACK = [min(-0.5, back_for(k)) for k in range(4)]          # for months that lack 0, 1, 2 and 3 days


def peg_place():
    """The peg at the end of the stroke, so that it falls square into the wheel, half way down its deepest step."""
    mx, my = MONTH
    far = math.hypot(PIVOT[0] - mx, PIVOT[1] - my)
    toward = math.degrees(math.atan2(PIVOT[1] - my, PIVOT[0] - mx))
    middle = 0.84 * FULL
    deep = spot(middle, toward - math.degrees(math.acos(middle / far)), MONTH)
    low, high = 0.0, 30.0
    for _ in range(50):
        turn_ = (low + high) / 2.0
        x, y = swung(deep, turn_)
        if math.hypot(x - mx, y - my) < FULL + 0.5 * PEG:
            low = turn_
        else:
            high = turn_
    return swung(deep, low - BACK[0])


BEAK = peg_place()
DEPTHS = [math.hypot(swung(BEAK, b)[0] - MONTH[0], swung(BEAK, b)[1] - MONTH[1]) - 0.5 * PEG for b in BACK]


def beak_angle(k):
    x, y = swung(BEAK, BACK[k])
    return math.degrees(math.atan2(y - MONTH[1], x - MONTH[0]))


LOBE = 16.0 * U


def tail_place():
    """The tail's peg against the night wheel's lobe, where the lobe pushes it the way it moves."""
    x, y = NIGHT[0], NIGHT[1] - LOBE
    for _ in range(12):
        dx, dy = x - PIVOT[0], y - PIVOT[1]
        far = math.hypot(dx, dy)
        x, y = NIGHT[0] - dy / far * (LOBE + 0.5 * PEG), NIGHT[1] + dx / far * (LOBE + 0.5 * PEG)
    return (x, y)


TAIL = tail_place()


def lever_at(t):
    """The lever's turn during the day, `t` from noon to noon: forward by eleven at night, back after one."""
    rest = BACK[3] - 0.7
    rise = (t - 5.5 / 24.0) / (5.5 / 24.0)
    fall = (t - 13.2 / 24.0) / (1.6 / 24.0)
    if rise <= 0.0 or fall >= 1.0:
        return rest
    if fall > 0.0:
        return rest * (0.5 - 0.5 * math.cos(math.pi * fall))
    if rise < 1.0:
        return rest * (0.5 + 0.5 * math.cos(math.pi * rise))
    return 0.0


def date_star():
    """Drawn on the first of a month."""
    body = flat(star_points(31, TIP, ROOT), thickness, Z[0]).rotate((0, 0, 0), (0, 0, 1), NIGHT_ANGLE + PITCH / 2.0)
    first = END_ANGLE - PITCH
    snail_ = [spot(HIGH - (HIGH - LOW) * min(1.0, i / 72.0), first - 4.0 * i) for i in range(90)] + [spot(LOW, first)]
    body = body.union(flat(snail_, thickness, Z[2])).union(disc(1.6 * LOW, Z[2] + 0.5 * thickness))
    arm = capsule((0, 0), (MONTH_REACH - 0.6 * U, 0), 1.2 * U, thickness, Z[1]).rotate((0, 0, 0), (0, 0, 1), -PITCH / 2.0)
    return drill(body.union(arm), bore)


def lacking(year, month, leap):
    """How many days a month falls short of thirty-one."""
    if month == 1:
        return (2 if year == 3 else 3) if leap else 1
    return 1 if month in (3, 5, 8, 10) else 0


def edge_of(leap):
    """The four-year wheel: forty-eight steps, January of the first year under the lever's peg."""
    radii = [DEPTHS[lacking(k // 12, k % 12, leap)] for k in range(48)]
    out = []
    for k, radius in enumerate(radii):
        middle = beak_angle(0) + 7.5 * k
        ends = (-3.75, -1.25, 1.25) if radius == radii[(k + 1) % 48] else (-3.75, -1.25, 1.25, 3.75)      # two equal months share a corner
        out += [spot(radius, middle + d) for d in ends]
    body = flat(out, thickness, Z[2]).union(flat(star_points(48, MONTH_TIP, MONTH_ROOT), thickness, Z[1]).rotate((0, 0, 0), (0, 0, 1), 180.0 + 3.75))
    body = body.union(disc(3.0 * bore, Z[2] - Z[1], Z[1]))
    return drill(body, bore).translate((MONTH[0], MONTH[1], 0))


def month_wheel():
    return edge_of(True)


def annual_wheel():
    return edge_of(False)


def grand_lever():
    wide = 4.0 * U
    body = disc(2.2 * wide, thickness, Z[3], *PIVOT)
    for place in (HINGE, BEAK, TAIL):
        body = body.union(capsule(PIVOT, place, wide, thickness, Z[3]))
    body = body.union(disc(1.25 * wide, thickness, Z[3], *HINGE)).union(disc(0.6 * wide, thickness + gap + 0.2, Z[2], *HINGE))
    for place in (BEAK, TAIL):
        body = body.union(disc(PEG, thickness + gap + 0.2, Z[2], *place))
    return drill(body, bore, *PIVOT)


def month_pawl():
    pin = 2.4 * U
    body = disc(2.0 * pin + 0.6 * U, thickness, Z[2], *HINGE).union(capsule(HINGE, nose_at(0.0), 1.7 * U, thickness, Z[2]))
    body = body.union(disc(NOSE, thickness, Z[2], *nose_at(0.0)))
    return drill(body, pin + 2.0 * play, *HINGE)


def night_wheel():
    """Drawn at noon: the finger points away from the date wheel."""
    tail = (TAIL[0] - PIVOT[0], TAIL[1] - PIVOT[1])
    far, start = math.hypot(*tail), math.degrees(math.atan2(tail[1], tail[0]))
    pivot = (PIVOT[0] - NIGHT[0], PIVOT[1] - NIGHT[1])
    edge = cam_edge(cam_track(pivot, far, lambda t: start + lever_at(t), 144, -1), PEG)
    body = flat(edge, thickness, Z[2]).union(disc(bore + 2.4 * U, Z[2] + 0.5 * thickness))
    body = body.union(finger(bore, bore + 2.4 * U, NIGHT_REACH, 1.6 * U, thickness).rotate((0, 0, 0), (0, 0, 1), NIGHT_ANGLE))
    return drill(body, bore).translate((NIGHT[0], NIGHT[1], 0))


def held(points, tip, root, degrees, away, centre, z):
    nose = nose_for(points, tip, root)
    out = tip + 0.7 * nose + blade
    return jumper(spot(nose_place(points, tip, root, nose), degrees, centre), spot(out, degrees, centre), spot(out + 0.6 * screw_dia, degrees + away, centre), nose, blade, thickness, screw_dia, z)


def date_jumper():
    return held(31, TIP, ROOT, NIGHT_ANGLE + 10.0 * PITCH, 40.0, (0.0, 0.0), Z[0])


def month_jumper():
    return held(48, MONTH_TIP, MONTH_ROOT, -90.0 + 45.0, 34.0, MONTH, Z[1])
'''
