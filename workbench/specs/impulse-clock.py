NAME = ("Master and Slave Clock Parts", "Piezas de reloj maestro y repetidor")
DESC = ("How one good clock moves all the others in a school or a station. Once or twice a minute the master closes a contact, and in every slave clock a magnet pulls an armature back; when the current stops, a spring pushes the pawl forward and the minute wheel goes one tooth. The slave has no pendulum and no balance: it only counts.",
        "Cómo un solo reloj bueno mueve a todos los demás en una escuela o una estación. Una o dos veces por minuto el maestro cierra un contacto, y en cada repetidor un imán jala una armadura hacia atrás; cuando se corta la corriente, un resorte empuja el trinquete hacia adelante y la rueda de los minutos avanza un diente. El repetidor no tiene péndulo ni volante: sólo cuenta.")
BENEFIT = ("The first network that carried the time, in parts that show each step.",
           "La primera red que llevó la hora, en piezas que muestran cada paso.")
TAGS = ["slave-clock", "master-clock", "impulse", "electromagnet", "ratchet", "station-clock"]
MODES = """
minute_wheel | Minute wheel | Rueda de minutos | #d0a94a | Saw teeth, one for each impulse | Dientes de sierra, uno por cada impulso
armature_lever | Armature | Armadura | #5f7698 | One arm goes to the magnet, the other carries the pawl | Un brazo va al imán, el otro lleva el trinquete
driving_pawl | Driving pawl | Trinquete de avance | #b0563c | It falls behind the next tooth, and then pushes it | Cae detrás del siguiente diente, y luego lo empuja
holding_pawl | Holding pawl | Trinquete de retención | #8fa7c4 | It keeps the wheel from going back | No deja que la rueda regrese
coil_yoke | Magnet | Electroimán | #b98a3a | Two coils on an iron foot | Dos bobinas sobre un pie de hierro
contact_cam | Master's cam | Leva del maestro | #c9a24a | It turns with the seconds arbor of the master clock | Gira con el eje de los segundos del reloj maestro
contact_blades | Contact | Contacto | #7f93ab | The cam lifts the lower blade until it touches the upper one | La leva levanta la hoja de abajo hasta que toca la de arriba
"""
PARAMS = """
#wheel | Minute wheel | Rueda de minutos
teeth | 60# | 60..120/60 | Teeth | Dientes | 60 for an impulse each minute, 120 for one each half minute | 60 para un impulso por minuto, 120 para uno cada medio minuto
wheel_dia | 80 | 40..220/1 | Wheel | Rueda | Over its points | Sobre sus puntas
bore | 5 | 2..16/0.1 | Bore | Orificio | Of the wheel and the cam | De la rueda y la leva
thickness | 3 | 1.2..8/0.1 | Thickness | Espesor | Of wheel, pawls and lever | De la rueda, los trinquetes y la palanca
#lever | Armature | Armadura
pin_dia | 3 | 1.5..8/0.1 | Pivots | Pivotes | Of the lever and the pawls | De la palanca y los trinquetes
pawl_arm | 34 | 14..100/1 | Pawl arm | Brazo del trinquete | From the lever's axis up to the pawl's pin | Del eje de la palanca hasta el perno del trinquete
magnet_arm | 44 | 24..140/1 | Magnet arm | Brazo del imán | From the lever's axis to the middle of the magnet | Del eje de la palanca al centro del imán
play | 0.25 | 0.1..0.6/0.05 | Play | Juego | Round the pivots | Alrededor de los pivotes
#magnet | Magnet | Electroimán
core_dia | 8 | 3..24/0.5 | Cores | Núcleos | Of iron, inside the coils | De hierro, dentro de las bobinas
coil_high | 24 | 10..80/1 | Coils | Bobinas | Their height | Su altura
#contact | Contact | Contacto
noses | 1# | 1..2/1 | Noses on the cam | Narices en la leva | One impulse for each, every minute | Un impulso por cada una, en cada minuto
"""
RULES = """
magnet_arm >= 3.2 * core_dia + 1.5 * pin_dia ;; The magnet runs into the lever's axis: use a longer arm or thinner cores ;; El imán choca con el eje de la palanca: usa un brazo más largo o núcleos más delgados
2 * pawl_arm >= wheel_dia * 6 / teeth + 8 * pin_dia ;; The pawl arm is too short for the step of this wheel ;; El brazo del trinquete es muy corto para el paso de esta rueda
pawl_arm <= wheel_dia ;; The pawl arm is longer than the wheel is tall ;; El brazo del trinquete es más largo que el alto de la rueda
wheel_dia >= 4 * bore + 14 ;; The wheel is too small for its bore ;; La rueda es muy chica para su orificio
wheel_dia >= 0.6 * teeth ;; The teeth are too fine to be caught ;; Los dientes son muy finos para atraparlos
wheel_dia >= 9 * pin_dia ;; The pivots are too thick for this wheel ;; Los pivotes son muy gruesos para esta rueda
coil_high >= 1.6 * core_dia ;; The coils are too short for their cores ;; Las bobinas son muy cortas para sus núcleos
magnet_arm <= 2.2 * pawl_arm ;; The armature would stand too far from the magnet ;; La armadura quedaría muy lejos del imán
"""
PRESETS = """
half-minute | minute_wheel | Every half minute | Cada medio minuto | teeth=120, wheel_dia=100, noses=2, pawl_arm=40
"""
IFACES = """
minute_arbor | Minute arbor | Eje de los minutos | socket | bore | motion-work
pawl_joint | Pawl joint | Unión del trinquete | hinge | pin_dia, play
seconds_arbor | Master's seconds arbor | Eje de segundos del maestro | socket | bore | clock-gears
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, +z toward the viewer, every part where it works, at rest between two impulses: the minute wheel at the origin, the lever to its left, the magnet below the lever's outer arm. The cam and the contact belong to the master clock and stand together to the right.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja, en reposo entre dos impulsos: la rueda de minutos en el origen, la palanca a su izquierda, el imán debajo del brazo exterior de la palanca. La leva y el contacto son del reloj maestro y están juntos a la derecha.")
FIT = ("""
**How it goes.** Current: the magnet pulls the armature down, the pawl slides back over one tooth and falls behind the next. Current off: the spring on the lever pushes the pawl forward and the wheel goes one tooth. The spring does the work, not the magnet, so a weaker current makes no difference to the step.

