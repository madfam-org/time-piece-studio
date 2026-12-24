NAME = ("Electric Balance", "Volante eléctrico")
DESC = ("The first electric watches turned the old order round. Here the train does not push the balance: the balance pushes the train. A coil on its rim passes between magnets, a contact lets the battery's current through for an instant at each swing, and the balance is kicked on its way. Its pin rocks a lever whose two pallets push a saw-toothed wheel half a tooth with each swing.",
        "Los primeros relojes eléctricos de pulsera voltearon el orden de siempre. Aquí el rodaje no empuja al volante: el volante empuja al rodaje. Una bobina en su aro pasa entre imanes, un contacto deja pasar la corriente de la pila un instante en cada oscilación, y el volante recibe un empujón. Su perno mece una palanca cuyas dos paletas empujan media diente por oscilación a una rueda de dientes de sierra.")
BENEFIT = ("The short bridge between the mechanical watch and the quartz one: still a balance, already a battery.",
           "El puente corto entre el reloj mecánico y el de cuarzo: todavía un volante, ya una pila.")
TAGS = ["electric-watch", "balance", "coil", "contact", "index-wheel", "watch"]
MODES = """
coil_balance | Balance with its coil | Volante con su bobina | #c9a24a | A rim with a flat coil on one side and a weight on the other | Un aro con una bobina plana de un lado y un peso del otro
drive_roller | Roller | Platillo | #8fa7c4 | Its pin rocks the lever at each swing | Su perno mece la palanca en cada oscilación
index_lever | Lever | Palanca | #5f7698 | A fork at one end and two pushing pallets at the other | Una horquilla en un extremo y dos paletas que empujan en el otro
index_wheel | Index wheel | Rueda de avance | #d0a94a | The first wheel of the train: one tooth for each full beat | La primera rueda del rodaje: un diente por cada latido completo
field_yoke | Magnets | Imanes | #7a5c9e | Two pairs of poles on an iron clamp, with room for the coil | Dos pares de polos en una abrazadera de hierro, con lugar para la bobina
contact_spring | Contact spring | Resorte de contacto | #b0563c | A pin under the balance touches it once in each swing | Un perno bajo el volante lo toca una vez en cada oscilación
"""
PARAMS = """
#wheel | Index wheel | Rueda de avance
teeth | 30# | 18..60/1 | Teeth | Dientes | Of the index wheel | De la rueda de avance
wheel_dia | 46 | 20..120/1 | Index wheel | Rueda de avance | Over its points | Sobre sus puntas
#lever | Lever | Palanca
swing | 13° | 8..20/0.5 | Lever swing | Giro de la palanca | From side to side | De lado a lado
fork_length | 38 | 14..100/0.5 | Fork | Horquilla | From the lever's axis to the balance pin | Del eje de la palanca al perno del volante
lift | 54° | 36..76/1 | Lift | Levantamiento | How far the balance turns while it holds the lever | Cuánto gira el volante mientras mueve la palanca
pin_dia | 3.6 | 1.5..9/0.1 | Balance pin | Perno del volante | Its diameter | Su diámetro
play | 0.25 | 0.1..0.6/0.05 | Play | Juego | Wherever something passes | Donde algo pasa
thickness | 2.4 | 1..6/0.1 | Thickness | Espesor | Of lever and wheel | De la palanca y la rueda
#balance | Balance | Volante
balance_dia | 84 | 40..220/1 | Balance | Volante | Outside of the rim | Por fuera del aro
rim | 4 | 1.5..12/0.1 | Rim | Aro | Its width and its height | Su ancho y su altura
gap | 1 | 0.4..3/0.1 | Gap | Entrehierro | Between the coil and each magnet | Entre la bobina y cada imán
#axes | Axes | Ejes
bore | 3 | 1..10/0.1 | Bores | Orificios | Of lever, wheel and roller | De la palanca, la rueda y el platillo
"""
RULES = """
wheel_dia >= 4 * bore + 12 ;; The wheel is too small for its bore ;; La rueda es muy chica para su orificio
fork_length >= 7 * pin_dia ;; The fork is too short for this pin ;; La horquilla es muy corta para este perno
fork_length >= 0.55 * wheel_dia ;; The fork runs into the wheel: use a longer one ;; La horquilla choca con la rueda: usa una más larga
balance_dia >= 14 * rim ;; The rim is too heavy for so small a balance ;; El aro es muy pesado para un volante tan chico
balance_dia >= 1.35 * fork_length * swing / lift + 12 * pin_dia ;; The balance does not cover its roller and contact ;; El volante no cubre su platillo y su contacto
swing * teeth >= 300 ;; The pallets do not go deep enough: use more teeth or a wider swing ;; Las paletas no entran lo suficiente: usa más dientes o un giro mayor
pin_dia >= 6 * play ;; There is too much play round the pin ;; Hay demasiado juego alrededor del perno
bore + 3.4 <= 0.32 * fork_length ;; The bore is too large for this lever ;; El orificio es muy grande para esta palanca
"""
PRESETS = """
large-model | coil_balance | Large model | Modelo grande | wheel_dia=70, teeth=36, fork_length=58, pin_dia=5, balance_dia=130, rim=6, thickness=3.5, bore=5, gap=1.5
"""
IFACES = """
balance_staff | Balance staff | Eje del volante | socket | bore | balance-and-spring
index_arbor | Index wheel arbor | Eje de la rueda de avance | socket | bore | clock-gears
magnet_gap | Room for the coil | Lugar para la bobina | pocket | gap, rim
yoke_screws | Yoke screws | Tornillos de la abrazadera | bolt_pattern | rim
"""
PARTS = "clock_levers clock_wheels"
FRAME = ("millimetres, +z toward the viewer, every part where it works and at its height: the lever's axis at the origin with the fork along +y, the index wheel below it, the balance above it with its coil at rest between the magnets. The lever is drawn in the middle of its swing.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja y a su altura: el eje de la palanca en el origen con la horquilla hacia +y, la rueda de avance debajo, el volante arriba con su bobina en reposo entre los imanes. La palanca está dibujada a la mitad de su giro.")
FIT = ("""
**How it goes.** The balance swings on its hairspring, from the balance and spring family. Near the middle of each swing its pin enters the fork and carries the lever across. One pallet leaves the wheel; the other comes down on the long slope of a tooth, half a step from its foot, and pushes the wheel until it reaches the bottom. The next swing does the same on the other side: one tooth for each beat there and back, always the same way.

**Between two pushes** both pallets are out of the wheel, so it needs a light friction spring on its arbor to stay where it was left.

**The kick.** The current goes in through the hairspring and out through the contact spring. The pin under the balance touches that spring just as the coil enters the magnets, and the coil is pushed out of them. The contact was the weak part of these watches: it wore, and it burned. The transistor, and then the tuning fork and the quartz crystal, took its place.
""", """
**Cómo camina.** El volante oscila con su espiral, de la familia del volante y espiral. Cerca de la mitad de cada oscilación su perno entra en la horquilla y lleva la palanca al otro lado. Una paleta sale de la rueda; la otra baja sobre la pendiente larga de un diente, a medio paso de su pie, y empuja la rueda hasta llegar al fondo. La siguiente oscilación hace lo mismo del otro lado: un diente por cada ida y vuelta, siempre hacia el mismo lado.

**Entre dos empujes** las dos paletas están fuera de la rueda, así que su eje necesita un resorte de fricción ligero para quedarse donde la dejaron.

**El empujón.** La corriente entra por la espiral y sale por el resorte de contacto. El perno bajo el volante toca ese resorte justo cuando la bobina entra entre los imanes, y la bobina sale empujada. El contacto era la parte débil de estos relojes: se gastaba y se quemaba. El transistor, y después el diapasón y el cristal de cuarzo, tomaron su lugar.
""")
CODE = '''
R = wheel_dia / 2.0
STEP = 360.0 / teeth
HALF = math.radians(swing / 2.0)
DEPTH = min(0.17 * R, 0.8 * 2.0 * math.pi * R / teeth)               # of the saw teeth
WANT = max(46.0, math.degrees(math.atan((DEPTH + 0.35 + play) / (HALF * R))))   # so far apart, the pallets go in and out by a whole tooth
COUNT = min(int(math.ceil((2.0 * WANT) / STEP - 0.5)), int(150.0 / STEP - 0.5))
SPAN = (COUNT + 0.5) * STEP / 2.0                                    # half the angle between the pallets, on the wheel
AWAY = R / math.cos(math.radians(SPAN))                              # from the lever's axis to the wheel's
ARM = R * math.tan(math.radians(SPAN))                               # from the lever's axis to each pallet
GUARD = 0.5 * thickness
FORK = {"length": fork_length, "swing": swing, "lift": lift, "pin": pin_dia, "play": play, "thickness": thickness, "width": 3.4 * pin_dia, "guard": GUARD}
SIZES = fork_sizes(FORK)
STAFF = SIZES["centre"]                                              # height of the balance staff over the lever's axis
TABLE = max(1.5, 0.5 * thickness)
UPPER = thickness + play + TABLE                                     # top of the roller
CONTACT = max(2.0, 0.7 * thickness)                                  # room for the contact spring
RIM_Z = UPPER + CONTACT                                              # underside of the balance
ROUND = SIZES["reach"] + 0.5 * pin_dia + 1.5 + 1.2 * rim             # the contact pin's circle
COIL = 0.24 * balance_dia                                            # length of the coil, along the rim
OUT = balance_dia / 2.0


def spot(radius, degrees, x=0.0, y=0.0):
    a = math.radians(degrees)
    return (x + radius * math.cos(a), y + radius * math.sin(a))


def index_wheel():
    """It turns clockwise. From each point a long slope goes down to the foot of the next one."""
    points = []
    first = 90.0 + SPAN - 0.92 * STEP                                # the left pallet, at the bottom of its swing, stands at the foot of a slope
    for k in range(teeth):
        a = first + STEP * k
        points += [spot(R, a - 0.03 * STEP), spot(R, a), spot(R - DEPTH, a + 0.92 * STEP)]
    return drill(flat(points, thickness), bore).translate((0, -AWAY, 0))


def wedge(side):
    """A pushing pallet, upright toward the steep faces and slanted on the other side. It is laid out where it goes
    deepest, at one end of the swing, and then turned back to the middle."""
    a = 90.0 + side * SPAN
    out = R - 0.92 * DEPTH + 0.1                                      # its point is this far from the wheel's axis
    wide, high = 0.55 * STEP, 0.9 * DEPTH
    lean = 0.02 * STEP + (57.3 * HALF * high / R if side < 0 else 0.0)       # the right one swings toward the next steep face
    points = [spot(out, a - 0.02 * STEP), spot(out + 1.9 * high + 1.0, a - lean), spot(out + 1.9 * high + 1.0, a - lean - wide), spot(out + high, a - wide), spot(out, a - 0.06 * STEP)]
    c, s = math.cos(HALF), -side * math.sin(HALF)
    return [(x * c - (y - AWAY) * s, x * s + (y - AWAY) * c) for x, y in points]


def index_lever():
    hub = bore + 3.4
    body = disc(1.25 * hub, thickness).union(lever_fork(FORK, 0.0))
    wide = max(min(0.13 * fork_length, 0.16 * ARM), 2.0)
    for side in (1.0, -1.0):
        points = wedge(side)
        x, y = (points[1][0] + points[2][0]) / 2.0, (points[1][1] + points[2][1]) / 2.0
        knee = (x + side * -0.2 * wide, y + 0.35 * wide)
        body = body.union(flat(points, thickness)).union(capsule((0.0, 0.0), knee, wide, thickness))
    return drill(body, bore)


def drive_roller():
    return double_roller(FORK, bore, TABLE).translate((0, STAFF, 0))


def coil_balance():
    """The coil lies on the rim's upper side, at +y; the weight across from it balances it."""
    hub = max(bore + 4.0, 0.1 * balance_dia)
    body = tube(balance_dia, balance_dia - 2.0 * rim, rim)
    body = body.union(cq.Workplane("XY").box(1.1 * rim, balance_dia - rim, 0.7 * rim, centered=(True, True, False)))
    body = body.union(cq.Workplane("XY").box(balance_dia - rim, 1.1 * rim, 0.7 * rim, centered=(True, True, False))).union(disc(hub, rim))
    y = OUT - 0.5 * rim - 0.32 * COIL
    long_, wide = COIL, 0.64 * COIL + rim
    coil = capsule((-(long_ - wide) / 2.0 - 0.01, y), ((long_ - wide) / 2.0 + 0.01, y), wide, rim) if long_ > wide else disc(wide, rim, 0.0, 0.0, y)
    open_ = 0.36 * wide
    coil = coil.cut(disc(open_, rim + 2.0, -1.0, 0.0, y))
    body = body.cut(disc(open_, rim + 2.0, -1.0, 0.0, y)).union(coil)
    body = body.union(disc(0.3 * COIL + rim, rim, 0.0, 0.0, -y)).intersect(disc(balance_dia, rim))
    x0, y0 = spot(ROUND, 20.0)
    body = body.union(disc(0.45 * rim, 0.7 * CONTACT + 0.5, -0.7 * CONTACT, x0, y0)).union(capsule((0.0, 0.0), (x0, y0), 0.8 * rim, 0.5 * rim))
    return drill(body, bore).translate((0, STAFF, RIM_Z))


def field_yoke():
    """A clamp of iron open toward the staff, with two magnets above the coil and two below."""
    room = rim + 2.0 * gap
    pole, iron = 0.3 * rim + 1.5, max(1.6, 0.5 * rim)
    y0, y1 = OUT - 0.9 * COIL, OUT + 1.5 * gap
    half = 0.62 * COIL
    low = RIM_Z - gap - pole - iron
    whole = 2.0 * (pole + iron) + room
    body = cq.Workplane("XY").box(2.0 * half, y1 + iron - y0, whole, centered=(True, False, False)).translate((0, y0, low))
    body = body.cut(cq.Workplane("XY").box(2.0 * half + 2.0, y1 - y0 + 1.0, whole - 2.0 * iron, centered=(True, False, False)).translate((0, y0 - 1.0, low + iron)))
    d = min(0.5 * COIL, 0.9 * half)
    for x in (-0.5 * half, 0.5 * half):
        for z in (low + iron - 0.2, RIM_Z + rim + gap):
            body = body.union(disc(d, pole + 0.2, z, x, (y0 + y1) / 2.0))
    for s in (-1.0, 1.0):                                            # ears for its screws
        ear = capsule((s * (half - 1.0), y1 + 0.5 * iron), (s * (half + 1.3 * rim), y1 + 0.5 * iron), 1.7 * rim, iron, low)
        body = body.union(ear.cut(cq.Workplane("XY").box(4.0 * half, 4.0 * rim, 3.0 * iron).translate((0, y1 - 2.0 * rim, low)))).cut(disc(0.7 * rim, 3.0 * iron, low - iron, s * (half + 1.2 * rim), y1 + 0.5 * iron + 0.1 * rim))
    return body.translate((0, STAFF, 0))


def contact_spring():
    """It comes in from the side, and its end stands in the way of the pin under the balance."""
    z = RIM_Z - 0.55 * CONTACT
    high = 0.35 * CONTACT
    x0, y0 = spot(ROUND, -28.0)
    far = max(OUT + 1.6 * rim, x0 + 8.0)
    blade = max(0.5, 0.12 * rim)
    body = capsule((x0, y0), (far, y0 - 0.12 * far), blade, high, z)
    block = disc(2.0 * rim, high + 0.6 * CONTACT, z - 0.6 * CONTACT, far + 0.6 * rim, y0 - 0.12 * far)
    return drill(body.union(block), 0.7 * rim, far + 0.6 * rim, y0 - 0.12 * far).translate((0, STAFF, 0))
'''
NOTIME = False
