NAME = ("Remontoire", "Fuerza constante")
DESC = ("A small store of force between the mainspring and the escapement, filled again many times an hour so that the escapement always gets the same push. A three-cornered cam on the escape wheel's arbor rocks a fork. The fork's two stones let a stop wheel go one step at a time, and with each step the train winds a small spring by the same little amount.",
        "Un pequeño almacén de fuerza entre el muelle real y el escape, que se vuelve a llenar muchas veces por hora para que el escape reciba siempre el mismo empuje. Una leva de tres esquinas en el eje de la rueda de escape mece una horquilla. Las dos paletas de la horquilla dejan pasar una rueda de paro un paso a la vez, y con cada paso el rodaje le da la misma poca cuerda a un resorte chico.")
BENEFIT = ("It shows in the hand an idea used far beyond clocks: a small tank kept full gives a steadier flow than a large one that empties.",
           "Enseña en la mano una idea que sirve mucho más allá de los relojes: un tanque chico siempre lleno da un flujo más parejo que uno grande que se vacía.")
TAGS = ["remontoire", "constant-force", "reuleaux", "stop-wheel", "escapement", "watch", "clock"]
MODES = """
rounded_cam | Three-cornered cam | Leva de tres esquinas | #c9a24a | The same width in every direction | El mismo ancho en todas direcciones
stop_fork | Stop fork | Horquilla de paro | #9aa7b5 | Two jaws round the cam, two stones at the stop wheel | Dos quijadas alrededor de la leva, dos paletas en la rueda de paro
stop_wheel | Stop wheel | Rueda de paro | #d8b866 | The train drives it; the fork holds it | El rodaje la empuja; la horquilla la detiene
spring_wheel | Spring wheel | Rueda del resorte | #b98f3e | Turns loose on the escape arbor and holds the outer end of the small spring | Gira libre en el eje de escape y sujeta la punta de afuera del resorte chico
"""
PARAMS = """
#cam | Cam and fork | Leva y horquilla
cam_wide | 24 | 8..70/0.5 | Cam | Leva | Its width, the same all round | Su ancho, igual por todos lados
cam_play | 0.2 | 0.05..0.6/0.05 | Play | Juego | Between cam and jaws, on each side | Entre leva y quijadas, de cada lado
fork_arm | 42 | 16..140/0.5 | Cam arm | Brazo de la leva | From the fork's pivot to the cam's axis | Del pivote de la horquilla al eje de la leva
stone_arm | 40 | 16..140/0.5 | Stone arm | Brazo de las paletas | From the fork's pivot to the stones | Del pivote de la horquilla a las paletas
#wheel | Stop wheel | Rueda de paro
stop_teeth | 12# | 8..24/1 | Teeth | Dientes | Each one is let go by one swing out and back | Cada uno pasa con una ida y vuelta de la horquilla
stop_dia | 50 | 16..140/1 | Wheel | Rueda | Over its teeth | Sobre sus dientes
stone_wide | 2.4 | 0.8..8/0.1 | Stones | Paletas | Width of the two stones | Ancho de las dos paletas
#plates | Plates and bores | Placas y orificios
spring_dia | 46 | 16..120/1 | Spring wheel | Rueda del resorte | Diameter | Diámetro
thickness | 2.5 | 1..6/0.1 | Thickness | Espesor | Of every flat part | De cada pieza plana
bore | 4 | 1..12/0.5 | Bores | Orificios | Of every part | De todas las piezas
"""
RULES = """
cam_wide >= 2.2 * bore + 3 ;; The cam is too small for its bore ;; La leva es muy chica para su orificio
fork_arm >= 0.75 * cam_wide + 1.5 * bore + 3 ;; The jaws would touch the fork's pivot ;; Las quijadas tocarían el pivote de la horquilla
stop_dia >= 3 * bore + 10 ;; The stop wheel is too small for its bore ;; La rueda de paro es muy chica para su orificio
stone_arm >= 0.62 * stop_dia ;; The stones stand too close to their pivot for this wheel ;; Las paletas quedan muy cerca de su pivote para esta rueda
stone_arm <= 1.15 * stop_dia ;; The stones stand too far from their pivot for this wheel ;; Las paletas quedan muy lejos de su pivote para esta rueda
stone_wide * stop_teeth <= 0.6 * stop_dia ;; The stones are too wide to pass between two teeth ;; Las paletas son muy anchas para pasar entre dos dientes
0.1547 * cam_wide * stone_arm >= fork_arm * (0.9 + 0.012 * stop_dia + 2 * cam_play * stone_arm / fork_arm) ;; The fork would not swing far enough to free a tooth ;; La horquilla no giraría lo bastante para soltar un diente
spring_dia >= 3 * bore + 8 ;; The spring wheel is too small for its bore ;; La rueda del resorte es muy chica para su orificio
"""
PRESETS = """
clock | stop_fork | For a clock | Para un reloj de pared | cam_wide=40, fork_arm=66, stone_arm=66, stop_dia=84, stone_wide=4, spring_dia=80, bore=6, thickness=4
"""
IFACES = """
cam_bore | Escape arbor | Eje de escape | socket | bore | escape-wheel, lever-escapement
stop_bore | Stop arbor | Eje de paro | socket | bore | clock-gears
fork_pivot | Fork pivot | Pivote de la horquilla | hinge | bore
spring_seat | Spring seat | Asiento del resorte | socket | spring_dia, bore | balance-and-spring
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, +z toward the viewer, every part where it works: the escape arbor with the cam at the origin, the fork's pivot to the left of it, the stop wheel farther to the left. All lie on z = 0, and the spring wheel stands on the escape arbor, over the cam.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja: el eje de escape con la leva en el origen, el pivote de la horquilla a su izquierda, la rueda de paro más a la izquierda. Todas descansan en z = 0, y la rueda del resorte va en el eje de escape, encima de la leva.")
FIT = ("""
The parts share one frame and go together as they come, with the upper stone holding a tooth.

