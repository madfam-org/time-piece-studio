NAME = ("Duplex Escapement", "Escape dúplex")
DESC = ("The escapement of fine English pocket watches, and later of the cheapest American ones. The wheel has two sets of teeth: long thin ones that rest on a slender roller, and upright ones on its face that push. Once in every full swing the notch of the roller lets a long tooth through, the wheel jumps, and an upright tooth strikes the finger of the balance. On the way back nothing happens but a small nudge.",
        "El escape de los relojes de bolsillo ingleses finos, y después de los estadounidenses más baratos. La rueda tiene dos juegos de dientes: unos largos y delgados que descansan en un rodillo esbelto, y otros parados sobre su cara, que empujan. Una vez por oscilación completa la muesca del rodillo deja pasar un diente largo, la rueda salta y un diente parado golpea el dedo del volante. De regreso no pasa nada, salvo un pequeño empujón.")
BENEFIT = ("Very few people have seen one work. It shows that a watch can be pushed once for every two beats and still go.",
           "Muy pocas personas han visto uno en marcha. Muestra que a un reloj se le puede empujar una vez cada dos golpes y que siga andando.")
TAGS = ["duplex-escapement", "escapement", "pocket-watch", "watch"]
MODES = """
wheel | Wheel | Rueda | #c9a24a | Long resting teeth round the edge, upright pushing teeth on the face | Dientes largos de reposo en la orilla y dientes de empuje parados en la cara
staff | Staff | Eje | #8fa7c4 | The balance's staff with its notched roller and its finger | El eje del volante con su rodillo de muesca y su dedo
"""
PARAMS = """
#wheel | Wheel | Rueda
teeth | 15# | 11..20/1 | Teeth | Dientes | Of each set | De cada juego
outer_dia | 100 | 60..180/1 | Diameter | Diámetro | Across the long teeth | Entre las puntas de los dientes largos
impulse_dia | 78 | 40..160/1 | Upright teeth | Dientes parados | Diameter of the circle of their tips | Diámetro del círculo de sus puntas
upright | 5 | 3..14/0.5 | Height of the upright teeth | Altura de los dientes parados | Above the wheel's face | Sobre la cara de la rueda
#staff | Staff | Eje
roller_dia | 7 | 3..16/0.1 | Roller | Rodillo | The long teeth rest on it | Los dientes largos descansan en él
notch | 46° | 42..60/1 | Notch | Muesca | Its opening round the roller | Su abertura alrededor del rodillo
drop | 1.5° | 0.8..3/0.1 | Drop | Caída | Free turn of the wheel before and after the push | Giro libre de la rueda antes y después del empuje
finger_width | 4 | 1.5..10/0.5 | Finger | Dedo | Width of the finger that takes the push | Ancho del dedo que recibe el empuje
pivot_dia | 1.6 | 0.6..5/0.1 | Pivots | Pivotes | Of the staff | Del eje
staff_length | 40 | 24..100/1 | Staff length | Largo del eje | From pivot to pivot | De pivote a pivote
#body | Bodies | Cuerpos
rim_width | 5 | 2..14/0.5 | Rim width | Ancho del aro | Of the wheel | De la rueda
hub_dia | 14 | 5..40/0.5 | Hub diameter | Diámetro del cubo | Of the wheel | De la rueda
bore | 3 | 1..12/0.1 | Bore | Barreno | Hole for the wheel's arbor | Orificio para el eje de la rueda
thickness | 2.5 | 1.2..8/0.1 | Thickness | Espesor | Of the wheel | De la rueda
"""
RULES = """
roller_dia <= 1.2 * outer_dia / teeth ;; The roller is too thick: the long teeth would not get past it ;; El rodillo es muy grueso: los dientes largos no pasarían
roller_dia >= 0.04 * outer_dia ;; The roller is too thin for this wheel ;; El rodillo es muy delgado para esta rueda
impulse_dia <= 0.84 * outer_dia ;; The upright teeth are too near the edge ;; Los dientes parados están muy cerca de la orilla
impulse_dia >= 0.66 * outer_dia ;; The upright teeth are too far in: the finger would be longer than the gap between them ;; Los dientes parados están muy adentro: el dedo sería más largo que el hueco entre ellos
impulse_dia / 2 - 0.09 * outer_dia - rim_width >= hub_dia / 2 + 3 ;; The rim runs into the hub ;; El aro llega al cubo
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
drop <= 100 / teeth - 4 ;; Too much drop for this many teeth ;; Demasiada caída para tantos dientes
pivot_dia <= 0.6 * roller_dia ;; The pivots are thicker than the roller allows ;; Los pivotes son más gruesos de lo que permite el rodillo
finger_width <= 0.09 * outer_dia ;; The finger is too wide for this wheel ;; El dedo es muy ancho para esta rueda
staff_length >= 2 * thickness + upright + 4 * pivot_dia + 8 ;; The staff is too short to reach past the wheel ;; El eje es muy corto para pasar de la rueda
"""
PRESETS = """
pocket-watch | wheel | Pocket watch, ten times | Reloj de bolsillo, diez veces | outer_dia=110, impulse_dia=86, roller_dia=7.5
thin-roller | staff | Thin roller | Rodillo delgado | roller_dia=5, pivot_dia=1.4
"""
IFACES = """
long_teeth | Resting teeth | Dientes de reposo | spline | teeth, outer_dia
upright_teeth | Pushing teeth | Dientes de empuje | spline | teeth, impulse_dia, upright
pivots | Pivots | Pivotes | boss | pivot_dia, staff_length
arbor_bore | Arbor bore | Barreno del eje | socket | bore
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, both parts at the height they work at, the wheel standing on z = 0. The wheel is drawn at rest, with the staff on +y, and turns clockwise seen from +z. The staff is drawn with its notch toward the wheel, the middle of its swing.",
         "milímetros, +z hacia quien mira, las dos piezas a la altura a la que trabajan y la rueda sobre z = 0. La rueda está dibujada en reposo, con el eje del volante sobre +y, y gira en el sentido del reloj vista desde +z. El eje está dibujado con la muesca hacia la rueda, a la mitad de su oscilación.")
FIT = ("""
With the wheel at the origin the staff stands on +y at `CENTRE`, worked out in `family.py`: a little less than the radius of the long teeth plus that of the roller, so that a tooth cannot pass without the notch.

