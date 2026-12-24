NAME = ("Sky Dial", "Carátula del cielo")
DESC = ("The night sky as a clock shows it. A disc with the brightest stars turns once in a sidereal day behind a plate whose opening is the horizon of a chosen latitude, so what stands in the opening stands in the sky. A second dial tells the tide: its hand goes round in twelve hours and twenty-five minutes.",
        "El cielo de noche como lo muestra un reloj. Un disco con las estrellas más brillantes da una vuelta por día sidéreo detrás de una placa cuya abertura es el horizonte de la latitud elegida: lo que se ve en la abertura está en el cielo. Otra carátula dice la marea: su manecilla da una vuelta en doce horas y veinticinco minutos.")
BENEFIT = ("Raised stars and an open horizon let a class, or a blind reader, follow the sky of their own town with a finger.",
           "Las estrellas en relieve y el horizonte abierto dejan que un grupo de alumnos, o una persona ciega, siga con el dedo el cielo de su propio pueblo.")
TAGS = ["planisphere", "star-map", "sidereal", "tide", "astronomy", "clock", "watch"]
MODES = """
star_disc | Star disc | Disco de estrellas | #1f2f4f | The brightest stars, larger for brighter, and the months round the rim | Las estrellas más brillantes, más grandes las que más brillan, y los meses en la orilla
horizon_plate | Horizon plate | Placa del horizonte | #d9c79a | An opening shaped by the latitude, and the hours round it | Una abertura con la forma que da la latitud, y las horas alrededor
tide_dial | Tide dial | Carátula de mareas | #6f93a8 | High water at the top, low water at the bottom, the hours between | Pleamar arriba, bajamar abajo, y las horas entre las dos
"""
PARAMS = """
#sky | Sky | Cielo
latitude | 20° | -65..65/1 | Latitude | Latitud | North is positive: Mexico City 19, Madrid 40, Buenos Aires -35 | Norte es positivo: Ciudad de México 19, Madrid 40, Buenos Aires -35
faintest | 2.5 | 0.5..3.4/0.1 | Faintest star | Estrella más tenue | A larger number shows more stars | Un número más grande muestra más estrellas
star_size | 2.4 | 0.8..8/0.1 | Star size | Tamaño de estrella | Of the brightest | De la más brillante
#discs | Discs | Discos
dial_dia | 120 | 50..300/1 | Diameter | Diámetro | Of plate and dials | De la placa y las carátulas
rim | 9 | 4..30/0.5 | Rim | Orilla | Width of the ring with months or hours | Ancho del aro con los meses o las horas
thickness | 2 | 1..6/0.1 | Thickness | Espesor | Of every disc | De cada disco
relief | 0.8 | 0.3..2/0.1 | Relief | Relieve | Of stars, marks and figures | De estrellas, marcas y números
bore | 5 | 1.5..14/0.5 | Bore | Orificio | Of star disc and tide dial | Del disco de estrellas y la carátula de mareas
screw_dia | 3 | 1.5..6/0.5 | Screws | Tornillos | Of plate and tide dial | De la placa y la carátula de mareas
"""
RULES = """
dial_dia >= 9 * rim ;; The rim leaves no room for the sky ;; La orilla no deja lugar para el cielo
dial_dia >= 5 * bore + 4 * rim ;; The bore is too large for this dial ;; El orificio es muy grande para esta carátula
star_size <= 0.05 * dial_dia - 0.2 * rim ;; The stars would run into each other ;; Las estrellas se encimarían
star_size >= 1.2 * relief ;; The stars would stand like needles: larger or lower ;; Las estrellas quedarían como agujas: más grandes o más bajas
dial_dia >= 20 * screw_dia ;; The screws are too large for this dial ;; Los tornillos son muy grandes para esta carátula
"""
PRESETS = """
madrid | horizon_plate | Forty degrees north | Cuarenta grados norte | latitude=40
south | star_disc | Thirty-five degrees south | Treinta y cinco grados sur | latitude=-35
"""
IFACES = """
star_arbor | Star arbor | Eje de las estrellas | socket | bore | clock-gears, watch-hands
plate_screws | Plate screws | Tornillos de la placa | bolt_pattern | dial_dia, screw_dia
"""
PARTS = "clock_wheels clock_marks"
FRAME = ("millimetres, +z toward the viewer, the celestial pole at the origin: the star disc lies on z = 0 and the horizon plate over it. South is up on the northern plate and north is up on the southern one, as the sky is seen when facing the higher half of it. The tide dial stands alone, on z = 0.",
         "milímetros, +z hacia quien mira, el polo celeste en el origen: el disco de estrellas descansa en z = 0 y la placa del horizonte encima. En la placa del norte el sur queda arriba, y en la del sur queda arriba el norte: así se ve el cielo de frente a su mitad más alta. La carátula de mareas va aparte, en z = 0.")
