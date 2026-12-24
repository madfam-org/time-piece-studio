NAME = ("Sun Cams", "Levas del sol")
DESC = ("Three cams that turn once a year and tell about the sun. One shows how far a sundial runs ahead of a clock or behind it, up to a quarter of an hour. The other two show when the sun rises and sets at a chosen latitude. One lever reads them all and points at a scale of minutes or of hours.",
        "Tres levas que dan una vuelta al año y cuentan del sol. Una muestra cuánto se adelanta o se atrasa un reloj de sol frente a uno de manecillas: hasta un cuarto de hora. Las otras dos muestran a qué hora sale y se pone el sol en la latitud elegida. Una sola palanca las lee todas y señala una escala de minutos o de horas.")
BENEFIT = ("The shape of the year can be held in the hand: anyone can cut the cams for their own town and see its days grow and shrink.",
           "La forma del año cabe en la mano: cualquiera puede hacer las levas de su pueblo y ver cómo crecen y se acortan sus días.")
TAGS = ["equation-of-time", "sunrise", "sunset", "cam", "astronomy", "sundial", "clock", "watch"]
MODES = """
equation_cam | Equation cam | Leva de la ecuación | #c9a24a | Sun time less clock time, through the year | Hora del sol menos hora del reloj, a lo largo del año
sunrise_cam | Sunrise cam | Leva de la salida | #d9a441 | When the sun rises, through the year | A qué hora sale el sol, a lo largo del año
sunset_cam | Sunset cam | Leva de la puesta | #b8663c | When the sun sets, through the year | A qué hora se pone el sol, a lo largo del año
sun_lever | Reading lever | Palanca lectora | #9aa7b5 | A finger on one side, a pointer on the other | Un dedo de un lado, un índice del otro
minute_scale | Minute scale | Escala de minutos | #dcdfe4 | From a quarter of an hour behind to a little more ahead | De un cuarto de hora de atraso a un poco más de adelanto
hour_scale | Hour scale | Escala de horas | #d4d8de | Marks every quarter of an hour, for sunrise or sunset | Marcas cada cuarto de hora, para la salida o la puesta
"""
PARAMS = """
#place | Place | Lugar
latitude | 20° | -60..60/1 | Latitude | Latitud | North is positive: Mexico City 19, Madrid 40, Buenos Aires -35 | Norte es positivo: Ciudad de México 19, Madrid 40, Buenos Aires -35
hour_span | 4 | 2..14/0.5 | Hours on the scale | Horas en la escala | Of sunrise or sunset: more for a place far from the equator | De salida o puesta: más para un lugar lejos del ecuador
#cam | Cams | Levas
low_dia | 44 | 20..200/1 | Smallest diameter | Diámetro menor | Of every cam, where the lever is lowest | De cada leva, donde la palanca está más baja
thickness | 3 | 1..8/0.1 | Thickness | Espesor | Of cams, lever and scales | De levas, palanca y escalas
bore | 6 | 1.5..16/0.5 | Bores | Orificios | Of cams and lever | De levas y palanca
months | 0.8 | 0.3..2/0.1 | Month marks | Marcas de los meses | Height of the marks on the cams | Altura de las marcas en las levas
#lever | Lever and scales | Palanca y escalas
arm | 60 | 25..160/1 | Finger arm | Brazo del dedo | From the pivot to the finger | Del pivote al dedo
pointer | 90 | 30..260/1 | Pointer | Índice | From the pivot to the tip of the pointer | Del pivote a la punta del índice
swing | 18° | 8..30/1 | Swing | Giro | Of the lever over a whole scale | De la palanca sobre toda la escala
nose | 4 | 1.5..12/0.5 | Finger | Dedo | Diameter of the round finger | Diámetro del dedo redondo
screw_dia | 3 | 1.5..6/0.5 | Screws | Tornillos | Of the scales | De las escalas
"""
RULES = """
0.8 * low_dia >= bore + 4 ;; The cams are too small for their bore ;; Las levas son muy chicas para su orificio
low_dia >= 5 * nose ;; The finger is too large for these cams ;; El dedo es muy grande para estas levas
0.0175 * swing * arm <= 0.62 * low_dia ;; The cams would be too steep: a longer smallest diameter or a smaller swing ;; Las levas serían muy empinadas: aumenta el diámetro menor o reduce el giro
arm * (1 - 0.0175 * swing) >= low_dia / 2 + 1.5 * bore + 4 ;; The lever's pivot would touch the cams ;; El pivote de la palanca tocaría las levas
latitude <= 12.5 * hour_span ;; So far north the sun's hours need a longer scale ;; Tan al norte las horas del sol piden una escala más larga
0.19 * latitude <= hour_span + 4.4 ;; So far north the sun's hours need a longer scale ;; Tan al norte las horas del sol piden una escala más larga
latitude >= -12.5 * hour_span ;; So far south the sun's hours need a longer scale ;; Tan al sur las horas del sol piden una escala más larga
-0.19 * latitude <= hour_span + 4.4 ;; So far south the sun's hours need a longer scale ;; Tan al sur las horas del sol piden una escala más larga
0.0175 * swing * pointer >= 3.2 * hour_span ;; The quarter hours would run together: a longer pointer or more swing ;; Los cuartos de hora se juntarían: índice más largo o más giro
0.0175 * swing * pointer >= 20 ;; The minutes would run together: a longer pointer or more swing ;; Los minutos se juntarían: índice más largo o más giro
pointer >= 2 * bore + 20 ;; The pointer is too short for its scale ;; El índice es muy corto para su escala
"""
PRESETS = """
madrid | sunset_cam | Forty degrees north | Cuarenta grados norte | latitude=40, hour_span=5
south | sunrise_cam | Thirty-five degrees south | Treinta y cinco grados sur | latitude=-35, hour_span=5
"""
IFACES = """
year_bore | Year arbor | Eje del año | socket | bore | perpetual-calendar, clock-gears
lever_pivot | Lever pivot | Pivote de la palanca | hinge | bore
scale_screws | Scale screws | Tornillos de la escala | bolt_pattern | pointer, swing, screw_dia
"""
PARTS = "clock_wheels clock_cams clock_marks"
FRAME = ("millimetres, +z toward the viewer, every part where it works, on the first of January: the cams' axis at the origin, the lever's pivot to the left of it, the scale farther to the left. Each cam lies on z = 0, and only one is in place at a time.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja, el primero de enero: el eje de las levas en el origen, el pivote de la palanca a su izquierda, la escala más a la izquierda. Cada leva descansa en z = 0, y sólo una está puesta a la vez.")
FIT = ("""
One lever serves the three cams. Put one cam on an arbor that turns clockwise once a year, let the finger ride on its edge, and set the scale that goes with it behind the pointer. For all three at once, make three levers.

**The pointer moves against the finger.** When the finger rises, the pointer falls. The scales take that into account.

**Equation of time.** The minute scale runs from 16 minutes behind to 18 ahead, with a longer mark every five and the longest at zero. Upward is "the sun is ahead of the clock". The largest values come in early November, 16 minutes ahead, and in the middle of February, 14 behind. The formula agrees with the almanac to within about half a minute.

**Sunrise and sunset.** The times are for the middle of a time zone, with the usual correction for the air's bending of light. A place to the east of that middle line sees both earlier, four minutes for each degree. The longest mark on the hour scale is six o'clock, in the morning or in the evening, and there is a mark for every quarter of an hour. Later is upward.

The twelve marks near the cam's bore show where each month begins, and the long one is January. On the first of January it stands under the finger.
""", """
Una sola palanca sirve a las tres levas. Pon una leva en un eje que dé una vuelta al año en el sentido de las manecillas, deja que el dedo se apoye en su borde y coloca detrás del índice la escala que le toca. Para las tres a la vez, haz tres palancas.

**El índice se mueve al revés que el dedo.** Cuando el dedo sube, el índice baja. Las escalas ya lo toman en cuenta.

**Ecuación del tiempo.** La escala de minutos va de 16 minutos de atraso a 18 de adelanto, con una marca más larga cada cinco y la más larga en cero. Hacia arriba es «el sol va adelante del reloj». Los valores más grandes llegan a principios de noviembre, 16 minutos adelante, y a mediados de febrero, 14 atrás. La fórmula coincide con el almanaque a cosa de medio minuto.

**Salida y puesta del sol.** Las horas son para el centro de un huso horario, con la corrección usual por cómo el aire dobla la luz. Un lugar al este de esa línea ve las dos más temprano, cuatro minutos por cada grado. La marca más larga de la escala de horas son las seis, de la mañana o de la tarde, y hay una marca cada cuarto de hora. Más tarde es hacia arriba.

Las doce marcas cerca del orificio de la leva muestran dónde empieza cada mes, y la larga es enero. El primero de enero queda debajo del dedo.
""")
CODE = '''
LOW = low_dia / 2.0 + nose / 2.0                       # the finger's middle at its lowest
PIVOT = (-arm, LOW + arm * math.sin(math.radians(swing / 2.0)))
MONTHS = (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334)
BEHIND, AHEAD = -16.0, 18.0                            # minutes at the two ends of the minute scale
HUB = max(1.8 * bore, bore + 4.0)
BEAM = max(1.3 * nose, 0.6 * HUB)
UNDER = thickness + months + 0.5                       # the lever moves over the marks of the cams


def spot(radius, degrees, about=(0.0, 0.0)):
    a = math.radians(degrees)
    return (about[0] + radius * math.cos(a), about[1] + radius * math.sin(a))


def equation(day):
    """Minutes that the sun is ahead of the clock on a day of the year, counted from 0."""
    m = 6.24004077 + 0.01720197 * (day + 0.5)
    return -7.659 * math.sin(m) + 9.863 * math.sin(2.0 * m + 3.5932)


def half_day(day):
    """Hours from the middle of the day to sunset."""
    tilt = math.asin(0.39779 * math.cos(math.radians(0.98565 * (day + 10.0) + 1.914 * math.sin(math.radians(0.98565 * (day - 2.0))))))
    place = math.radians(latitude)
    c = (-0.01454 + math.sin(place) * math.sin(tilt)) / (math.cos(place) * math.cos(tilt))
    return math.degrees(math.acos(max(-1.0, min(1.0, c)))) / 15.0


def share(kind, day):
    """Where the pointer stands on its scale, 0 at the bottom and 1 at the top."""
    if kind == 0:
        return (equation(day) - BEHIND) / (AHEAD - BEHIND)
    late = half_day(day) - 6.0 if kind == 2 else 6.0 - half_day(day)
    return 0.5 + (late - equation(day) / 60.0) / hour_span


def level(up):
    """The lever's angle: the finger is low when the pointer is high."""
    return swing * (0.5 - up)


def year_cam(kind):
    track = cam_track(PIVOT, arm, lambda t: level(share(kind, 365.0 * t)), 180)
    body = flat(cam_edge(track, nose + 0.04), thickness)
    inner = bore / 2.0 + 1.5
    for k in range(12):
        a = 90.0 + 360.0 * MONTHS[k] / 365.0
        far = inner + (0.85 if k == 0 else 0.45) * (low_dia / 2.0 - 1.5 - inner)
        body = body.union(capsule(spot(inner + 0.5, a), spot(far, a), 1.0, months + 0.2, thickness - 0.2))
    return drill(body, bore)


def equation_cam():
    return year_cam(0)


def sunrise_cam():
    return year_cam(1)


def sunset_cam():
    return year_cam(2)


def sun_lever():
    """Drawn in the middle of its swing. The finger hangs from the beam, down to the cam's level."""
    rise = math.radians(swing)
    bow = 0.5 * (LOW + arm * rise) * (rise + 0.3) ** 2
    knee = (arm - (BEAM - nose) / 2.0, BEAM / 2.0 + max(0.8 * nose, bow))
    body = disc(HUB, thickness, UNDER).union(capsule((0, 0), knee, BEAM, thickness, UNDER))
    body = body.union(capsule(knee, (arm, 0), nose, thickness, UNDER)).union(disc(nose, UNDER + thickness, 0.0, arm, 0.0))
    body = body.union(flat([(0, BEAM / 2.0), (-pointer, 0.4), (-pointer, -0.4), (0, -BEAM / 2.0)], thickness, UNDER))
    return drill(body, bore).translate((*PIVOT, 0))


def scale_arc(shares, lengths):
    """An arc behind the pointer's tip, with a mark at each of `shares` of its height."""
    more = math.degrees(2.4 * screw_dia / pointer)
    half = swing / 2.0
    inner, outer = pointer - 12.0, pointer + 5.0
    body = sector(inner, outer, 180.0 - half - more, 180.0 + half + more, thickness)
    for side in (-1.0, 1.0):
        body = body.union(disc(3.4 * screw_dia, thickness, 0.0, *spot(pointer - 3.5, 180.0 + side * (half + more))))
    for side in (-1.0, 1.0):
        body = drill(body, screw_dia, *spot(pointer - 3.5, 180.0 + side * (half + more)))
    wide = min(1.2, 0.45 * math.radians(swing) * pointer / (len(shares) - 1.0))
    for up, far in zip(shares, lengths):
        a = 180.0 - swing * (up - 0.5)
        body = body.union(capsule(spot(pointer + 3.0 - far, a), spot(pointer + 3.0, a), wide, months + 0.2, thickness - 0.2))
    return body.translate((*PIVOT, 0))


def minute_scale():
    minutes = range(int(BEHIND), int(AHEAD) + 1, 2) if math.radians(swing) * pointer < 40.0 else range(int(BEHIND), int(AHEAD) + 1)
    marks = sorted(set(minutes) | {-15, -10, -5, 0, 5, 10, 15}) if math.radians(swing) * pointer >= 40.0 else [-15, -10, -5, 0, 5, 10, 15]
    return scale_arc([(m - BEHIND) / (AHEAD - BEHIND) for m in marks], [13.0 if m == 0 else 8.0 if m % 5 == 0 else 4.5 for m in marks])


def hour_scale():
    quarters = range(-int(2.0 * hour_span), int(2.0 * hour_span) + 1)
    return scale_arc([0.5 + q / 4.0 / hour_span for q in quarters], [13.0 if q == 0 else 8.0 if q % 4 == 0 else 4.5 for q in quarters])
'''
NOTIME = False
