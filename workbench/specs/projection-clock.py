NAME = ("Projection Clock", "Reloj de proyección")
DESC = ("A small lamp throws the time on the wall or the ceiling. The light passes through a dial cut in a disc, past two clear discs that carry the hands, and out through a lens that screws in and out until the picture is sharp.",
        "Una lámpara pequeña proyecta la hora en la pared o en el techo. La luz pasa por una carátula calada en un disco, por dos discos transparentes que llevan las manecillas, y sale por un lente que se enrosca hasta que la imagen queda nítida.")
BENEFIT = ("The time can be read from bed, large and without glasses.",
           "La hora se lee desde la cama, grande y sin lentes.")
TAGS = ["projection", "projector", "lens", "slide", "dial", "night", "clock"]
MODES = """
lamp_house | Lamp house | Casa de la lámpara | #3d4650 | Holds the lamp at one end and the dial at the other | Lleva la lámpara en un extremo y la carátula en el otro
dial_slide | Dial | Carátula | #a7b0ba | Its marks and figures are holes | Sus marcas y números son huecos
hour_slide | Hour disc | Disco de la hora | #dfe4ea | Clear, with a short dark hand | Transparente, con una manecilla corta oscura
minute_slide | Minute disc | Disco de los minutos | #cfe3ee | Clear, with a long dark hand | Transparente, con una manecilla larga oscura
focus_tube | Focus tube | Tubo de enfoque | #7c6a9c | Screws into the lamp house and holds the lens | Se enrosca en la casa de la lámpara y sostiene el lente
lens | Lens | Lente | #bcd8ea | Flat on one side, round on the other | Plano por un lado y curvo por el otro
swivel_foot | Foot | Pie | #a86a4a | Lets the light point at the wall or the ceiling | Permite apuntar a la pared o al techo
"""
PARAMS = """
#slide | Dial | Carátula
slide_dia | 40 | 24..90/1 | Diameter | Diámetro | Of the dial and the two discs | De la carátula y los dos discos
slide_thick | 1.2 | 0.8..3/0.1 | Thickness | Espesor | Of each | De cada uno
pinion_dia | 3 | 1.5..8/0.1 | Centre | Centro | Bore of the discs | Orificio de los discos
#lens | Lens | Lente
focal | 45 | 25..120/1 | Focal length | Distancia focal | From the lens to a sharp picture of something far away | Del lente a la imagen nítida de algo lejano
lens_dia | 26 | 14..60/1 | Diameter | Diámetro | Of the lens | Del lente
glass | 1.49 | 1.4..1.8/0.01 | Material | Material | How strongly it bends light: 1.49 for acrylic, 1.52 for glass | Cuánto desvía la luz: 1.49 el acrílico, 1.52 el vidrio
#house | House | Casa
lamp_dia | 12 | 3..40/0.5 | Lamp | Lámpara | Its diameter | Su diámetro
pitch | 3 | 1.5..6/0.5 | Thread | Rosca | One turn moves the lens this far | Lo que avanza el lente en una vuelta
wall | 2 | 1.2..5/0.1 | Walls | Paredes | Thickness | Espesor
play | 0.3 | 0.15..0.8/0.05 | Play | Juego | Of thread and discs | De la rosca y los discos
"""
RULES = """
slide_dia >= lens_dia + 2 * wall + 4 ;; The lens is too large for this dial ;; El lente es muy grande para esta carátula
focal >= 1.4 * lens_dia ;; The lens would be too fat for its diameter ;; El lente quedaría muy grueso para su diámetro
slide_dia >= lamp_dia + 2 * wall + 4 ;; The lamp is too large for this house ;; La lámpara es muy grande para esta casa
0.12 * slide_dia >= pinion_dia ;; The centre is too large for this dial ;; El centro es muy grande para esta carátula
pitch >= 3 * play ;; The play is too large for this thread ;; El juego es muy grande para esta rosca
wall >= 0.35 * pitch + 0.4 ;; The walls are too thin for this thread ;; Las paredes son muy delgadas para esta rosca
"""
PRESETS = """
ceiling | lamp_house | Ceiling | Techo | slide_dia=60, focal=80, lens_dia=40, lamp_dia=20, pitch=4, wall=2.6, play=0.35
"""
IFACES = """
discs | Discs' axis | Eje de los discos | hinge | pinion_dia | motion-work
focus | Focus thread | Rosca de enfoque | threaded_socket | slide_dia, pitch
lamp | Lamp | Lámpara | socket | lamp_dia
"""
PARTS = "clock_wheels clock_marks clock_bars"
FRAME = ("millimetres, +z along the light, from the lamp toward the wall; the dial's face is z = 0 and twelve o'clock is drawn toward +y. The focus tube is drawn where it throws a sharp picture two metres away. The foot stands under the house, with its axle along x.",
         "milímetros, +z en el sentido de la luz, de la lámpara hacia la pared; la cara de la carátula es z = 0 y las doce están dibujadas hacia +y. El tubo de enfoque está donde da una imagen nítida a dos metros. El pie queda debajo de la casa, con su eje a lo largo de x.")
