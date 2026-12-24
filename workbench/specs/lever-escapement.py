NAME = ("Lever Escapement", "Escape de áncora suiza")
DESC = ("The escapement in nearly every mechanical watch: a wheel with club-shaped teeth, a lever with two pallets, and the roller on the balance that the lever drives. The wheel and the pallets share the push between them, the locking faces lean so that the wheel itself holds the lever still, and for most of its swing the balance touches nothing. The pallets are computed from the wheel, the lift, the lock, the drop and the draw, and the fork from the balance's own angle of lift. It is drawn about ten times the size of a watch's.",
        "El escape de casi todos los relojes mecánicos de pulsera: una rueda con dientes en forma de palo, un áncora con dos paletas y el platillo del volante que el áncora empuja. La rueda y las paletas se reparten el impulso, las caras de reposo están inclinadas para que la propia rueda sujete el áncora, y durante casi todo su giro el volante no toca nada. Las paletas se calculan a partir de la rueda, el levante, el reposo, la caída y el tiro, y la horquilla a partir del ángulo de levante del volante. Está dibujado unas diez veces más grande que el de un reloj de pulsera.")
BENEFIT = ("This is the part that makes a mechanical watch tick, and it is almost too small to see. At a size the hand can turn, a school or an apprentice can follow lock, impulse and drop one at a time.",
           "Es la parte que hace el tictac de un reloj mecánico, y casi no se alcanza a ver. A un tamaño que la mano puede girar, una escuela o quien aprende puede seguir el reposo, el impulso y la caída uno por uno.")
