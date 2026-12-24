NAME = ("Pinwheel Escapement", "Escape de rueda de clavijas")
DESC = ("The escapement of many French tower clocks and regulators: instead of teeth the wheel has half-round pins standing on its face, and the pallets are two long arms that hang beside each other with the pins passing between them. A pin rests on one toe, slides off its slope and gives the push, and drops on the toe of the other arm. Both pushes point the same way along the arbor's side, so the clock's pivots carry less.",
        "El escape de muchos relojes de torre y reguladores franceses: en lugar de dientes la rueda tiene clavijas de media caña paradas sobre su cara, y las paletas son dos brazos largos que cuelgan uno junto al otro, con las clavijas pasando entre ellos. Una clavija descansa en una uña, resbala por su pendiente y da el empuje, y cae en la uña del otro brazo. Los dos empujes van del mismo lado del eje, así que los pivotes del reloj cargan menos.")
BENEFIT = ("Pins are easier to make by hand than teeth, and a broken one is replaced on its own. It is a good first escapement to build.",
           "Las clavijas son más fáciles de hacer a mano que los dientes, y si una se rompe se cambia sola. Es un buen primer escape para construir.")
TAGS = ["pinwheel-escapement", "pin-wheel", "dead-beat", "escapement", "tower-clock", "regulator"]
MODES = """
wheel | Pinwheel | Rueda de clavijas | #c9a24a | A crossed wheel with half-round pins on its face | Una rueda calada con clavijas de media caña en su cara
pallets | Pallets | Paletas | #8fa7c4 | Two arms on one arbor, each with its toe | Dos brazos en un mismo eje, cada uno con su uña
"""
PARAMS = """
#wheel | Wheel | Rueda
pins | 30# | 16..60/1 | Pins | Clavijas | Thirty make a seconds hand of the wheel, with a one-second pendulum | Treinta hacen de la rueda un segundero, con péndulo de un segundo
pin_circle | 100 | 50..240/1 | Pin circle | Círculo de clavijas | Diameter through the middle of the pins | Diámetro por el centro de las clavijas
pin_dia | 3 | 1..10/0.1 | Pin | Clavija | Diameter, before half of it is cut away | Diámetro, antes de quitarle la mitad
pin_height | 8 | 3..24/0.5 | Pin height | Altura de la clavija | Above the wheel's face | Sobre la cara de la rueda
#act | How it acts | Cómo actúa
arm | 80 | 35..220/1 | Arm length | Largo de los brazos | From the pallet arbor down to the pins | Del eje de las paletas a las clavijas
lift | 3° | 1.5..6/0.1 | Lift | Levante | Swing given by one pin on one toe | Giro que da una clavija en una uña
lock | 0.6° | 0.2..2/0.1 | Rest | Reposo | How far a pin lands above the slope | Cuánto antes de la pendiente cae la clavija
drop | 0.8 | 0.3..2.5/0.1 | Drop | Caída | Free fall of a pin from one toe to the other | Caída libre de una clavija de una uña a la otra
#pallets | Pallets | Paletas
arm_width | 7 | 2..24/0.5 | Arm width | Ancho de los brazos | Of each arm | De cada brazo
toe_length | 9 | 4..30/0.5 | Toe length | Largo de la uña | Behind its slope | Detrás de su pendiente
pallet_hub | 16 | 6..50/0.5 | Pallet hub | Cubo de las paletas | Round their arbor | Alrededor de su eje
pallet_bore | 4 | 1..16/0.1 | Pallet bore | Barreno de las paletas | Hole for their arbor | Orificio para su eje
#body | Bodies | Cuerpos
rim_width | 7 | 3..24/0.5 | Rim width | Ancho del aro | Of the wheel under the pins | De la rueda debajo de las clavijas
hub_dia | 16 | 6..50/0.5 | Hub diameter | Diámetro del cubo | Of the wheel | De la rueda
bore | 4 | 1..16/0.1 | Bore | Barreno | Hole for the wheel's arbor | Orificio para el eje de la rueda
thickness | 3 | 1.5..12/0.1 | Thickness | Espesor | Of the wheel and of the arms | De la rueda y de los brazos
"""
RULES = """
1.5708 * pin_circle / pins >= pin_dia / 2 + drop + 1 ;; The pins are too close for a toe to pass between them: use fewer or thinner pins, or less drop ;; Las clavijas están muy juntas para que pase una uña: usa menos o más delgadas, o menos caída
lift - lock >= 0.8 + 28.65 * pin_dia / arm ;; The rest and the pin take up the whole lift: use more lift, longer arms or thinner pins ;; El reposo y la clavija ocupan todo el levante: usa más levante, brazos más largos o clavijas más delgadas
arm * lift <= 120 * (1.5708 * pin_circle / pins - pin_dia / 2 - drop) ;; The slope is too flat for a pin to slide: use shorter arms or less lift ;; La pendiente es muy acostada para que la clavija resbale: usa brazos más cortos o menos levante
arm >= 0.5 * pin_circle ;; The arms are too short for this wheel ;; Los brazos son muy cortos para esta rueda
rim_width >= pin_dia + 1.5 ;; The rim is too narrow for its pins ;; El aro es muy angosto para sus clavijas
pin_circle / 2 - rim_width >= hub_dia / 2 + 4 ;; The rim runs into the hub ;; El aro llega al cubo
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
pallet_bore + 2.4 <= pallet_hub ;; The pallet hub is too thin around its bore ;; El cubo de las paletas queda muy delgado
arm_width <= toe_length ;; The arm is wider than its toe: it would reach over the pins' path ;; El brazo es más ancho que su uña: taparía el paso de las clavijas
arm_width <= 0.9 * pallet_hub ;; The arms are wider than their hub ;; Los brazos son más anchos que su cubo
"""
PRESETS = """
tower | wheel | Tower clock | Reloj de torre | pins=40, pin_circle=200, pin_dia=5, arm=160, lift=2.5, rim_width=14, hub_dia=34, bore=10, thickness=6, pin_height=14, toe_length=16, arm_width=12, pallet_hub=30, pallet_bore=10
long-arms | pallets | Long arms | Brazos largos | arm=130, lift=2, lock=0.4
"""
IFACES = """
pin_ring | Ring of pins | Anillo de clavijas | custom | pins, pin_circle, pin_dia, pin_height
arbor_bore | Arbor bores | Barrenos de los ejes | socket | bore, pallet_bore
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer. The wheel stands on z = 0 with its pins above it, and a pin at rest near +x. The pallets are drawn on their own arbor, at the height they work at and in the middle of their swing, hanging to -y. The wheel turns clockwise seen from +z.",
         "milímetros, +z hacia quien mira. La rueda asienta en z = 0 con las clavijas arriba, y una clavija cerca de +x. Las paletas están dibujadas en su propio eje, a la altura a la que trabajan y a la mitad de su oscilación, colgando hacia -y. La rueda gira en el sentido del reloj vista desde +z.")
FIT = ("""
With the wheel at the origin, the pallet arbor stands at `(pin_circle / 2, arm)`: straight above the place where the pins go straight down.

