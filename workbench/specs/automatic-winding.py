NAME = ("Automatic Winding", "Cuerda automática")
DESC = ("A watch that winds itself from the movement of the arm. A half-round weight swings on its hub. Under the hub sits an eccentric, and a lever with two claws rides on it: one claw pushes a toothed wheel, the other pulls it, so the wheel advances whichever way the weight turns. A one-way wheel shows the other way to do it.",
        "Un reloj que se da cuerda con el movimiento del brazo. Una pesa de medio círculo gira en su cubo. Bajo el cubo hay una excéntrica, y sobre ella monta una palanca con dos garras: una empuja una rueda dentada y la otra la jala, así que la rueda avanza gire hacia donde gire la pesa. Una rueda de un solo sentido muestra la otra manera de lograrlo.")
BENEFIT = ("Energy that would be lost in walking is stored in a spring: a small machine to see how motion in both directions becomes motion in one.",
           "La energía que se perdería al caminar se guarda en un resorte: una máquina chica para ver cómo un movimiento de ida y vuelta se vuelve de un solo sentido.")
TAGS = ["automatic-winding", "rotor", "pawl", "ratchet", "one-way", "watch"]
MODES = """
winding_rotor | Rotor | Rotor | #b8893c | The weight, with the eccentric under its hub | La pesa, con la excéntrica bajo su cubo
pawl_lever | Pawl lever | Palanca de garras | #9aa7b5 | One claw pushes, one pulls | Una garra empuja, la otra jala
pawl_wheel | Pawl wheel | Rueda de las garras | #c9a24a | Fine slanted teeth; its arbor winds the mainspring | Dientes finos inclinados; su eje da cuerda al muelle real
oneway_rim | One-way rim | Aro de un solo sentido | #d8b866 | Slanted teeth inside, a plain outside for a gear | Dientes inclinados por dentro, liso por fuera para un engrane
oneway_hub | One-way hub | Cubo de un solo sentido | #8fa6c0 | Three springy arms that catch the rim one way and slip the other | Tres brazos flexibles que atoran el aro en un sentido y resbalan en el otro
"""
PARAMS = """
#rotor | Rotor | Rotor
rotor_dia | 150 | 40..300/1 | Rotor | Rotor | Diameter of the circle it sweeps | Diámetro del círculo que barre
rim_height | 6 | 1.5..16/0.5 | Weight | Pesa | Height of the heavy rim | Altura de la orilla pesada
bore | 5 | 1.5..14/0.5 | Bores | Orificios | Of rotor, wheel and one-way hub | Del rotor, la rueda y el cubo de un solo sentido
eccentric_dia | 13 | 5..40/0.5 | Eccentric | Excéntrica | Diameter | Diámetro
throw | 2.4 | 0.6..8/0.1 | Throw | Desplazamiento | From the hub's axis to the eccentric's | Del eje del cubo al de la excéntrica
#wheel | Pawl wheel | Rueda de las garras
teeth | 48# | 24..100/1 | Teeth | Dientes | Of the pawl wheel | De la rueda de las garras
wheel_dia | 56 | 16..140/1 | Wheel | Rueda | Over its teeth | Sobre sus dientes
centre | 62 | 24..160/1 | Centre distance | Distancia entre ejes | From the rotor's axis to the wheel's | Del eje del rotor al de la rueda
arm_wide | 2 | 0.8..6/0.1 | Claws | Garras | Width of the lever's two arms, which must bend a little | Ancho de los dos brazos de la palanca, que deben doblarse un poco
thickness | 2.5 | 1..6/0.1 | Thickness | Espesor | Of lever, wheels and rotor plate | De la palanca, las ruedas y la placa del rotor
#oneway | One-way wheel | Rueda de un solo sentido
ring_dia | 44 | 18..120/1 | Rim | Aro | Diameter outside | Diámetro por fuera
ring_teeth | 24# | 12..60/3 | Rim teeth | Dientes del aro | Inside, a multiple of three | Por dentro, múltiplo de tres
"""
RULES = """
eccentric_dia >= bore + 2 * throw + 3 ;; The eccentric does not close round its bore ;; La excéntrica no se cierra alrededor de su orificio
2 * throw * teeth >= 3.7 * wheel_dia ;; The throw is too short to catch the next tooth ;; El desplazamiento es muy corto para alcanzar el diente siguiente
centre >= wheel_dia / 2 + eccentric_dia / 2 + throw + 8 ;; The wheel is too close to the rotor's hub ;; La rueda queda muy cerca del cubo del rotor
centre <= 2.2 * wheel_dia ;; The claws would be too long to push ;; Las garras serían muy largas para empujar
wheel_dia >= 3 * bore + 6 ;; The wheel is too small for its bore ;; La rueda es muy chica para su orificio
rotor_dia >= 3 * eccentric_dia + 24 ;; The rotor is too small for its hub ;; El rotor es muy chico para su cubo
ring_dia >= 3 * bore + 12 ;; The one-way wheel is too small for its bore ;; La rueda de un solo sentido es muy chica para su orificio
3.14 * ring_dia >= 3 * ring_teeth ;; The teeth of the rim are too fine ;; Los dientes del aro son muy finos
arm_wide <= 0.09 * centre ;; The claws are too stiff ;; Las garras son muy rígidas
"""
PRESETS = """
small | winding_rotor | A smaller one | Uno más chico | rotor_dia=80, eccentric_dia=9, throw=1.4, wheel_dia=32, teeth=45, centre=34, arm_wide=1.2, bore=3, thickness=1.6, rim_height=3
"""
IFACES = """
rotor_bore | Rotor bearing | Cojinete del rotor | hinge | bore
winding_bore | Winding arbor | Eje de la cuerda | socket | bore | mainspring-barrel, clock-gears
gear_seat | Gear seat | Asiento del engrane | boss | ring_dia | gears, gear-kit
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the back of the watch, every part where it works: the rotor's axis at the origin, the pawl wheel on +x, lever and wheel on z = 0 and the rotor over them. The one-way wheel stands alone, with both its parts on z = 0 round the origin.",
         "milímetros, +z hacia la tapa del reloj, cada pieza donde trabaja: el eje del rotor en el origen, la rueda de las garras en +x, palanca y rueda en z = 0 y el rotor encima. La rueda de un solo sentido va aparte, con sus dos piezas en z = 0 alrededor del origen.")
FIT = ("""
Rotor, lever and wheel share one frame, so they go together as they come. They are drawn with the eccentric at the far end of its stroke: the upper claw is about to push, the lower one has just finished pulling.

