NAME = ("Jumping Hours", "Horas saltantes")
DESC = ("The hour as a number in a window that changes all at once. A disc with twelve points carries the hours. The minute hand's own arbor has a finger that moves it one point an hour, and a spring finishes the jump in an instant.",
        "La hora como un número en una ventana, que cambia de golpe. Un disco de doce puntas lleva las horas. El mismo eje del minutero tiene un dedo que lo mueve una punta por hora, y un muelle termina el salto en un instante.")
BENEFIT = ("One figure and one hand are easier to read than two hands, for a child or for anyone who finds a dial hard.",
           "Un número y una manecilla se leen más fácil que dos manecillas, para un niño o para quien batalla con la carátula.")
TAGS = ["jumping-hour", "digital-mechanical", "star-wheel", "jumper", "watch", "clock"]
MODES = """
hour_disc | Hour disc | Disco de horas | #e9e4d6 | Twelve points underneath, the hours on top | Doce puntas abajo, las horas arriba
hour_finger | Hour finger | Dedo de la hora | #b98f3e | On the arbor of the minute hand | En el eje del minutero
hour_jumper | Jumper | Muelle | #9aa7b5 | Holds the disc and finishes the jump | Sujeta el disco y termina el salto
hour_plate | Dial plate | Carátula | #dcdfe4 | The window, and the circle of minutes round the finger's arbor | La ventana, y el círculo de minutos alrededor del eje del dedo
"""
PARAMS = """
#disc | Hour disc | Disco de horas
disc_dia | 84 | 36..180/1 | Diameter | Diámetro | Of the disc | Del disco
figure_size | 12 | 5..40/0.5 | Figures | Números | Height of the hours | Altura de las horas
relief | 0.8 | 0.3..2/0.1 | Relief | Relieve | Of figures and marks | De números y marcas
disc_hours | 12# | 12..24/12 | Hours | Horas | On the disc | En el disco
star_dia | 44 | 18..140/1 | Star | Estrella | Over its points | Sobre sus puntas
#works | Works | Mecanismo
finger_reach | 22 | 10..80/0.5 | Finger | Dedo | From its axis to its end | De su eje a su punta
thickness | 2 | 1..6/0.1 | Thickness | Espesor | Of every flat part | De cada pieza plana
bore | 5 | 1.5..14/0.5 | Disc bore | Orificio del disco | It turns on a post | Gira sobre un poste
arbor_dia | 6 | 1.5..20/0.5 | Finger bore | Orificio del dedo | The arbor of the minute hand | El eje del minutero
blade | 1.2 | 0.6..3/0.1 | Blade | Hoja | Thickness of the spring | Grueso del muelle
screw_dia | 3 | 1.5..6/0.5 | Screw | Tornillo | Of the spring | Del muelle
"""
RULES = """
disc_dia >= star_dia + 6 ;; The disc must stand out over its star ;; El disco debe sobresalir de su estrella
disc_dia / 2 >= 2 * figure_size + bore / 2 + 2 ;; The figures do not fit on the disc ;; Los números no caben en el disco
3.14 * disc_dia >= figure_size * (1.25 * disc_hours + 6) ;; The figures would run into each other ;; Los números se encimarían
finger_reach >= 0.38 * star_dia ;; The finger is too short to move the disc a whole step ;; El dedo es muy corto para mover el disco un paso completo
finger_reach <= 1.2 * star_dia ;; The finger is too long for this star ;; El dedo es muy largo para esta estrella
finger_reach >= arbor_dia + 5 ;; The finger is too short for its hub ;; El dedo es muy corto para su cubo
star_dia >= 4 * bore ;; The star is too small for its bore ;; La estrella es muy chica para su orificio
"""
PRESETS = """
day | hour_disc | 24 hours | 24 horas | disc_hours=24, figure_size=9, disc_dia=130, star_dia=70, finger_reach=30
"""
IFACES = """
hour_points | Hour points | Puntas de las horas | spline | star_dia, disc_hours
finger_bore | Finger bore | Orificio del dedo | socket | arbor_dia | motion-work
disc_bore | Disc bore | Orificio del disco | hinge | bore
"""
PARTS = "clock_wheels clock_jumps clock_marks"
FRAME = ("millimetres, +z toward the viewer, every part where it works: the hour disc's axis at the origin with the hour shown at the top, the minute arbor straight below it. The star lies on z = 0 with its disc over it and the dial plate over both.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja: el eje del disco de horas en el origen, con la hora que se ve arriba, y el eje de los minutos derecho abajo. La estrella descansa en z = 0, con su disco encima y la carátula sobre los dos.")
FIT = ("""
The four parts share one frame, so they go together as they come. The finger is drawn at half past the hour, pointing down; at the hour it points straight up, into the star.

The finger meets a point a few minutes before the hour and pushes it slowly. The figure drifts a little in its window, and just past the crest of the spring's nose it jumps.

All the work of the jump comes from the minute arbor, once an hour. The spring must be stiff enough to hold the disc and no stiffer, or the clock stops at five to.

The minute hand goes on the finger's own arbor, over the plate. The window shows one hour; the next one waits under the plate.
""", """
Las cuatro piezas comparten un marco, así que van juntas tal como salen. El dedo está dibujado a la media hora, apuntando hacia abajo; a la hora en punto apunta derecho hacia arriba, dentro de la estrella.

El dedo encuentra una punta unos minutos antes de la hora y la empuja despacio. El número se corre un poco en su ventana y, apenas pasada la cresta de la nariz del muelle, salta.

Todo el trabajo del salto sale del eje de los minutos, una vez por hora. El muelle debe ser tan duro como haga falta para sujetar el disco y no más, o el reloj se para a las menos cinco.

El minutero va en el mismo eje del dedo, sobre la carátula. La ventana muestra una hora; la siguiente espera debajo.
""")
CODE = '''
TIP = star_dia / 2.0
ROOT = TIP - 0.4 * 2.0 * math.pi * TIP / disc_hours
STEP = 2.0 * math.pi * TIP / disc_hours
NOSE = 0.7 * nose_for(disc_hours, TIP, ROOT)
HOLD = nose_place(disc_hours, TIP, ROOT, NOSE)
AXIS = finger_axis(disc_hours, TIP, finger_reach, 0.55 if disc_hours < 18 else 0.62)
WIDE = max(0.16 * STEP, 0.8)
GAP = 0.4
TOP = 2.0 * thickness + GAP                   # upper face of the hour disc
FACE = TOP + relief + GAP                     # lower face of the dial plate
RING = disc_dia / 2.0 - 0.95 * figure_size    # the circle of the figures


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def hour_disc():
    star = flat(star_points(disc_hours, TIP, ROOT), thickness + GAP + 0.2).rotate((0, 0, 0), (0, 0, 1), -90.0 + 180.0 / disc_hours)
    body = star.union(disc(disc_dia, thickness, thickness + GAP))
    body = body.union(dial_figures([str(k if k else disc_hours) for k in range(disc_hours)], RING, figure_size, relief + 0.2, TOP - 0.2, upright=False))
    return drill(body, bore)


def hour_finger():
    body = finger(arbor_dia, arbor_dia + 5.0, finger_reach, WIDE, thickness).rotate((0, 0, 0), (0, 0, 1), -90.0)
    return body.translate((0, -AXIS, 0))


SIDE = -90.0 + 360.0 / disc_hours * (disc_hours // 4)            # a gap at three o'clock


def hour_jumper():
    out = TIP + 0.7 * NOSE + blade
    return jumper(spot(HOLD, SIDE), spot(out, SIDE), spot(out + 0.6 * screw_dia, SIDE + 50.0), NOSE, blade, thickness, screw_dia)


def hour_plate():
    """A figure of eight: the disc's circle and the circle of the minutes, joined."""
    small = 0.5 * disc_dia + 3.0
    big = max(finger_reach + 6.0, 0.62 * disc_dia)
    body = capsule((0, 0), (0, -AXIS), 2.0 * small, thickness, FACE).union(disc(2.0 * big, thickness, FACE, 0.0, -AXIS))
    marks = dial_marks(60, big - 7.0, big - 3.0, 0.8, relief + 0.2, FACE + thickness - 0.2, 1, 5).add(dial_marks(12, big - 9.0, big - 3.0, 1.6, relief + 0.2, FACE + thickness - 0.2))
    body = body.union(marks.translate((0, -AXIS, 0)))
    wide, tall = 1.5 * figure_size, 1.25 * figure_size
    body = body.union(cq.Workplane("XY").rect(wide + 3.0, tall + 3.0).extrude(thickness).translate((0, RING, FACE)))
    body = body.cut(cq.Workplane("XY").rect(wide, tall).extrude(thickness + 2.0 * relief + 2.0).translate((0, RING, FACE - 1.0)))
    return drill(body, arbor_dia + 1.0, 0.0, -AXIS)
'''
NOTIME = False