The arms run in front of the pins and only the toes reach back between them. The top of each toe is an arc about the pallet arbor, so a pin resting on it does not move the wheel: this is a dead-beat escapement. The slope under it is where the pin pushes.

One pin does both pushes. It leaves the toe of the left arm, drops onto the toe of the right arm half a pitch lower, pushes that one the other way, and the next pin lands on the left. Half of each pin is cut away because a whole one would have to fall twice as far.
""", """
Con la rueda en el origen, el eje de las paletas está en `(pin_circle / 2, arm)`: justo encima del lugar donde las clavijas bajan derecho.

Los brazos corren por delante de las clavijas y sólo las uñas entran entre ellas. La parte de arriba de cada uña es un arco con centro en el eje de las paletas, así que una clavija que descansa ahí no mueve la rueda: es un escape de reposo. La pendiente de abajo es donde la clavija empuja.

Una sola clavija da los dos empujes. Deja la uña del brazo izquierdo, cae en la del derecho medio paso más abajo, la empuja hacia el otro lado, y la clavija siguiente cae en la izquierda. A cada clavija se le quita la mitad porque una entera tendría que caer el doble.
""")
CODE = '''
R = pin_circle / 2.0
STEP = math.pi * R / pins                     # half the pitch of the pins
FIRST = arm - STEP / 2.0                      # pallet arbor to a pin at rest on the left toe
SLOPE = STEP - pin_dia / 2.0 - drop           # height of a toe's slope
CLEAR = 0.8                                   # between the pallets and the wheel, and over the pins


def path_angle(far):
    """Direction from the pallet arbor, in degrees from straight down toward +x, of a pin `far` from it."""
    # Where the circle of radius `far` round the arbor (R, arm) meets the pin circle, on the right.
    apart = math.hypot(R, arm)
    along = (R * R - far * far + apart * apart) / (2.0 * apart)
    off = math.sqrt(max(0.0, R * R - along * along))
    ux, uy = R / apart, arm / apart
    x, y = along * ux + off * uy, along * uy - off * ux
    return math.degrees(math.atan2(x - R, arm - y))


def toe_points(side):
    """The toe of the left (-1) or right (+1) arm, round the pallet arbor, at the middle of the swing."""
    rest = FIRST if side < 0 else FIRST + STEP
    top, low = rest + pin_dia / 2.0, rest + pin_dia / 2.0 + SLOPE
    corner = path_angle(rest) + side * (lift / 2.0 - lock)
    # The pin lets go of the foot of the slope with its edge, half a pin to one side of its middle.
    foot = path_angle(low) - side * (lift / 2.0 - math.degrees(pin_dia / 2.0 / low))
    back = side * math.degrees(toe_length / arm)
    def at(far, angle):
        a = math.radians(angle)
        return (far * math.sin(a), -far * math.cos(a))
    arc = [at(top, corner + back * k / 5.0) for k in range(6)]
    under = [at(low, foot + (corner + back - foot) * k / 4.0) for k in range(4, -1, -1)]
    return arc + under


def wheel():
    body = disc(2.0 * R + rim_width, thickness)
    body = cut_all(body, crossings(hub_dia / 2.0, R - rim_width / 2.0, 5, 0.55 * hub_dia, thickness))
    pin = disc(pin_dia, pin_height + thickness / 2.0, thickness / 2.0, R, 0.0)
    pin = pin.cut(cq.Workplane("XY").box(2.0 * pin_dia, pin_dia, 3.0 * pin_height, centered=(True, False, False)).translate((R, 0, thickness)))
    for k in range(pins):
        body = body.union(pin.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / pins))
    return drill(body, bore)


def pallets():
    over = thickness + pin_height + CLEAR
    body = disc(pallet_hub, thickness, over)
    for side in (-1, 1):
        points = toe_points(side)
        body = body.union(flat(points, pin_height + thickness, thickness + CLEAR))
        # The arm comes down over the back of the toe, clear of the pins' path.
        rest = FIRST if side < 0 else FIRST + STEP
        lean = path_angle(rest) + side * (lift / 2.0 - lock + math.degrees((toe_length - arm_width / 2.0) / arm))
        a, far = math.radians(lean), rest + pin_dia / 2.0 + SLOPE / 2.0
        body = body.union(capsule((0, 0), (far * math.sin(a), -far * math.cos(a)), arm_width, thickness, over))
    return drill(body, pallet_bore)
'''
