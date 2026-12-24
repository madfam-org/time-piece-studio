NAME = ("Synchronous Clock Motor", "Motor síncrono de reloj")
DESC = ("The motor of the clock that is plugged into the wall and keeps no time of its own. The mains swing 50 or 60 times a second; a ring-shaped coil turns that into two rows of iron fingers that change poles together, and a magnet with the same number of poles walks from one finger to the next. It cannot go faster or slower than the mains, so the power station keeps the hour.",
        "El motor del reloj que se conecta a la pared y no lleva la hora por sí mismo. La red eléctrica oscila 50 o 60 veces por segundo; una bobina en forma de aro lo convierte en dos hileras de dedos de hierro que cambian de polo juntas, y un imán con el mismo número de polos camina de un dedo al siguiente. No puede ir más rápido ni más lento que la red, así que la hora la lleva la central eléctrica.")
BENEFIT = ("Count the fingers and you know its speed: a motor that explains itself.",
           "Cuenta los dedos y sabrás su velocidad: un motor que se explica solo.")
TAGS = ["synchronous-motor", "mains-clock", "claw-pole", "electric-clock", "motor"]
MODES = """
claw_plate | Plate with fingers | Placa con dedos | #8fa7c4 | Two of them face each other, with their fingers in between | Dos van de frente, con los dedos entre sí
coil_bobbin | Coil | Bobina | #b98a3a | A ring of wire between the two plates | Un aro de alambre entre las dos placas
pole_rotor | Rotor | Rotor | #7a5c9e | A magnet with many poles, its shaft and its pinion | Un imán de muchos polos, su eje y su piñón
motor_cup | Cup | Copa | #aab4bd | It carries the magnetism back round the outside, and holds one end of the shaft | Lleva el magnetismo de regreso por fuera, y sostiene un extremo del eje
motor_lid | Lid | Tapa | #c3cbd3 | It holds the other end of the shaft | Sostiene el otro extremo del eje
start_knob | Starting knob | Perilla de arranque | #c9a24a | The first ones had to be given a spin by hand | A los primeros había que darles una vuelta con la mano
"""
PARAMS = """
#poles | Poles | Polos
poles | 24# | 8..60/2 | Poles | Polos | Half of them on each plate | La mitad en cada placa
rotor_dia | 40 | 16..120/1 | Rotor | Rotor | Its diameter | Su diámetro
gap | 0.8 | 0.3..2/0.1 | Gap | Entrehierro | Between the magnet and the fingers | Entre el imán y los dedos
finger | 1.6 | 0.8..5/0.1 | Iron | Hierro | Thickness of plates and fingers | Espesor de placas y dedos
#coil | Coil | Bobina
height | 16 | 8..60/0.5 | Height | Altura | Between the two plates | Entre las dos placas
winding | 9 | 4..40/0.5 | Winding | Bobinado | From inside to outside | De adentro hacia afuera
wall | 2 | 1..6/0.1 | Wall | Pared | Of cup and lid | De la copa y la tapa
#shaft | Shaft | Eje
shaft_dia | 3 | 1.5..10/0.1 | Shaft | Eje | Its diameter | Su diámetro
leaves | 8# | 6..14/1 | Pinion leaves | Hojas del piñón | They drive the first wheel of the train | Mueven la primera rueda del rodaje
module | 1 | 0.5..3/0.1 | Module | Módulo | Size of the pinion's leaves | Tamaño de las hojas del piñón
play | 0.2 | 0.1..0.5/0.05 | Play | Juego | Where one part goes into another | Donde una pieza entra en otra
"""
RULES = """
3.14 * (rotor_dia + 2 * gap) >= poles * 2.2 ;; The fingers would be thinner than they are wide apart: use fewer poles or a larger rotor ;; Los dedos serían demasiado delgados: usa menos polos o un rotor mayor
rotor_dia >= 3 * shaft_dia + 6 ;; The rotor is too small for its shaft ;; El rotor es muy chico para su eje
module * (leaves - 3.4) >= shaft_dia * 0.72 ;; The pinion's leaves reach into the shaft: use more of them or a larger module ;; Las hojas del piñón llegan hasta el eje: usa más o un módulo mayor
module * (leaves + 3) + 2 <= rotor_dia ;; The pinion does not pass through the lid's middle ;; El piñón es más grande que el rotor
"""
PRESETS = """
one-turn-per-second | pole_rotor | 60 turns a minute at 60 per second | 60 vueltas por minuto con 60 por segundo | poles=60, rotor_dia=70, height=20
hand-started | start_knob | Hand-started | De arranque manual | poles=16, rotor_dia=52, gap=1
"""
IFACES = """
shaft_pinion | Pinion | Piñón | spline | module, leaves | clock-gears
bearings | Bearings | Cojinetes | socket | shaft_dia, play
fingers | Row of fingers | Hilera de dedos | grid | poles, gap
"""
PARTS = "clock_drives clock_teeth clock_wheels"
FRAME = ("millimetres, every part on the shaft's axis and at the height it works at: z = 0 is the underside of the lower plate. The plate is drawn as the lower one; the upper one is the same part turned over, half a finger step round.",
         "milímetros, todas las piezas en el eje y a la altura a la que trabajan: z = 0 es la cara de abajo de la placa inferior. La placa está dibujada como la inferior; la superior es la misma pieza volteada y girada medio paso de dedos.")