TAGS = ["lever-escapement", "swiss-lever", "escapement", "pallets", "watch"]
MODES = """
wheel | Escape wheel | Rueda de escape | #c9a24a | The wheel, with club teeth | La rueda, con dientes en forma de palo
lever | Lever | Áncora | #b9bec6 | The lever: two pallets, the fork and the guard finger | El áncora: dos paletas, la horquilla y el dardo
roller | Double roller | Platillo doble | #8fa7c4 | The roller on the balance staff, with its impulse pin | El platillo del eje del volante, con su elipse
"""
PARAMS = """
#wheel | Wheel | Rueda
teeth | 15# | 12..20/1 | Teeth | Dientes | Fifteen is the usual number in a watch | Quince es el número usual en un reloj de pulsera
outer_dia | 80 | 50..160/1 | Diameter | Diámetro | Across the locking corners of the teeth | Entre las esquinas de reposo de los dientes
tooth_width | 4.0° | 2.5..6/0.1 | Tooth face | Cara del diente | Angle the end of a tooth takes up on the wheel | Ángulo que ocupa la punta de un diente en la rueda
tooth_height | 11 | 5..24/0.5 | Tooth height | Altura del diente | From the rim to the locking corner | Del aro a la esquina de reposo
rim_width | 4 | 2..10/0.5 | Rim width | Ancho del aro | Thickness of the ring the teeth stand on | Espesor del anillo que lleva los dientes
#act | How it acts | Cómo actúa
swing | 10° | 8..14/0.5 | Lever swing | Giro del áncora | Whole angle the lever turns from one rest to the other | Ángulo completo que gira el áncora de un reposo al otro
lock | 1.75° | 1..3/0.25 | Lock | Reposo | Part of that swing in which the wheel is still held | Parte de ese giro en que la rueda sigue detenida
tooth_lift | 3.0° | 1.5..5/0.25 | Lift on the tooth | Levante en el diente | Part of the push that the slope of the tooth gives; the pallet gives the rest | Parte del impulso que da la pendiente del diente; la paleta da el resto
drop | 1.5° | 1..3/0.25 | Drop | Caída | Free turn of the wheel between one pallet and the other | Giro libre de la rueda entre una paleta y la otra
draw | 13° | 8..18/1 | Draw | Tiro | Lean of the locking faces, which pulls the pallets toward the wheel | Inclinación de las caras de reposo, que jala las paletas hacia la rueda
balance_lift | 52° | 38..60/1 | Balance lift | Levante del volante | Angle of the balance while the pin is in the fork | Ángulo del volante mientras la elipse está en la horquilla
#lever | Lever and roller | Áncora y platillo
stone_length | 14 | 8..28/0.5 | Pallet length | Largo de las paletas | From the push face back into the lever | De la cara de impulso hacia el áncora
fork_length | 56 | 36..120/1 | Fork length | Largo de la horquilla | From the lever's arbor to the pin as it enters | Del eje del áncora a la elipse cuando entra
bend | 0° | -90..90/5 | Bend | Quiebre | Angle between pallets and fork: 0 for a straight lever, 90 for one set square | Ángulo entre las paletas y la horquilla: 0 para un áncora recta, 90 para una en escuadra
arm_width | 6 | 3..14/0.5 | Arm width | Ancho de los brazos | Of the two arms that carry the pallets | De los dos brazos que llevan las paletas
pin_dia | 4 | 2..8/0.2 | Impulse pin | Elipse | Diameter of the pin before its flat is cut | Diámetro de la elipse antes de cortarle la cara plana
play | 0.4 | 0.2..0.8/0.05 | Clearance | Holgura | Between parts that must pass without touching | Entre piezas que deben pasar sin tocarse
#body | Bodies | Cuerpos
hub_dia | 8 | 4..24/0.5 | Hub diameter | Diámetro del cubo | Of the wheel and of the lever | De la rueda y del áncora
bore | 3 | 1..10/0.1 | Bore | Barreno | Hole for each arbor | Orificio para cada eje
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of the wheel, the lever and the roller table | De la rueda, del áncora y de la mesa del platillo
"""
RULES = """
180 / teeth - tooth_width - drop >= 4.0 ;; The pallets would be too thin: use a narrower tooth or less drop ;; Las paletas quedarían muy delgadas: usa un diente más angosto o menos caída
180 / teeth - tooth_width - drop <= 9.5 ;; The pallets would be too wide for the space between the teeth: use a wider tooth or more drop ;; Las paletas quedarían muy anchas para el espacio entre dientes: usa un diente más ancho o más caída
drop >= 0.4 + lock * (0.15 + 0.0177 * draw * (7.85 / teeth + 161 / (teeth * teeth * teeth))) ;; Too little drop for this lock and draw: a pallet would come down on the tooth that has just left ;; Muy poca caída para este reposo y este tiro: una paleta bajaría sobre el diente que acaba de salir
tooth_height >= 0.10 * outer_dia ;; The teeth are too short for the pallets to come down between them ;; Los dientes son muy cortos para que las paletas bajen entre ellos
tooth_height <= 0.20 * outer_dia ;; The teeth are too long: they would run into each other at the rim ;; Los dientes son muy largos: se encontrarían en el aro
outer_dia / 2 - tooth_height - rim_width >= hub_dia / 2 + 4 ;; The rim runs into the hub ;; El aro llega al cubo
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
hub_dia + 0.8 <= outer_dia * (30.8 / (teeth * teeth) + 790 / (teeth * teeth * teeth * teeth) - 0.01745 * tooth_lift * (7.85 / teeth + 161 / (teeth * teeth * teeth))) ;; The lever's hub would touch the wheel: use a smaller hub, a larger wheel or fewer teeth ;; El cubo del áncora tocaría la rueda: usa un cubo menor, una rueda mayor o menos dientes
arm_width <= hub_dia ;; The arms are wider than the hub ;; Los brazos son más anchos que el cubo
tooth_lift + lock <= swing - 2 ;; The tooth and the lock leave no push for the pallet ;; El diente y el reposo no dejan impulso para la paleta
stone_length >= 0.6 * arm_width + 0.0062 * swing * outer_dia + 0.01 * outer_dia + 2 ;; The pallets are too short for these arms ;; Las paletas son muy cortas para estos brazos
stone_length <= 0.3 * outer_dia ;; The pallets are too long for this wheel ;; Las paletas son muy largas para esta rueda
arm_width >= 0.04 * outer_dia ;; The arms are too thin for this wheel ;; Los brazos son muy delgados para esta rueda
fork_length >= 0.6 * outer_dia ;; The fork is too short for this wheel ;; La horquilla es muy corta para esta rueda
pin_dia >= 0.055 * fork_length && pin_dia <= 0.085 * fork_length ;; The impulse pin does not suit this fork: keep it between 5.5 % and 8.5 % of the fork's length ;; La elipse no corresponde a esta horquilla: mantenla entre 5.5 % y 8.5 % de su largo
play <= 0.12 * pin_dia ;; Too much clearance for this pin ;; Demasiada holgura para esta elipse
bore + 2.4 <= 0.15 * fork_length ;; The bore is too large for the roller ;; El barreno es muy grande para el platillo
swing * 5.6 >= balance_lift ;; The lever turns too little for so much lift at the balance ;; El áncora gira muy poco para tanto levante del volante
swing * 4 <= balance_lift ;; The lever turns too much for so little lift at the balance ;; El áncora gira demasiado para tan poco levante del volante
"""
PRESETS = """
watch-15 | wheel | Watch, 15 teeth, ten times | Reloj de pulsera, 15 dientes, diez veces | teeth=15, outer_dia=50, tooth_height=7, rim_width=2.5, hub_dia=5, bore=2, arm_width=4, stone_length=10, fork_length=36, pin_dia=2.6, play=0.3
clock-15 | lever | Large carriage-clock size | Tamaño grande, de reloj de carruaje | outer_dia=120, tooth_height=16, stone_length=21, arm_width=9, hub_dia=13, bore=5, fork_length=84, pin_dia=6
wide-lift | roller | Low lift at the balance | Poco levante en el volante | balance_lift=44
side-lever | lever | Side lever | Áncora lateral | bend=90
"""
IFACES = """
tooth_corners | Locking corners | Esquinas de reposo | spline | teeth, outer_dia, tooth_width
impulse_pin | Impulse pin | Elipse | boss | pin_dia, fork_length, balance_lift
arbor_bore | Arbor bore | Barreno del eje | socket | bore
"""
PARTS = "clock_teeth clock_levers"
FRAME = ("millimetres, +z toward the viewer, every part on its own arbor: the wheel's origin is on its axis on the lower face, the lever's on the pallet arbor on the lower face with the fork toward +y, or turned from it by `bend`, the roller's on the balance staff at the level of the lever's lower face with the pin toward -y. The wheel turns clockwise seen from +z.",
         "milímetros, +z hacia quien mira, cada pieza sobre su propio eje: el origen de la rueda está en su eje, en la cara inferior; el del áncora, en su eje, en la cara inferior, con la horquilla hacia +y, o girada `bend` desde ahí; el del platillo, en el eje del volante, a la altura de la cara inferior del áncora, con la elipse hacia -y. La rueda gira en el sentido del reloj vista desde +z.")