**What a turn gives.** The lever goes forward and back once for each turn of the rotor, and each claw takes one tooth or more every time. With 48 teeth, that is about twenty-four turns of the rotor for one of the wheel. The train after it must be slow: a mainspring asks for hundreds of turns of the rotor.

**The claws are springs.** On their way back they climb over the slanted sides of the teeth, so they must bend. Print them flat, in a plastic that bends without breaking, and make them thinner if they feel stiff.

**The wheel needs a click** to keep it from running back: use the ratchet pawl of the Commons on the winding arbor.

**The one-way wheel** goes inside a gear of the gears family. Two of them, meshing with each other, do the work of the lever: whichever way the rotor turns, one catches while the other slips.
""", """
Rotor, palanca y rueda comparten un marco, así que van juntas tal como salen. Están dibujadas con la excéntrica al final de su carrera: la garra de arriba está por empujar y la de abajo acaba de jalar.

**Qué da una vuelta.** La palanca va y viene una vez por cada vuelta del rotor, y cada garra toma un diente o más cada vez. Con 48 dientes son unas veinticuatro vueltas del rotor por una de la rueda. El tren que sigue debe ser lento: un muelle real pide cientos de vueltas del rotor.

**Las garras son resortes.** De regreso se suben por el lado inclinado de los dientes, así que deben doblarse. Imprímelas acostadas, en un plástico que se doble sin romperse, y hazlas más delgadas si se sienten duras.

**La rueda necesita un trinquete** que no la deje regresar: usa el trinquete del Commons en el eje de la cuerda.

