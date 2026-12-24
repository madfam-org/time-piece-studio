NAME = ("Big Date", "Fecha grande")
DESC = ("A date in two large figures, each on a disc of its own. One wheel with thirty-one places turns a step a day. Thirty fingers on it move the units; four move the tens, on the 9th, the 19th, the 29th and the 31st. From the 31st to the 1st the units stay where they are.",
        "La fecha en dos números grandes, cada uno en su propio disco. Una rueda de treinta y un lugares avanza un paso por día. Treinta dedos mueven las unidades; cuatro mueven las decenas, el 9, el 19, el 29 y el 31. Del 31 al 1 las unidades se quedan donde están.")
BENEFIT = ("A date twice the usual size can be read without glasses, and the wheel shows how a calendar can be counted with nothing but fingers and gaps.",
           "Una fecha del doble de tamaño se lee sin lentes, y la rueda enseña cómo se cuenta un calendario con puros dedos y huecos.")
TAGS = ["big-date", "calendar", "star-wheel", "jumper", "program-wheel", "watch", "clock"]
MODES = """
program_wheel | Program wheel | Rueda de programa | #c9a24a | Thirty fingers for the units, thirty-one points for the day, four fingers for the tens | Treinta dedos para las unidades, treinta y una puntas para el día, cuatro dedos para las decenas
units_disc | Units disc | Disco de unidades | #e9e4d6 | Ten points underneath, 0 to 9 on top | Diez puntas abajo, del 0 al 9 arriba
tens_disc | Tens disc | Disco de decenas | #e2dcc9 | Eight points underneath, a blank, 1, 2 and 3 twice over | Ocho puntas abajo; un blanco, 1, 2 y 3, dos veces
units_jumper | Units jumper | Muelle de unidades | #9aa7b5 | Holds the units disc | Sujeta el disco de unidades
tens_jumper | Tens jumper | Muelle de decenas | #8d9aa8 | Holds the tens disc | Sujeta el disco de decenas
program_jumper | Program jumper | Muelle de la rueda | #808d9b | Holds the wheel from one midnight to the next | Sujeta la rueda de una medianoche a la otra
day_finger | Day finger | Dedo del día | #b98f3e | Turns once in twenty-four hours | Da una vuelta cada veinticuatro horas
date_window | Window plate | Placa de la ventana | #dcdfe4 | One window for both figures | Una sola ventana para los dos números
"""
PARAMS = """
#figures | Figures | Números
disc_dia | 62 | 30..180/1 | Discs | Discos | Diameter of the two discs | Diámetro de los dos discos
figure_size | 13 | 5..46/0.5 | Figures | Números | Height of the figures | Altura de los números
relief | 0.8 | 0.3..2/0.1 | Relief | Relieve | Of the figures | De los números
gap | 0.6 | 0.3..2/0.1 | Gap | Holgura | Between moving parts | Entre piezas que se mueven
#works | Works | Mecanismo
program_dia | 80 | 36..240/1 | Program wheel | Rueda de programa | Over its fingers | Sobre sus dedos
day_reach | 18 | 8..70/0.5 | Day finger | Dedo del día | From its axis to its end | De su eje a su punta
thickness | 2.5 | 1.2..6/0.1 | Thickness | Espesor | Of each layer | De cada capa
bore | 5 | 1.5..14/0.5 | Bores | Orificios | Every wheel turns on a post | Cada rueda gira sobre un poste
blade | 1.2 | 0.6..3/0.1 | Blades | Hojas | Thickness of the springs | Grueso de los muelles
screw_dia | 3 | 1.5..6/0.5 | Screws | Tornillos | Of springs and plate | De los muelles y de la placa
"""
RULES = """
disc_dia / 2 >= 1.35 * figure_size + bore / 2 + 1 ;; The figures do not fit on the discs ;; Los números no caben en los discos
3.14 * disc_dia >= 14.5 * figure_size ;; The figures would run into each other ;; Los números se encimarían
disc_dia + gap <= 1.05 * program_dia ;; The discs stand too far apart for this program wheel ;; Los discos quedan muy separados para esta rueda
disc_dia + gap >= 0.55 * program_dia ;; The discs are too small: the two stars would touch the same finger ;; Los discos son muy chicos: las dos estrellas tocarían el mismo dedo
program_dia >= 11 * bore ;; The stars are too small for this bore ;; Las estrellas son muy chicas para este orificio
program_dia >= 26 * blade ;; The springs are too stout for these stars ;; Los muelles son muy gruesos para estas estrellas
day_reach >= 0.16 * program_dia ;; The day finger is too short to move the wheel a whole step ;; El dedo del día es muy corto para mover la rueda un paso completo
day_reach <= 0.42 * program_dia ;; The day finger is too long for this wheel ;; El dedo del día es muy largo para esta rueda
day_reach >= bore + 4 ;; The day finger is too short for its hub ;; El dedo del día es muy corto para su cubo
thickness >= 2 * gap ;; The layers are too thin for this gap ;; Las capas son muy delgadas para esta holgura
"""
PRESETS = """
large | program_wheel | For the wall | De pared | disc_dia=150, figure_size=32, program_dia=190, day_reach=44, thickness=4, bore=10, blade=2, screw_dia=5, relief=1.4, gap=0.8
"""
IFACES = """
program_places | Thirty-one places | Treinta y un lugares | spline | program_dia
disc_bores | Disc bores | Orificios de los discos | hinge | bore
finger_bore | Day finger bore | Orificio del dedo del día | socket | bore
window_screws | Window screws | Tornillos de la ventana | bolt_pattern | disc_dia, screw_dia
"""
PARTS = "clock_wheels clock_jumps clock_marks"
FRAME = ("millimetres, +z toward the viewer, every part where it works, on the first of the month: the middle of the window over the origin, the units disc to the right of it and the tens disc to the left, the program wheel below both. The lowest layer lies on z = 0.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja, en el día primero: el centro de la ventana sobre el origen, el disco de unidades a su derecha y el de decenas a su izquierda, la rueda de programa abajo de los dos. La capa más baja descansa en z = 0.")
FIT = ("""
The eight parts share one frame and are drawn on the 1st, so they go together as they come.

**Three layers on one wheel.** The lowest has thirty fingers and one gap, and meets the ten points of the units disc. The middle one has thirty-one points; the day finger moves it and its spring holds it. The top one has four fingers, for the tens.

**Why it cannot slip.** The fingers stand on either side of a point at rest. Each one leaves the point just past the crest of the spring's nose, and the spring finishes the step. Where a finger is missing, the next one passes over the points without touching them.

**The first nine days** show one figure: the tens disc has a blank there.

**Setting it.** Turn the program wheel by hand, a day at a time, in the direction it runs. The two discs follow by themselves. If one is out of step, lift its spring and turn it alone.

Short months are the owner's work, as in any simple calendar: at the end of a month of thirty days the wheel needs one more push.
""", """
Las ocho piezas comparten un marco y están dibujadas en el día 1, así que van juntas tal como salen.

**Tres capas en una rueda.** La de abajo tiene treinta dedos y un hueco, y encuentra las diez puntas del disco de unidades. La de en medio tiene treinta y una puntas; el dedo del día la mueve y su muelle la sujeta. La de arriba tiene cuatro dedos, para las decenas.

**Por qué no se salta.** Los dedos quedan a los dos lados de una punta en reposo. Cada uno suelta la punta apenas pasada la cresta de la nariz del muelle, y el muelle termina el paso. Donde falta un dedo, el siguiente pasa por encima de las puntas sin tocarlas.

**Los primeros nueve días** muestran un solo número: el disco de decenas tiene ahí un blanco.

**Cómo ponerla.** Gira la rueda de programa con la mano, un día a la vez, hacia donde camina. Los dos discos la siguen solos. Si uno perdió el paso, levanta su muelle y gíralo aparte.

Los meses cortos son tarea del dueño, como en cualquier calendario sencillo: al final de un mes de treinta días la rueda necesita un empujón más.
""")
CODE = '''
R = program_dia / 2.0
PITCH = 2.0 * math.pi / 31.0
UNITS, TENS = R * 10.0 / 31.0, R * 8.0 / 31.0          # the stars, point to axis
MEET = 0.74                                            # of a star's step: where a finger meets it and leaves it
WIDE = 0.26 * R * PITCH                                # width of a finger
LAYER = thickness - gap / 2.0                          # what a star keeps of its layer
UP = 3.0 * thickness + gap                             # lower face of the two discs
TOP = UP + thickness + relief + gap                    # lower face of the window plate
APART = (disc_dia + gap) / 2.0                         # from the middle to each disc's axis
FIGURE = disc_dia / 2.0 - 0.52 * figure_size           # the circle of the figures


def away(points, tip):
    """Distance from the program wheel's axis to a star's."""
    a = MEET * 2.0 * math.pi / points
    return tip * math.cos(a) + math.sqrt(R * R - (tip * math.sin(a)) ** 2)


UNITS_AWAY, TENS_AWAY = away(10, UNITS), away(8, TENS)
PX = (TENS_AWAY ** 2 - UNITS_AWAY ** 2) / (4.0 * APART)                    # the program wheel's axis
PY = -math.sqrt(UNITS_AWAY ** 2 - (PX - APART) ** 2)
UNITS_SIDE = math.degrees(math.atan2(-PY, APART - PX))                     # the stars, seen from the program wheel
TENS_SIDE = math.degrees(math.atan2(-PY, -APART - PX))
STEP = 360.0 / 31.0


def spot(radius, degrees, about=(0.0, 0.0)):
    a = math.radians(degrees)
    return (about[0] + radius * math.cos(a), about[1] + radius * math.sin(a))


def fingers(days, side, points, tip, z):
    """A finger for each of `days`: it stands half a step before the star's side the evening of that day."""
    low = away(points, tip) - tip - gap - 0.6                               # the body stays clear of the star
    body = disc(2.0 * low, thickness, z)
    for day in days:
        a = side + (day - 0.5) * STEP
        body = body.union(capsule(spot(low - WIDE, a), spot(R - WIDE / 2.0, a), WIDE, thickness, z))
    return body


DAY_ROOT = R - 0.5 * R * PITCH
DAY_GAP = -90.0 + 180.0 / 31.0


def program_wheel():
    """It turns clockwise, a step a day."""
    day = flat(star_points(31, R, DAY_ROOT), thickness, thickness).rotate((0, 0, 0), (0, 0, 1), DAY_GAP)
    body = fingers(range(1, 31), UNITS_SIDE, 10, UNITS, 0.0).union(day).union(fingers((9, 19, 29, 31), TENS_SIDE, 8, TENS, 2.0 * thickness))
    return drill(body, bore).translate((PX, PY, 0))


def figure_ring(texts, side, z):
    """Figures round a disc, each one upright when it comes to `side`: 1 to the right, -1 to the left."""
    out = None
    for k, text in enumerate(texts):
        if text:
            word = cq.Workplane("XY").text(text, figure_size, relief + 0.2, font=DIAL_FONT, combine=False)
            word = word.translate((side * FIGURE, 0, z)).rotate((0, 0, 0), (0, 0, 1), -360.0 * k / len(texts))
            out = word if out is None else out.add(word)
    return out


def star_disc(points, tip, z, side):
    root = tip * (1.0 - 1.9 / points)
    star = flat(star_points(points, tip, root), LAYER, z).rotate((0, 0, 0), (0, 0, 1), side + 180.0)
    body = star.union(disc(1.5 * root, UP - z, z)).union(disc(disc_dia, thickness, UP))
    return body


def units_disc():
    body = star_disc(10, UNITS, 0.0, UNITS_SIDE)
    body = body.union(figure_ring([str((k + 1) % 10) for k in range(10)], -1.0, UP + thickness - 0.2))
    return drill(body, bore).translate((APART, 0, 0))


def tens_disc():
    body = star_disc(8, TENS, 2.0 * thickness + gap / 2.0, TENS_SIDE)
    body = body.union(figure_ring(["", "1", "2", "3"] * 2, 1.0, UP + thickness - 0.2))
    return drill(body, bore).translate((-APART, 0, 0))


def star_spring(points, tip, about, side, gaps, lean, z):
    """The spring of a star: its nose lies `gaps` and a half from the side that looks at the program wheel."""
    root = tip * (1.0 - 1.9 / points)
    nose = 0.62 * nose_for(points, tip, root)
    at = side + 180.0 + (gaps + 0.5) * 360.0 / points
    out = tip + 0.7 * nose + blade
    return jumper(spot(nose_place(points, tip, root, nose), at, about), spot(out, at, about), spot(out + 1.2 * screw_dia, at + lean, about), nose, blade, LAYER, screw_dia, z)


def units_jumper():
    return star_spring(10, UNITS, (APART, 0.0), UNITS_SIDE, 3, 62.0, 0.0)


def tens_jumper():
    return star_spring(8, TENS, (-APART, 0.0), TENS_SIDE, -4, -66.0, 2.0 * thickness + gap / 2.0)


DAY_NOSE = nose_for(31, R, DAY_ROOT)
THIN = thickness - gap                                 # the day's layer, between two rows of fingers


def program_jumper():
    at = DAY_GAP - 8.5 * STEP
    out = R + 0.7 * DAY_NOSE + blade
    where = (PX, PY)
    return jumper(spot(nose_place(31, R, DAY_ROOT, DAY_NOSE), at, where), spot(out, at, where), spot(out + 0.8 * screw_dia, at + 34.0, where), DAY_NOSE, blade, THIN, screw_dia, thickness + gap / 2.0)


def day_finger():
    """Drawn at noon, pointing away from the wheel. It turns anticlockwise."""
    body = finger(bore, 1.7 * bore + 1.0, day_reach, max(0.3 * R * PITCH, 0.8), THIN, thickness + gap / 2.0).rotate((0, 0, 0), (0, 0, 1), -90.0)
    return body.translate((PX, PY - finger_axis(31, R, day_reach, 0.66), 0))


def date_window():
    wide, tall = 1.5 * figure_size, 1.18 * figure_size
    end = APART + disc_dia / 2.0 + 1.6 * screw_dia
    plate = capsule((-end, 0), (end, 0), tall + 0.5 * figure_size, thickness, TOP)
    plate = plate.cut(cq.Workplane("XY").rect(wide, tall).extrude(thickness + 2.0).translate((0, 0, TOP - 1.0)))
    return drill(drill(plate, screw_dia, end, 0.0), screw_dia, -end, 0.0)
'''
NOTIME = False
