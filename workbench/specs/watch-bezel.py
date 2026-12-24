NAME = ("Watch Bezel", "Bisel de reloj")
DESC = ("The ring round the glass that the wearer turns. It snaps over the case and clicks from place to place on a spring, one way only or both ways. Four scales go with it: minutes already spent under water, speed over a measured distance, and the two halves of a slide rule that multiplies and divides.",
        "El aro alrededor del cristal que gira quien usa el reloj. Entra a presión en la caja y avanza de clic en clic sobre un muelle, en un solo sentido o en los dos. Lleva cuatro escalas: los minutos que ya pasaron bajo el agua, la velocidad en una distancia medida, y las dos mitades de una regla de cálculo que multiplica y divide.")
BENEFIT = ("It times a dose, a parking meter or a pot on the stove with no battery and no screen, and it can be read by touch.",
           "Mide el tiempo de una medicina, de un estacionamiento o de una olla sin batería ni pantalla, y se puede leer con los dedos.")
TAGS = ["bezel", "rotating-bezel", "dive", "tachymeter", "slide-rule", "click-spring", "ratchet", "watch"]
MODES = """
bezel_ring | Bezel | Bisel | #4a5563 | Turns on the case; a ring of teeth inside its foot | Gira sobre la caja; lleva un aro de dientes en su base
click_spring | Click spring | Muelle de clic | #c0504d | Two long blades with a nose at each end | Dos hojas largas con una nariz en cada punta
case_seat | Seat on the case | Asiento de la caja | #a7b0ba | What the bezel snaps on to | Donde entra a presión el bisel
dive_insert | Minutes scale | Escala de minutos | #2f5d8a | A mark to set, and the minutes since | Una marca para fijar, y los minutos desde entonces
speed_insert | Speed scale | Escala de velocidad | #3d4650 | Seconds for one kilometre read as kilometres an hour | Los segundos de un kilómetro leídos en kilómetros por hora
rule_insert | Slide rule, turning half | Regla de cálculo, mitad que gira | #6b7f94 | Goes in the bezel | Va en el bisel
rule_scale | Slide rule, fixed half | Regla de cálculo, mitad fija | #dfe4ea | Goes on the case, inside the other | Va en la caja, dentro de la otra
"""
PARAMS = """
#bezel | Bezel | Bisel
bezel_dia | 160 | 80..320/1 | Outside | Diámetro exterior | Of the bezel | Del bisel
height | 14 | 8..40/0.5 | Height | Altura | Of the bezel | Del bisel
grips | 40# | 16..90/1 | Notches | Muescas | On the edge, for the fingers | En el borde, para los dedos
clicks | 120# | 48..180/12 | Clicks | Clics | In one turn | En una vuelta
one_way | 1# | 0..1/1 | One way only | Un solo sentido | 1 turns anticlockwise only, 0 turns both ways | 1 gira sólo al revés de las manecillas, 0 en los dos sentidos
#scale | Scales | Escalas
insert_width | 18 | 8..40/0.5 | Width | Ancho | Of the ring that carries the scale | Del aro que lleva la escala
insert_thick | 2.4 | 1.2..5/0.1 | Thickness | Espesor | Of the scales | De las escalas
figure_size | 7 | 2.5..16/0.5 | Figures | Números | Their height | Su altura
engraving | 0.6 | 0.3..1.5/0.1 | Engraving | Grabado | Depth of marks and figures | Profundidad de marcas y números
#works | Click | Clic
blade | 1.6 | 0.8..3/0.1 | Blade | Hoja | Thickness of the spring | Grueso del muelle
spring_high | 3 | 1.5..8/0.1 | Spring height | Altura del muelle | Along the axis | A lo largo del eje
play | 0.25 | 0.1..0.6/0.05 | Play | Juego | Between the bezel and its seat | Entre el bisel y su asiento
"""
RULES = """
0.4775 * bezel_dia - 1.2 - insert_width >= 0.25 * bezel_dia ;; The scale is too wide for this bezel ;; La escala es muy ancha para este bisel
insert_width >= 2.1 * figure_size ;; The figures do not fit on the scale ;; Los números no caben en la escala
0.25 * (0.4775 * bezel_dia - 1.2 - 0.5 * insert_width) >= 2.1 * figure_size ;; The figures would run into each other ;; Los números se encimarían
insert_width >= blade + 3 * play + 2.6 * 0.5 * bezel_dia / clicks * 2 + 2 ;; The spring and its teeth do not fit under this scale ;; El muelle y sus dientes no caben bajo esta escala
height >= insert_thick + spring_high + 5 * play + 3.8 ;; The bezel is too low for its spring and its scale ;; El bisel es muy bajo para su muelle y su escala
insert_thick >= engraving + 0.6 ;; The engraving would go through the scale ;; El grabado atravesaría la escala
1.1 * bezel_dia / clicks >= 1.6 * play ;; The teeth are too small for this play ;; Los dientes son muy chicos para este juego
"""
PRESETS = """
kitchen | bezel_ring | Kitchen timer ring | Aro de cocina | bezel_dia=220, height=20, grips=24, clicks=60, insert_width=30, insert_thick=3, figure_size=10, blade=2, spring_high=4, play=0.35
"""
IFACES = """
seat | Seat | Asiento | snap | bezel_dia, play | watch-case
click | Click | Clic | spline | clicks, bezel_dia
scale_seat | Scale seat | Asiento de la escala | pocket | insert_width, insert_thick
glass | Opening | Abertura | pocket | bezel_dia, insert_width | watch-dial
"""
PARTS = "clock_teeth clock_wheels clock_marks"
FRAME = ("millimetres, +z toward the viewer, twelve o'clock toward +y. Every part lies where it works, on one axis: the case's face is z = 0, the spring lies on it, the bezel turns over both and carries its scale level with its top.",
         "milímetros, +z hacia quien mira, las doce hacia +y. Cada pieza está donde trabaja, en un solo eje: la cara de la caja es z = 0, el muelle descansa en ella, y el bisel gira sobre los dos y lleva su escala al ras de su borde.")
