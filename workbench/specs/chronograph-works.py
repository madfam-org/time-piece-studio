NAME = ("Chronograph Works", "Mecanismo de cronógrafo")
DESC = ("What starts, stops and clears a stopwatch hand. A wheel with columns, or a cam with three lobes, tells three levers what to do: one brings a wheel into mesh, one holds the hand still, and one strikes the two heart-shaped pieces, which turn to zero from wherever they stand. A finger counts the minutes on a star.",
        "Lo que arranca, detiene y pone en cero la aguja de un cronómetro. Una rueda de pilares, o una leva de tres lóbulos, manda a tres palancas: una acerca una rueda hasta que engrana, otra frena la aguja, y otra golpea las dos piezas en forma de corazón, que giran a cero desde donde estén. Un dedo cuenta los minutos en una estrella.")
BENEFIT = ("The heart-shaped piece is one of the neatest ideas in mechanics, and here it can be felt with a finger.",
           "La pieza en forma de corazón es una de las ideas más finas de la mecánica, y aquí se puede sentir con un dedo.")
TAGS = ["chronograph", "stopwatch", "column-wheel", "cam", "heart-cam", "reset-hammer", "clutch", "brake", "minute-counter", "watch"]
MODES = """
chrono_wheel | Seconds wheel | Rueda de los segundos | #d1a24a | Carries the stopwatch hand, its heart and the finger for the minutes | Lleva la aguja del cronómetro, su corazón y el dedo de los minutos
minute_wheel | Minutes star | Estrella de los minutos | #c98f5a | Thirty points and a heart of its own | Treinta puntas y su propio corazón
minute_jumper | Minutes jumper | Muelle de los minutos | #8f9dac | Holds the star between two minutes | Sujeta la estrella entre un minuto y otro
clutch_wheel | Clutch wheel | Rueda del embrague | #e0bd6b | Two alike: one turns with the movement, one joins it to the seconds wheel | Dos iguales: una gira con el movimiento y la otra la une a la rueda de los segundos
clutch_lever | Clutch lever | Palanca del embrague | #5a7ba6 | Swings the second clutch wheel into mesh | Lleva la segunda rueda del embrague hasta que engrana
brake_lever | Brake | Freno | #7c6a9c | Rests on the seconds wheel when it is stopped | Se apoya en la rueda de los segundos cuando está detenida
reset_hammer | Hammer | Martillo | #c0504d | One flat face for each heart | Una cara plana para cada corazón
column_wheel | Column wheel or cam | Rueda de pilares o leva | #4d5b6b | Six columns on a wheel of twelve points, or a cam with three lobes | Seis pilares sobre una rueda de doce puntas, o una leva con tres lóbulos
column_jumper | Column wheel jumper | Muelle de la rueda de pilares | #9aa7b5 | Holds it at every step | La sujeta en cada paso
push_lever | Button lever | Palanca del botón | #6f8f76 | The button pushes its end | El botón empuja su punta
flyback_slide | Flyback slide | Corredera de retorno | #c98f5a | One press lifts the clutch and then the hammer, so the hand jumps to zero and sets off again | Una sola presión levanta el embrague y luego el martillo, así la aguja salta a cero y vuelve a salir
push_pawl | Pawl | Trinquete | #a86a4a | Hangs on that lever and pushes one point | Cuelga de esa palanca y empuja una punta
"""
PARAMS = """
#size | Size | Tamaño
wheel_dia | 90 | 70..200/1 | Seconds wheel | Rueda de los segundos | Its outside; everything else follows it | Su diámetro exterior; lo demás lo sigue
teeth | 100# | 90..160/1 | Teeth | Dientes | Of the seconds wheel | De la rueda de los segundos
minutes | 30# | 24..36/6 | Minutes | Minutos | Points of the star | Puntas de la estrella
flyback | 0# | 0..1/1 | Flyback | Retorno al vuelo | 1 leaves the columns out of the hammer's way and gives the clutch lever a pin for the slide | 1 quita los pilares del camino del martillo y le pone a la palanca del embrague un perno para la corredera
cam_type | 0# | 0..1/1 | Switch | Mando | 0 column wheel, 1 cam | 0 rueda de pilares, 1 leva
#make | Making | Fabricación
thickness | 3 | 1.6..8/0.1 | Thickness | Espesor | Of wheels and levers | De ruedas y palancas
gap | 0.6 | 0.3..2/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
post_dia | 3 | 1.5..8/0.1 | Posts | Postes | What wheels and levers turn on | Donde giran ruedas y palancas
play | 0.2 | 0.1..0.5/0.05 | Play | Juego | Of posts and faces | De postes y caras
"""
RULES = """
0.055 * wheel_dia >= post_dia / 2 + play / 2 + 0.8 ;; The posts are too thick for the hearts of this wheel ;; Los postes son muy gruesos para los corazones de esta rueda
0.0075 * wheel_dia >= 2 * play ;; The play is too large for this wheel ;; El juego es muy grande para esta rueda
0.02 * wheel_dia >= 0.5 * post_dia ;; The posts are too thick for the levers ;; Los postes son muy gruesos para las palancas
"""
PRESETS = """
cam | column_wheel | With a cam | Con leva | cam_type=1
flyback | flyback_slide | Flyback | Retorno al vuelo | flyback=1
bench | chrono_wheel | Workbench size | Tamaño de banco | wheel_dia=160, teeth=120, thickness=5, gap=1, post_dia=5, play=0.3
"""
IFACES = """
drive | Drive | Entrada | hinge | post_dia, wheel_dia | clock-gears
hand | Stopwatch hand | Aguja del cronómetro | hinge | post_dia | watch-hands
posts | Posts | Postes | bolt_pattern | post_dia, wheel_dia | movement-plates
"""
PARTS = "clock_teeth clock_wheels clock_jumps"
FRAME = ("millimetres, +z toward the viewer, the seconds wheel's axis at the origin and its lower face on z = 0. Every part is drawn at zero: stopped and cleared, the clutch out, the brake on and the hammer on the hearts. The switch stands at the upper right, the minutes at the left.",
         "milímetros, +z hacia quien mira, el eje de la rueda de los segundos en el origen y su cara de abajo en z = 0. Cada pieza está dibujada en cero: detenido y borrado, el embrague afuera, el freno puesto y el martillo sobre los corazones. El mando está arriba a la derecha, los minutos a la izquierda.")
