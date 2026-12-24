NAME = ("Co-axial Escapement", "Escape coaxial")
DESC = ("The most successful new escapement of the last century, invented by the English watchmaker George Daniels in the 1970s. Two wheels on one arbor share the work: the large one pushes the balance directly on one beat, and the small one pushes the lever on the next, while two stones on the lever only stop the wheel and never slide under a push. It takes most of the rubbing, and most of the oil, out of the lever escapement.",
        "El escape nuevo con más éxito del siglo pasado, inventado por el relojero inglés George Daniels en los años setenta. Dos ruedas en un mismo eje se reparten el trabajo: la grande empuja el volante directamente en un golpe y la pequeña empuja el áncora en el siguiente, mientras dos piedras del áncora sólo detienen la rueda y nunca resbalan bajo un empuje. Le quita al escape de áncora casi todo el roce y casi todo el aceite.")
BENEFIT = ("It is the hardest escapement to picture from a drawing, because it works on two levels at once. Turned by hand, each push can be seen on its own.",
           "Es el escape más difícil de imaginar en un dibujo, porque trabaja en dos niveles a la vez. Girado a mano, cada empuje se ve por separado.")
TAGS = ["co-axial-escapement", "escapement", "lever", "watch"]
MODES = """
wheel | Double wheel | Rueda doble | #c9a24a | Two sets of teeth, one above the other, on one arbor | Dos juegos de dientes, uno sobre el otro, en un mismo eje
lever | Lever | Áncora | #b9bec6 | Two stopping stones, one pushing pallet, the fork and its guard finger | Dos piedras de reposo, una paleta de empuje, la horquilla y su dardo
roller | Roller | Platillo | #8fa7c4 | The balance's roller: a pin for the fork and a notch for the large wheel | El platillo del volante: una elipse para la horquilla y una muesca para la rueda grande
"""
PARAMS = """
#wheel | Wheel | Rueda
teeth | 12# | 10..14/1 | Teeth | Dientes | On each level | En cada nivel
outer_dia | 100 | 60..180/1 | Diameter | Diámetro | Of the large wheel | De la rueda grande
drop | 1.6° | 1..2.5/0.1 | Drop | Caída | Free turn of the wheel at each step | Giro libre de la rueda en cada paso
#lever | Lever | Áncora
swing | 10° | 8..12/0.5 | Lever swing | Giro del áncora | From side to side | De lado a lado
lock | 2° | 1.4..3/0.1 | Lock | Reposo | Turn of the lever that frees a tooth | Giro del áncora que suelta un diente
arm_width | 5 | 2..12/0.5 | Arms | Brazos | Of the lever | Del áncora
pin_dia | 4 | 2..10/0.1 | Impulse pin | Elipse | On the roller | En el platillo
#roller | Roller | Platillo
roller_dia | 34 | 18..70/1 | Notched roller | Platillo de muesca | The large wheel pushes it directly | La rueda grande lo empuja directamente
balance_lift | 46° | 40..56/1 | Balance lift | Levante del volante | Turn of the balance while the pin is in the fork | Giro del volante mientras la elipse está en la horquilla
play | 0.4 | 0.2..0.8/0.05 | Clearance | Holgura | Between parts that must pass | Entre piezas que deben pasar
#body | Bodies | Cuerpos
hub_dia | 12 | 5..30/0.5 | Hubs | Cubos | Of the wheel and of the lever | De la rueda y del áncora
bore | 3 | 1..10/0.1 | Bores | Barrenos | Holes for the three arbors | Orificios para los tres ejes
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of each level | De cada nivel
"""
RULES = """
roller_dia >= 0.3 * outer_dia ;; The notched roller is too small: the push would be too steep ;; El platillo de muesca es muy chico: el empuje sería muy inclinado
roller_dia <= 0.4 * outer_dia ;; The notched roller would reach the stones ;; El platillo de muesca llegaría a las piedras
balance_lift <= 5.6 * swing ;; The lever turns too little for so much lift at the balance ;; El áncora gira muy poco para tanto levante del volante
balance_lift >= 4 * swing ;; The lever turns too much for so little lift at the balance ;; El áncora gira demasiado para tan poco levante del volante
lock <= 0.25 * swing ;; The lock leaves no turn for the push ;; El reposo no deja giro para el empuje
drop <= 45 / teeth - 1.4 ;; Too much drop for this many teeth ;; Demasiada caída para tantos dientes
((90 / teeth - drop) * outer_dia / roller_dia + 1) * swing / balance_lift + lock >= swing / 2 + 0.5 ;; A stone would come down too late to catch its tooth: use less drop, more lock or a smaller roller ;; Una piedra bajaría tarde para detener su diente: usa menos caída, más reposo o un platillo más chico
pin_dia <= 0.055 * outer_dia ;; The impulse pin is too thick for this roller ;; La elipse es muy gruesa para este platillo
pin_dia >= 0.03 * outer_dia ;; The impulse pin is too thin for this lever ;; La elipse es muy delgada para esta áncora
play <= 0.12 * pin_dia ;; Too much clearance for this pin ;; Demasiada holgura para esta elipse
arm_width <= 0.07 * outer_dia ;; The arms are too wide for this wheel ;; Los brazos son muy anchos para esta rueda
hub_dia >= bore + 2.4 ;; The hubs are too thin around their bores ;; Los cubos quedan muy delgados alrededor del barreno
hub_dia <= 0.18 * outer_dia ;; The hubs are too large for this wheel ;; Los cubos son muy grandes para esta rueda
hub_dia >= arm_width + 1 ;; The arms are wider than their hub ;; Los brazos son más anchos que su cubo
bore <= 0.05 * outer_dia ;; The bore is too large for the roller ;; El barreno es muy grande para el platillo
"""
PRESETS = """
watch | wheel | Watch, ten times | Reloj de pulsera, diez veces | outer_dia=60, roller_dia=20, arm_width=3, pin_dia=2.6, hub_dia=7, bore=2, play=0.3, thickness=2
ten-teeth | lever | Ten teeth | Diez dientes | teeth=10, drop=2
"""
IFACES = """
two_levels | Two sets of teeth | Dos juegos de dientes | spline | teeth, outer_dia, thickness
arbor_bore | Arbor bores | Barrenos de los ejes | socket | bore
impulse_pin | Impulse pin | Elipse | boss | pin_dia, balance_lift
"""
PARTS = "clock_teeth clock_wheels clock_levers"
FRAME = ("millimetres, +z toward the viewer, every part on its own axis and at the height it works at, the large wheel standing on z = 0. The wheel is drawn with the balance's staff on +y and turns clockwise seen from +z. The lever is drawn at the middle of its swing with its fork toward +y; the roller, with its pin toward -y.",
         "milímetros, +z hacia quien mira, cada pieza en su propio eje y a la altura a la que trabaja, con la rueda grande sobre z = 0. La rueda se dibuja con el eje del volante sobre +y y gira en el sentido del reloj vista desde +z. El áncora se dibuja a la mitad de su giro con la horquilla hacia +y; el platillo, con la elipse hacia -y.")
