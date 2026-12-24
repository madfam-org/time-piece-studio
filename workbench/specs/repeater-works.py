NAME = ("Repeater Works", "Repetición de minutos")
DESC = ("How a watch tells the time in the dark. Push a lever and three toothed racks fall, each until its beak meets a snail: the hours, the quarters and the minutes. One ridge on the arbor then brings them home one after another, and their teeth trip two hammers: low notes for the hours, two notes for each quarter, high notes for the minutes. A governor inside a cup keeps the pace.",
        "Cómo dice un reloj la hora en la oscuridad. Se empuja una palanca y caen tres cremalleras, cada una hasta que su pico toca un caracol: las horas, los cuartos y los minutos. Una cresta en el eje las regresa una tras otra, y sus dientes disparan dos martillos: notas graves para las horas, dos notas para cada cuarto, notas agudas para los minutos. Un regulador dentro de una copa lleva el paso.")
BENEFIT = ("Lets anyone read the time by ear, and see where each note comes from.",
           "Permite leer la hora con el oído, y ver de dónde sale cada nota.")
TAGS = ["repeater", "minute-repeater", "striking", "snail", "rack", "hammer", "gong", "governor", "watch"]
MODES = """
quarter_snail | Quarter snail | Caracol de los cuartos | #d1a24a | Four steps, one turn in an hour | Cuatro escalones, una vuelta por hora
minute_snail | Minute snail | Caracol de los minutos | #e0bd6b | Four arms of fifteen steps | Cuatro brazos de quince escalones
hour_rack | Hour rack | Cremallera de las horas | #5a7ba6 | Twelve teeth for the low hammer | Doce dientes para el martillo grave
quarter_rack | Quarter rack | Cremallera de los cuartos | #6f8f76 | Two rows of three teeth, for both hammers | Dos hileras de tres dientes, para los dos martillos
minute_rack | Minute rack | Cremallera de los minutos | #7c6a9c | Fourteen teeth for the high hammer | Catorce dientes para el martillo agudo
drive_arbor | Drive arbor | Eje motor | #4d5b6b | Its ridge picks up the racks in their order | Su cresta recoge las cremalleras en su orden
push_lever | Push lever | Palanca de mando | #8f5f3f | The thumb winds the spring with it | Con ella el pulgar da cuerda al resorte
low_hammer | Low hammer | Martillo grave | #c0504d | Trips on the two lower rows of teeth | Lo disparan las dos hileras de abajo
high_hammer | High hammer | Martillo agudo | #d98a6a | Trips on the two upper rows | Lo disparan las dos hileras de arriba
low_gong | Low gong | Timbre grave | #a7b0ba | A long bent wire on its foot | Un alambre largo y curvo en su pie
high_gong | High gong | Timbre agudo | #c3c9cf | A shorter wire | Un alambre más corto
governor_rotor | Governor | Regulador | #b98f3e | Two weights on thin arms that spread as it turns | Dos pesas en brazos delgados que se abren al girar
governor_cup | Governor cup | Copa del regulador | #59636e | The weights rub inside it | Las pesas rozan por dentro
"""
PARAMS = """
#size | Size | Tamaño
snail_dia | 80 | 60..200/1 | Snails | Caracoles | Largest diameter; racks, hammers and gongs follow it | Diámetro mayor; cremalleras, martillos y timbres lo siguen
wire | 2 | 1..6/0.1 | Gongs | Timbres | Thickness of the wire | Grueso del alambre
low_turn | 310° | 120..330/5 | Low gong | Timbre grave | How far round it goes; longer sounds lower | Cuánto rodea; más largo suena más grave
high_turn | 250° | 100..330/5 | High gong | Timbre agudo | How far round it goes | Cuánto rodea
#make | Making | Fabricación
thickness | 2.4 | 1.6..8/0.1 | Thickness | Espesor | Of snails, racks and hammers | De caracoles, cremalleras y martillos
gap | 0.6 | 0.3..2/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
post_dia | 3.6 | 2..9/0.1 | Posts | Postes | What the parts turn on | Donde giran las piezas
play | 0.15 | 0.1..0.4/0.05 | Play | Juego | Of the posts and the arbor | De los postes y del eje
"""
RULES = """
0.09 * snail_dia >= post_dia / 2 + play + 1.4 ;; The posts are too thick for this arbor ;; Los postes son muy gruesos para este eje
0.0025 * snail_dia >= play ;; The play is too large for these teeth ;; El juego es muy grande para estos dientes
wire <= 1.2 * thickness ;; The gongs are too thick for their level ;; Los timbres son muy gruesos para su nivel
0.045 * snail_dia >= wire ;; The gongs are too thick for this size ;; Los timbres son muy gruesos para este tamaño
low_turn >= high_turn ;; The low gong has to be the longer one ;; El timbre grave tiene que ser el más largo
"""
PRESETS = """
large | minute_rack | Large model | Modelo grande | snail_dia=140, wire=3.2, thickness=4, gap=0.8, post_dia=6, play=0.25
"""
IFACES = """
minutes | Minute axis | Eje de los minutos | hinge | post_dia | motion-work
hour_snail | Hour snail | Caracol de las horas | spline | snail_dia | striking-works
posts | Posts | Postes | bolt_pattern | post_dia, snail_dia | movement-plates
spring | Arbor | Eje | hinge | post_dia, snail_dia | mainspring-barrel
"""
PARTS = "clock_teeth clock_wheels clock_bars"
FRAME = ("millimetres, +z toward the viewer, the minute axis at the origin, every part drawn silent: racks and arbor home, hammers just off the gongs. The racks turn round a post to the upper left. The governor lies below by itself.",
         "milímetros, +z hacia quien mira, el eje de los minutos en el origen, cada pieza dibujada en silencio: cremalleras y eje en su sitio, los martillos apenas separados de los timbres. Las cremalleras giran en un poste arriba a la izquierda. El regulador queda abajo, aparte.")