A long tooth rests on the side of the roller while the balance swings. When the notch comes round, the tooth drops into it, is carried through and leaves. The wheel jumps until an upright tooth meets the finger, pushes it for some forty degrees and lets it go, and the next long tooth lands on the roller.

On the way back the notch passes the resting tooth, which dips into it and is pushed out again. The finger goes back through the gap between two upright teeth without touching. All of it depends on a roller a few tenths of a millimetre thick in a real watch, and a little wear is enough to spoil it.
""", """
Con la rueda en el origen, el eje del volante está sobre +y a `CENTRE`, que calcula `family.py`: un poco menos que el radio de los dientes largos más el del rodillo, para que un diente no pueda pasar sin la muesca.

Un diente largo descansa al costado del rodillo mientras el volante oscila. Cuando llega la muesca, el diente cae en ella, pasa y sale. La rueda salta hasta que un diente parado encuentra el dedo, lo empuja unos cuarenta grados y lo suelta, y el siguiente diente largo cae en el rodillo.

De regreso la muesca pasa frente al diente en reposo, que se asoma a ella y es empujado hacia afuera. El dedo regresa por el hueco entre dos dientes parados sin tocarlos. Todo depende de un rodillo de unas décimas de milímetro en un reloj real, y un poco de desgaste basta para arruinarlo.
""")
CODE = '''
R, P = outer_dia / 2.0, impulse_dia / 2.0     # tips of the long teeth, tips of the upright ones
Q = roller_dia / 2.0
SIDE = 50.0                                   # a tooth rests this far round the roller from the line of centres
NEAR = math.degrees(math.asin(Q * math.sin(math.radians(SIDE)) / R))    # the resting tooth, seen from the wheel
CENTRE = R * math.cos(math.radians(NEAR)) + Q * math.cos(math.radians(SIDE))
PUSH = (360.0 / teeth - 2.0 * NEAR - 2.0 * drop) / 2.0                   # half the turn in which the wheel pushes
FINGER = math.hypot(CENTRE - P * math.cos(math.radians(PUSH)), P * math.sin(math.radians(PUSH)))
MEET = math.degrees(math.asin(P * math.sin(math.radians(PUSH)) / FINGER))
GO = SIDE - notch / 2.0                       # turn of the staff at which the long tooth is let out
GAP = 0.6                                     # between the staff's parts and the wheel


def clock_point(radius, clock):
    """`clock` degrees clockwise from +y."""
    return polar(radius, 90.0 - clock)


def long_tooth_points():
    """The long tooth at rest beside the roller; its front face leans back so that only the point touches."""
    root, wide = P + 0.02 * outer_dia, 0.045 * outer_dia
    lean = 0.35 * (R - root)
    front = clock_point(R, -NEAR)
    ux, uy = clock_point(1.0, -NEAR)          # outward
    tx, ty = uy, -ux                          # the way the wheel turns
    def at(down, back):
        return (front[0] - down * ux - back * tx, front[1] - down * uy - back * ty)
    deep = R - root + 0.02 * outer_dia
    return [front, at(0.02 * R, 0.012 * outer_dia), at(deep, lean + wide), at(deep, lean)]


def upright_points():
    """The upright tooth that goes with it, a wedge with its point outward."""
    clock = -NEAR - (PUSH + NEAR + drop) + 0.0
    front = clock_point(P, clock)
    ux, uy = clock_point(1.0, clock)
    tx, ty = uy, -ux
    def at(down, back):
        return (front[0] - down * ux - back * tx, front[1] - down * uy - back * ty)
    size = 0.05 * outer_dia
    return [front, at(0.004 * outer_dia, 0.003 * outer_dia), at(size, 1.55 * size), at(1.35 * size, 1.3 * size), at(1.2 * size, 0.8 * size)]


def finger_points():
    """The finger, round the staff's axis, with its notch side toward -y at the middle of the swing."""
    lean = 2.0 - MEET - GO                    # its pushing face, from straight down toward +x, well inside the teeth
    a = math.radians(lean)
    ux, uy = math.sin(a), -math.cos(a)        # along the finger
    tx, ty = -uy, ux                          # the way the staff turns when it is pushed
    w = finger_width
    def at(along, ahead):
        return (along * ux + ahead * tx, along * uy + ahead * ty)
    return [at(0.0, 0.0), at(FINGER, 0.0), at(FINGER - 0.12 * w, 0.3 * w), at(0.55 * FINGER, w), at(0.0, w)]


