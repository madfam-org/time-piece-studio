NAME = ("Stepping Motor", "Motor paso a paso")
DESC = ("The motor of nearly every quartz watch and wall clock: a small round magnet in a split iron plate, and a coil. A pulse in the coil turns the magnet half a turn, the next pulse the other way turns it the other half. Turned from outside instead, the same parts are the generator that charges a watch from the wearer's arm, or the brake that keeps an electronic spring movement to time.",
        "El motor de casi todos los relojes de cuarzo, de pulso y de pared: un imán redondo y pequeño en una placa de hierro partida, y una bobina. Un pulso en la bobina gira el imán media vuelta; el siguiente, en sentido contrario, lo gira la otra media. Movidas desde afuera, las mismas piezas son el generador que carga un reloj con el brazo de quien lo lleva, o el freno que mantiene a tiempo un movimiento de muelle electrónico.")
BENEFIT = ("Billions of these run unseen. Ten times life size, a class can see how two pulses become a second hand's step.",
           "Miles de millones de estos trabajan sin que nadie los vea. Diez veces más grandes, un grupo puede ver cómo dos pulsos se vuelven el paso de un segundero.")
TAGS = ["stepping-motor", "lavet", "quartz", "stator", "rotor", "coil", "watch"]
MODES = """
stator | Stator | Estator | #9aa2ab | Soft iron, cut nearly in two at the necks so that the field must cross the magnet | Hierro dulce, casi partido en los cuellos para que el campo cruce el imán
core | Core | Núcleo | #7f8791 | The iron bar inside the coil; it closes the ring | La barra de hierro dentro de la bobina; cierra el anillo
coil | Coil | Bobina | #b5652f | Thousands of turns of thin wire, drawn as one body | Miles de vueltas de alambre delgado, dibujadas como un solo cuerpo
rotor | Rotor | Rotor | #8fa7c4 | The arbor, with the pinion that drives the train | El eje, con el piñón que mueve el rodaje
magnet | Magnet | Imán | #4b5563 | Magnetised across; the groove marks the line between its poles | Magnetizado de lado a lado; la ranura marca la línea entre sus polos
"""
PARAMS = """
#rotor | Rotor | Rotor
magnet_dia | 14 | 6..40/0.5 | Magnet | Imán | Diameter | Diámetro
magnet_height | 8 | 3..24/0.5 | Magnet height | Altura del imán | Along the arbor | A lo largo del eje
gap | 1.5 | 0.5..5/0.1 | Air gap | Entrehierro | Between magnet and stator | Entre el imán y el estator
pivot_dia | 1.4 | 0.6..4/0.1 | Pivots | Pivotes | Ends of the arbor | Extremos del eje
module | 1 | 0.5..2.5/0.1 | Module | Módulo | Of the pinion: pitch diameter over leaves | Del piñón: diámetro primitivo entre dientes
pinion_leaves | 8# | 6..12/1 | Pinion leaves | Dientes del piñón | Eight against sixty teeth is a common first step | Ocho contra sesenta dientes es un primer paso común
wheel_teeth | 60# | 24..120/1 | Teeth of its wheel | Dientes de su rueda | Of the wheel the pinion drives | De la rueda que mueve el piñón
#stator | Stator | Estator
stator_length | 90 | 40..220/1 | Length | Largo | Between the two screws | Entre los dos tornillos
coil_offset | 28 | 12..80/1 | To the coil | A la bobina | From the rotor's axis to the coil's | Del eje del rotor al de la bobina
arm_width | 12 | 5..30/0.5 | Arm width | Ancho de los brazos | Of the stator and the ends of the core | Del estator y de los extremos del núcleo
neck | 1.2 | 0.6..3/0.1 | Necks | Cuellos | Thin enough to fill with field at once | Tan delgados que el campo los llena enseguida
notch | 2 | 0.8..5/0.1 | Notches | Muescas | They set where the magnet rests with no pulse | Fijan dónde descansa el imán sin pulso
thickness | 4 | 1.5..10/0.5 | Plate thickness | Espesor de la placa | Stator and core | Estator y núcleo
screw_dia | 5 | 2..12/0.5 | Screw holes | Orificios de tornillo | They clamp core and stator together | Sujetan núcleo y estator
#coil | Coil | Bobina
coil_dia | 22 | 8..60/1 | Coil diameter | Diámetro de la bobina | Over the wire | Sobre el alambre
coil_length | 56 | 20..180/1 | Coil length | Largo de la bobina | With its end discs | Con sus discos
"""
RULES = """
stator_length >= coil_length + 2 * arm_width ;; The coil is too long for this stator ;; La bobina es muy larga para este estator
coil_offset >= coil_dia / 2 + arm_width / 2 + 1.5 ;; The coil would touch the stator's lower arm ;; La bobina tocaría el brazo inferior del estator
coil_offset >= coil_dia / 2 + magnet_dia / 2 + gap + 1.5 * neck + 3 ;; The coil would touch the ring around the rotor ;; La bobina tocaría el anillo alrededor del rotor
stator_length >= 2.6 * (magnet_dia + 2 * gap) + arm_width ;; The stator is too short for this rotor ;; El estator es muy corto para este rotor
arm_width >= screw_dia + 3 ;; The arms are too narrow for the screws ;; Los brazos son muy angostos para los tornillos
coil_dia >= 0.7 * arm_width + 5 ;; The coil is too thin around its core ;; La bobina es muy delgada alrededor de su núcleo
coil_dia * coil_dia >= 0.5 * arm_width * arm_width + 4 * thickness * thickness ;; The core does not fit in the coil ;; El núcleo no cabe en la bobina
notch <= 0.22 * magnet_dia ;; The notches are too large for this rotor ;; Las muescas son muy grandes para este rotor
neck + notch >= 1.6 ;; The ring around the rotor is too thin ;; El anillo alrededor del rotor es muy delgado
module * (pinion_leaves - 3.2) >= pivot_dia + 0.8 ;; The pinion is too small for its arbor ;; El piñón es muy pequeño para su eje
magnet_dia >= module * pinion_leaves / 2 + 4 ;; The magnet is too small for this pinion ;; El imán es muy pequeño para este piñón
magnet_height >= thickness ;; The magnet is thinner than the stator ;; El imán es más delgado que el estator
"""
PRESETS = """
wall-clock | stator | Wall clock movement | Máquina de reloj de pared | magnet_dia=20, magnet_height=10, stator_length=110, coil_offset=36, coil_dia=28, coil_length=70
"""
IFACES = """
rotor_hole | Rotor hole | Hueco del rotor | socket | magnet_dia, gap
pinion_teeth | Pinion | Piñón | spline | module, pinion_leaves, wheel_teeth | clock-gears
core_screws | Core screws | Tornillos del núcleo | bolt_pattern | stator_length, coil_offset, screw_dia
pivots | Pivots | Pivotes | hinge | pivot_dia | jewel-bearing
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, every part where it works: the rotor's axis at the origin, the stator on z = 0, the coil's axis along x at y = `coil_offset`.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja: el eje del rotor en el origen, el estator en z = 0, el eje de la bobina a lo largo de x en y = `coil_offset`.")
FIT = ("""
All five parts share one frame, so they go together as they come. Two screws clamp the ends of the core on the ends of the stator; with that the iron makes a ring, open only where the magnet stands.

