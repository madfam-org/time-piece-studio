NAME = ("Watch and Clock Dial", "Carátula")
DESC = ("The plate a clock is read from. The plain dial carries raised minute and hour marks and, if asked, figures in the numerals of either script, for twelve hours or for twenty-four, with a window for the date. The regulator dial gives each hand its own circle, minutes outside, seconds above, hours below, as in the clocks watchmakers set the others by.",
        "La placa donde se lee un reloj. La carátula sencilla lleva en relieve las marcas de minutos y horas y, si se pide, números arábigos o romanos, de doce horas o de veinticuatro, con una ventana para la fecha. La de regulador da a cada manecilla su propio círculo, minutos afuera, segundos arriba y horas abajo, como en los relojes con los que un relojero ajustaba los demás.")
BENEFIT = ("A dial made at home can have figures large enough for tired eyes, or marks that can be read with a fingertip.",
           "Una carátula hecha en casa puede tener números grandes para ojos cansados, o marcas que se lean con la yema del dedo.")
TAGS = ["dial", "clock-face", "chapter-ring", "regulator-dial", "numerals", "watch"]
MODES = """
dial | Dial | Carátula | #e9e4d6 | One centre for all the hands | Un solo centro para todas las manecillas
regulator_dial | Regulator dial | Carátula de regulador | #e4dfd0 | A circle for each hand | Un círculo para cada manecilla
"""
PARAMS = """
#plate | Plate | Placa
dial_dia | 120 | 40..260/1 | Diameter | Diámetro | Of the plate | De la placa
thickness | 2 | 0.8..6/0.1 | Thickness | Espesor | Of the plate | De la placa
relief | 0.8 | 0.3..2/0.1 | Relief | Relieve | Height of the marks and figures | Altura de las marcas y los números
centre_bore | 10 | 1..30/0.5 | Centre hole | Orificio central | For the hour pipe | Para el tubo de las horas
feet | 3 | 0..8/0.5 | Feet | Patas | Length of the pins that hold the dial to the movement; 0 leaves them out | Largo de los pernos que sujetan la carátula al movimiento; 0 los quita
#marks | Marks | Marcas
dial_hours | 12# | 12..24/12 | Hours on the dial | Horas de la carátula | Once round for the hour hand | Una vuelta de la manecilla de las horas
mark_length | 6 | 2..20/0.5 | Hour marks | Marcas de horas | Their length; the minute marks are half as long | Su largo; las de los minutos miden la mitad
mark_width | 2 | 0.6..8/0.1 | Mark width | Ancho de las marcas | Of the hour marks | De las marcas de horas
numerals | 2# | 0..3/1 | Numerals | Números | 0 none, 1 only 12, 3, 6 and 9, 2 all, 3 all in Roman | 0 ninguno, 1 sólo 12, 3, 6 y 9, 2 todos, 3 todos en romanos
figure_size | 11 | 3..40/0.5 | Figure size | Tamaño de los números | Height of the letters | Altura de las letras
date_window | 0# | 0..1/1 | Date window | Ventana de fecha | 1 opens it at three o'clock, in place of the figure | 1 la abre a las tres, en lugar del número
"""
RULES = """
dial_dia / 2 >= centre_bore / 2 + mark_length + 1.5 * figure_size + 8 ;; The marks and figures do not fit: use a larger dial or smaller figures ;; Las marcas y los números no caben: usa una carátula mayor o números más pequeños
figure_size * dial_hours <= 1.75 * (dial_dia - 2 * mark_length - 6) ;; The figures would run into each other ;; Los números se encimarían
mark_width * dial_hours <= dial_dia ;; The hour marks are too wide ;; Las marcas de horas son muy anchas
"""
PRESETS = """
station | dial | Marks only | Sólo marcas | numerals=0, mark_length=14, mark_width=5
roman | dial | Roman | Romanos | numerals=3, figure_size=10
dial-of-24 | dial | 24 hours | 24 horas | dial_hours=24, figure_size=7
date | dial | With a date window | Con ventana de fecha | date_window=1
"""
IFACES = """
centre | Centre hole | Orificio central | socket | centre_bore
feet | Dial feet | Patas de la carátula | boss | feet, dial_dia
date_window | Date window | Ventana de fecha | pocket | date_window, figure_size
"""
PARTS = "clock_wheels clock_marks"
FRAME = ("millimetres, the centre of the dial at the origin, its back at z = 0 and its face toward +z, twelve o'clock toward +y.",
         "milímetros, el centro de la carátula en el origen, el reverso en z = 0 y la cara hacia +z, con las doce hacia +y.")