FIT = ("""
Lay the spring round the seat with its key in the slot, and press the bezel down until it snaps. One of the three scales goes in the bezel. For the slide rule, glue the fixed half on the seat as well.

**Why it turns one way.** A diver sets the mark at the minute hand and reads the minutes under water. If a knock could turn the bezel forward, the dive would look shorter than it was. Backward it only looks longer, and that is safe.

**Reading a speed.** Start timing at one end of a measured kilometre. At the other end the seconds hand points at the kilometres an hour. It works for anything counted per hour.

**The slide rule.** Turn the 10 of the outer half to the first number on the inner half. Over the second number on the outer half stands the product, on the inner one. The place of the decimal point is yours to keep.

**Not for diving.** This is a model. Do not trust your life to it.
""", """
Pon el muelle alrededor del asiento con su llave en la ranura y aprieta el bisel hasta que entre. En el bisel va una de las tres escalas. Para la regla de cálculo, pega también la mitad fija en el asiento.

**Por qué gira en un solo sentido.** Quien bucea pone la marca en la manecilla de los minutos y lee los minutos bajo el agua. Si un golpe pudiera girar el bisel hacia adelante, la inmersión parecería más corta de lo que fue. Hacia atrás sólo parece más larga, y eso es seguro.

**Leer una velocidad.** Empieza a medir en un extremo de un kilómetro conocido. En el otro extremo la manecilla de los segundos señala los kilómetros por hora. Sirve para todo lo que se cuenta por hora.

**La regla de cálculo.** Lleva el 10 de la mitad de afuera al primer número de la mitad de adentro. Frente al segundo número de la mitad de afuera queda el producto, en la de adentro. El lugar del punto decimal lo llevas tú.

**No es para bucear.** Es un modelo. No le confíes tu vida.
""")
CODE = '''
R = bezel_dia / 2.0
NOTCH = 0.03 * R
SEAT = R - 0.045 * R - 1.2                    # where the scale's seat ends, radius
BORE = SEAT - insert_width                    # the bezel's bore; the scale is as wide as the ledge
POST = BORE - play                            # the seat's wall
STEP = 360.0 / clicks
DEPTH = 0.4 * 2.0 * math.pi * BORE / clicks   # of a tooth
BLADE_IN = POST + DEPTH + 2.0 * play          # room for the nose to give way
TIP = BLADE_IN + blade + play
ROOT = TIP + DEPTH
SNAP = 2.0 * play + 0.3
RIB = spring_high + play + 1.0                # where the seat's rib begins
LEDGE = height - insert_thick
OPEN = POST - 0.8 * insert_width              # the opening for the glass
KEY = 0.24 * insert_width
NOSES = (-60.0, 240.0)


def bezel_ring():
    c = min(0.6, 0.2 * insert_thick)
    body = turned([(BORE, play), (R, play), (R, height - c), (R - c, height), (SEAT, height), (SEAT, LEDGE), (BORE, LEDGE),
                   (BORE, RIB + 2.0 * SNAP + 0.4), (BORE + SNAP, RIB + SNAP + 0.4), (BORE + SNAP, RIB + SNAP), (BORE, RIB)])
    teeth = saw_outline(clicks, ROOT, TIP) if one_way else star_outline(clicks, ROOT, TIP)
    body = body.cut(flat(teeth, spring_high + 2.0 * play, 0.0))
    size = min(0.62 * 2.0 * math.pi * R / grips, 0.3 * R)
    for k in range(grips):
        a, r = 2.0 * math.pi * (k + 0.5) / grips, R + size / 2.0 - NOTCH
        body = body.cut(disc(size, height + 2.0, -1.0, r * math.cos(a), r * math.sin(a)))
    return body


def nose(at):
    """A tooth of the spring, drawn in the gap that begins (or, both ways, lies) at angle `at`."""
    mid = BLADE_IN + blade / 2.0
    if one_way:
        way = [(ROOT - play, 0.95), (ROOT - 1.2 * play, 0.84), (TIP - 1.2 * play, 0.0), (mid, -1.4), (mid, -0.6), (mid, 0.2), (mid, 0.95)]
    else:
        way = [(ROOT - 1.4 * play, 0.0), (TIP - play, -0.42), (mid, -0.85), (mid, 0.0), (mid, 0.85), (TIP - play, 0.42)]
    return flat([polar(r, at + u * STEP) for r, u in way], spring_high)


def click_spring():
    body = sector(BLADE_IN, BLADE_IN + blade, NOSES[0] - 1.5 * STEP, NOSES[1] + 1.2 * STEP, spring_high)
    for at in NOSES:
        body = body.union(nose(at))
    foot = cq.Workplane("XY").box(4.0 * blade, BLADE_IN + 0.5 * blade - POST + KEY - play, spring_high, centered=(True, False, False))
    return body.union(foot.translate((0, POST - KEY + play, 0)))


def case_seat():
    low = -max(2.0, 0.03 * R)
    body = turned([(OPEN, low), (0.96 * R, low), (0.96 * R, 0.0), (POST, 0.0), (POST, RIB), (POST + SNAP, RIB + SNAP), (POST + SNAP, RIB + SNAP + 0.4),
                   (POST, RIB + 2.0 * SNAP + 0.4), (POST, LEDGE), (OPEN, LEDGE)])
    slot = cq.Workplane("XY").box(4.0 * blade + 2.0 * play, KEY + 1.0, spring_high + play, centered=(True, False, False))
    return body.cut(slot.translate((0, POST - KEY, 0)))


def scale_ring(inner, outer):
    return tube(2.0 * outer, 2.0 * inner, insert_thick, LEDGE)


def engrave(body, marks, words, edge, sense, size):
    """Cut marks (clock angle, length) from `edge` toward `sense`, and words (clock angle, text) behind them."""
    z, deep, wide = height - engraving, engraving + 1.0, max(0.5, 0.012 * R)
    long = 0.26 * insert_width
    tools = None
    for clock, part in marks:
        mark = capsule(dial_point(edge + sense * 0.8 * wide, clock), dial_point(edge + sense * part * long, clock), wide, deep, z)
        tools = mark if tools is None else tools.add(mark)
    for clock, text in words:
        x, y = dial_point(edge + sense * (long + 0.75 * size + 0.4), clock)
        tools.add(cq.Workplane("XY").text(text, size, deep, font=DIAL_FONT, kind="bold", combine=False).rotate((0, 0, 0), (0, 0, 1), -clock).translate((x, y, z)))
    return body.cut(tools)


RING = (BORE + 0.2, SEAT - 0.5 * play)


def dive_insert():
    """A triangle to set at the minute hand, every minute of the first quarter, then every five."""
    body = scale_ring(*RING)
    marks = [(6.0 * m, 1.0 if m % 5 == 0 else 0.6) for m in range(1, 60) if m % 10 and (m < 15 or m % 5 == 0)]
    marks += [(60.0 * k, 0.75) for k in range(1, 6)]
    body = engrave(body, marks, [(60.0 * k, str(10 * k)) for k in range(1, 6)], RING[0], 1.0, figure_size)
    low, high, wide = RING[0] + 0.12 * insert_width, RING[1] - 0.12 * insert_width, 0.36 * insert_width
    return body.cut(flat([(0.0, low), (wide, high), (-wide, high)], engraving + 1.0, height - engraving))


SPEEDS = (60, 65, 70, 75, 80, 90, 100, 110, 120, 140, 160, 180, 200, 250, 300, 400)


def speed_insert():
    """The seconds hand stands at 6 degrees a second, so a speed stands at 21600 over itself."""
    places = [(21600.0 / v % 360.0, str(v)) for v in SPEEDS]
    return engrave(scale_ring(*RING), [(a, 1.0) for a, _ in places], places, RING[0], 1.0, figure_size)


def rule_places():
    numbers = [10 + k for k in range(10)] + [20 + 2 * k for k in range(10)] + [40 + 5 * k for k in range(12)]
    words = (10, 12, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90)
    marks = [(360.0 * math.log10(n / 10.0), 1.0 if n in words else 0.6) for n in numbers] + [(360.0 * math.log10(2.5), 1.0)]
    return marks, [(360.0 * math.log10(n / 10.0), str(n)) for n in words]


def rule_insert():
    marks, words = rule_places()
    return engrave(scale_ring(*RING), marks, words, RING[0], 1.0, figure_size)


def rule_scale():
    marks, words = rule_places()
    return engrave(scale_ring(OPEN + 0.2, POST), marks, words, POST, -1.0, min(figure_size, 0.3 * insert_width))
'''