**La rueda de un solo sentido** va dentro de un engrane de la familia de engranes. Dos de ellas, engranadas entre sí, hacen el trabajo de la palanca: gire hacia donde gire el rotor, una atora mientras la otra resbala.
""")
CODE = '''
TIP = wheel_dia / 2.0
PITCH = 2.0 * math.pi * TIP / teeth
DEPTH = 0.42 * PITCH
ROOT = TIP - DEPTH
STEP = 360.0 / teeth
EYE = -throw                                           # the lever's hub, at the far end of its stroke
AWAY = centre + throw                                  # from there to the wheel's axis
PUSH = math.degrees(math.acos(ROOT / AWAY)) - math.degrees(math.atan2(DEPTH, PITCH)) - 7.0    # where the pushing claw stands on the wheel, from the side of the hub
PULL_R = TIP + 0.25 * DEPTH + 0.3 + arm_wide / 2.0
PULL = math.degrees(math.acos(PULL_R / AWAY))
PULL = PUSH + STEP * math.floor((360.0 - PULL - PUSH) / STEP + 1.0)     # the nearest tooth there
PLAY = 0.3
HUB = eccentric_dia + 2.0 * PLAY + 2.0 * max(2.0, 0.8 * arm_wide)


def seat(radius, degrees):
    """A point of the wheel, `degrees` from the side that looks at the rotor, over the top."""
    a = math.radians(180.0 - degrees)
    return (centre + radius * math.cos(a), radius * math.sin(a))


def pawl_wheel():
    """It turns clockwise. The steep faces look back."""
    points = []
    for k in range(teeth):
        a = PUSH + STEP * k
        points += [seat(ROOT, a), seat(TIP, a + 0.04 * STEP), seat(TIP, a + 0.16 * STEP)]
    return drill(flat(points, thickness), bore, centre, 0.0)


def pawl_lever():
    back = 0.12 * DEPTH + 0.05                         # it does not press on the tooth as drawn
    tip = seat(ROOT + 0.12 * DEPTH, PUSH - 57.3 * back / ROOT)
    far = math.hypot(tip[0] - EYE, tip[1])
    ux, uy = (tip[0] - EYE) / far, tip[1] / far
    wide = arm_wide
    start = (EYE + 0.42 * HUB * ux, 0.42 * HUB * uy)
    push = flat([tip, seat(TIP - 0.1 * DEPTH, PUSH - 57.3 * back / ROOT - 0.02 * STEP), (tip[0] - uy * wide - ux * wide, tip[1] + ux * wide - uy * wide), (start[0] - uy * wide, start[1] + ux * wide), start], thickness)
    a = PULL - 57.3 * back / ROOT
    knee = seat(PULL_R + 0.1 * wide, a - 0.4 * STEP)
    hook = [seat(ROOT + 0.12 * DEPTH, a), seat(PULL_R, a), seat(PULL_R + 0.1 * wide, a - 0.7 * STEP), seat(TIP + 0.2 * DEPTH, a - 0.55 * STEP)]
    hub = (EYE + 0.42 * HUB * math.cos(math.radians(-60.0)), 0.42 * HUB * math.sin(math.radians(-60.0)))
    body = disc(HUB, thickness, 0.0, EYE, 0.0).union(push).union(capsule(hub, knee, wide, thickness)).union(flat(hook, thickness))
    return drill(body, eccentric_dia + 2.0 * PLAY, EYE, 0.0)


def winding_rotor():
    """The weight hangs to the left as drawn; the eccentric stands below the plate, away from the wheel."""
    low = thickness + 0.5
    r = rotor_dia / 2.0
    heavy = max(0.16 * r, 4.0)
    hub = eccentric_dia + 2.0 * throw + 5.0
    body = disc(hub, thickness, low).union(sector(0.3 * hub, r, 92.0, 268.0, thickness, low))
    body = body.union(sector(r - heavy, r, 92.0, 268.0, rim_height, low))
    for a in (118.0, 156.0, 204.0, 242.0):             # lighter near the hub, so that the weight counts
        body = body.cut(sector(hub / 2.0 + 0.12 * r, r - heavy - 0.05 * r, a - 13.0, a + 13.0, thickness + 2.0, low - 1.0))
    body = body.union(disc(eccentric_dia, low + 0.2, 0.0, EYE, 0.0))
    return drill(body, bore)


RING_IN = ring_dia / 2.0 - max(1.6, 0.05 * ring_dia)   # the roots of the rim's teeth
RING_PITCH = 2.0 * math.pi * RING_IN / ring_teeth
RING_DEPTH = 0.34 * RING_PITCH


def oneway_rim():
    points = []
    for k in range(ring_teeth):
        a = 2.0 * math.pi * k / ring_teeth
        for radius, turn_ in ((RING_IN, 0.0), (RING_IN - RING_DEPTH, 0.03), (RING_IN - RING_DEPTH, 0.14)):
            b = a + turn_ * 2.0 * math.pi / ring_teeth
            points.append((radius * math.cos(b), radius * math.sin(b)))
    return disc(ring_dia, thickness).cut(flat(points, thickness + 2.0, -1.0))


def oneway_hub():
    """Turned anticlockwise its arms catch the steep faces; clockwise they slide."""
    hub = 1.7 * bore + 3.0
    wide = max(0.9, 0.055 * ring_dia)
    body = disc(hub, thickness)
    reach = RING_IN - 0.12 * RING_DEPTH - 0.1
    for k in range(3):
        tip = 360.0 / ring_teeth * round(ring_teeth / 3.0) * k - 0.05 * 360.0 / ring_teeth
        path = [(hub / 2.0 - 0.3 * wide, tip - 150.0), (0.72 * reach, tip - 95.0), (reach - RING_DEPTH - 0.7 * wide, tip - 48.0)]
        spots = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for r, a in path]
        end = (reach * math.cos(math.radians(tip)), reach * math.sin(math.radians(tip)))
        low = ((reach - wide) * math.cos(math.radians(tip)), (reach - wide) * math.sin(math.radians(tip)))
        x, y = spots[2]
        out = math.atan2(y, x)
        blade = [end, (x + 0.5 * wide * math.cos(out), y + 0.5 * wide * math.sin(out)), (x - 0.5 * wide * math.cos(out), y - 0.5 * wide * math.sin(out)), low]
        body = body.union(capsule(spots[0], spots[1], wide, thickness)).union(capsule(spots[1], spots[2], wide, thickness)).union(flat(blade, thickness))
    return drill(body, bore)
'''
NOTIME = False
