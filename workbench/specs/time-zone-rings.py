NAME = ("Time Zone Works", "Mecanismo de husos horarios")
DESC = ("Two ways to carry a second time. For the whole world at once, a ring of twenty-four places round a ring of twenty-four hours that turns once a day: each place reads the hour beside it. For a traveller, an hour hand that jumps: its pipe has a star of twelve points held by two springs inside the hour wheel, so the crown can move it hour by hour while the minutes run on.",
        "Dos maneras de llevar una segunda hora. Para todo el mundo a la vez, un aro con veinticuatro lugares alrededor de otro de veinticuatro horas que gira una vez al día: cada lugar lee la hora que tiene al lado. Para quien viaja, una manecilla de horas que salta: su tubo tiene una estrella de doce puntas sujeta por dos muelles dentro de la rueda de horas, y la corona la mueve de hora en hora mientras los minutos siguen.")
BENEFIT = ("The twenty-four places keep the same hour all year. None of them changes its clocks in summer, so the ring is always right.",
           "Los veinticuatro lugares conservan la misma hora todo el año. Ninguno cambia sus relojes en verano, así que el aro siempre dice la verdad.")
TAGS = ["world-time", "gmt", "time-zone", "traveller", "jumping-hour-hand", "watch", "clock"]
MODES = """
city_ring | Ring of places | Aro de lugares | #dcdfe4 | Twenty-four places, one for each whole hour from Greenwich | Veinticuatro lugares, uno por cada hora entera desde Greenwich
day_ring | Ring of hours | Aro de horas | #e9e4d6 | Turns once a day; the night half stands higher | Da una vuelta al día; la mitad de noche está más alta
zone_wheel | Hour wheel | Rueda de horas | #c9a24a | Its two springs hold the star | Sus dos muelles sujetan la estrella
zone_star | Star and pipe | Estrella y tubo | #8fa7c4 | Carries the hour hand, and jumps an hour at a time | Lleva la manecilla de las horas y salta de hora en hora
"""
PARAMS = """
#rings | Rings | Aros
ring_dia | 190 | 100..320/1 | Outside | Diámetro exterior | Of the ring of places | Del aro de lugares
word_size | 5 | 2..12/0.1 | Letters | Letras | Height of the names | Altura de los nombres
word_room | 34 | 14..70/1 | Band | Franja | Width of the ring of places | Ancho del aro de lugares
hour_size | 8 | 3..20/0.5 | Figures | Números | Height of the hours | Altura de las horas
relief | 0.7 | 0.3..2/0.1 | Relief | Relieve | Of letters and figures | De letras y números
thickness | 2 | 1..6/0.1 | Thickness | Espesor | Of rings and wheel | De los aros y la rueda
play | 0.4 | 0.2..1.2/0.1 | Clearance | Holgura | Between parts that turn | Entre piezas que giran
#wheel | Hour wheel | Rueda de horas
module | 1.2 | 0.6..3/0.1 | Module | Módulo | Pitch diameter over teeth | Diámetro primitivo entre dientes
wheel_teeth | 48# | 36..96/1 | Teeth | Dientes | Of the hour wheel | De la rueda de horas
leaves | 12# | 6..16/1 | Leaves | Hojas | Of the pinion that drives it | Del piñón que la mueve
star_dia | 22 | 10..60/0.5 | Star | Estrella | Over its points | Sobre sus puntas
blade | 1 | 0.5..3/0.1 | Blades | Hojas | Thickness of the springs | Grueso de los muelles
pipe_bore | 7 | 1.5..24/0.1 | Pipe | Tubo | Inside, over the cannon pinion | Por dentro, sobre el piñón de cañón
pipe_wall | 1.2 | 0.6..4/0.1 | Pipe wall | Pared del tubo | The hour hand is pressed on it | En él se aprieta la manecilla de horas
pipe_length | 10 | 3..30/0.5 | Pipe length | Largo del tubo | Above the wheel | Sobre la rueda
"""
RULES = """
0.13 * (ring_dia - 2 * word_room) >= 1.35 * word_size ;; The names would run into each other ;; Los nombres se encimarían
word_room >= 6.4 * word_size + 2 ;; The longest name does not fit on the ring ;; El nombre más largo no cabe en el aro
0.13 * (ring_dia - 2 * word_room - 4 * hour_size) >= 1.15 * hour_size ;; The hours would run into each other ;; Las horas se encimarían
ring_dia / 2 >= word_room + 2.2 * hour_size + pipe_bore + 4 ;; The rings leave no room for the hands ;; Los aros no dejan lugar a las manecillas
star_dia >= 2 * (pipe_bore / 2 + pipe_wall) / 0.76 + 1 ;; The star is too small for its pipe ;; La estrella es muy chica para su tubo
module * (wheel_teeth - 4) / 2 >= star_dia / 2 + 0.22 * star_dia + 3 * blade + 2 * play + 2 ;; The star and its springs do not fit in this wheel ;; La estrella y sus muelles no caben en esta rueda
"""
PRESETS = """
"""
IFACES = """
wheel_teeth | Wheel teeth | Dientes de la rueda | spline | module, wheel_teeth, leaves | motion-work
pipe | Pipe | Tubo | boss | pipe_bore, pipe_wall, pipe_length | watch-hands
ring_fit | Between the rings | Entre los aros | seal | ring_dia, word_room, play
"""
PARTS = "clock_teeth clock_wheels clock_jumps clock_marks"
FRAME = ("millimetres, the hands' axis at the origin, +z toward the viewer, twelve o'clock toward +y. The two rings lie on z = 0, one inside the other. The hour wheel and the star have their own z = 0, the lower face of both.",
         "milímetros, el eje de las manecillas en el origen, +z hacia quien mira, las doce hacia +y. Los dos aros descansan en z = 0, uno dentro del otro. La rueda de horas y la estrella tienen su propio z = 0, la cara inferior de las dos.")
