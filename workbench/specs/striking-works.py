NAME = ("Striking Works", "Sonería de las horas")
DESC = ("How a clock knows how many times to strike. In one way, a snail with twelve steps on the hour hand's axis tells a toothed rack how far to fall, and a pallet gathers it back one tooth for each blow. In the older way, a wheel with notches further and further apart does the counting. Both lift the same hammer, and a fly beats the air to keep the blows even.",
        "Cómo sabe un reloj cuántas veces debe sonar. En una manera, un caracol de doce escalones en el eje de la manecilla de las horas le dice a una cremallera cuánto caer, y un dedo la recoge un diente por cada golpe. En la más antigua, una rueda con muescas cada vez más separadas lleva la cuenta. Las dos levantan el mismo martillo, y un volante bate el aire para que los golpes salgan parejos.")
BENEFIT = ("People who cannot see the dial can hear the hour, and here they can touch how it is counted.",
           "Quien no puede ver la carátula escucha la hora, y aquí puede tocar cómo se cuenta.")
TAGS = ["striking", "rack", "snail", "count-wheel", "gathering-pallet", "hammer", "bell", "fly", "clock"]
MODES = """
hour_snail | Hour snail | Caracol de las horas | #d1a24a | Twelve steps, one for each hour | Doce escalones, uno por hora
strike_rack | Rack | Cremallera | #5a7ba6 | Its tail falls on the snail and its teeth are gathered one by one | Su cola cae en el caracol y sus dientes se recogen uno por uno
rack_hook | Rack hook | Gancho de la cremallera | #7c6a9c | Keeps the teeth that have been gathered | Guarda los dientes ya recogidos
gathering_pallet | Gathering pallet | Dedo recogedor | #c0504d | One turn for each blow; its tail stops on the rack's pin | Una vuelta por golpe; su cola se detiene en el perno de la cremallera
count_wheel | Count wheel | Rueda contadora | #c98f5a | The older way: a notch after each hour's blows | La manera más antigua: una muesca después de los golpes de cada hora
count_lever | Count lever | Palanca contadora | #6f8f76 | Its blade feels for the notches | Su hoja busca las muescas
pin_wheel | Pin wheel | Rueda de pernos | #e0bd6b | Each pin lifts the hammer once | Cada perno levanta el martillo una vez
strike_hammer | Hammer | Martillo | #4d5b6b | Lifted by its tail, it falls by its own weight | Lo levantan por la cola y cae por su peso
strike_bell | Bell | Campana | #b98f3e | A bowl on a post | Un cuenco sobre un poste
fly | Fly | Volante de aire | #a7b0ba | Two vanes that slow the train | Dos aspas que frenan el tren
"""
PARAMS = """
#size | Size | Tamaño
snail_dia | 100 | 70..200/1 | Snail | Caracol | Its largest diameter; rack and levers follow it | Su diámetro mayor; la cremallera y las palancas lo siguen
halves | 0# | 0..1/1 | Half hours | Medias horas | 1 adds one blow at each half hour to the count wheel | 1 agrega un golpe en cada media hora a la rueda contadora
pins | 8# | 4..8/1 | Pins | Pernos | On the pin wheel | En la rueda de pernos
bell_dia | 80 | 40..200/1 | Bell | Campana | Its mouth | Su boca
bell_wall | 2 | 1.2..6/0.1 | Bell wall | Pared de la campana | Thickness at the lip | Espesor en el labio
#make | Making | Fabricación
thickness | 3 | 1.6..8/0.1 | Thickness | Espesor | Of wheels and levers | De ruedas y palancas
gap | 0.6 | 0.3..2/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
post_dia | 3.6 | 1.5..8/0.1 | Posts | Postes | What wheels and levers turn on | Donde giran ruedas y palancas
play | 0.2 | 0.1..0.5/0.05 | Play | Juego | Of the posts | De los postes
"""
RULES = """
0.038 * snail_dia >= post_dia / 2 + play / 2 + 0.7 ;; The posts are too thick for the gathering pallet of this size ;; Los postes son muy gruesos para el dedo recogedor de este tamaño
0.0075 * snail_dia >= 2 * play ;; The play is too large for these teeth ;; El juego es muy grande para estos dientes
bell_dia >= 14 * bell_wall ;; The bell is too thick to ring ;; La campana es muy gruesa para sonar
bell_dia >= 4 * post_dia + 8 ;; The bell is too small for its post ;; La campana es muy chica para su poste
"""
PRESETS = """
halves | count_wheel | With half hours | Con medias horas | halves=1
wall | strike_rack | Wall clock | Reloj de pared | snail_dia=74, thickness=2, gap=0.5, post_dia=2.4, play=0.15, bell_dia=60, bell_wall=1.6
"""
IFACES = """
hours | Hour axis | Eje de las horas | hinge | post_dia | motion-work
posts | Posts | Postes | bolt_pattern | post_dia, snail_dia | movement-plates
bell_post | Bell post | Poste de la campana | hinge | post_dia
"""
PARTS = "clock_teeth clock_wheels clock_cams"
FRAME = ("millimetres, +z toward the viewer, the hour hand's axis at the origin, every part drawn at rest: rack gathered, pallet stopped on its pin, hammer down. The count wheel and its lever take the place of snail and rack, on the same axis.",
         "milímetros, +z hacia quien mira, el eje de la manecilla de las horas en el origen, cada pieza dibujada en reposo: la cremallera recogida, el dedo detenido en su perno, el martillo abajo. La rueda contadora y su palanca ocupan el lugar del caracol y la cremallera, en el mismo eje.")