def notch_points():
    """What is cut from the roller, its middle toward -y."""
    half = notch / 2.0
    out = 1.6 * Q
    return [polar(out, -90.0 - 1.15 * half), polar(out, -90.0 + 1.15 * half), polar(Q, -90.0 + half), polar(0.52 * Q, -90.0 + 0.5 * half),
            polar(0.52 * Q, -90.0 - 0.5 * half), polar(Q, -90.0 - half)]


def wheel():
    foot = P + 0.03 * outer_dia
    body = disc(2.0 * foot, thickness)
    inner = P - 0.09 * outer_dia - rim_width + 1.0
    body = cut_all(body, crossings(hub_dia / 2.0, inner, 4, 0.5 * hub_dia, thickness))
    spike = flat(long_tooth_points(), thickness)
    post = flat(upright_points(), upright + 0.5 * thickness, 0.5 * thickness)
    for k in range(teeth):
        body = body.union(spike.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth)).union(post.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth))
    return drill(body, bore)


def staff():
    low, high = -1.0, thickness + 0.35 * GAP           # the roller reaches past the long teeth on both sides
    tip = 1.5 * pivot_dia
    reach = thickness + GAP
    rest = staff_length - 2.0 * tip - (reach + upright + 1.0) - 3.0
    body = arbor([(pivot_dia, tip), (roller_dia, 3.0 + 1.0 + reach + upright + 1.0 - 1.0), (roller_dia, rest), (pivot_dia, tip)], -3.0 - tip)
    groove = flat(notch_points(), high - low, low)
    finger = flat(finger_points(), upright - GAP, thickness + GAP)
    return body.cut(groove).union(finger)
'''