**How it goes.** The mainspring pushes the stop wheel all the time, and one of the two stones holds it. The escape wheel turns, driven only by the small spring. Its cam rocks the fork: three times out and three times back in each turn. At each swing one stone lets a tooth go and the other catches the next one half a step later. In that instant the train turns the spring wheel by as much as the escape wheel has moved, and the small spring is as tight as before.

**The gearing.** The train between stop wheel and spring wheel must turn the spring wheel once for every three teeth of the stop wheel: with twelve teeth, the spring wheel turns four times for one turn of the stop wheel.

**The stones do not push.** Their faces are arcs about the fork's pivot, so a tooth that leans on one neither lifts nor turns the fork, whatever the force of the mainspring. That is why the escape wheel does not feel it, apart from the friction.

**The spring** is a small spiral from the balance and spring family: its inner end on the escape arbor, its outer end in the post of the spring wheel. Wind it half a turn or more before the first start.
""", """
Las piezas comparten un marco y van juntas tal como salen, con la paleta de arriba deteniendo un diente.

**Cómo camina.** El muelle real empuja la rueda de paro todo el tiempo, y una de las dos paletas la detiene. La rueda de escape gira movida sólo por el resorte chico. Su leva mece la horquilla: tres idas y tres vueltas en cada giro. En cada movimiento una paleta suelta un diente y la otra atrapa el siguiente medio paso después. En ese instante el rodaje gira la rueda del resorte lo mismo que avanzó la rueda de escape, y el resorte chico queda tan tenso como antes.

**El engranaje.** El rodaje entre la rueda de paro y la del resorte debe girar la del resorte una vez por cada tres dientes de la rueda de paro: con doce dientes, la rueda del resorte da cuatro vueltas por una de la rueda de paro.

**Las paletas no empujan.** Sus caras son arcos alrededor del pivote de la horquilla, así que un diente recargado en una ni levanta ni gira la horquilla, por fuerte que sea el muelle real. Por eso la rueda de escape no lo siente, salvo por la fricción.