With no current the magnet does not rest straight across. The two notches in the hole turn its resting place about forty-five degrees from the line of the field. So a pulse always finds it off to the same side, and it starts in the right direction. It swings half a turn and stays there. The next pulse has to be the other way round.

A crystal from `tuning-fork` beats 32,768 times a second. A chip halves that fifteen times and gives one pulse a second. One pulse is half a turn, so with eight leaves driving sixty teeth the first wheel turns 24 degrees.

As a **generator** or as a **brake** the same parts work backward: the train turns the magnet and the coil gives current.
""", """
Las cinco piezas comparten un marco, así que van juntas tal como salen. Dos tornillos aprietan los extremos del núcleo sobre los del estator; con eso el hierro forma un anillo, abierto sólo donde está el imán.

Sin corriente, el imán no descansa atravesado. Las dos muescas del hueco giran su lugar de descanso unos cuarenta y cinco grados respecto a la línea del campo. Así, un pulso siempre lo encuentra cargado al mismo lado y arranca en el sentido correcto. Gira media vuelta y ahí se queda. El siguiente pulso tiene que ir al revés.

Un cristal de `tuning-fork` late 32 768 veces por segundo. Un circuito divide eso a la mitad quince veces y da un pulso por segundo. Un pulso es media vuelta, así que con ocho dientes que mueven sesenta la primera rueda gira 24 grados.