**The spring** goes from a hole in the frame to the lever's arm: any light one that lifts the armature. A screw under the pawl arm sets where it stops.

**The holding pawl** falls just after the driving one has finished. Without it the wheel would come back with the pawl.

**In the master.** The cam goes on the seconds arbor. Its nose lifts the lower blade, and lets it drop as soon as it has passed, so the current is short. All the slave clocks are wired one after another, so the same current goes through every one of them and they all step together.
""", """
**Cómo camina.** Con corriente: el imán jala la armadura hacia abajo, el trinquete se desliza hacia atrás sobre un diente y cae detrás del siguiente. Sin corriente: el resorte de la palanca empuja el trinquete hacia adelante y la rueda avanza un diente. El trabajo lo hace el resorte, no el imán, así que una corriente más débil no cambia el paso.

**El resorte** va de un orificio en el marco al brazo de la palanca: cualquiera ligero que levante la armadura. Un tornillo debajo del brazo del trinquete fija dónde se detiene.

**El trinquete de retención** cae justo después de que el de avance terminó. Sin él, la rueda regresaría con el trinquete.

**En el maestro.** La leva va en el eje de los segundos. Su nariz levanta la hoja de abajo y la suelta en cuanto pasó, así que la corriente es corta. Todos los repetidores van conectados uno tras otro, de modo que la misma corriente pasa por todos y dan el paso juntos.
""")
CODE = '''
R = wheel_dia / 2.0
STEP = 360.0 / teeth
ARC = 2.0 * math.pi * R / teeth
DEPTH = min(0.55 * ARC, 0.12 * R)
FOOT = R - DEPTH
HUB = 2.0 * pin_dia + 1.6
LONG = R + 0.5 * HUB + 0.8 * pin_dia + 3.0             # the driving pawl, along x
RISE = 0.1 * LONG                                      # its pin stands higher than its point, so that the push holds it down
PIN = (-LONG, FOOT + RISE)
AXIS = (-LONG, PIN[1] - pawl_arm)                      # of the lever
STROKE = 1.42 * ARC                                    # the pawl goes back so far
SWING = math.degrees(STROKE / pawl_arm)
SPREAD = 1.25 * core_dia                               # each core stands so far from the middle of the magnet
POLES = AXIS[1] - 0.5 * HUB - 0.6                      # height of the pole faces


def about(points, degrees, centre=(0.0, 0.0)):
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    return [(centre[0] + (x - centre[0]) * c - (y - centre[1]) * s, centre[1] + (x - centre[0]) * s + (y - centre[1]) * c) for x, y in points]


def rim(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def minute_wheel():
    """It turns clockwise. The steep faces look back; one of them stands on the y axis."""
    points = []
    for k in range(teeth):
        a = 90.0 - STEP * k
        points += [rim(FOOT, a), rim(R, a - 0.04 * STEP), rim(R, a - 0.16 * STEP)]
    body = flat(points, thickness)
    hub, edge = 1.1 * bore + 2.0, FOOT - max(3.0, 0.09 * R)
    if edge - hub > 5.0:
        body = cut_all(body, crossings(hub, edge, 5, max(2.0, 0.08 * R), thickness))
    return drill(body, bore)


def pawl(long_, rise):
    """The pawl as it lies against the face on the y axis: its point at x = 0, its pin at x = -`long_`."""
    low = FOOT + 0.3 * DEPTH
    wide = max(1.6, 0.045 * long_ + 0.5)
    shoulder = -0.62 * ARC
    high = R + 0.35 * DEPTH
    pin = (-long_, FOOT + rise)
    lean = math.atan2(pin[1] - high - 0.5 * wide, shoulder - pin[0])
    x, y = pin[0] + 0.42 * HUB * math.cos(lean), pin[1] - 0.42 * HUB * math.sin(lean)
    return [(-0.03 * ARC, low), (-0.03 * ARC, high + wide), (shoulder, high + wide), (x, y + 0.5 * wide), (x, y - 0.5 * wide), (shoulder - 0.3 * ARC, high + 0.02 * long_), (-0.1 * ARC, low)], pin


def driving_pawl():
    points, pin = pawl(LONG, RISE)
    body = flat(points, thickness).union(disc(HUB, thickness, 0.0, pin[0], pin[1]))
    return drill(body, pin_dia + play, pin[0], pin[1])


def holding_pawl():
    """The same pawl, shorter, farther round the wheel and a little behind its tooth."""
    long_ = 0.75 * R + HUB
    points, pin = pawl(long_, 0.1 * long_)
    a = -STEP * round(72.0 / STEP) + 0.12 * STEP
    pin = about([pin], a)[0]
    body = flat(about(points, a), thickness).union(disc(HUB, thickness, 0.0, pin[0], pin[1]))
    return drill(body, pin_dia + play, pin[0], pin[1])


def armature_lever():
    """It lies behind the pawl, whose pin it carries. The iron lies flat on the poles when the magnet pulls."""
    z = -thickness - play
    wide = max(2.0, 0.5 * HUB)
    body = capsule(AXIS, PIN, wide, thickness, z).union(disc(HUB, thickness, z, AXIS[0], AXIS[1])).union(disc(HUB, thickness, z, PIN[0], PIN[1]))
    half = SPREAD + 0.75 * core_dia
    middle = AXIS[0] - magnet_arm
    iron = [(middle - half, POLES + 0.3), (middle + half, POLES + 0.3), (middle + half, POLES + 0.3 + 0.8 * HUB), (middle - half, POLES + 0.3 + 0.8 * HUB)]
    arm = [(middle, POLES + 0.3 + 0.4 * HUB - 0.5 * wide), (AXIS[0], AXIS[1] - 0.5 * wide), (AXIS[0], AXIS[1] + 0.5 * wide), (middle, POLES + 0.3 + 0.4 * HUB + 0.5 * wide)]
    body = body.union(flat(about(iron, -SWING, AXIS), thickness, z)).union(flat(about(arm, -SWING, AXIS), thickness, z))
    body = body.union(disc(pin_dia, thickness + play + 0.7 * thickness + 0.3, z + 0.3 * thickness, PIN[0], PIN[1]))
    return drill(body, pin_dia + play, AXIS[0], AXIS[1])


def pillar(x, y0, y1, diameter):
    """A round thing standing along y, in the plane of the lever."""
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(y0 - y1).translate((x, y0, -play - 0.5 * thickness))


def coil_yoke():
    middle = AXIS[0] - magnet_arm
    foot = 0.6 * core_dia
    low = POLES - 0.35 * core_dia - coil_high
    body = cq.Workplane("XY").box(2.0 * SPREAD + 2.4 * core_dia, foot, 1.5 * core_dia).translate((middle, low - foot / 2.0, -play - 0.5 * thickness))
    for s in (-1.0, 1.0):
        x = middle + s * SPREAD
        body = body.union(pillar(x, low - 0.2, POLES, core_dia))
        body = body.union(pillar(x, low - 0.2, low + 0.08 * coil_high, 2.36 * core_dia)).union(pillar(x, low, low + coil_high, 2.1 * core_dia)).union(pillar(x, low + 0.92 * coil_high, low + coil_high, 2.36 * core_dia))
    return body


CAM = 0.32 * R + bore                                  # radius of the cam's round part
CAM_X = 1.15 * R + HUB + 3.4 * CAM + 12.0
NOSE = 0.16 * CAM + 1.0                                # how far its nose stands out


def contact_cam():
    points = []
    for k in range(120):
        a = 3.0 * k
        near = min(abs((a - 60.0 - 360.0 * j / noses + 180.0) % 360.0 - 180.0) for j in range(noses))
        points.append((CAM_X + (CAM + NOSE * max(0.0, 1.0 - near / 18.0)) * math.cos(math.radians(a)), (CAM + NOSE * max(0.0, 1.0 - near / 18.0)) * math.sin(math.radians(a))))
    return drill(flat(points, thickness), bore, CAM_X, 0.0)


def contact_blades():
    """The lower blade's round shoe stands a hair over the cam's round part, and the nose lifts it to the upper blade."""
    blade = max(0.6, 0.05 * CAM)
    shoe = 0.35 * CAM
    y0 = CAM + 0.3 + shoe
    y1 = y0 + 0.62 * NOSE + blade
    end = CAM_X + 0.9 * CAM
    wall = CAM_X - 2.6 * CAM - 4.0
    body = cq.Workplane("XY").box(0.8 * CAM + 4.0, y1 - y0 + 0.8 * CAM + 4.0, 1.2 * thickness, centered=(False, False, False)).translate((wall - 0.8 * CAM - 3.5, y0 - 0.4 * CAM - 2.0, 0))
    body = body.union(capsule((wall - 1.0, y0), (CAM_X, y0), blade, thickness)).union(disc(2.0 * shoe, thickness, 0.0, CAM_X, y0))
    body = body.union(capsule((wall - 1.0, y1 + 0.9 * blade), (end, y1 + 0.9 * blade), blade, thickness))
    body = body.union(capsule((CAM_X, y0), (end, y0), blade, thickness))
    for y, s in ((y0, 1.0), (y1 + 0.9 * blade, -1.0)):                   # the two points that touch
        body = body.union(flat([(end - 0.35 * CAM, y), (end - 0.05 * CAM, y), (end - 0.05 * CAM, y + s * 0.95 * blade), (end - 0.35 * CAM, y + s * 0.95 * blade)], thickness))
    return drill(body, 0.3 * CAM, wall - 0.4 * CAM - 1.7, (y0 + y1) / 2.0)
'''
NOTIME = False