FIT = ("""
**The world.** The ring of hours turns anticlockwise, once in twenty-four hours, inside the ring of places. Going clockwise the places lie farther east and the figures grow. Set the ring of places so that your own is at twelve and every other hour is right. Places with a half hour of their own, as in India, are not on it.

The ring names one place for each hour: from Tarawa, twelve hours ahead of Greenwich, to Pago Pago, eleven behind. All of them keep one time through the year, checked in 2026. Governments change their minds: look again before you cut one in brass.

**The traveller.** The star's pipe stands inside the hour wheel and turns with it, held by the two noses. Pushed by the crown it clicks on by a twelfth, one hour, and the minute hand never notices. A second hour hand on an ordinary hour wheel stays at home.
""", """
**El mundo.** El aro de horas gira al revés de las manecillas, una vuelta en veinticuatro horas, dentro del aro de lugares. En el sentido de las manecillas los lugares quedan cada vez más al este y los números crecen. Pon el aro de lugares con el tuyo en las doce y todas las demás horas salen bien. No aparecen los lugares que tienen media hora propia, como la India.

El aro nombra un lugar por cada hora: de Tarawa, doce horas adelante de Greenwich, a Pago Pago, once atrás. Todos conservan una sola hora durante el año, según se revisó en 2026. Los gobiernos cambian de opinión: vuelve a revisar antes de cortarlo en latón.

**Quien viaja.** El tubo de la estrella está dentro de la rueda de horas y gira con ella, sujeto por las dos narices. Empujado por la corona avanza un doceavo, una hora, y el minutero ni se entera. Una segunda manecilla de horas en una rueda común se queda en casa.
""")
CODE = '''
PLACES = ("DAKAR", "LAGOS", "HARARE", "NAIROBI", "DUBAI", "KARACHI", "DHAKA", "BANGKOK", "BEIJING", "TOKYO", "BRISBANE", "NOUMÉA",
          "TARAWA", "PAGO PAGO", "HONOLULU", "GAMBIER", "PITCAIRN", "PHOENIX", "MÉXICO", "LIMA", "LA PAZ", "SÃO PAULO", "NORONHA", "PRAIA")
INSIDE = ring_dia / 2.0 - word_room
TIP = star_dia / 2.0
ROOT = 0.76 * TIP
NOSE = nose_for(12, TIP, ROOT, 0.5)
HOLD = nose_place(12, TIP, ROOT, NOSE)
RIM = module * (wheel_teeth - 4) / 2.0 - 1.0


def spokes_of(words, radius, size, height, z, first=0):
    """Words that run outward like spokes, clockwise, the one numbered `first` at twelve o'clock."""
    out = None
    for k, word in enumerate(words):
        text = cq.Workplane("XY").text(word, size, height, font=DIAL_FONT, combine=False).translate((radius, 0, z))
        text = text.rotate((0, 0, 0), (0, 0, 1), 90.0 - 360.0 * (k - first) / len(words))
        out = text if out is None else out.add(text)
    return out


def city_ring():
    body = tube(ring_dia, 2.0 * INSIDE, thickness)
    words = spokes_of(PLACES, ring_dia / 2.0 - 0.5 * word_room, word_size, relief + 0.2, thickness - 0.2, 18)
    return body.union(words).union(dial_marks(24, INSIDE + 0.4, INSIDE + 1.6, 0.8, relief + 0.2, thickness - 0.2))


def day_ring():
    outer = INSIDE - play
    inner = outer - 2.2 * hour_size
    body = tube(2.0 * outer, 2.0 * inner, thickness)
    body = body.union(sector(inner + 0.4, outer - 0.4, -90.0, 90.0, 0.3 + 0.2, thickness - 0.2).rotate((0, 0, 0), (0, 0, 1), 90.0))
    figures = dial_figures([str(k if k else 24) for k in range(24)], (inner + outer) / 2.0, hour_size, relief + 0.4, thickness - 0.2, upright=False)
    return body.union(figures)


def zone_wheel():
    """The rim, and from it two springs that reach in to opposite gaps of the star."""
    out = TIP + 0.7 * NOSE + blade
    body = flat(clock_wheel_outline(wheel_teeth, module, leaves), thickness).cut(disc(2.0 * RIM, thickness + 2.0, -1.0))
    for side in (0.0, 180.0):
        a = 15.0 + side
        at, knee, foot = polar(HOLD, a), polar(out, a), polar(RIM + 0.4 * blade, a + 75.0)
        body = body.union(disc(NOSE, thickness, 0.0, *at)).union(capsule(at, knee, 0.72 * NOSE, thickness)).union(capsule(knee, foot, blade, thickness))
        body = body.union(sector(RIM - 1.6 * blade, RIM + 0.3, a + 70.0, a + 88.0, thickness))
    return body


def zone_star():
    body = flat(star_points(12, TIP, ROOT), thickness).union(disc(pipe_bore + 2.0 * pipe_wall, thickness + pipe_length))
    return drill(body, pipe_bore)
'''
NOTIME = False