FIT = ("""
The feet go into the front plate of the movement, at half past ten and half past four, `0.36 * dial_dia` from the centre. The hour pipe of a `motion-work` comes through the centre hole.

In the regulator dial the minute hand has the centre, the seconds hand a circle above it and the hour hand one below it, each `0.215 * dial_dia` from the centre, so the wheel that carries each hand must stand there. Nothing crosses the seconds, which is why a regulator can be read to the second from across a room.

Old clock dials write four as IIII. The Roman figures here follow them.
""", """
Las patas entran en la placa delantera del movimiento, a las diez y media y a las cuatro y media, a `0.36 * dial_dia` del centro. El tubo de las horas de un `motion-work` sale por el orificio central.

En la carátula de regulador el minutero tiene el centro, el segundero un círculo arriba y la manecilla de horas uno abajo, cada uno a `0.215 * dial_dia` del centro, así que la rueda que lleva cada manecilla debe estar ahí. Nada cruza los segundos, y por eso un regulador se lee al segundo desde el otro lado de un cuarto.

Las carátulas antiguas escriben el cuatro como IIII. Los números romanos de aquí las siguen.
""")
CODE = '''
ROMAN = ("XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI")
EDGE = dial_dia / 2.0 - 2.0                   # outer end of the marks
UP = thickness - 0.2                          # marks and figures start inside the plate


def plate():
    body = disc(dial_dia, thickness)
    if feet > 0:
        for clock in (315.0, 135.0):
            body = body.union(disc(2.5, feet + 0.5, -feet, *dial_point(0.36 * dial_dia, clock)))
    return body


def strings():
    """The figures in clockwise order from the top."""
    if numerals == 0:
        return []
    if numerals == 3 and dial_hours < 18:
        out = list(ROMAN)
    else:
        out = [str(k if k else dial_hours) for k in range(dial_hours)]
    if numerals == 1:
        out = [s if k % (dial_hours // 4) == 0 else "" for k, s in enumerate(out)]
    return out


def dial():
    high = relief + 0.2
    body = plate()
    body = body.union(dial_marks(60, EDGE - 0.5 * mark_length, EDGE, max(0.5, 0.35 * mark_width), high, UP, 1, 5))
    body = body.union(dial_marks(dial_hours, EDGE - mark_length, EDGE, mark_width, high, UP))
    texts = strings()
    ring = EDGE - mark_length - 0.85 * figure_size
    if date_window and texts:
        texts[dial_hours // 4] = ""
    if texts:
        body = body.union(dial_figures(texts, ring, figure_size * (0.8 if numerals == 3 else 1.0), high, UP, upright=numerals != 3))
    if date_window:
        wide = 1.5 * figure_size
        body = body.union(cq.Workplane("XY").rect(wide + 2.0, figure_size + 2.0).extrude(high).translate((ring, 0, UP)))
        body = body.cut(cq.Workplane("XY").rect(wide, figure_size).extrude(4.0 * thickness + 2.0 * relief).translate((ring, 0, -1.0)))
    return drill(body, centre_bore)


def circle_of(count, major, radius, width, height, z, labels, size):
    """A small dial round its own centre: marks, and figures inside them."""
    marks = dial_marks(count, radius - 0.12 * radius, radius, width, height, z)
    marks = marks.add(dial_marks(major, radius - 0.2 * radius, radius - 0.11 * radius, 1.6 * width, height, z))
    return marks.add(dial_figures(labels, 0.62 * radius, size, height, z))


def regulator_dial():
    high, away = relief + 0.2, 0.215 * dial_dia
    small = 0.155 * dial_dia
    body = plate()
    body = body.union(dial_marks(60, EDGE - 0.5 * mark_length, EDGE, max(0.5, 0.35 * mark_width), high, UP, 1, 5))
    body = body.union(dial_marks(12, EDGE - mark_length, EDGE, mark_width, high, UP))
    size = 0.3 * small
    seconds_ = circle_of(60, 12, small, max(0.4, 0.02 * small), high, UP, ["60", "", "15", "", "30", "", "45", ""], size)
    hours_ = circle_of(dial_hours, 4, small, max(0.5, 0.04 * small), high, UP, [str(dial_hours), "", str(dial_hours // 4), "", str(dial_hours // 2), "", str(3 * dial_hours // 4), ""], size)
    body = body.union(seconds_.translate((0, away, 0))).union(hours_.translate((0, -away, 0)))
    small_bore = min(centre_bore, 0.35 * small)
    return drill(drill(drill(body, small_bore), 0.6 * small_bore, 0.0, away), small_bore, 0.0, -away)
'''
NOTIME = False
