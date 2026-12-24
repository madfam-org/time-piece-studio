NAME = ("Motion Work", "Minutería")
DESC = ("The three small parts behind every dial that make one arbor drive two hands. The cannon pinion sits on the centre arbor and carries the minute hand; it turns a minute wheel off to one side; and the minute wheel's own pinion turns the hour wheel, whose pipe rides on the cannon and carries the hour hand, once in twelve hours or once in twenty-four.",
        "Las tres piezas pequeñas detrás de toda carátula que hacen que un solo eje mueva dos manecillas. El piñón de cañón va sobre el eje central y lleva el minutero; mueve una rueda de minutos que está a un lado; y el piñón de esa rueda mueve la rueda de horas, cuyo tubo gira sobre el cañón y lleva la manecilla de las horas, una vuelta cada doce horas o cada veinticuatro.")
BENEFIT = ("Why the hour hand moves a twelfth as fast is a sum anyone can do with three wheels in front of them.",
           "Por qué la manecilla de las horas va doce veces más lento es una cuenta que cualquiera hace con tres ruedas enfrente.")
TAGS = ["motion-work", "cannon-pinion", "hour-wheel", "minute-wheel", "clock", "watch"]
MODES = """
cannon_pinion | Cannon pinion | Piñón de cañón | #8fa7c4 | Friction-tight on the centre arbor, with the seat of the minute hand on top | A fricción sobre el eje central, con el asiento del minutero arriba
minute_wheel | Minute wheel | Rueda de minutos | #c9a24a | The wheel off to one side, with its own pinion | La rueda que va a un lado, con su propio piñón
hour_wheel | Hour wheel | Rueda de horas | #d8b866 | The wheel whose pipe carries the hour hand | La rueda cuyo tubo lleva la manecilla de las horas
"""
PARAMS = """
#teeth | Teeth | Dientes
dial_hours | 12# | 12..24/12 | Hours on the dial | Horas de la carátula | One turn of the hour hand | Una vuelta de la manecilla de las horas
module | 1.2 | 0.5..3/0.1 | Module | Módulo | Size of the cannon pinion's teeth | Tamaño de los dientes del piñón de cañón
cannon_leaves | 12# | 10..16/1 | Cannon pinion leaves | Hojas del piñón de cañón | The minute wheel has three times as many, or four on a 24-hour dial | La rueda de minutos tiene tres veces más, o cuatro en carátula de 24 horas
minute_leaves | 10# | 8..14/1 | Minute pinion leaves | Hojas del piñón de minutos | The hour wheel has four times as many, or six on a 24-hour dial | La rueda de horas tiene cuatro veces más, o seis en carátula de 24 horas
#bodies | Bodies | Cuerpos
thickness | 2.5 | 1..6/0.1 | Wheel thickness | Espesor de las ruedas | Of both wheels | De las dos ruedas
arbor_dia | 4 | 1..12/0.1 | Centre arbor | Eje central | The cannon pinion grips it | El piñón de cañón lo aprieta
post_dia | 3 | 1..10/0.1 | Post | Poste | The minute wheel turns on it | La rueda de minutos gira sobre él
wall | 1.2 | 0.8..4/0.1 | Pipe walls | Paredes de los tubos | Of the cannon and of the hour pipe | Del cañón y del tubo de las horas
play | 0.2 | 0.1..0.6/0.05 | Running play | Juego | Between parts that turn on each other | Entre piezas que giran una sobre otra
#height | Heights | Alturas
hour_pipe | 8 | 3..30/0.5 | Hour pipe | Tubo de las horas | Height above its wheel | Altura sobre su rueda
minute_seat | 4 | 2..15/0.5 | Minute hand seat | Asiento del minutero | Part of the cannon that stands above the hour pipe | Parte del cañón que sale sobre el tubo de las horas
"""
RULES = """
arbor_dia / 2 + wall + 0.4 <= module * (cannon_leaves / 2 - 2.2) ;; The cannon is too thick for its leaves: use larger teeth, more leaves or a thinner arbor ;; El cañón es muy grueso para sus hojas: usa dientes mayores, más hojas o un eje más delgado
post_dia / 2 + 0.6 <= 0.9 * module * (minute_leaves / 2 - 2.2) ;; The post breaks into the foot of the minute pinion ;; El poste llega al pie del piñón de minutos
dial_hours == 12 || cannon_leaves <= 14 ;; With a 24-hour dial use fourteen leaves or fewer ;; Con carátula de 24 horas usa catorce hojas o menos
"""
PRESETS = """
wall-clock | hour_wheel | Wall clock | Reloj de pared | module=1.5, hour_pipe=12, minute_seat=6
dial-of-24 | hour_wheel | 24-hour dial | Carátula de 24 horas | dial_hours=24, module=1.3, cannon_leaves=12, minute_leaves=10
"""
IFACES = """
arbor_grip | Friction bore | Barreno de fricción | socket | arbor_dia
minute_hand_seat | Minute hand seat | Asiento del minutero | boss | arbor_dia, wall, minute_seat
hour_hand_seat | Hour hand seat | Asiento de la manecilla de horas | boss | arbor_dia, wall, play, hour_pipe
minute_post | Post bore | Barreno del poste | socket | post_dia, play
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, every part on its own axis, all at the heights they work at: z = 0 is the lower face of the cannon pinion and of the minute wheel. In both wheels a tooth stands on +x, and in both pinions a leaf.",
         "milímetros, cada pieza en su propio eje y todas a la altura a la que trabajan: z = 0 es la cara inferior del piñón de cañón y de la rueda de minutos. En las dos ruedas hay un diente sobre +x, y en los dos piñones una hoja.")
FIT = ("""
The cannon pinion and the hour wheel share the centre; the minute wheel stands `module * cannon_leaves * (1 + first) / 2` away, where `first` is 3 on a twelve-hour dial and 4 on a twenty-four. The second pair must span the same distance with other counts, so its module is not a round number: `family.py` works it out.