FIT = ("""
Print the clutch wheel twice. The first one goes on the movement and never stops, and the clutch lever swings about its post, so the second one never leaves it.

**Start.** The button turns the switch by one step. A column comes under the hammer, another pushes the brake off the wheel, and the clutch lever drops into the gap between two columns: its wheel comes into mesh and the hand sets off.

**Stop.** One more step. A column lifts the clutch, and the brake drops into a gap.

**Zero.** The second button presses the hammer. Its two flat faces turn the hearts until each lies on its flat foot. The edge of each heart is drawn so that the hammer pulls on it with the same leverage all the way. While the hand is running a column stands under the hammer, so it cannot fall.

**Columns or cam.** Both give the levers the same orders. The column wheel always turns the same way, and is harder to make. The cam goes to and fro, one ear for each direction. Set the switch to see either.

**Flyback.** Set it, and the second button works while the hand is running. It pushes the slide: the upper shelf lifts the clutch lever by its pin, and only then does the lower shelf reach the hammer. Let go and the hand is off again from zero.

**The springs.** Clutch and brake each need a light spring that pulls them toward the switch, and the hammer needs one that keeps it off the hearts until the button presses it. Rubber bands will do.
""", """
Imprime dos veces la rueda del embrague. La primera va en el movimiento y nunca se detiene, y la palanca del embrague gira en su mismo poste, así que la segunda nunca la suelta.

**Arrancar.** El botón gira el mando un paso. Un pilar se pone bajo el martillo, otro aparta el freno de la rueda, y la palanca del embrague cae en el hueco entre dos pilares: su rueda engrana y la aguja sale.

**Detener.** Un paso más. Un pilar levanta el embrague, y el freno cae en un hueco.

**A cero.** El segundo botón aprieta el martillo. Sus dos caras planas giran los corazones hasta que cada uno descansa en su pie plano. El borde de cada corazón está dibujado para que el martillo tire de él con la misma palanca en todo el camino. Mientras la aguja corre hay un pilar bajo el martillo, así que no puede caer.

**Pilares o leva.** Los dos dan las mismas órdenes a las palancas. La rueda de pilares gira siempre en el mismo sentido y es más difícil de hacer. La leva va y viene, con una oreja para cada sentido. Cambia el mando para ver una u otra.

**Retorno al vuelo.** Actívalo, y el segundo botón funciona mientras la aguja corre. Empuja la corredera: el estante de arriba levanta por su perno la palanca del embrague, y sólo después el estante de abajo alcanza al martillo. Al soltar, la aguja ya va otra vez desde cero.

**Los resortes.** El embrague y el freno necesitan cada uno un resorte suave que los jale hacia el mando, y el martillo uno que lo aparte de los corazones hasta que el botón lo aprieta. Sirven unas ligas.
""")
CODE = '''
R = wheel_dia / 2.0
T, G = thickness, gap
ARM = 0.1 * R                                 # width of the levers
HOLE = post_dia + play
LEVEL = T + G                                 # one level to the next: switch foot -2, clutch lever -1, wheels 0, hearts 1, minutes 2

# Wheels with fine pointed teeth
PITCH = 2.0 * math.pi * R / teeth
TOOTH = 0.75 * PITCH
MESH = 0.55 * TOOTH                           # how deep the points stand in one another
SMALL = int(round(0.35 * teeth))
RK = SMALL * PITCH / (2.0 * math.pi)


def spot(at, radius, degrees):
    a = math.radians(degrees)
    return (at[0] + radius * math.cos(a), at[1] + radius * math.sin(a))


def swing(point, about, degrees):
    a = math.radians(degrees)
    x, y = point[0] - about[0], point[1] - about[1]
    return (about[0] + x * math.cos(a) - y * math.sin(a), about[1] + x * math.sin(a) + y * math.cos(a))


def solve(enough, top):
    """The smallest angle up to `top` for which `enough` holds."""
    low, high = 0.0, top
    for _ in range(40):
        middle = (low + high) / 2.0
        low, high = (low, middle) if enough(middle) else (middle, high)
    return high


# The switch: three levers rest on it, 85, 175 and 295 degrees round, all drawn at zero
SWITCH = (1.5 * R, 0.75 * R)
RC = 0.4 * R                                  # outside of the columns
HALF_COLUMN = 13.0
ON = RC + 0.5 * play                          # a beak that stands on a column

# Clutch: the lever swings about the driving wheel, so that the wheel it carries never leaves it
MESHED = spot((0.0, 0.0), R + RK - MESH, 80.0)
DRIVE = spot(MESHED, 2.0 * RK - MESH, 170.0)
CLUTCH = solve(lambda a: math.hypot(*swing(MESHED, DRIVE, a)) >= R + RK + 0.012 * R, 30.0)
JOIN = swing(MESHED, DRIVE, CLUTCH)           # its place at zero: out of mesh
CLUTCH_TIP = spot(SWITCH, ON, 85.0)

# Brake
BRAKE_UP = spot(SWITCH, ON, 175.0)
BRAKE = spot(BRAKE_UP, 0.42 * R, 85.0)        # its post
BRAKING = 9.5                                 # degrees from the column down to the wheel
BRAKE_TIP = swing(BRAKE_UP, BRAKE, BRAKING)
PAD = 0.07 * R
SHOE = spot((0.0, 0.0), R + PAD + 0.05, 54.0)

# Hearts and hammer: the edge is the involute of a circle, so the flat face pulls with one leverage
LOW = 0.11 * R                                # from the axis to the heart's flat foot
PULL = 0.071 * R                              # that leverage
APART = finger_axis(minutes, 0.5 * R, 0.36 * R, 0.65)
MINUTE = (-APART, 0.0)
HEART_TOP = solve(lambda d: math.radians(d) + math.atan2(PULL, LOW + PULL * math.radians(d)) >= math.pi, 180.0)
HEART = math.hypot(LOW + PULL * math.radians(HEART_TOP), PULL)
HAMMER_UP = spot(SWITCH, ON, -65.0)
HAMMER = spot(HAMMER_UP, 0.4 * R, -155.0)     # its post
STRIKE = solve(lambda d: HAMMER[0] * math.sin(math.radians(d)) - HAMMER[1] * (1.0 - math.cos(math.radians(d))) + LOW >= HEART + 0.02 * R, 30.0)
HAMMER_TIP = swing(HAMMER_UP, HAMMER, STRIKE)

# The switch's foot, its jumper and its pawl
FOOT_TIP, FOOT_ROOT = 0.48 * R, 0.385 * R
HOLD = 106.0                                  # where its jumper lies, seen from the switch
NOSE = 0.09 * R
SLOPE = polar(FOOT_TIP, 26.0)                 # the easy side of a point, from (FOOT_ROOT, 0)
WALL = polar(FOOT_TIP - 0.015 * R, 2.4)       # the steep side: it leans over the gap, so that the pawl cannot slip off
LEANS = [math.atan2(y, x - FOOT_ROOT) for x, y in (WALL, SLOPE)]
SEAT = NOSE / 2.0 / math.sin((LEANS[1] - LEANS[0]) / 2.0) * 1.04
REST = (FOOT_ROOT + SEAT * math.cos(sum(LEANS) / 2.0), SEAT * math.sin(sum(LEANS) / 2.0))      # the nose in a gap of the column wheel
TURNED = HOLD - math.degrees(math.atan2(REST[1], REST[0]))
CAM_NOSE = nose_place(12, FOOT_TIP, FOOT_ROOT, NOSE) if NOSE > 0 else 0.0
PUSH_AT = TURNED - 150.0                      # the face that the pawl pushes
PAWL = 0.7 * R
PIN = 0.6 * R                                 # from the button lever's post to the pawl's


# Flyback: a slide that goes up; each shelf lies under the place its lever takes while the hand runs
PEG = (1.78 * R, 1.5 * R)                     # on the clutch lever, drawn at zero
PEG_LOW = swing(PEG, DRIVE, -CLUTCH)
HAMMER_END = spot(HAMMER, 0.6 * R, -8.0)
END_LOW = swing(HAMMER_END, HAMMER, -STRIKE)
FREE = 0.012 * R
LIFT = PEG[1] - PEG_LOW[1] + 2.0 * FREE       # the slide's way before it meets the hammer


def fine_wheel(count, z=0.0):
    r = count * PITCH / (2.0 * math.pi)
    return flat(star_outline(count, r, r - TOOTH), T, z)


def heart(z):
    """Its flat foot looks to +y."""
    half = []
    for i in range(33):
        d = HEART_TOP * i / 32.0
        a, h = math.radians(d), LOW + PULL * math.radians(d)
        half.append((h * math.sin(a) + PULL * math.cos(a), h * math.cos(a) - PULL * math.sin(a)))
    half[-1] = (0.0, half[-1][1])
    return flat(half + [(-x, y) for x, y in reversed(half[:-1])], T, z)


AFTER = 180.0 - 1.35 * math.degrees(math.asin(min(0.9, 0.5 / 0.36 * math.sin(0.65 * 2.0 * math.pi / minutes))))   # the finger has just passed the star


def chrono_wheel():
    hub = 1.8 * LOW
    body = fine_wheel(teeth).cut(crossings(0.3 * R, 0.82 * R, 5, 0.09 * R, T + 2.0, -1.0))
    body = body.union(disc(hub, 2.0 * LEVEL, 0.5 * T)).union(heart(LEVEL))
    arm = capsule((0.0, 0.0), (0.36 * R - 0.02 * R, 0.0), 0.04 * R, T, 2.0 * LEVEL).rotate((0, 0, 0), (0, 0, 1), AFTER)
    return drill(body.union(disc(hub, T, 2.0 * LEVEL)).union(arm), HOLE)


def minute_wheel():
    star = flat(star_points(minutes, 0.5 * R, 0.5 * R - 0.62 * math.pi * R / minutes), T, 2.0 * LEVEL).rotate((0, 0, 0), (0, 0, 1), 180.0 / minutes)
    return drill(star.union(disc(1.8 * LOW, LEVEL, 1.5 * T + G)).union(heart(LEVEL)), HOLE).translate((MINUTE[0], MINUTE[1], 0))


def minute_jumper():
    """At nine o'clock on the star, with its foot above."""
    tip, root = 0.5 * R, 0.5 * R - 0.62 * math.pi * R / minutes
    nose = nose_for(minutes, tip, root, 0.6)
    at = nose_place(minutes, tip, root, nose)
    knee = (MINUTE[0] - tip - 0.09 * R, 0.0)
    return jumper((MINUTE[0] - at, 0.0), knee, (knee[0] - 0.02 * R, 0.62 * R), nose, 0.03 * R, T, post_dia, 2.0 * LEVEL)


def clutch_wheel():
    """Drawn on the driving post, a gap toward the other clutch wheel."""
    body = fine_wheel(SMALL).cut(crossings(0.3 * RK, 0.74 * RK, 4, 0.14 * RK, T + 2.0, -1.0))
    return drill(body, HOLE).translate((DRIVE[0], DRIVE[1], 0))


def beak(tip, degrees, z):
    """A lever's nose: it points at the switch from `degrees` and stands with its end on `tip`."""
    a = math.radians(degrees)
    out, side = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    place = lambda far, wide: (tip[0] + far * out[0] + wide * side[0], tip[1] + far * out[1] + wide * side[1])
    return flat([place(0.0, -0.025 * R), place(0.18 * R, -0.075 * R), place(0.3 * R, -0.075 * R), place(0.3 * R, 0.075 * R), place(0.18 * R, 0.075 * R), place(0.0, 0.025 * R)], T, z)


def rod(points, z, width):
    """A bar from point to point."""
    out = None
    for a, b in zip(points, points[1:]):
        piece = capsule(a, b, width, T, z)
        out = piece if out is None else out.union(piece)
    return out


def clutch_lever():
    z = -LEVEL
    body = rod([DRIVE, JOIN, (1.05 * R, 1.6 * R), spot(CLUTCH_TIP, 0.27 * R, 85.0)], z, ARM)
    body = body.union(disc(2.0 * ARM, T, z, *DRIVE)).union(disc(2.0 * ARM, T, z, *JOIN)).union(beak(CLUTCH_TIP, 85.0, z))
    if flyback:
        body = body.union(rod([(1.4 * R, 1.55 * R), PEG], z, ARM)).union(disc(ARM, 2.0 * LEVEL + T, z, *PEG))
    return drill(drill(body, HOLE, *DRIVE), post_dia, *JOIN)


def brake_lever():
    """The shoe touches the wheel's points when the beak is down."""
    aim = 175.0 + BRAKING
    base = spot(BRAKE_TIP, 0.27 * R, aim)
    body = rod([BRAKE, base], 0.0, ARM).union(rod([base, SHOE], 0.0, 0.9 * ARM)).union(disc(2.0 * PAD, T, 0.0, *SHOE))
    body = body.union(disc(1.9 * ARM, T, 0.0, *BRAKE)).union(beak(BRAKE_TIP, aim, 0.0))
    return drill(body, HOLE, *BRAKE)


def reset_hammer():
    z = LEVEL
    aim = -65.0 + STRIKE
    face = cq.Workplane("XY").box(APART + 0.36 * R, 0.13 * R, T, centered=(False, False, False)).translate((-APART - 0.18 * R, LOW + 0.02, z))
    body = face.union(rod([(0.1 * R, LOW + 0.066 * R), HAMMER], z, 1.2 * ARM)).union(disc(2.0 * ARM, T, z, *HAMMER))
    if not flyback:
        body = body.union(rod([HAMMER, spot(HAMMER_TIP, 0.27 * R, aim)], z, ARM)).union(beak(HAMMER_TIP, aim, z))
    body = body.union(rod([HAMMER, HAMMER_END], z, ARM)).union(disc(1.6 * ARM, T, z, *HAMMER_END))
    return drill(body, HOLE, *HAMMER)


def column_wheel():
    """The six columns, or the three lobes of the cam, each lobe on its own lever's level."""
    low = -2.0 * LEVEL
    hub = 0.5 * RC
    if cam_type:
        foot = flat(star_points(12, FOOT_TIP, FOOT_ROOT), T, low).rotate((0, 0, 0), (0, 0, 1), HOLD + 15.0)
        foot = foot.union(sector(0.3 * R, FOOT_TIP - 0.4, HOLD + 58.0, HOLD + 332.0, T, low))
        for a in (-20.0, 215.0):
            foot = foot.union(capsule((0.0, 0.0), (0.66 * R * math.cos(math.radians(a)), 0.66 * R * math.sin(math.radians(a))), 1.1 * ARM, T, low))
    else:
        foot = flat(repeat([polar(FOOT_ROOT, 0.0), SLOPE, polar(FOOT_TIP - 0.015 * R, 32.4)], 12), T, low).rotate((0, 0, 0), (0, 0, 1), TURNED)
    rise = low + 0.7 * T
    body = foot.union(disc(2.0 * hub, LEVEL + T - rise, rise))
    if cam_type:
        for a, z in ((85.0, -LEVEL), (205.0, 0.0), (-35.0, LEVEL)):
            body = body.union(sector(0.8 * hub, RC, a - HALF_COLUMN, a + HALF_COLUMN, T, z))
    else:
        for k in range(6):
            a = 85.0 + 60.0 * k
            body = body.union(sector(0.8 * hub, RC, a - HALF_COLUMN, a + HALF_COLUMN, LEVEL + T - rise, rise))
    return drill(body, HOLE).translate((SWITCH[0], SWITCH[1], 0))


def column_jumper():
    low = -2.0 * LEVEL
    at = spot(SWITCH, CAM_NOSE if cam_type else math.hypot(*REST), HOLD)
    knee = spot(SWITCH, FOOT_TIP + 0.1 * R, HOLD)
    return jumper(at, knee, (SWITCH[0] + 0.55 * R, SWITCH[1] + 0.86 * R), NOSE, 0.035 * R, T, post_dia, low)


AIM = PUSH_AT + 84.0
PAWL_TIP = spot(SWITCH, 0.435 * R, PUSH_AT + 2.2)
PAWL_PIN = spot(PAWL_TIP, PAWL, AIM)
BUTTON = spot(PAWL_PIN, PIN, 120.0)           # the button lever's post


def flyback_slide():
    """At rest, just under the peg and further under the hammer; two posts guide it up."""
    z, wide = LEVEL, 0.16 * R
    left, right = 2.14 * R, 2.14 * R + wide
    high, low = PEG_LOW[1] - 0.5 * ARM - FREE, END_LOW[1] - 0.8 * ARM - LIFT
    bar = lambda x0, x1, y0, y1: cq.Workplane("XY").box(x1 - x0, y1 - y0, T, centered=(False, False, False)).translate((x0, y0, z))
    body = bar(left, right, low - 0.5 * R, high).union(bar(PEG[0] - 0.12 * R, right, high - 0.09 * R, high)).union(bar(END_LOW[0] - 0.12 * R, right, low - 0.09 * R, low))
    for y in (low + 0.12 * R, high - 0.62 * R):
        slot = capsule(((left + right) / 2.0, y), ((left + right) / 2.0, y + 0.45 * R), HOLE, T + 2.0, z - 1.0)
        body = body.cut(slot)
    return body


def push_lever():
    low = -LEVEL
    body = rod([BUTTON, PAWL_PIN], low, ARM).union(disc(2.0 * ARM, T, low, *BUTTON)).union(disc(1.8 * ARM, T, low, *PAWL_PIN))
    end = spot(BUTTON, 0.62 * PIN, -30.0)
    body = body.union(rod([BUTTON, end], low, ARM)).union(disc(1.6 * ARM, T, low, *end))
    return drill(drill(body, HOLE, *BUTTON), post_dia, *PAWL_PIN)


def push_pawl():
    """Bent, to pass over the point behind the one it pushes."""
    low = -2.0 * LEVEL
    a = math.radians(AIM)
    out, side = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    place = lambda far, wide: (PAWL_TIP[0] + far * R * out[0] + wide * R * side[0], PAWL_TIP[1] + far * R * out[1] + wide * R * side[1])
    knee = place(0.24, -0.14)
    body = flat([place(0.0, 0.03), place(0.0, 0.0), place(0.022, -0.045), place(0.13, -0.15), place(0.19, -0.09)], T, low)
    body = body.union(rod([place(0.14, -0.1), knee, PAWL_PIN], low, 0.07 * R)).union(disc(1.8 * ARM, T, low, *PAWL_PIN))
    return drill(body, HOLE, *PAWL_PIN)
'''