Como **generador** o como **freno** las mismas piezas trabajan al revés: el rodaje gira el imán y la bobina da corriente.
""")
CODE = '''
HOLE = magnet_dia + 2.0 * gap
ENDS = [(-stator_length / 2.0, coil_offset), (stator_length / 2.0, coil_offset)]
RING = HOLE + 2.0 * max(1.6 * notch + neck, 0.3 * arm_width)
CORE_WIDTH = 0.7 * arm_width


def stator():
    body = disc(RING, thickness)
    for x, y in ENDS:
        body = body.union(capsule((x, y), (x, 0), arm_width, thickness)).union(capsule((x, 0), (0, 0), arm_width, thickness))
    body = drill(body, HOLE)
    for angle in (45.0, 225.0):                      # where the magnet will rest
        body = drill(body, 2.0 * notch, *polar(HOLE / 2.0, angle))
    reach = max(RING, arm_width) / 2.0
    for side in (-1.0, 1.0):                         # the necks
        slot = cq.Workplane("XY").box(1.6 * neck, reach, thickness + 2.0, centered=(True, False, False)).translate((0, HOLE / 2.0 + neck, -1.0))
        body = body.cut(slot if side > 0 else slot.mirror("XZ"))
    for x, y in ENDS:
        body = drill(body, screw_dia, x, y)
    return body


def core():
    body = None
    for x, y in ENDS:
        pad = disc(arm_width, thickness, thickness, x, y)
        body = pad if body is None else body.union(pad)
    bar_ = cq.Workplane("XY").box(stator_length, CORE_WIDTH, thickness, centered=(True, True, False)).translate((0, coil_offset, thickness))
    body = body.union(bar_)
    for x, y in ENDS:
        body = drill(body, screw_dia, x, y)
    return body


def coil():
    ends = 1.5
    body = cq.Workplane("YZ").circle(coil_dia / 2.0 - 0.8).extrude(coil_length).translate((-coil_length / 2.0, 0, 0))
    for x in (-coil_length / 2.0, coil_length / 2.0 - ends):
        body = body.union(cq.Workplane("YZ").circle(coil_dia / 2.0).extrude(ends).translate((x, 0, 0)))
    window = cq.Workplane("XY").box(2.0 * coil_length, CORE_WIDTH + 0.6, thickness + 0.6)
    return body.cut(window).translate((0, coil_offset, 1.5 * thickness))


LOW = (thickness - magnet_height) / 2.0              # the magnet is centred on the stator
FACE = 5.0 * module
STEM = max(pivot_dia + 0.6, 0.55 * module * (pinion_leaves - 3.2))


def rotor():
    top = LOW + magnet_height + 1.0
    body = arbor([(pivot_dia, 2.0 * pivot_dia), (STEM, 2.0 + magnet_height + 1.0 + FACE + 1.0), (pivot_dia, 2.0 * pivot_dia)], LOW - 2.0 - 2.0 * pivot_dia)
    return body.union(flat(clock_pinion_outline(pinion_leaves, module, wheel_teeth), FACE, top))


def magnet():
    body = drill(disc(magnet_dia, magnet_height, LOW), STEM)
    groove = cq.Workplane("XY").box(2.0 * magnet_dia, 0.08 * magnet_dia, 1.0).rotate((0, 0, 0), (0, 0, 1), 135.0)
    return body.cut(groove.translate((0, 0, LOW + magnet_height)))
'''