Three times four is twelve: the minute wheel turns a third as fast as the minute hand, and the hour wheel a quarter as fast as that. On a 24-hour dial it is four times six.

The cannon pinion only grips its arbor by friction. That is how a clock is set: turn the minute hand and all three parts follow, while the train behind keeps its time. The seat of the minute hand has two flats, so that it goes on one way only.
""", """
El piñón de cañón y la rueda de horas comparten el centro; la rueda de minutos está a `module * cannon_leaves * (1 + primera) / 2`, donde `primera` es 3 en una carátula de doce horas y 4 en una de veinticuatro. El segundo par debe cubrir la misma distancia con otros números, así que su módulo no es redondo: `family.py` lo calcula.

Tres por cuatro son doce: la rueda de minutos gira a un tercio de la velocidad del minutero, y la de horas a un cuarto de esa. En una carátula de 24 horas son cuatro por seis.

El piñón de cañón sólo aprieta su eje por fricción. Así se pone en hora un reloj: gira el minutero y las tres piezas lo siguen, mientras el rodaje de atrás conserva su marcha. El asiento del minutero tiene dos caras planas, para que entre de una sola manera.
""")
CODE = '''
FIRST, SECOND = (3, 4) if dial_hours < 18 else (4, 6)
MINUTE_TEETH, HOUR_TEETH = FIRST * cannon_leaves, SECOND * minute_leaves
APART = module * (cannon_leaves + MINUTE_TEETH) / 2.0       # centre arbor to post
INNER = 2.0 * APART / (minute_leaves + HOUR_TEETH)          # module of the second pair
GAP = 0.6                                                   # between the two levels
UP = thickness + GAP                                        # lower face of the hour wheel
CANNON = arbor_dia + 2.0 * wall
TOP = UP + thickness + hour_pipe                            # top of the hour pipe


def cannon_pinion():
    body = flat(clock_pinion_outline(cannon_leaves, module, MINUTE_TEETH), thickness)
    body = body.union(disc(CANNON, TOP + minute_seat - thickness / 2.0, thickness / 2.0))
    flat_at = CANNON / 2.0 - 0.45 * wall
    for side in (-1.0, 1.0):
        body = body.cut(cq.Workplane("XY").box(wall, 2.0 * CANNON, minute_seat, centered=(True, True, False)).translate((side * (flat_at + wall / 2.0), 0, TOP + 0.4)))
    return drill(body, arbor_dia)


def minute_wheel():
    body = flat(clock_wheel_outline(MINUTE_TEETH, module, cannon_leaves), thickness)
    leaves = flat(clock_pinion_outline(minute_leaves, INNER, HOUR_TEETH), 1.5 * thickness + GAP + 0.4, thickness / 2.0)
    return drill(body.union(leaves), post_dia + play)


def hour_wheel():
    body = flat(clock_wheel_outline(HOUR_TEETH, INNER, minute_leaves), thickness, UP)
    pipe = CANNON + 2.0 * play + 2.0 * wall
    return drill(body.union(disc(pipe, thickness / 2.0 + hour_pipe, UP + thickness / 2.0)), CANNON + 2.0 * play)
'''