FIT = ("""
With the wheel at the origin, the lever's arbor stands on +y at `D = (outer_dia / 2) / cos(half)`, where `half = 2.5 * 180 / teeth` degrees is half the angle the pallets embrace. The staff stands further along +y, at `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`. If the lever is bent, turn that second distance about the lever's arbor by `bend`, and the roller with it: at 0 the three arbors stand in one line, at 90 they make a right angle, as in an English side lever.

One full swing of the balance lets one tooth past, in two beats of half a tooth each: `180 / teeth = tooth face + pallet + drop`. The pallets take what the tooth and the drop leave.

- **Lock.** A tooth's corner rests on a pallet's long face. The face leans by the draw, so the wheel's own push holds the lever against its stop.
- **Impulse.** The pin turns the lever until the corner slips onto the short face. First the corner climbs the pallet, then the pallet's edge climbs the tooth.
- **Drop.** The tooth leaves, the wheel turns free for an instant and another tooth lands on the other pallet: the tick.

Two stops, which are part of the plate and not of this cartridge, keep the lever to `swing`.
""", """
Con la rueda en el origen, el eje del áncora está sobre +y a `D = (outer_dia / 2) / cos(half)`, donde `half = 2.5 * 180 / teeth` grados es la mitad del ángulo que abrazan las paletas. El eje del volante está más lejos sobre +y, a `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`. Si el áncora lleva quiebre, gira esa segunda distancia `bend` alrededor del eje del áncora, y el platillo con ella: con 0 los tres ejes quedan en línea; con 90, en escuadra, como en un áncora inglesa lateral.

Una oscilación completa del volante deja pasar un diente, en dos golpes de medio diente: `180 / teeth = cara del diente + paleta + caída`. Las paletas ocupan lo que dejan el diente y la caída.

- **Reposo.** La esquina de un diente descansa en la cara larga de una paleta. La cara está inclinada por el tiro, así que el empuje de la propia rueda sujeta el áncora contra su tope.
- **Impulso.** La elipse gira el áncora hasta que la esquina pasa a la cara corta. Primero la esquina sube por la paleta; después el borde de la paleta sube por el diente.
- **Caída.** El diente sale, la rueda gira libre un instante y otro diente cae en la otra paleta: el tictac.

Dos topes, que son parte de la platina y no de este cartucho, limitan el áncora a `swing`.
""")
CODE = '''
HALF = 2.5 * 180.0 / teeth                    # half the angle the pallets embrace, in tooth angles
R = outer_dia / 2.0
D = R / math.cos(math.radians(HALF))          # wheel axis to lever arbor
STONE = 180.0 / teeth - tooth_width - drop    # a pallet, as an angle of the wheel
HEEL = R + R * math.tan(math.radians(HALF)) * math.radians(tooth_lift)
FORK = {"length": fork_length, "swing": swing, "lift": balance_lift, "pin": pin_dia, "play": play,
        "thickness": thickness, "width": 0.24 * fork_length, "guard": 0.6 * thickness}


def wheel_points():
    """One club tooth: a face that falls back 24 degrees, a sloping end, and a hollow behind the
    end where the pallet comes down."""
    root = R - tooth_height
    lean = math.tan(math.radians(24.0)) * tooth_height
    foot = math.degrees(math.atan2(lean, root))
    base = foot + math.degrees(0.36 * tooth_height / root)
    neck = polar(HEEL - 0.2 * tooth_height, tooth_width)
    waist = polar(HEEL - 0.55 * tooth_height, tooth_width + 0.36 * (base - tooth_width))
    tooth = [polar(root, foot), (R, 0.0), polar(HEEL, tooth_width), neck, waist, polar(root, base)]
    gap = 360.0 / teeth + foot - base
    return repeat(tooth + [polar(root, base + gap * k / 3.0) for k in (1, 2)], teeth)


def on_lever(radius, angle, lift):
    """Where a point of the wheel's plane falls on the lever when the lever has turned `lift`."""
    x, y = polar(radius, 90.0 + angle)
    return turn([(x, y - D)], lift)[0]


def stones():
    """The two pallets as four-sided slabs: [lock corner, let-off corner, back, back], entry first."""
    out = []
    for side in (1.0, -1.0):
        rest = side * swing / 2.0
        corner = on_lever(R, side * HALF, side * lock - rest)
        leave = on_lever(HEEL, side * HALF - STONE, rest)
        away = math.degrees(math.atan2(corner[1], corner[0])) - side * 90.0 - draw
        dx, dy = polar(stone_length, away)
        out.append([corner, leave, (leave[0] + dx, leave[1] + dy), (corner[0] + dx, corner[1] + dy)])
    return out


def wheel():
    body = flat(wheel_points(), thickness)
    body = cut_all(body, crossings(hub_dia / 2.0 + 1.0, R - tooth_height - rim_width, 4, 0.9 * rim_width, thickness))
    return drill(body, bore)


def arms():
    """For each pallet the points its arm runs through: the hub, an elbow, and the pallet's middle.

    Both bends stand clear of the wheel by half an arm, the lever's own swing and a little more."""
    dip = math.sin(math.radians(swing / 2.0))
    air = 0.8 + 0.018 * R
    out = []
    for side, (a, b, c, d) in zip((1.0, -1.0), stones()):
        x, y = polar(1.0, 90.0 + side * HALF / 2.0)
        far = HEEL + arm_width / 2.0 + air + D * abs(x) * dip
        reach = (arm_width / 2.0 + air + (HEEL - R) + 2.0 * R * math.sin(math.radians(HALF)) * dip) / stone_length
        hold = tuple((a[i] + b[i]) / 2.0 * (1.0 - reach) + (c[i] + d[i]) / 2.0 * reach for i in (0, 1))
        out.append([(0.0, 0.0), (far * x, far * y - D), hold])
    return out


def lever():
    body = disc(hub_dia, thickness).union(lever_fork(FORK, 0.0).rotate((0, 0, 0), (0, 0, 1), bend))
    for slab, (hub, elbow, hold) in zip(stones(), arms()):
        body = body.union(capsule(hub, elbow, arm_width, thickness)).union(capsule(elbow, hold, arm_width, thickness))
        body = body.union(flat(slab, thickness))
    return drill(body, bore)


def roller():
    return double_roller(FORK, bore, thickness)
'''
UNDER = ["roller"]