**El resorte** es una espiral chica de la familia del volante y espiral: la punta de adentro en el eje de escape, la de afuera en el poste de la rueda del resorte. Dale media vuelta o más de cuerda antes de arrancar por primera vez.
""")
CODE = '''
R = stop_dia / 2.0
STEP = 360.0 / stop_teeth
ROUND = 0.06 * cam_wide                                # radius of the cam's corners
CORE = cam_wide - 2.0 * ROUND
CORNER = CORE / math.sqrt(3.0)                         # from the cam's axis to the centre of each corner
SWING = math.degrees((0.0774 * CORE - cam_play) / fork_arm)        # the fork goes so far to each side
TRAVEL = math.radians(SWING) * stone_arm
LOCK = 0.32 * TRAVEL                                   # how deep both stones stand in the middle of the swing
WANT = math.degrees(math.atan(stone_arm / R))
HALVES = min((abs((k + 0.5) * STEP / 2.0 - WANT), k) for k in range(stop_teeth // 2))[1]
PSI = (HALVES + 0.5) * STEP / 2.0                      # half the span of the stones, on the wheel
AWAY = R * math.cos(math.radians(PSI)) + math.sqrt(max(1.0, stone_arm ** 2 - (R * math.sin(math.radians(PSI))) ** 2))
BETA = math.degrees(math.atan2(R * math.sin(math.radians(PSI)), R * math.cos(math.radians(PSI)) - AWAY))      # the stones, seen from the pivot


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def cam_outline():
    """Six arcs: three wide ones, each round the corner opposite, and three small ones at the corners."""
    out = []
    for k in range(180):
        a = 2.0 * k + 1.0
        near = round((a - 90.0) / 60.0)                # an even place is a corner, an odd one a side
        corner = 90.0 + 60.0 * (near if near % 2 == 0 else near + 3)
        far = ROUND if near % 2 == 0 else CORE + ROUND
        x, y = spot(CORNER, corner)
        out.append((x + far * math.cos(math.radians(a)), y + far * math.sin(math.radians(a))))
    return out


def rounded_cam():
    """Drawn with a corner up: the fork stands at the end of its swing."""
    return drill(flat(cam_outline(), thickness), bore)


def stop_wheel():
    """It turns anticlockwise. Only the points touch the stones."""
    pitch = 2.0 * math.pi * R / stop_teeth
    deep = min(0.75 * pitch, 0.34 * R)
    points = []
    for k in range(stop_teeth):
        a = PSI + STEP * k
        lean = 57.3 * 0.22 * deep / (R - deep)
        points += [spot(R - deep, a - 0.62 * STEP), spot(R, a - 57.3 * 0.05 * pitch / R), spot(R, a), spot(R - deep, a - lean)]
    return drill(flat(points, thickness), bore).translate((-fork_arm - AWAY, 0, 0))


HUB = max(2.2 * bore, bore + 4.0)
ARM = max(0.5 * HUB, 1.3 * stone_wide)


def stone(side):
    """One stone with its arm: side 1 stands above the wheel and stops a tooth from outside, -1 below it, from inside."""
    inner, outer = (stone_arm, stone_arm + stone_wide) if side > 0 else (stone_arm - stone_wide, stone_arm)
    edge = side * BETA + math.degrees(LOCK / stone_arm)                    # both reach the same way: down into the wheel above, out of it below
    if side < 0:
        edge = -BETA - math.degrees(LOCK / stone_arm)
    lift = math.degrees((LOCK + TRAVEL + 0.6 * ARM + 0.06 * R) / stone_arm)
    far = side * (BETA - lift)
    low, high = sorted((edge, far))
    body = sector(inner, outer, low, high, thickness)
    knee = spot((inner + outer) / 2.0, far)
    return body.union(capsule((0, 0), knee, ARM, thickness))


def stop_fork():
    """Drawn in the middle of its swing."""
    body = disc(HUB, thickness).union(stone(1)).union(stone(-1))
    gap = cam_wide / 2.0 + cam_play
    wall = max(0.14 * cam_wide, 1.6)
    back, front = fork_arm - 0.6 * cam_wide - cam_play, fork_arm + 0.42 * cam_wide
    yoke = cq.Workplane("XY").rect(front - back + wall, 2.0 * (gap + wall)).extrude(thickness).translate(((front + back - wall) / 2.0, 0, 0))
    yoke = yoke.cut(cq.Workplane("XY").rect(front - back + 1.0, 2.0 * gap).extrude(thickness + 2.0).translate(((front + back + 1.0) / 2.0, 0, -1.0)))
    body = body.union(yoke).union(capsule((0, 0), (back - 0.3 * wall - 0.5 * max(0.5 * HUB, wall), 0), max(0.5 * HUB, wall), thickness))
    return drill(body, bore).translate((-fork_arm, 0, 0))


def spring_wheel():
    z = thickness + 1.0
    rim = spring_dia - 2.0 * max(1.6, 0.07 * spring_dia)
    hub = bore + 0.16 * spring_dia
    body = disc(spring_dia, thickness, z).cut(crossings(hub, rim, 3, max(1.4, 0.09 * spring_dia), thickness + 2.0, z - 1.0))
    post = max(2.4, 0.09 * spring_dia)
    body = body.union(disc(post, 2.2 * thickness, z, (rim + spring_dia) / 4.0 - 0.1 * post, 0.0))
    slot = cq.Workplane("XY").rect(0.3 * post, 2.0 * post).extrude(1.2 * thickness + 1.0).translate(((rim + spring_dia) / 4.0 - 0.1 * post, 0, z + 1.2 * thickness))
    return drill(body.cut(slot), bore + 0.3)
'''
NOTIME = False
