NAME = ("Sundial", "Reloj de sol")
DESC = ("Two sundials for your own latitude: one that lies flat in a garden and one that hangs on a wall. Each is a plate with its hour lines cut in, and a style that points at the pole of the sky, so that its shadow falls on the same line at the same hour all year.",
        "Dos relojes de sol para tu propia latitud: uno acostado en un jardín y otro colgado en un muro. Cada uno es una placa con sus líneas horarias grabadas y un estilo que apunta al polo del cielo, para que su sombra caiga en la misma línea a la misma hora todo el año.")
BENEFIT = ("Works out the hour lines for any place from its latitude, and for the clock on the wall from its longitude, with nothing to look up.",
           "Calcula las líneas horarias de cualquier lugar a partir de su latitud, y las del reloj de pared a partir de su longitud, sin consultar tablas.")
TAGS = ["sundial", "gnomon", "horizontal-dial", "vertical-dial", "latitude", "astronomy", "ancient", "clock"]
MODES = """
flat_dial | Flat dial | Carátula plana | #b9b2a3 | Lies level, its noon line toward the pole | Va a nivel, con la línea del mediodía hacia el polo
flat_style | Flat dial's style | Estilo de la carátula plana | #a77a30 | Rises at the angle of the latitude | Se levanta con el ángulo de la latitud
wall_dial | Wall dial | Carátula de muro | #c9bfa9 | Hangs plumb, facing the noon sun | Va a plomo, de cara al sol del mediodía
wall_style | Wall dial's style | Estilo de la carátula de muro | #8d6a2f | Leans out from the wall | Sale del muro hacia abajo
"""
PARAMS = """
#place | Place | Lugar
latitude | 19.5° | 8..70/0.5 | Latitude | Latitud | North or south of the equator | Al norte o al sur del ecuador
southern | 0# | 0..1/1 | Southern half | Hemisferio sur | 1 south of the equator: the hours run the other way | 1 al sur del ecuador: las horas corren al revés
east | 0° | -20..20/0.5 | East of the meridian | Al este del meridiano | Of your time zone; 0 shows the sun's own time | De tu huso horario; 0 muestra la hora del sol
#plate | Plate | Placa
plate_dia | 160 | 60..500/1 | Plate | Placa | Diameter | Diámetro
plate | 6 | 2..30/0.5 | Thickness | Espesor | Of the plate | De la placa
depth | 1 | 0.4..4/0.1 | Lines | Líneas | Depth of lines and figures | Profundidad de líneas y números
halves | 1# | 0..1/1 | Half hours | Medias horas | 1 marks them with short lines | 1 las marca con líneas cortas
#style | Style | Estilo
style_thick | 4 | 1.5..20/0.5 | Style | Estilo | Thickness | Espesor
screw_dia | 4 | 2..12/0.1 | Screws | Tornillos | Holes in the plates | Orificios en las placas
play | 0.2 | 0..0.6/0.05 | Play | Juego | Of the style in its slots | Del estilo en sus ranuras
"""
RULES = """
style_thick <= 0.06 * plate_dia ;; The style hides too much of the plate ;; El estilo tapa demasiada placa
depth <= 0.5 * plate ;; The lines cut too deep for this plate ;; Las líneas son muy profundas para esta placa
plate <= 0.12 * plate_dia ;; The plate is too thick ;; La placa es muy gruesa
screw_dia <= 0.05 * plate_dia ;; The screws are too large for this plate ;; Los tornillos son muy grandes para esta placa
plate >= 1.5 * depth + 1 ;; The plate is too thin ;; La placa es muy delgada
"""
PRESETS = """
southern_garden | flat_dial | Garden at 35 degrees south | Jardín a 35 grados sur | latitude=35, southern=1, plate_dia=240, plate=8, style_thick=6
temperate | wall_dial | Wall at 45 degrees north | Muro a 45 grados norte | latitude=45, plate_dia=200
"""
IFACES = """
slots | Style slots | Ranuras del estilo | pocket | style_thick, plate, play | -
holes | Screw holes | Orificios para tornillos | bolt_pattern | screw_dia, plate_dia | -
"""
PARTS = "clock_teeth clock_wheels clock_marks clock_cases"
FRAME = ("millimetres, the plate's face at z = 0 and its middle at the origin. On the flat dial noon lies toward +y, which must point to the pole in your half of the world; on the wall dial noon lies toward -y, straight down, and +z leaves the wall",
         "milímetros, la cara de la placa en z = 0 y su centro en el origen. En la carátula plana el mediodía queda hacia +y, que debe apuntar al polo de tu hemisferio; en la de muro queda hacia -y, derecho hacia abajo, y +z sale del muro")
