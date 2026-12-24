NAME = ("Retrograde Hand", "Manecilla retrógrada")
DESC = ("A hand that sweeps along an arc, reaches the last mark, and flies back to the first. A snail turns once while the hand crosses its scale. A lever rides on the snail's edge, and its toothed arc turns the hand's pinion. At the end of the edge the lever falls and the hand goes home.",
        "Una manecilla que recorre un arco, llega a la última marca y vuelve de golpe a la primera. Un caracol da una vuelta mientras la manecilla cruza su escala. Una palanca se apoya en el borde del caracol y su arco dentado gira el piñón de la manecilla. Donde el borde termina, la palanca cae y la manecilla vuelve a su lugar.")
BENEFIT = ("The snail, the lever and the rack show in three pieces how a steady turn becomes any motion wanted, which is the idea behind every cam.",
           "El caracol, la palanca y el arco dentado enseñan en tres piezas cómo una vuelta pareja se vuelve el movimiento que se quiera: la idea detrás de toda leva.")
TAGS = ["retrograde", "snail-cam", "rack", "display", "watch", "clock"]
MODES = """
retro_snail | Snail | Caracol | #c9a24a | Its edge rises for the whole turn, then drops | Su borde sube toda la vuelta y luego cae
retro_lever | Rack lever | Palanca con cremallera | #9aa7b5 | A round finger below, a toothed arc above | Un dedo redondo abajo, un arco dentado arriba
retro_pinion | Hand pinion | Piñón de la manecilla | #b98f3e | Carries the hand | Lleva la manecilla
retro_spring | Return spring | Resorte de regreso | #8d9aa8 | Presses the finger on the snail | Aprieta el dedo contra el caracol
retro_scale | Scale | Escala | #dcdfe4 | An arc of marks round the hand's axis | Un arco de marcas alrededor del eje de la manecilla
"""
PARAMS = """
#hand | Hand and scale | Manecilla y escala
span | 120° | 60..180/1 | Arc of the hand | Arco de la manecilla | From the first mark to the last | De la primera marca a la última
divisions | 30# | 5..62/1 | Divisions | Divisiones | Of the scale: 60 minutes, 30 days, 6 week days | De la escala: 60 minutos, 30 días, 6 días de la semana
long_every | 5# | 1..15/1 | Long mark every | Marca larga cada | Divisions between two long marks | Divisiones entre dos marcas largas
scale_dia | 130 | 40..300/1 | Scale | Escala | Diameter of the arc of marks | Diámetro del arco de marcas
relief | 0.8 | 0.3..2/0.1 | Relief | Relieve | Of the marks | De las marcas
#rack | Rack and pinion | Cremallera y piñón
module | 1.5 | 0.5..4/0.05 | Module | Módulo | Size of the teeth | Tamaño de los dientes
pinion_teeth | 12# | 8..20/1 | Pinion | Piñón | Teeth | Dientes
rack_teeth | 72# | 40..160/1 | Rack circle | Círculo de la cremallera | Teeth it would have if it went all the way round | Dientes que tendría si diera toda la vuelta
#cam | Snail and lever | Caracol y palanca
arm | 40 | 15..120/0.5 | Lever arm | Brazo de la palanca | From its pivot to its finger | De su pivote a su dedo
low_dia | 26 | 8..90/0.5 | Snail at its lowest | Caracol en lo más bajo | Diameter where the hand is at the first mark | Diámetro donde la manecilla está en la primera marca
nose | 3 | 1..10/0.1 | Finger | Dedo | Diameter of the round finger | Diámetro del dedo redondo
thickness | 2.5 | 1..6/0.1 | Thickness | Espesor | Of every flat part | De cada pieza plana
bore | 5 | 1.5..14/0.5 | Bores | Orificios | Of snail, lever and pinion | Del caracol, la palanca y el piñón
blade | 1.2 | 0.6..3/0.1 | Blade | Hoja | Thickness of the spring | Grueso del resorte
screw_dia | 3 | 1.5..6/0.5 | Screws | Tornillos | Of spring and scale | Del resorte y de la escala
"""
RULES = """
0.8 * low_dia >= bore + 3 ;; The snail is too small for its bore ;; El caracol es muy chico para su orificio
low_dia >= 4 * nose ;; The finger is too large for the foot of this snail ;; El dedo es muy grande para el pie de este caracol
span * pinion_teeth <= 40 * rack_teeth ;; The lever would swing more than 40 degrees: give the rack more teeth ;; La palanca giraría más de 40 grados: dale más dientes a la cremallera
span * pinion_teeth >= 8 * rack_teeth ;; The snail would hardly rise: give the rack fewer teeth ;; El caracol casi no subiría: dale menos dientes a la cremallera
module * (pinion_teeth - 3) >= bore + 2 ;; The pinion is too small for its bore ;; El piñón es muy chico para su orificio
module * rack_teeth >= 4 * bore + 8 ;; The rack is too close to its pivot ;; La cremallera queda muy cerca de su pivote
0.0175 * span * pinion_teeth * arm <= low_dia * rack_teeth ;; The snail is too steep for its size ;; El caracol sube demasiado para su tamaño
arm * rack_teeth - 0.0175 * span * pinion_teeth * arm >= (low_dia / 2 + 1.2 * bore + 3) * rack_teeth ;; The lever's pivot would touch the snail ;; El pivote de la palanca tocaría el caracol
scale_dia >= module * pinion_teeth + 30 ;; The scale is too small for its pinion ;; La escala es muy chica para su piñón
0.0087 * span * scale_dia >= 1.5 * divisions ;; The marks would run together ;; Las marcas se juntarían
nose >= 1.2 * blade ;; The finger is too thin for this spring ;; El dedo es muy delgado para este resorte
"""
PRESETS = """
minutes | retro_scale | 60 minutes | 60 minutos | span=180, divisions=60, long_every=5, rack_teeth=96, pinion_teeth=12, module=1.2
"""
IFACES = """
snail_bore | Snail bore | Orificio del caracol | socket | bore | motion-work, clock-gears
hand_seat | Hand seat | Asiento de la manecilla | boss | bore | watch-hands
lever_pivot | Lever pivot | Pivote de la palanca | hinge | bore
rack_teeth_mesh | Rack and pinion | Cremallera y piñón | spline | module, rack_teeth, pinion_teeth
"""
PARTS = "clock_teeth clock_wheels clock_cams clock_marks"
FRAME = ("millimetres, +z toward the viewer, every part where it works, with the hand at the first mark: the snail's axis at the origin, the lever's pivot to the left of it, the hand's axis straight above that pivot. All the moving parts lie on z = 0.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja, con la manecilla en la primera marca: el eje del caracol en el origen, el pivote de la palanca a su izquierda, el eje de la manecilla derecho arriba de ese pivote. Las piezas que se mueven descansan en z = 0.")
FIT = ("""
The five parts share one frame, so they go together as they come. The snail turns clockwise, once for each crossing of the hand.

**The edge is computed, not drawn.** For every place of the hand the part asks where the finger's middle has to stand, and the edge follows from that. So the hand moves by equal steps for equal parts of the turn.

**The last moment.** A round finger cannot reach into the corner of the drop. The hand is right until it is almost at the last mark, falls back a little early, and waits at the first mark for its time to come. With a thinner finger the wait is shorter.

**The spring** pulls the hand home and presses the finger on the edge. It must be soft: the snail lifts it for the whole turn.

The pinion's collar takes a hand from the hands family. Snail, rack and pinion can turn a scale of minutes, of hours, of days of the week or of the month: only the wheel that turns the snail changes.
""", """
Las cinco piezas comparten un marco, así que van juntas tal como salen. El caracol gira en el sentido de las manecillas, una vuelta por cada recorrido de la manecilla.

**El borde se calcula, no se dibuja.** Para cada lugar de la manecilla la pieza pregunta dónde tiene que estar el centro del dedo, y de ahí sale el borde. Así la manecilla avanza pasos iguales en partes iguales de la vuelta.

**El último momento.** Un dedo redondo no alcanza a entrar en la esquina de la caída. La manecilla va bien hasta casi la última marca, se regresa un poco antes de tiempo y espera en la primera marca a que llegue su hora. Con un dedo más delgado la espera es más corta.

**El resorte** regresa la manecilla y aprieta el dedo contra el borde. Debe ser suave: el caracol lo levanta durante toda la vuelta.

El collar del piñón recibe una manecilla de la familia de manecillas. Con caracol, cremallera y piñón se mueve una escala de minutos, de horas, de días de la semana o del mes: sólo cambia la rueda que gira el caracol.
""")
CODE = '''
SWING = span * pinion_teeth / rack_teeth               # what the lever turns while the hand crosses its scale
LOW = low_dia / 2.0 + nose / 2.0                       # the finger's middle at the first mark, straight above the snail's axis
PIVOT = (-arm, LOW)                                    # level with the finger at the first mark, so that it falls along the drop
WAIT = math.degrees(math.asin(min(0.9, (nose / 2.0 + 0.3) / LOW))) / 360.0 * 1.1 + 0.004    # the part of a turn the drop takes
FAR = module * (rack_teeth + pinion_teeth) / 2.0       # from the lever's pivot to the hand's axis
HAND = (PIVOT[0], PIVOT[1] + FAR)
STEP = 360.0 / rack_teeth
HUB = max(1.8 * bore, bore + 4.0)
BEAM = max(1.3 * nose, 0.6 * HUB)                      # width of the lever's arms
BOW = 0.3 * (LOW + arm * math.sin(math.radians(SWING))) * (math.tan(math.radians(SWING)) + math.radians(SWING) * arm / (2.0 * math.pi * LOW)) ** 2 + 0.5
FACE = thickness + 0.5                                 # lower face of the scale


def spot(radius, degrees, about=(0.0, 0.0)):
    a = math.radians(degrees)
    return (about[0] + radius * math.cos(a), about[1] + radius * math.sin(a))


def retro_snail():
    """Drawn with the hand at the first mark. The drop follows the arc on which the finger falls."""
    count = 150
    track = [turn([lever_tip(PIVOT, arm, SWING * max(0.0, i / count - WAIT))], 360.0 * (i / count - WAIT))[0] for i in range(count + 1)]
    edge = cam_edge(track, nose + 0.06, False)
    fall = [turn([lever_tip(PIVOT, arm, SWING * (1.0 - i / 9.0))], -360.0 * WAIT)[0] for i in range(10)]
    for i in range(1, 9):
        part = i / 9.0
        edge.append(tuple(fall[i][k] + (edge[count][k] - fall[0][k]) * (1.0 - part) + (edge[0][k] - fall[9][k]) * part for k in (0, 1)))
    return drill(flat(edge, thickness), bore)


def retro_lever():
    """The finger's arm to the right, the toothed arc on top, a tail for the spring to the left."""
    tip = (arm, 0.0)
    knee = (tip[0] - (BEAM - nose) / 2.0, BEAM / 2.0 + max(BEAM / 2.0 + 0.8 * nose, BOW))      # the finger hangs from the beam, clear of the rising edge and of the drop
    body = disc(HUB, thickness).union(capsule((-0.45 * arm, 0.0), (0, 0), BEAM, thickness))
    body = body.union(capsule((0, 0), knee, BEAM, thickness)).union(capsule(knee, tip, nose, thickness))
    half = SWING / 2.0 + 2.5 * STEP
    middle = 90.0 - SWING / 2.0                        # it stands so far to the right at the first mark
    root = module * (rack_teeth / 2.0 - 1.9)
    teeth = turn(clock_wheel_outline(rack_teeth, module, pinion_teeth), 90.0 + STEP / 2.0)
    strut = max(1.6 * module, 0.35 * HUB)
    arc = flat(teeth, thickness).intersect(sector(root - max(2.5 * module, 1.1 * strut), module * rack_teeth, middle - half, middle + half, thickness + 2.0, -1.0))
    body = body.union(arc)
    for side in (-0.6, 0.6):
        body = body.union(capsule((0, 0), spot(root - 0.55 * strut, middle + side * half), strut, thickness))
    return drill(body, bore).translate((*PIVOT, 0))


def retro_pinion():
    body = flat(turn(clock_pinion_outline(pinion_teeth, module, rack_teeth), -90.0), thickness)
    seat = module * (pinion_teeth - 3.0) * 0.9
    body = body.union(disc(seat, 2.0 * thickness + 1.5, thickness - 0.2))
    return drill(body, 0.6 * bore).translate((*HAND, 0))


def retro_spring():
    """A thin blade under the lever's tail: it lifts the tail, and so presses the finger down."""
    tail = (PIVOT[0] - 0.42 * arm, PIVOT[1])
    end = (tail[0], tail[1] - (BEAM + blade) / 2.0 - 0.02)
    foot = (end[0] - 0.75 * arm, end[1] - 0.12 * arm)
    body = capsule(end, foot, blade, thickness).union(disc(2.4 * screw_dia, thickness, 0.0, *foot))
    return drill(body, screw_dia, *foot)


def retro_scale():
    """The first mark is to the left."""
    outer = scale_dia / 2.0
    wide = min(0.35 * 0.01745 * span * outer / divisions, 1.6)
    start, stop = 90.0 + span / 2.0, 90.0 - span / 2.0
    more = 57.3 * 2.2 * screw_dia / outer              # degrees beyond the last mark, for a screw
    body = sector(outer - 9.0, outer + 2.0, stop - more, start + more, thickness, FACE)
    for degrees in (stop - more, start + more):
        body = body.union(disc(3.2 * screw_dia, thickness, FACE, *spot(outer - 3.5, degrees)))
    for degrees in (stop - more, start + more):
        body = drill(body, screw_dia, *spot(outer - 3.5, degrees))
    for k in range(divisions + 1):
        a = start - span * k / divisions
        far = k % long_every == 0
        body = body.union(capsule(spot(outer - (6.5 if far else 3.5), a), spot(outer, a), wide * (1.5 if far else 1.0), relief + 0.2, FACE + thickness - 0.2))
    return body.translate((*HAND, 0))
'''
NOTIME = False