FIT = ("""
**Pushing.** The lever turns the arbor back by a quarter turn and winds its spring. Nothing holds the racks any more, and light springs of their own bring each beak down on its snail. The hour rack works with the `hour_snail` of `striking-works` at the same `snail_dia`, `thickness` and `gap`, on a post of its own and seated a hair lower than the rack's beak, so that its hub stays clear.

**Sounding.** Let go, and the arbor comes back. Its ridge runs in a wide slot in each hub. The slot of the hour rack ends first, so the hours sound first: as many teeth pass the low hammer as steps were missing. The slot of the quarters ends next, then the one of the minutes. At 12:59 that is twelve low notes, three double ones and fourteen high ones.

**The gongs** stand on their feet, screwed to the case, and touch nothing else. The hammers rest a hair's breadth away on a stop.

**The governor** belongs on the last axis of a small train driven by the arbor. The faster it turns, the harder its weights rub.

**Left out:** the piece that keeps the minutes right in the last seconds of a quarter, and the one that lets nothing sound unless the lever was pushed all the way.
""", """
**Al empujar.** La palanca regresa el eje un cuarto de vuelta y le da cuerda a su resorte. Ya nada detiene las cremalleras, y sus propios resortes suaves bajan cada pico sobre su caracol. La cremallera de las horas trabaja con el `hour_snail` de `striking-works` con los mismos `snail_dia`, `thickness` y `gap`, en un poste propio y apenas más abajo que el pico, para que su cubo no estorbe.

**Al sonar.** Se suelta, y el eje regresa. Su cresta corre en una ranura ancha en cada cubo. La ranura de las horas termina primero, así que primero suenan las horas: pasan por el martillo grave tantos dientes como escalones faltaban. Luego termina la de los cuartos, y al final la de los minutos. A las 12:59 son doce notas graves, tres dobles y catorce agudas.

**Los timbres** se apoyan en sus pies, atornillados a la caja, y no tocan nada más. Los martillos descansan en un tope, a un pelo de distancia.

**El regulador** va en el último eje de un tren pequeño movido por el eje motor. Mientras más rápido gira, más fuerte rozan sus pesas.

**Lo que falta:** la pieza que mantiene bien los minutos en los últimos segundos de un cuarto, y la que no deja sonar nada si la palanca no se empujó hasta el fondo.
""")
CODE = '''
R = snail_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
HOLE = post_dia + play
TAIL = 1.35 * R                               # from the racks' post to the ends of their beaks
POST = (-TAIL, 0.72 * R)
HOURS = math.degrees(0.62 * R / 11.0 / TAIL)  # one step, seen from that post: the same as in striking-works
QUARTERS = math.degrees(0.15 * R / TAIL)
MINUTES = math.degrees(0.042 * R / TAIL)
LAND = {"h": 0.25, "q": 0.1, "m": 0.2}        # each rack falls this part of a step too far
REACH = 2.2 * R                               # radius of the teeth
HIGH = 0.05 * R                               # their height
DIP = 0.034 * R                               # how deep the hammers' noses hang among them
PAUSE = 5.0
AFTER_Q = 3.0 * QUARTERS + PAUSE              # the arbor's turn after which the quarters have sounded
AFTER_M = AFTER_Q + 14.0 * MINUTES + PAUSE
HOME = AFTER_M + 4.0                          # and where it stops
BACK = -13.0 * HOURS - 1.0                    # how far the lever brings it back
AXLE = 0.18 * R                               # radius of the arbor, and of its ridge
RIDGE = 0.26 * R
HUB = 0.4 * R
KEY = 200.0                                   # where the ridge stands when the hours have sounded
HALF = 9.0                                    # half its width, in degrees
SPARE = 1.6 * play                            # room round the ridge
NOSE = 78.0                                   # the hammers' noses, seen from the racks' post
LEAN = 58.0                                   # how far the noses' arms lean from the radius
NOSE_ARM = 0.42 * R
OFF = NOSE + math.degrees(DIP / math.tan(math.radians(LEAN)) / REACH) + 0.12     # a tooth has let go here
FAR_HOUR = -170.0                             # the hour snail, turned round the racks' post


def there(radius, degrees):
    x, y = polar(radius, degrees)
    return (POST[0] + x, POST[1] + y)


def beak(k, step, land):
    """Where a beak's end lies after falling k steps."""
    first = math.degrees(math.asin(0.262 / 1.35)) + land * step
    return there(TAIL + 0.036 * R, first - (k + land) * step)


def snail(places, degrees):
    """A step for each place in turn; it turns clockwise by `degrees` from one to the next. Each begins half a minute early."""
    polars = [(math.hypot(x, y), math.degrees(math.atan2(y, x)) + degrees * k) for k, (x, y) in enumerate(places)]
    edges = [a - 3.0 for _, a in polars]
    edges.append(edges[0] + 360.0)
    out = []
    for (r, _), a, b in zip(polars, edges, edges[1:]):
        n = max(1, int((b - a) / 5.0))
        out += [polar(r, a + (b - a) * i / n) for i in range(n + 1)]
    return out


def quarter_snail():
    body = flat(snail([beak(k, QUARTERS, LAND["q"]) for k in range(4)], 90.0), T).union(disc(2.4 * post_dia, 2.0 * LEVEL, 0.0))
    return drill(body, HOLE)


def minute_snail():
    """Shown at the full hour, with the first step of the first arm at the top."""
    places = [beak(k % 15, MINUTES, LAND["m"]) for k in range(60)]
    return drill(flat(snail(places, 6.0), T, 2.0 * LEVEL), HOLE)


def teeth_row(step, count, z, sooner=0.0):
    """A spoke with teeth at its end. Their steep faces look to the left; as the rack comes home, moving left, each trips a nose once."""
    first = OFF + (0.5 + sooner) * step
    edge = [there(REACH - HIGH, first - step)]
    for k in range(count):
        edge += [there(REACH, first + k * step - 0.02 * step), there(REACH, first + k * step), there(REACH - HIGH, first + k * step + 0.04 * step)]
    last = first + (count - 1) * step + 2.0
    edge.append(there(REACH - HIGH, last))
    inner = [there(REACH - 0.2 * R, last - (last - first + step) * k / 10.0) for k in range(11)]
    return flat(edge + inner, T, z).union(capsule(there(0.3 * R, 0.5 * (first - step + last)), there(REACH - 0.14 * R, 0.5 * (first - step + last)), 0.13 * R, T, z))


def hub_slot(after, low, high):
    """The hub's bore, with the slot in which the arbor's ridge runs before it takes the rack along."""
    end = KEY + HALF + after + 0.3
    long = HOME - BACK + 2.0 * HALF + 4.0     # even for a rack that stays behind
    slot = sector(0.5 * AXLE, RIDGE + SPARE, end - long, end, high - low + 2.0, low - 1.0)
    return slot.union(disc(2.0 * AXLE + play, high - low + 2.0, low - 1.0)).translate((POST[0], POST[1], 0))


def rack(rows, tail, tip, drawn, low, after):
    """Rows of teeth, a hub, and a tail with its beak one level lower."""
    body = disc(2.0 * HUB, low[1] - low[0], low[0], *POST)
    for row in rows:
        body = body.union(row)
    a = math.degrees(math.atan2(tip[1] - POST[1], tip[0] - POST[0]))
    ox, oy = polar(1.0, a + 90.0)
    ax, ay = polar(1.0, a)
    point = lambda along, up: (tip[0] + ax * along * R + ox * up * R, tip[1] + ay * along * R + oy * up * R)
    blade = [point(-0.008, 0.0), point(0.008, 0.0), point(0.014, 0.17), point(0.045, 0.21), point(0.045, 0.3), point(-0.045, 0.3), point(-0.045, 0.21), point(-0.014, 0.17)]
    body = body.union(flat(blade, LEVEL + T, tail - LEVEL)).union(capsule(there(0.3 * R, a + 5.0), point(0.0, 0.25), 0.1 * R, T, tail))
    body = body.cut(hub_slot(after, *low))
    return body.rotate((POST[0], POST[1], 0), (POST[0], POST[1], 1), drawn)


def hour_rack():
    a = 7.5 * HOURS + FAR_HOUR
    first = there(TAIL, a)
    ox, oy = polar(0.06 * R, a - 90.0)          # striking-works feels with a round pin of this radius
    return rack([teeth_row(HOURS, 12, 0.0)], 0.0, (first[0] + ox, first[1] + oy), HOME, (0.0, T), 0.0)


def quarter_rack():
    rows = [teeth_row(QUARTERS, 3, LEVEL), teeth_row(QUARTERS, 3, 2.0 * LEVEL, 0.4)]
    return rack(rows, LEVEL, beak(-LAND["q"], QUARTERS, LAND["q"]), HOME - AFTER_Q, (LEVEL, 2.0 * LEVEL + T), AFTER_Q)


def minute_rack():
    return rack([teeth_row(MINUTES, 14, 3.0 * LEVEL)], 3.0 * LEVEL, beak(-LAND["m"], MINUTES, LAND["m"]), HOME - AFTER_M, (3.0 * LEVEL, 3.0 * LEVEL + T), AFTER_M)


SQUARE = 1.32 * AXLE


def drive_arbor():
    high = 3.0 * LEVEL + T + 0.5 * G
    body = disc(2.0 * AXLE, high + 0.4 * G).union(sector(0.5 * AXLE, RIDGE, KEY + HOME - HALF, KEY + HOME + HALF, high, 0.0))
    body = body.union(cq.Workplane("XY").box(SQUARE, SQUARE, T + 0.7 * G, centered=(True, True, False)).translate((0, 0, 4.0 * LEVEL - 0.2 * G)))
    return drill(body, HOLE).translate((POST[0], POST[1], 0))


def push_lever():
    """At the front; the thumb brings it clockwise."""
    long, z = 2.7 * R, 4.0 * LEVEL + 0.3 * G
    side = SQUARE + play
    body = disc(2.0 * HUB, T, z).union(capsule((0, 0), (long, 0), 0.24 * R, T, z)).union(cq.Workplane("XY").box(0.3 * R, 0.6 * R, 3.0 * T, centered=(True, True, False)).translate((long, 0, z)))
    body = body.cut(cq.Workplane("XY").box(side, side, T + 2.0, centered=(True, True, False)).translate((0, 0, z - 1.0)))
    return body.rotate((0, 0, 0), (0, 0, 1), 270.0).translate((POST[0], POST[1], 0))


U, V = polar(1.0, NOSE), polar(1.0, NOSE + 90.0)          # outward and to the left, at the noses
TIP = there(REACH - DIP, NOSE)
HAMMERS = tuple(TIP[i] + NOSE_ARM * (math.cos(math.radians(LEAN)) * U[i] - math.sin(math.radians(LEAN)) * V[i]) for i in (0, 1))
HEAD = 0.11 * R


def hammer(long, degrees, z):
    """A nose among the teeth, a hub on the hammers' post and a head just inside its gong."""
    at = lambda left, up: (TIP[0] + left * R * V[0] + up * R * U[0], TIP[1] + left * R * V[1] + up * R * U[1])
    nose = flat([at(0.0, 0.0), at(0.008, 0.0), at(0.05, 0.075), at(0.05, 0.16), at(-0.05, 0.16), at(0.0, 0.075)], LEVEL + T, z)
    x, y = HAMMERS
    end = head_place(long, degrees)
    body = nose.union(capsule(at(0.0, 0.14), (x, y), 0.08 * R, LEVEL + T, z)).union(disc(0.34 * R if 0.34 * R > HOLE + 2.0 else HOLE + 2.0, LEVEL + T, z, x, y))
    body = body.union(capsule((x, y), end, 0.1 * R, T, z)).union(disc(2.0 * HEAD, LEVEL + T, z, *end))
    return drill(body, HOLE, x, y)


def head_place(long, degrees):
    x, y = polar(long, NOSE - 90.0 + degrees)
    return (HAMMERS[0] + x, HAMMERS[1] + y)


LOW, HIGHER = (1.15 * R, 8.0), (0.8 * R, 14.0)            # the hammers' arms: length and outward lean


def low_hammer():
    return hammer(*LOW, 0.0)


def high_hammer():
    return hammer(*HIGHER, 2.0 * LEVEL)


def gong(arm, z, turn):
    """A wire bent round the racks' post, starting at its foot, beside the hammer's head."""
    x, y = head_place(*arm)
    radius = math.hypot(x - POST[0], y - POST[1]) + HEAD + 0.015 * R + wire / 2.0
    start = math.degrees(math.atan2(y - POST[1], x - POST[0])) - 24.0
    n = int(turn / 7.5)
    bar = bent_bar([bar_corners(radius, start - 3.0 + turn * k / n, z + (LEVEL + T) / 2.0, wire, wire) for k in range(n + 1)])
    foot = cq.Workplane("XY").box(0.42 * R, 0.3 * R, LEVEL + T, centered=(True, True, False)).cut(disc(HOLE, 3.0 * LEVEL, -1.0, 0.1 * R, 0.0))
    fx, fy = polar(radius + 0.13 * R, start - 5.0)
    body = bar.union(foot.rotate((0, 0, 0), (0, 0, 1), start - 5.0).translate((fx, fy, z)))
    return body.translate((POST[0], POST[1], 0))


def low_gong():
    return gong(LOW, 0.0, low_turn)


def high_gong():
    return gong(HIGHER, 2.0 * LEVEL, high_turn)


GOVERNOR = (0.0, -3.6 * R)
CUP = 0.62 * R


def governor_rotor():
    """Each arm runs round a third of a turn, so that it can bend."""
    thin = max(0.6, 0.022 * R)
    body = disc(0.32 * R if 0.32 * R > HOLE + 2.0 else HOLE + 2.0, T)
    for s in (0.0, 180.0):
        path = [polar(0.12 * R + (0.46 * R - 0.12 * R) * k / 12.0, s + 150.0 * k / 12.0) for k in range(13)]
        for a, b in zip(path, path[1:]):
            body = body.union(capsule(a, b, thin, T))
        body = body.union(sector(0.38 * R, CUP - 0.05 * R, s + 140.0, s + 195.0, T, 0.0))
    return drill(body, HOLE).translate((GOVERNOR[0], GOVERNOR[1], 0))


def governor_cup():
    wall = max(1.0, 0.05 * R)
    body = turned([(HOLE / 2.0, -G - wall), (CUP + wall, -G - wall), (CUP + wall, T), (CUP, T), (CUP, -G), (HOLE / 2.0, -G)])
    return body.translate((GOVERNOR[0], GOVERNOR[1], 0))
'''