FIT = ("""
**The style** is the slanted upper edge. It has to lie along the axis on which the Earth turns: on the flat dial it rises at your latitude, on the wall dial it leans out by what is left of a right angle. The base has two tabs that go through the plate; glue them from behind.

**The lines.** The sun turns 15 degrees an hour round the style. On the flat plate the shadow's angle from noon has a tangent of `sin(latitude)` times that of the sun's angle; on the wall it is `cos(latitude)`. Morning is read from one upper edge of the style and afternoon from the other, so the two halves of the dial stand apart by its thickness.

**Setting it up.** Lay the flat dial level, the wall dial plumb, and turn the noon line to true north or south, not to the compass needle. The wall dial is for a wall that faces the noon sun squarely.

**Between the tropics** the sun stands on the other side of the zenith for some weeks at midsummer. The flat dial still works; the wall dial then gets no sun at noon.

**Sun time and clock time.** With `east` at 0 the dial shows the sun's own time. Give the degrees between your place and your zone's meridian and the lines are shifted to clock time. What remains is the equation of time, up to 16 minutes, which `sun-cams` draws; and summer time where it is used.

**For another latitude** tilt the whole plate toward the pole by the difference. `sail-sundial` is the third kind, with its plate square to the style.
""", """
**El estilo** es la orilla inclinada de arriba. Debe quedar a lo largo del eje en que gira la Tierra: en la carátula plana sube con tu latitud, en la de muro sale con lo que falta para un ángulo recto. La base tiene dos lengüetas que atraviesan la placa; pégalas por atrás.

**Las líneas.** El sol gira 15 grados por hora alrededor del estilo. En la placa plana, la tangente del ángulo de la sombra desde el mediodía es `sin(latitud)` por la del ángulo del sol; en el muro es `cos(latitud)`. La mañana se lee con una orilla de arriba del estilo y la tarde con la otra, así que las dos mitades de la carátula quedan separadas por su espesor.

**Para colocarlo.** Pon la carátula plana a nivel, la de muro a plomo, y dirige la línea del mediodía al norte o sur verdadero, no al de la brújula. La de muro es para un muro que mira de frente al sol del mediodía.

**Entre los trópicos** el sol pasa del otro lado del cenit durante algunas semanas a mediados del verano. La carátula plana sigue sirviendo; la de muro no recibe sol al mediodía en esas semanas.

**Hora del sol y hora del reloj.** Con `east` en 0 la carátula muestra la hora propia del sol. Escribe los grados entre tu lugar y el meridiano de tu huso y las líneas se recorren a la hora del reloj. Queda la ecuación del tiempo, hasta 16 minutos, que dibuja `sun-cams`; y el horario de verano donde se use.

**Para otra latitud** inclina toda la placa hacia el polo lo que haya de diferencia. `sail-sundial` es la tercera clase, con la placa en ángulo recto con el estilo.
""")
CODE = '''
R = plate_dia / 2.0
SIDE = -1.0 if southern else 1.0              # morning falls to the left, or to the right south of the equator
HALF = style_thick / 2.0
RING = 0.76 * R                               # the lines end here, the figures stand outside
WIDTH = max(0.6, 0.008 * plate_dia)           # of a line
STYLE = 0.92 * R                              # length of the slanted edge
FLAT_ROOT, WALL_ROOT = -0.46 * R, 0.46 * R    # where the style leaves the plate, on the noon line
FLAT, WALL = math.radians(latitude), math.radians(90.0 - latitude)     # its angle with the plate


def shadow(hour, slope):
    """Angle from noon of the shadow at an hour of the clock, or None while the sun is behind the style's root."""
    sun = 15.0 * (hour - 12.0) + east
    if abs(sun) > 90.001:
        return None
    s = math.radians(sun)
    return math.degrees(math.atan2(math.sin(slope) * math.sin(s), max(0.0, math.cos(s))))


def lines(slope, root, noon):
    """[(hour, starting point, direction)]: `noon` is 1 where noon lies toward +y, -1 toward -y."""
    out = []
    for k in range(4 * 2, 20 * 2 + 1):
        if k % 2 and not halves:
            continue
        a = shadow(k / 2.0, slope)
        if a is None:
            continue
        for s in ((-1.0, 1.0) if abs(a) < 1e-6 else (math.copysign(1.0, a),)):      # noon is read from both edges
            out.append((k / 2.0, (SIDE * s * HALF, root), (SIDE * math.sin(math.radians(a)), noon * math.cos(math.radians(a)))))
    return out


def reach(start, way, radius):
    """How far along a line it is to the circle of this radius."""
    b = start[0] * way[0] + start[1] * way[1]
    return -b + math.sqrt(b * b - start[0] ** 2 - start[1] ** 2 + radius * radius)


def dial(slope, root, noon):
    rows = lines(slope, root, noon)
    marks, spots = None, {}
    for hour, start, way in rows:
        far, full = reach(start, way, RING), hour == int(hour)
        near = 0.16 * R if full else far - 0.12 * R
        x, y = (start[0] + way[0] * (near + far) / 2.0, start[1] + way[1] * (near + far) / 2.0)
        bar = cq.Workplane("XY").rect(far - near, WIDTH).extrude(depth + 1.0).rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(way[1], way[0]))).translate((x, y, -depth))
        marks = bar if marks is None else marks.add(bar)
        if full:
            d = reach(start, way, 0.88 * R)
            spots.setdefault(hour, []).append((start[0] + way[0] * d, start[1] + way[1] * d))
    spots = {h: (sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)) for h, q in spots.items()}
    row = [spots[h] for h in sorted(spots)]
    size = min(0.15 * R, 0.72 * min(math.dist(p, q) for p, q in zip(row, row[1:])))
    for h, (x, y) in spots.items():
        marks = marks.add(cq.Workplane("XY").text(str(int(h - 1) % 12 + 1), size, depth + 1.0, font=DIAL_FONT, kind="bold", combine=False).translate((x, y, -depth)))
    ring = tube(2.0 * RING + 2.0 * WIDTH, 2.0 * RING, depth + 1.0, -depth)
    body = disc(plate_dia, plate, -plate).cut(marks).cut(ring)
    for low, high in tabs(slope, root, noon):
        body = body.cut(slab((-HALF - play, HALF + play), (low - play, high + play), (-plate - 1.0, 1.0)))
    for a in (45.0, 135.0, 225.0, 315.0):               # in the band inside the ring
        x, y = polar(0.6 * R, a + (0.0 if math.sin(math.radians(a)) * noon < 0 else -20.0 if a in (45.0, 225.0) else 20.0))
        if y * noon < 0:
            body = drill(body, screw_dia, x, y)
    return body


def foot_end(slope):
    """Length of the style's base."""
    return STYLE * max(0.4, math.cos(slope))


def tabs(slope, root, noon):
    b = foot_end(slope)
    return [tuple(sorted((root + noon * p * b, root + noon * q * b))) for p, q in ((0.18, 0.4), (0.62, 0.84))]


def style(slope, root, noon):
    """The slanted edge starts at the root; behind it the sheet comes back down to the plate."""
    b = foot_end(slope)
    tip = (STYLE * math.cos(slope), STYLE * math.sin(slope))
    side = [(0.0, 0.0), tip]
    if b - tip[0] < 0.02 * STYLE:
        side += [(b, 0.0)]                              # low latitudes: a plain triangle
    else:
        side += [(b, 0.12 * STYLE), (b, 0.0)]
    body = cq.Workplane("YZ").polyline([(root + noon * y, z) for y, z in side]).close().extrude(style_thick).translate((-HALF, 0, 0))
    for low, high in tabs(slope, root, noon):
        body = body.union(slab((-HALF, HALF), (low, high), (-plate, 0.5)))
    return body


def flat_dial():
    return dial(FLAT, FLAT_ROOT, 1.0)


def flat_style():
    return style(FLAT, FLAT_ROOT, 1.0)


def wall_dial():
    return dial(WALL, WALL_ROOT, -1.0)


def wall_style():
    return style(WALL, WALL_ROOT, -1.0)
'''