FIT = ("""
Lamp, dial, hour disc, minute disc and lens stand one behind the other. A movement at the side turns the two discs from their edges or from the centre.

**Upside down.** A lens turns the picture over, top for bottom and left for right. So put the dial in with twelve down and its face toward the lamp: on the wall it reads right.

**Sharp.** Far away the picture is sharp with the lens one focal length from the dial, and nearer it needs a little more. Turn the tube until it is. The picture grows with the distance: at two metres it is about forty times the dial with a lens of 50 mm.

**Printing.** The three discs and the lens need a clear material. Sand and polish the lens, or put a bought lens of the same focal length in its place. Paint or print the hands dark.
""", """
Lámpara, carátula, disco de la hora, disco de los minutos y lente van uno detrás de otro. Un movimiento a un lado gira los dos discos desde el borde o desde el centro.

**De cabeza.** Un lente voltea la imagen, de arriba abajo y de izquierda a derecha. Por eso pon la carátula con las doce hacia abajo y la cara hacia la lámpara: en la pared se lee bien.

**Nítida.** A lo lejos la imagen es nítida con el lente a una distancia focal de la carátula, y más cerca necesita un poco más. Gira el tubo hasta que lo esté. La imagen crece con la distancia: a dos metros mide unas cuarenta veces la carátula con un lente de 50 mm.

**Impresión.** Los tres discos y el lente necesitan un material transparente. Lija y pule el lente, o pon en su lugar uno comprado de la misma distancia focal. Pinta o imprime oscuras las manecillas.
""")
CODE = '''
R = slide_dia / 2.0
SPACE = 0.6                                   # between one disc and the next
STEP = slide_thick + 1.0 + SPACE              # a disc, its hand, and a little air
SHARP = focal * 2000.0 / (2000.0 - focal)     # from the dial to the lens, for a wall two metres away
INSIDE = R + play                             # of the house, round the discs
THREAD = 0.35 * pitch                         # depth of the thread
TUBE = R + THREAD + 0.3                       # outside of the focus tube, over its thread; the discs pass through the house's nut
NUT_IN = TUBE + play                          # bore of the house's nut
RIDGE = 0.5 * pitch - 0.5 * play              # height of each thread; the two lie half a turn's advance apart
OUT = NUT_IN + wall                            # outside of the house
RIB = 1.2                                     # the ledge that the dial leans on
LENS_AT = SHARP
CURVE = (glass - 1.0) * focal                 # radius of the lens's round face
RISE = CURVE - math.sqrt(CURVE * CURVE - lens_dia * lens_dia / 4.0)
EDGE = 1.6                                    # the lens's edge
GRIP = 7.0
NUT = 4.0 * pitch                             # length of the house's thread
FRONT = 2.0 * STEP + slide_thick + 2.0        # where that thread begins
DEEP = 1.1 * slide_dia                        # from the lamp to the dial


def screw(radius, high, z, turns, wide):
    """A thread as one bent bar, half sunk in the wall it stands on."""
    count = int(16 * turns)
    return bent_bar([bar_corners(radius, 360.0 * turns * k / count, z + pitch * turns * k / count, wide, high) for k in range(count + 1)])


def lamp_house():
    body = turned([(lamp_dia / 2.0 + play, -DEEP - wall), (OUT, -DEEP - wall), (OUT, FRONT + NUT + pitch), (NUT_IN, FRONT + NUT + pitch), (NUT_IN, FRONT),
                   (INSIDE, FRONT - 1.0), (INSIDE, -slide_thick), (INSIDE - RIB, -slide_thick), (INSIDE - RIB, -DEEP), (lamp_dia / 2.0 + play, -DEEP)])
    body = body.union(screw(NUT_IN - 0.25 * THREAD, RIDGE, FRONT + 0.7 * pitch, NUT / pitch - 0.2, 1.5 * THREAD))
    for a in range(0, 360, 60):                        # to let the heat out
        body = body.cut(capsule((NUT_IN - 2.0, 0.0), (OUT + 2.0, 0.0), 0.2 * R, 0.4 * DEEP, -0.75 * DEEP).rotate((0, 0, 0), (0, 0, 1), a + 30.0))
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("YZ").circle(0.16 * R).extrude(wall + 3.0).translate((0 if s > 0 else -wall - 3.0, 0, -0.5 * DEEP)).translate((s * (OUT - 0.4 * wall), 0, 0)))
    return body


def dial_slide():
    body = drill(disc(slide_dia, slide_thick, -slide_thick), pinion_dia)
    marks = dial_marks(12, 0.84 * R, 0.94 * R, 0.05 * R, slide_thick + 2.0, -slide_thick - 1.0, skip=3)
    words = dial_figures(["12", "3", "6", "9"], 0.72 * R, 0.3 * R, slide_thick + 2.0, -slide_thick - 1.0)
    body = body.cut(marks.add(words))
    for clock in (180.0, 270.0):                       # the middles of the 6 and the 9 would fall out without a bridge
        x, y = dial_point(0.72 * R, clock)
        body = body.union(capsule((x, y - 0.2 * R), (x, y + 0.2 * R), 0.045 * R, slide_thick, -slide_thick))
    return body


def hand_disc(z, reach, width):
    body = disc(slide_dia, slide_thick, z).union(capsule((0.0, 0.0), (0.0, reach), width, 0.8, z + slide_thick - 0.2))
    return drill(body, pinion_dia)


def hour_slide():
    return hand_disc(SPACE, 0.44 * R, 0.13 * R)


def minute_slide():
    return hand_disc(SPACE + STEP, 0.66 * R, 0.08 * R)


def focus_tube():
    """Its thread stands in the house's; the lens lies on a ledge at the far end."""
    low, high = FRONT + 0.6, max(LENS_AT + EDGE + RISE + 2.0, FRONT + NUT + pitch + GRIP + 1.0)
    bore, ledge = lens_dia / 2.0 + 0.15, lens_dia / 2.0 - 1.2
    outside = TUBE - THREAD
    body = turned([(ledge, low), (outside, low), (outside, high - GRIP), (outside + THREAD + wall, high - GRIP), (outside + THREAD + wall, high), (bore, high), (bore, LENS_AT), (ledge, LENS_AT)])
    turns = (min(high - GRIP, FRONT + NUT) - low - 0.8 * pitch) / pitch
    skip = 0.2 * pitch + pitch                         # so that it lies between the turns of the house's
    return body.union(screw(outside + 0.25 * THREAD, RIDGE, FRONT + skip, max(0.6, turns - 1.2), 1.5 * THREAD))


def lens():
    r = lens_dia / 2.0
    top = LENS_AT + EDGE
    edge = [(0.0, LENS_AT + 0.02), (r, LENS_AT + 0.02), (r, top)]
    for k in range(1, 24):                             # the last step to the axis is flat
        x = r * (1.0 - k / 24.0)
        edge.append((x, top + math.sqrt(CURVE * CURVE - x * x) - CURVE + RISE))
    edge.append((0.0, edge[-1][1]))
    return turned(edge)


def swivel_foot():
    middle, down = -0.5 * DEEP, 1.3 * OUT + 6.0
    arm = max(3.0, 1.2 * wall)
    at = OUT + 1.0
    base = cq.Workplane("XZ").rect(2.0 * (at + arm), 1.5 * OUT).extrude(arm).translate((0, -down + arm, middle))
    for s in (-1.0, 1.0):
        x = s * (at + arm / 2.0)
        cheek = cq.Workplane("XY").box(arm, down, 0.6 * R, centered=(True, False, True)).translate((x, -down, middle)).union(cq.Workplane("YZ").circle(0.3 * R).extrude(arm).translate((x - arm / 2.0, 0, middle)))
        base = base.union(cheek.cut(cq.Workplane("YZ").circle(0.16 * R + play).extrude(arm + 2.0).translate((x - arm / 2.0 - 1.0, 0, middle))))
    return base
'''