FIT = ("""
**Going together.** Into the cup go one plate with its fingers up, the coil, and the second plate with its fingers down between the others. The rotor goes in the middle and the lid closes it. The pinion comes out through the lid.

**Its speed.** Each swing of the current carries the rotor two poles on. Turns a minute are 120 times the swings a second, divided by the number of poles: 24 poles give 300 at 60 per second and 250 at 50 per second. A clock made for one mains runs wrong on the other, and that is the reason.

**Starting.** A motor like this can start either way round. Later ones have a small click that turns it back; the first ones waited for a hand on the knob, which also told the owner that the power had failed.

**What it is not.** A model of the parts. Do not connect a printed or home-wound one to the mains.
""", """
**Cómo van juntas.** En la copa entran una placa con los dedos hacia arriba, la bobina, y la segunda placa con los dedos hacia abajo entre los otros. El rotor va en el centro y la tapa lo cierra. El piñón sale por la tapa.

**Su velocidad.** Cada oscilación de la corriente lleva al rotor dos polos adelante. Las vueltas por minuto son 120 veces las oscilaciones por segundo, entre el número de polos: 24 polos dan 300 con 60 por segundo y 250 con 50 por segundo. Un reloj hecho para una red camina mal en la otra, y ésa es la razón.

**El arranque.** Un motor así puede arrancar hacia cualquiera de los dos lados. Los más nuevos tienen un trinquete chico que lo regresa; los primeros esperaban una mano en la perilla, que de paso avisaba que se había ido la luz.

**Lo que no es.** Un modelo de las piezas. No conectes a la red uno impreso o embobinado en casa.
""")
CODE = '''
NEAR = rotor_dia / 2.0 + gap                           # inside of the fingers, radius
FAR = NEAR + finger
COIL_IN = FAR + play + 0.2
COIL_OUT = COIL_IN + winding
EDGE = COIL_OUT + 0.4                                  # outside of the plates
TOP = 2.0 * finger + height                            # upper face of the upper plate
PITCH = 360.0 / poles


def claw_plate():
    """Turned in one piece, then cut away between the fingers: wide gaps above, narrow ones below."""
    end = finger + 0.9 * height
    body = turned([(NEAR, 0.0), (EDGE, 0.0), (EDGE, finger), (FAR, finger), (FAR, end), (NEAR, end)])
    wide, gaps = 0.36 * PITCH, []
    for k in range(poles // 2):
        a = 2.0 * PITCH * k
        gaps.append(sector(NEAR - 1.0, FAR + 0.8, a + wide, a + 2.0 * PITCH - wide, height, finger + 0.1))
        gaps.append(sector(NEAR - 0.8, FAR + 1.0, a + 0.66 * wide, a + 2.0 * PITCH - 0.66 * wide, height, finger + 0.55 * height))
    return cut_all(body, gaps)


def coil_bobbin():
    low, high = finger + 0.2, finger + height - 0.2
    cheek = max(0.8, 0.05 * height)
    a, b = COIL_IN, COIL_OUT
    core = a + max(0.8, 0.08 * winding)
    wire = b - 0.12 * winding
    outline = [(a, low), (b, low), (b, low + cheek), (wire, low + cheek), (wire, high - cheek), (b, high - cheek), (b, high), (a, high)]
    body = turned(outline)
    notch = cq.Workplane("XY").box(b - wire + 1.0, 0.16 * b, 0.6 * height, centered=(False, True, False)).translate((wire - 0.5, 0, high - 0.5 * height))
    return body.cut(notch) if core < wire else body


def pole_rotor():
    r, low = rotor_dia / 2.0, finger + 0.08 * height
    tall = 0.84 * height
    ring = tube(rotor_dia, rotor_dia - max(4.0, 0.22 * rotor_dia), tall, low)
    deep = 0.35 * min(gap, 1.0)
    for k in range(poles):                             # a mark between one pole and the next
        ring = ring.cut(disc(2.0 * deep, tall + 2.0, low - 1.0, (r + 0.4 * deep) * math.cos(math.radians(PITCH * (k + 0.5))), (r + 0.4 * deep) * math.sin(math.radians(PITCH * (k + 0.5)))))
    web = disc(rotor_dia - 3.0, 0.3 * tall, low + 0.35 * tall)
    hub = disc(2.0 * shaft_dia + 2.0, 0.8 * tall, low + 0.1 * tall)
    out = TOP + wall + 0.8                             # the pinion stands over the lid
    face = 5.0 * module + 1.0
    body = ring.union(web).union(hub).union(arbor([(shaft_dia, out + face + 0.5 * shaft_dia + wall)], -wall))
    return body.union(flat(clock_pinion_outline(leaves, module, 8 * leaves), face, out))


def motor_cup():
    r = EDGE + play
    body = turned([(0.0, -wall), (r + wall, -wall), (r + wall, TOP), (r, TOP), (r, 0.0), (0.0, 0.0)])
    slot = cq.Workplane("XY").box(wall + 2.0, 0.2 * r, 0.5 * height, centered=(False, True, False)).translate((r - 1.0, 0, finger + 0.4 * height))
    return drill(body.cut(slot), shaft_dia + play)


def motor_lid():
    r = EDGE + play + wall
    body = disc(2.0 * r, wall, TOP).union(tube(2.0 * NEAR - 0.6, 2.0 * NEAR - 0.6 - 2.0 * min(wall, 0.2 * NEAR), 0.6 * finger + 0.2, TOP - 0.6 * finger))
    for s in (-1.0, 1.0):
        body = body.union(capsule((s * (r - 0.5), 0.0), (s * (r + 2.4 * wall), 0.0), 3.4 * wall, wall, TOP)).cut(disc(1.7 * wall, 3.0 * wall, TOP - wall, s * (r + 2.4 * wall), 0.0))
    return drill(body, shaft_dia + play)


def start_knob():
    """It goes on the end of the shaft at the back, and stands clear of the cup."""
    d = 4.0 * shaft_dia + 8.0
    body = knurled(d, 1.6 * shaft_dia + 2.0, 18, 0.03 * d, 0.0).union(disc(2.0 * shaft_dia + 2.0, shaft_dia + 0.5, 1.6 * shaft_dia + 1.5))
    body = body.cut(disc(shaft_dia + 0.1, 2.6 * shaft_dia + 2.0, 0.8 * shaft_dia))
    return body.translate((0, 0, -wall - 0.5 - 2.6 * shaft_dia - 2.0))
'''
NOTIME = False