FIT = ("""
With the wheel at the origin the balance's staff stands on +y at `CENTRE`. The lever's arbor stands two teeth further on, `720 / teeth` degrees clockwise round the wheel, at `ARBOR` from its axis; its fork points at the staff. `family.py` works out both distances, and `TILT`, the angle the lever is turned from its own drawing.

The balance turns anticlockwise: its pin moves the lever, one stone lets the large wheel go, and a large tooth drives the notch of the roller. Before that push is over the lever is across and the other stone is waiting. The balance comes back: the lever is moved again, the second stone lets go, and now a small tooth pushes the lever's own pallet, and the lever pushes the pin.

Each push crosses the line of centres, so the parts roll on each other more than they slide. That is what the invention is for.
""", """
Con la rueda en el origen, el eje del volante está sobre +y a `CENTRE`. El eje del áncora está dos dientes más adelante, a `720 / teeth` grados alrededor de la rueda en el sentido del reloj, a `ARBOR` de su eje; la horquilla apunta al eje del volante. `family.py` calcula las dos distancias, y `TILT`, el ángulo que se gira el áncora desde su dibujo.

El volante gira en sentido contrario al reloj: su elipse mueve el áncora, una piedra suelta la rueda grande y un diente grande empuja la muesca del platillo. Antes de que termine ese empuje el áncora ya cruzó y la otra piedra espera. El volante regresa: el áncora se mueve otra vez, la segunda piedra suelta, y ahora un diente pequeño empuja la paleta del áncora, y el áncora empuja la elipse.

Cada empuje cruza la línea de centros, así que las piezas ruedan una sobre otra más de lo que resbalan. Para eso se inventó.
""")
CODE = '''
R, F = outer_dia / 2.0, roller_dia / 2.0
PITCH = 360.0 / teeth
PUSH = PITCH / 4.0 - drop                     # half the turn in which a tooth pushes
CENTRE = R * math.cos(math.radians(PUSH)) + math.sqrt(F * F - (R * math.sin(math.radians(PUSH))) ** 2)
MEET = math.degrees(math.asin(R * math.sin(math.radians(PUSH)) / F))
SPREAD = 1.25 * PITCH                         # each stone, from the lever's own line of centres
ARBOR = R / math.cos(math.radians(SPREAD))    # wheel axis to lever arbor
AWAY = 2.0 * PITCH                            # round the wheel from the staff to the lever's arbor
HALF = swing / 2.0
# The small wheel turns through 2 PUSH while the lever turns through what the lock leaves it.
TURN = HALF - lock / 2.0
SMALL = ARBOR * math.sin(math.radians(TURN)) / math.sin(math.radians(TURN + PUSH))
PALLET = ARBOR * math.sin(math.radians(PUSH)) / math.sin(math.radians(TURN + PUSH))


def clock_point(radius, clock):
    """`clock` degrees clockwise from +y, round the wheel."""
    return polar(radius, 90.0 - clock)


PIVOT = clock_point(ARBOR, AWAY)
APART = math.hypot(PIVOT[0], CENTRE - PIVOT[1])               # lever's arbor to the staff
TILT = math.degrees(math.atan2(CENTRE - PIVOT[1], -PIVOT[0])) - 90.0
FORK = {"length": APART / (math.cos(math.radians(HALF)) + math.sin(math.radians(HALF)) / math.tan(math.radians(balance_lift / 2.0))),
        "swing": swing, "lift": balance_lift, "pin": pin_dia, "play": play, "thickness": thickness, "width": 0.15 * outer_dia, "guard": 0.6 * thickness}
LEVEL = 2.0 * thickness + 0.8                 # lower face of the lever


def on_lever(point, turned_):
    """A point of the wheel's plane, on the lever's own drawing, when the lever has turned `turned_` from its middle."""
    return turn([(point[0] - PIVOT[0], point[1] - PIVOT[1])], -TILT - turned_)[0]


def tooth_points(radius, deep, wide, lean):
    """A tooth with its leading tip on +x, its front leaning back."""
    return [(radius, 0.0), (radius - 0.006 * R, 0.014 * R), (radius - 0.55 * deep, lean * 0.55 + 0.62 * wide), (radius - deep, lean + wide), (radius - deep, 0.85 * lean)]


def large_tooth():
    return tooth_points(R, 0.24 * R, 0.13 * R, 0.1 * R)


def small_tooth():
    return tooth_points(SMALL, 0.42 * SMALL, 0.3 * SMALL, 0.2 * SMALL)


def stone_points(side):
    """The stone on the left (-1) or the right (+1) of the lever's line of centres."""
    clock, rest = AWAY + side * SPREAD, -side * HALF
    deep = R * math.tan(math.radians(SPREAD)) * math.radians(lock)
    face = [clock_point(R - deep, clock - 0.3), clock_point(R + 0.035 * R, clock)]
    back = [clock_point(R + 0.035 * R, clock + 4.2), clock_point(R - deep, clock + 3.4)]
    return [on_lever(p, rest) for p in face + back]


def pallet_points():
    """The lever's own pallet: its face looks at the small wheel's oncoming tooth."""
    lead = 0.7 - lock / 2.0
    line = math.degrees(math.atan2(-PIVOT[1], -PIVOT[0])) - TILT + lead    # toward the wheel's axis, in the lever's drawing
    wide = 0.05 * R
    a = math.radians(line)
    ux, uy = math.cos(a), math.sin(a)
    def at(along, ahead):                     # `ahead`: the way the tooth pushes
        return (along * ux - ahead * uy, along * uy + ahead * ux)
    return [at(0.3 * PALLET, 0.0), at(PALLET, 0.0), at(PALLET - 0.3 * wide, 0.4 * wide), at(0.72 * PALLET, wide), at(0.3 * PALLET, wide)]


def notch_points():
    """Cut from the roller: the face the large tooth pushes ends it on the side the balance turns to."""
    begin = -balance_lift / 2.0 + 0.42 * lock * balance_lift / swing * 2.0    # where the first stone lets go
    toward = math.degrees(math.atan2(PIVOT[1] - CENTRE, PIVOT[0]))          # the pin's place when the lever is at its middle
    face = -90.0 - MEET + 1.5 - begin - (toward + 90.0)
    floor = F - 1.8 * (R + F - CENTRE) - 0.8
    out = 1.3 * F
    return [polar(floor, face), polar(out, face), polar(out, face - 18.0), polar(out, face - 52.0), polar(floor, face - 40.0)]


def wheel():
    body = disc(2.0 * 0.78 * R, thickness)
    body = cut_all(body, crossings(0.62 * SMALL + 1.5, 0.66 * R, 4, 0.7 * hub_dia, thickness)) if 0.66 * R > 0.62 * SMALL + 5.0 else body
    one, two = flat(large_tooth(), thickness), flat(small_tooth(), 1.5 * thickness, 0.5 * thickness)
    first = 90.0 + PITCH / 4.0                # a large tooth at rest, before the staff
    for k in range(teeth):
        body = body.union(one.rotate((0, 0, 0), (0, 0, 1), first + PITCH * k))
        body = body.union(two.rotate((0, 0, 0), (0, 0, 1), first + PITCH * (k + 0.5)))
    return drill(body.union(disc(1.3 * SMALL, 2.0 * thickness)), bore)


def middle_of(points):
    return (sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points))


def lever():
    body = disc(hub_dia, thickness).union(lever_fork(FORK, 0.0))
    down = LEVEL - 0.3                        # the stones reach down to the large wheel, the pallet to the small one
    for side in (-1, 1):
        slab = stone_points(side)
        body = body.union(capsule((0, 0), middle_of(slab), arm_width, thickness)).union(flat(slab, down + 0.5 * thickness, -down))
    slab = pallet_points()
    body = body.union(capsule((0, 0), middle_of(slab), 0.8 * arm_width, thickness)).union(flat(slab, thickness + 0.6 + 0.5 * thickness, -thickness - 0.6))
    return drill(body, bore).translate((0, 0, LEVEL))


def roller():
    body = double_roller(FORK, bore, thickness).translate((0, 0, LEVEL))
    under = LEVEL - 0.6 * thickness - play
    large = disc(2.0 * F, thickness + 0.8, -0.4).cut(flat(notch_points(), 3.0 * thickness, -thickness))
    neck = disc(max(bore + 3.0, 0.5 * F), under + 0.2, 0.0)
    return body.union(drill(large.union(neck), bore))
'''
UNDER = ["roller"]