FIT = ("""
**Setting it by hand.** The months stand on the rim of the star disc, outside the plate; the hours on the rim of the plate. Turn the disc until today's place among the months meets the hour, and the opening shows the sky of that moment.

**Driving it.** The disc turns once in 23 hours, 56 minutes and 4 seconds, anticlockwise for the north and clockwise for the south. A pair of wheels with 366 and 365 teeth on a day arbor does that to within a second a day; the clock gears family cuts them.

**What the map keeps.** The pole is at the middle and every star at its true distance from it, so shapes far from the pole are stretched sideways. The map ends sixty degrees beyond the celestial equator, and the opening is cut there too. Positions are for the year 2000 and move by less than a hair on this scale in a lifetime.

**The tide dial.** On an open coast high water comes about every twelve hours and twenty-five minutes. The marks divide that time in twelve. A hand set at one high water will be near the truth for a week or two, then needs setting again: the moon is not that regular, and each harbour has a delay of its own. It is no help for a boat.
""", """
**Ponerlo a mano.** Los meses van en la orilla del disco de estrellas, por fuera de la placa; las horas en la orilla de la placa. Gira el disco hasta que el lugar de hoy entre los meses quede frente a la hora, y la abertura muestra el cielo de ese momento.

**Moverlo.** El disco da una vuelta en 23 horas, 56 minutos y 4 segundos, al revés de las manecillas en el norte y como ellas en el sur. Un par de ruedas de 366 y 365 dientes en un eje de un día lo logra con menos de un segundo de error al día; la familia de engranes de reloj las corta.

**Qué conserva el mapa.** El polo está en medio y cada estrella a su distancia verdadera de él, así que las figuras lejos del polo se ven estiradas a los lados. El mapa termina sesenta grados más allá del ecuador celeste, y ahí se corta también la abertura. Las posiciones son del año 2000 y en esta escala se mueven menos de un pelo en toda una vida.

**La carátula de mareas.** En una costa abierta la pleamar llega más o menos cada doce horas y veinticinco minutos. Las marcas parten ese tiempo en doce. Una manecilla puesta en una pleamar anda cerca de la verdad una semana o dos y luego hay que ponerla otra vez: la luna no es tan pareja y cada puerto tiene su propio retraso. No sirve para salir en lancha.
""")
CODE = '''
# Right ascension in hours, declination in degrees, magnitude. Public positions for the year 2000.
STARS = (
    (6.752, -16.72, -1.46), (6.399, -52.70, -0.72), (14.261, 19.18, -0.04), (14.660, -60.83, -0.27), (18.616, 38.78, 0.03),
    (5.278, 46.00, 0.08), (5.242, -8.20, 0.12), (7.655, 5.22, 0.38), (1.629, -57.24, 0.46), (5.919, 7.41, 0.50),
    (14.064, -60.37, 0.61), (19.846, 8.87, 0.77), (12.443, -63.10, 0.77), (4.599, 16.51, 0.85), (16.490, -26.43, 0.96),
    (13.420, -11.16, 0.98), (7.755, 28.03, 1.14), (22.961, -29.62, 1.16), (12.795, -59.69, 1.25), (20.690, 45.28, 1.25),
    (10.140, 11.97, 1.35), (6.977, -28.97, 1.50), (7.577, 31.89, 1.58), (12.519, -57.11, 1.63), (17.560, -37.10, 1.63),
    (5.419, 6.35, 1.64), (5.438, 28.61, 1.65), (9.220, -69.72, 1.68), (5.604, -1.20, 1.69), (22.137, -46.96, 1.74),
    (5.679, -1.94, 1.77), (12.900, 55.96, 1.77), (3.405, 49.86, 1.79), (11.062, 61.75, 1.79), (8.159, -47.34, 1.78),
    (7.140, -26.39, 1.84), (18.403, -34.38, 1.85), (8.375, -59.51, 1.86), (13.792, 49.31, 1.86), (17.622, -43.00, 1.87),
    (5.992, 44.95, 1.90), (16.811, -69.03, 1.92), (6.629, 16.40, 1.93), (8.745, -54.71, 1.96), (20.427, -56.74, 1.94),
    (6.378, -17.96, 1.98), (2.530, 89.26, 1.98), (9.460, -8.66, 1.98), (2.120, 23.46, 2.00), (10.333, 19.84, 2.01),
    (0.727, -17.99, 2.02), (18.921, -26.30, 2.02), (14.111, -36.37, 2.06), (0.140, 29.09, 2.06), (1.162, 35.62, 2.06),
    (14.845, 74.16, 2.08), (17.582, 12.56, 2.08), (22.711, -46.88, 2.10), (3.136, 40.96, 2.12), (2.065, 42.33, 2.10),
    (11.818, 14.57, 2.14), (12.692, -48.96, 2.17), (9.285, -59.28, 2.21), (15.578, 26.71, 2.23), (0.675, 56.54, 2.24),
    (5.533, -0.30, 2.23), (20.370, 40.26, 2.20), (17.943, 51.49, 2.23), (0.153, 59.15, 2.27), (13.399, 54.93, 2.27),
    (16.836, -34.29, 2.29), (14.699, -47.39, 2.30), (16.006, -22.62, 2.32), (11.031, 56.38, 2.37), (21.736, 9.88, 2.39),
    (23.063, 28.08, 2.42), (0.945, 60.72, 2.47), (23.079, 15.21, 2.49), (3.038, 4.09, 2.53), (11.235, 20.52, 2.56),
    (11.897, 53.69, 2.44), (5.796, -9.67, 2.09), (1.430, 60.24, 2.68), (12.257, 57.03, 3.32), (13.911, 18.40, 2.68),
    (19.771, 10.61, 2.72), (19.512, 27.96, 3.05), (20.770, 33.97, 2.46), (15.737, 6.43, 2.65), (3.791, 24.11, 2.87),
    (12.253, -58.75, 2.80), (18.350, -29.83, 2.70), (0.220, 15.18, 2.83), (22.097, -0.32, 2.96), (21.526, -5.57, 2.91),
    (21.784, -16.13, 2.87), (1.911, 20.81, 2.64), (5.545, -17.82, 2.58), (4.950, 33.17, 2.69), (18.097, -30.42, 2.99))
EDGE = 60.0                                            # degrees beyond the celestial equator where the map ends
RING = dial_dia / 2.0 - rim                            # radius of the horizon plate; the months stand out beyond it
SKY = RING - rim                                       # radius of the map
SIDE = 1.0 if latitude >= 0 else -1.0                  # which pole is in the middle
FACE = thickness + relief + 0.4                        # lower face of the horizon plate


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def away(declination):
    """How far from the middle a star of this declination stands."""
    return SKY * (90.0 - SIDE * declination) / (90.0 + EDGE)


def star_disc():
    """Drawn with right ascension 0 at the top. Seen from inside, the sky's hours run clockwise round the north pole."""
    body = disc(dial_dia, thickness)
    placed, sky = [], None
    for hours, declination, light in STARS:
        r = away(declination)
        size = max(0.38, 1.0 - 0.17 * max(0.0, light)) * star_size
        x, y = spot(r, 90.0 - SIDE * 15.0 * hours)
        free = all(math.hypot(x - a, y - b) > 0.5 * (size + c) + 0.3 for a, b, c in placed)
        if light <= faintest and bore / 2.0 + size < r < SKY - 0.6 * size and free:
            star = disc(size, relief + 0.2, thickness - 0.2, x, y)
            sky = star if sky is None else sky.add(star)
            placed.append((x, y, size))
    outer = dial_dia / 2.0
    for k, days in enumerate((0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334)):
        hours = 6.66 + 24.0 * days / 365.2422                        # what is highest at midnight on the first of the month
        a = 90.0 - SIDE * 15.0 * hours
        sky = sky.add(capsule(spot(outer - 0.85 * rim, a), spot(outer - 1.2, a), 1.0, relief + 0.2, thickness - 0.2))
        sky = sky.add(dial_figures([str(k + 1)], outer - 0.5 * rim, 0.62 * rim, relief + 0.2, thickness - 0.2, start=90.0 - a + SIDE * 15.0, upright=False))
    return drill(body.union(sky), bore)


def horizon():
    """The opening: every point of the horizon, as far from the pole as the map goes."""
    out = []
    place = math.radians(abs(latitude))
    for k in range(120):
        way = 2.0 * math.pi * (k + 0.5) / 120.0                      # from the low side of the pole, round the horizon
        up = math.asin(math.cos(place) * math.cos(way))
        turn_ = math.atan2(-math.sin(way), -math.sin(place) * math.cos(way))
        r = min(SKY * (90.0 - math.degrees(up)) / (90.0 + EDGE), SKY - 0.5)
        out.append((r * math.sin(turn_), r * math.cos(turn_)))
    return out


def horizon_plate():
    """The meridian is upright, with the point overhead above the pole. Midnight stands at the top."""
    body = disc(2.0 * RING, thickness, FACE)
    for degrees in (45.0, 135.0, 270.0):
        body = body.union(capsule(spot(RING - 0.5 * rim, degrees), spot(dial_dia / 2.0 + 2.0 * screw_dia, degrees), 3.2 * screw_dia, thickness, FACE))
    body = body.cut(flat(horizon(), thickness + 2.0, FACE - 1.0))
    marks = None
    for k in range(24):
        a = 90.0 + 15.0 * k * SIDE
        mark = capsule(spot(RING - (0.3 if k % 3 else 0.42) * rim, a), spot(RING - 0.8, a), 0.8, relief + 0.2, FACE + thickness - 0.2)
        marks = mark if marks is None else marks.add(mark)
        if k % 3 == 0:
            marks = marks.add(dial_figures([str(k if k else 24)], RING - 0.7 * rim, 0.42 * rim, relief + 0.2, FACE + thickness - 0.2, start=90.0 - a))
    body = body.union(marks)
    for degrees in (45.0, 135.0, 270.0):
        body = drill(body, screw_dia, *spot(dial_dia / 2.0 + 2.0 * screw_dia, degrees))
    return body


def tide_dial():
    body = disc(dial_dia, thickness)
    ring = dial_dia / 2.0
    body = body.union(dial_marks(12, ring - rim, ring - 1.5, 1.4, relief + 0.2, thickness - 0.2))
    body = body.union(dial_marks(48, ring - 0.45 * rim, ring - 1.5, 0.7, relief + 0.2, thickness - 0.2, 1, 4))
    middle = 0.55 * (ring - rim)
    wave = [(-0.8 * middle + 1.6 * middle * i / 40.0, 0.12 * middle * math.sin(6.0 * math.pi * i / 40.0)) for i in range(41)]
    wide = 0.05 * middle
    for up, scale in ((middle, 1.0), (-middle, 0.6)):
        line = [(x * (0.62 if up < 0 else 0.8), up + y * scale + wide) for x, y in wave] + [(x * (0.62 if up < 0 else 0.8), up + y * scale - wide) for x, y in reversed(wave)]
        body = body.union(flat(line, relief + 0.2, thickness - 0.2))
    for degrees in (45.0, 225.0):
        body = drill(body, screw_dia, *spot(0.6 * ring, degrees))
    return drill(body, bore)
'''
NOTIME = False