FIT = ("""
**The rack.** A few minutes before the hour the clock lifts the hook, and the rack falls until its tail meets the snail: one tooth at one o'clock, twelve at twelve. A light spring helps it. The train starts. With every turn the pallet gathers one tooth and the pin wheel gives one blow. When the last tooth is in, a pin on the rack stands in the way of the pallet's tail, and all is quiet. Because the snail turns with the hour hand, the count can never fall out of step.

**The count wheel.** It turns once in twelve hours while the bell sounds. As long as the blade of the lever rides on the rim, the clock goes on striking; when it drops into a notch, it stops. The spaces grow by one blow from hour to hour. If the hands are moved without letting it strike, it tells the wrong hour until it is brought round again.

**The pin wheel** needs one turn for as many turns of the pallet as it has pins.

**The fly** sits on the last axis, held by a light spring, so that it can run on a little when the train stops.
""", """
**La cremallera.** Unos minutos antes de la hora el reloj levanta el gancho, y la cremallera cae hasta que su cola toca el caracol: un diente a la una, doce a las doce. Un resorte suave la ayuda. El tren arranca. En cada vuelta el dedo recoge un diente y la rueda de pernos da un golpe. Cuando entra el último diente, un perno de la cremallera queda en el camino de la cola del dedo, y todo calla. Como el caracol gira con la manecilla de las horas, la cuenta nunca se desfasa.

**La rueda contadora.** Da una vuelta en doce horas de campanadas. Mientras la hoja de la palanca va sobre el borde, el reloj sigue sonando; cuando cae en una muesca, se detiene. Los espacios crecen un golpe de una hora a otra. Si se mueven las manecillas sin dejarlo sonar, dice la hora equivocada hasta que se vuelve a acomodar.

**La rueda de pernos** da una vuelta por cada tantas vueltas del dedo como pernos tiene.

**El volante** va en el último eje, sujeto con un resorte suave, para que siga girando un poco cuando el tren se detiene.
""")
CODE = '''
R = snail_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
HOLE = post_dia + play
ARM = 0.1 * R
FALL = 0.62 * R / 11.0                        # from one step of the snail to the next
TAIL = 1.35 * R                               # from the rack's post to the end of its tail
TOOTH = math.degrees(FALL / TAIL)             # one tooth, seen from that post
REACH = 2.2 * R                               # radius of the teeth
HIGH = 0.075 * R                              # their height
POST = (-TAIL, 0.72 * R)
FEELER = 0.06 * R                             # radius of the tail's end
HOME = 7.5 * TOOTH                            # the tail's angle at rest, over the level line
PALLET_AT = 70.0                              # the pallet and the hook, seen from the rack's post
HOOK_AT = 86.0
FINGER = 0.14 * R
PALLET = polar(REACH + FINGER - 0.62 * HIGH, PALLET_AT)
PALLET = (POST[0] + PALLET[0], POST[1] + PALLET[1])
LAND = 0.25                                   # the rack falls this much of a tooth too far
FIRST = HOOK_AT - TOOTH * 10.0                # a steep face of the teeth lies here, at rest


def there(point, radius, degrees):
    x, y = polar(radius, degrees)
    return (point[0] + x, point[1] + y)


def rod(points, z, width):
    out = None
    for a, b in zip(points, points[1:]):
        piece = capsule(a, b, width, T, z)
        out = piece if out is None else out.union(piece)
    return out


def feeler(hour):
    """Where the tail's end lies when the rack has fallen for `hour` blows."""
    return there(POST, TAIL, HOME - (hour + LAND) * TOOTH if hour else HOME)


def hour_snail():
    """The step of twelve o'clock looks up; the later the hour, the deeper the step. It turns clockwise."""
    radii = [math.hypot(*feeler(k)) - FEELER for k in range(12, 0, -1)]
    at = math.degrees(math.atan2(feeler(6)[1], feeler(6)[0]))
    body = flat(stepped(radii, at + 15.0), T).union(disc(4.0 * post_dia + 2.0, T + G, 0.0))
    return drill(body, HOLE)


PIN = (PALLET[0] + 0.36 * R, PALLET[1] - 0.05 * R)
RIGHT, LEFT = int(round((HOOK_AT - PALLET_AT) / TOOTH)) + 2, 14      # teeth on each side of the hook


def strike_rack():
    """The teeth lie on the snail's level. The tail passes one level higher, so that it can fall deep beside a high step."""
    first = HOOK_AT - RIGHT * TOOTH
    edge = []
    for k in range(RIGHT + LEFT):
        a = first + k * TOOTH
        edge += [there(POST, REACH - HIGH, a), there(POST, REACH, a - 0.03 * TOOTH), there(POST, REACH, a + 0.14 * TOOTH)]
    last = first + (RIGHT + LEFT) * TOOTH
    edge.append(there(POST, REACH - HIGH, last))
    inner = [there(POST, REACH - 0.28 * R, last - (last - first) * k / 12.0) for k in range(13)]
    body = flat(edge + inner, T).union(rod([there(POST, REACH - 0.2 * R, 0.5 * (first + last)), POST], 0.0, 1.2 * ARM)).union(disc(2.4 * ARM, LEVEL + T, 0.0, *POST))
    body = body.union(rod([POST, feeler(0)], LEVEL, 1.2 * ARM)).union(disc(2.0 * FEELER, LEVEL + T, 0.0, *feeler(0)))      # the tail passes over the snail, its pin reaches down
    body = body.union(rod([there(POST, REACH - 0.2 * R, first + 1.0), PIN], 0.0, 0.8 * ARM)).union(disc(0.8 * ARM, LEVEL + T, 0.0, *PIN))
    return drill(body, HOLE, *POST)


HOOK_POST = there(POST, REACH + 0.2 * R, HOOK_AT + 26.0)


def rack_hook():
    """Its nose lies behind a steep face; pressed at its far end it lets the rack fall."""
    at = HOOK_AT
    nose = [there(POST, r, at + a * TOOTH) for r, a in ((REACH - 0.8 * HIGH, -0.06), (REACH + 0.02 * R, -0.12), (REACH + 0.16 * R, -0.12), (REACH + 0.16 * R, -1.5), (REACH + 0.05 * R, -1.1), (REACH - 0.58 * HIGH, -0.3))]
    base = there(POST, REACH + 0.13 * R, at - 0.9 * TOOTH)
    body = flat(nose, T).union(rod([base, HOOK_POST, there(HOOK_POST, 0.45 * R, HOOK_AT + 100.0)], 0.0, 0.8 * ARM)).union(disc(2.2 * ARM, T, 0.0, *HOOK_POST))
    return drill(body, HOLE, *HOOK_POST)


STOPPED = 197.0                               # where the pallet's finger stands at rest


def gathering_pallet():
    """The finger works on the rack's level, the tail one level higher."""
    claw = [(FINGER, -0.003 * R), (FINGER, 0.005 * R), (FINGER - 0.075 * R, 0.047 * R), (0.0, 0.06 * R), (0.0, -0.05 * R), (FINGER - 0.075 * R, -0.016 * R)]
    body = disc(0.15 * R, LEVEL + T).union(flat(claw, T).rotate((0, 0, 0), (0, 0, 1), STOPPED))
    top = math.degrees(math.atan2(PIN[1] - PALLET[1], PIN[0] - PALLET[0])) + math.degrees(math.asin((0.04 + 0.03) * R / math.hypot(PIN[0] - PALLET[0], PIN[1] - PALLET[1]))) + 0.4
    x, y = polar(0.37 * R, top)
    body = body.union(capsule((0.0, 0.0), (x, y), 0.06 * R, T, LEVEL))
    return drill(body, HOLE).translate((PALLET[0], PALLET[1], 0))


BLOWS = 90 if halves else 78
NOTCH = 0.12 * R


def rests():
    """How many blows have sounded at each notch of the count wheel."""
    out, count = [0], 0
    for hour in range(1, 13):
        for blows in ([hour, 1] if halves else [hour]):
            count += blows
            out.append(count)
    return out[:-1]


def count_wheel():
    """Drawn after twelve o'clock's last blow, with that notch at the top."""
    wide = 0.62 * 360.0 / BLOWS
    body = disc(2.0 * R, T).cut(crossings(0.3 * R, 0.76 * R, 4, 0.14 * R, T + 2.0, -1.0))
    for count in rests():
        a = 90.0 + 360.0 * count / BLOWS
        body = body.cut(sector(R - NOTCH, R + 1.0, a - wide / 2.0, a + wide / 2.0, T + 2.0, -1.0))
    return drill(body, HOLE)


COUNT_POST = (-1.25 * R, R + 0.1 * R)


def count_lever():
    """The blade stands in a notch; the far end holds a pin of the train."""
    thin = 0.34 * 2.0 * math.pi * R / BLOWS
    low = R - 0.9 * NOTCH
    blade = flat([(-thin / 2.0, low), (thin / 2.0, low), (thin / 2.0, R + 0.02 * R), (thin / 2.0 + 0.03 * R, R + 0.07 * R), (thin / 2.0 + 0.03 * R, R + 0.2 * R), (-thin / 2.0 - 0.03 * R, R + 0.2 * R), (-thin / 2.0 - 0.03 * R, R + 0.07 * R), (-thin / 2.0, R + 0.02 * R)], T)
    body = rod([COUNT_POST, (-0.5 * R, 1.2 * R), (0.0, 1.2 * R), (0.7 * R, 1.3 * R), (0.74 * R, 1.13 * R)], 0.0, ARM).union(blade).union(disc(2.4 * ARM, T, 0.0, *COUNT_POST))
    return drill(body, HOLE, *COUNT_POST)


WHEEL = (1.0 * R, 3.4 * R)
CIRCLE = 0.36 * R                             # of the pins
PEG = 0.035 * R
HAMMER = (WHEEL[0] + 0.95 * R, WHEEL[1])
HIT = 0.07 * R                                # how deep the hammer's tail stands in the pins' way


def pin_wheel():
    """The pins stand up on the hammer's level. One has just let the hammer go."""
    body = disc(2.0 * (CIRCLE + 0.1 * R), T, -LEVEL).cut(crossings(0.12 * R, 0.27 * R, 4, 0.08 * R, T + 2.0, -LEVEL - 1.0))
    for k in range(pins):
        x, y = polar(CIRCLE, 14.0 + 360.0 * k / pins)
        body = body.union(disc(2.0 * PEG, LEVEL + T, -LEVEL, x, y))
    return drill(body, HOLE).translate((WHEEL[0], WHEEL[1], 0))


def strike_hammer():
    """The tail points at the pin wheel, the head stands over the post."""
    tail = (WHEEL[0] + CIRCLE + PEG - HIT + 0.05 * R, WHEEL[1])
    head = (HAMMER[0], HAMMER[1] + 1.05 * R)
    body = rod([tail, HAMMER, head], 0.0, ARM).union(disc(2.4 * ARM, T, 0.0, *HAMMER))
    body = body.union(cq.Workplane("XY").box(0.36 * R, 0.24 * R, 1.6 * T, centered=(True, True, False)).translate((head[0], head[1], -0.3 * T)))
    return drill(body, HOLE, *HAMMER)


def strike_bell():
    """A bowl whose lip stands just beside the hammer's head, its mouth down."""
    b, deep = bell_dia / 2.0, 0.42 * bell_dia
    n = 14
    outer = [(b * (1.0 - 0.02) * math.sin(math.radians(90.0 * (1.0 - k / n))) ** 0.8, deep * math.cos(math.radians(90.0 * (1.0 - k / n))) ** 1.0) for k in range(n)]
    crown = 2.0 * post_dia
    outer = [(b, 0.0)] + [p for p in outer[1:] if p[0] > crown + 0.5] + [(crown, deep)]
    thick = lambda k: bell_wall * (1.0 - 0.35 * k / len(outer))
    inner = []
    for k, (x, z) in enumerate(outer):
        ax, az = outer[max(0, k - 1)]
        bx, bz = outer[min(len(outer) - 1, k + 1)]
        far = math.hypot(bx - ax, bz - az)
        inner.append((x - thick(k) * (bz - az) / far, z + thick(k) * (bx - ax) / far))
    inner[0] = (b - bell_wall, 0.0)
    inner[-1] = (crown, deep - 0.65 * bell_wall)
    hole = HOLE / 2.0
    body = turned([(hole, deep)] + outer[::-1] + inner + [(hole, deep - 0.65 * bell_wall)])
    lip = HAMMER[0] + 0.18 * R + 0.02 * R
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((lip + b, HAMMER[1] + 1.0 * R, 0.5 * T))


def fly():
    """Two vanes and a slot in the hub for the spring that holds them."""
    wide, long = 0.5 * R, 1.1 * R
    body = cq.Workplane("XY").box(long, max(1.2, 0.03 * R), wide, centered=(True, True, False)).union(disc(3.0 * post_dia, wide))
    body = body.cut(disc(HOLE, wide + 2.0, -1.0)).cut(tube(3.0 * post_dia + 2.0, 2.2 * post_dia + play, 0.12 * wide, 0.44 * wide))
    return body.translate((-0.35 * R, 3.9 * R, 0))
'''
