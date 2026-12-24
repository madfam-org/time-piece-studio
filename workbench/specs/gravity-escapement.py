NAME = ("Gravity Escapement", "Escape de gravedad")
DESC = ("The escapement of the great tower clocks since the middle of the nineteenth century, the double three-legged gravity escapement devised by Edmund Beckett Denison. The train never touches the pendulum. It only lifts two light arms, one after the other, always to the same height; the pendulum is pushed by the weight of an arm coming down, so wind on the hands or cold oil in the wheels cannot reach it.",
        "El escape de los grandes relojes de torre desde mediados del siglo XIX, el escape de gravedad doble de tres patas ideado por Edmund Beckett Denison. El rodaje nunca toca el péndulo. Sólo levanta dos brazos ligeros, uno tras otro, siempre a la misma altura; al péndulo lo empuja el peso de un brazo que baja, y por eso ni el viento en las manecillas ni el aceite frío en las ruedas pueden alcanzarlo.")
BENEFIT = ("Many town clocks still work this way, out of sight. A model on a table lets people see what keeps the hour over their square.",
           "Muchos relojes públicos todavía trabajan así, donde nadie los ve. Un modelo sobre la mesa deja ver qué da la hora sobre la plaza.")
TAGS = ["gravity-escapement", "three-legged", "tower-clock", "turret-clock", "escapement", "pendulum"]
MODES = """
wheel | Double wheel | Rueda doble | #c9a24a | Two sets of three legs with three lifting pins between them | Dos juegos de tres patas con tres clavijas de levante entre ellos
right_arm | Right arm | Brazo derecho | #8fa7c4 | Its block stops the front legs; the pendulum moves it out as it swings right | Su tope detiene las patas de adelante; el péndulo lo aparta al ir a la derecha
left_arm | Left arm | Brazo izquierdo | #6f86a8 | Its block stops the back legs | Su tope detiene las patas de atrás
fly | Fly | Volante de aire | #d8b866 | A vane on the wheel's arbor that softens every stop | Una paleta en el eje de la rueda que suaviza cada parada
"""
PARAMS = """
#size | Size | Tamaño
drop_height | 130 | 80..260/1 | Arms' pivots | Pivotes de los brazos | Height above the wheel's axis | Altura sobre el eje de la rueda
leg_length | 86 | 44..180/1 | Legs | Patas | From the axis to the tip | Del eje a la punta
#act | How it acts | Cómo actúa
lift | 3° | 2..5/0.1 | Lift | Levante | Height an arm is raised, as an angle | Cuánto sube un brazo, como ángulo
lock | 1.5 | 0.6..4/0.1 | Lock | Reposo | How deep a leg rests on a block | Cuánto descansa una pata en un tope
pin_dia | 3 | 1.5..8/0.1 | Lifting pins | Clavijas de levante | Between the two sets of legs | Entre los dos juegos de patas
apart | 9 | 4..24/0.5 | Between the pivots | Entre los pivotes | Distance between the two arms' arbors | Distancia entre los ejes de los dos brazos
#body | Bodies | Cuerpos
leg_width | 8 | 3..20/0.5 | Leg width | Ancho de las patas | At the hub; they taper to the tip | Junto al cubo; se adelgazan hacia la punta
arm_width | 5 | 2..14/0.5 | Arm width | Ancho de los brazos | Lighter arms push less and need less power | Los brazos ligeros empujan menos y piden menos fuerza
bore | 3 | 1..10/0.1 | Bores | Barrenos | Holes for the three arbors | Orificios para los tres ejes
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of each layer | De cada capa
fly_length | 120 | 60..260/2 | Fly | Volante de aire | From end to end | De punta a punta
fly_height | 24 | 10..70/1 | Height of the fly | Altura del volante de aire | Of its vanes | De sus paletas
"""
RULES = """
leg_length >= 0.52 * drop_height ;; The legs are too short: they would push the arms aside ;; Las patas son muy cortas: apartarían los brazos
leg_length <= 0.74 * drop_height ;; The legs are too long for these arms ;; Las patas son muy largas para estos brazos
0.01745 * lift * drop_height >= 1.5 * pin_dia + bore / 2 + 0.4 ;; The pins stand too close to the axis: use more lift, longer arms, or a thinner pin or arbor ;; Las clavijas quedan muy cerca del eje: usa más levante, brazos más largos, o clavija o eje más delgados
lock <= 0.012 * lift * drop_height ;; The lock is deeper than the arms rise ;; El reposo es más hondo de lo que suben los brazos
leg_width <= 0.16 * leg_length ;; The legs are too wide to pass the blocks ;; Las patas son muy anchas para pasar los topes
leg_width >= bore + 2.4 ;; The legs are too narrow around the bore ;; Las patas son muy angostas alrededor del barreno
arm_width <= 0.08 * leg_length ;; The arms are too wide for this wheel ;; Los brazos son muy anchos para esta rueda
apart >= bore + 2.8 + arm_width / 2 ;; The two pivots are too close ;; Los dos pivotes están muy juntos
apart <= 0.14 * drop_height ;; The two pivots are too far apart ;; Los dos pivotes están muy separados
"""
PRESETS = """
tower | wheel | Tower clock, one third | Reloj de torre, un tercio | drop_height=200, leg_length=132, leg_width=14, thickness=5, bore=6, pin_dia=5, lock=3, arm_width=8, apart=16, lift=3.4
"""
IFACES = """
legs | Legs | Patas | spline | leg_length, leg_width
arbor_bore | Arbor bores | Barrenos de los ejes | socket | bore
arm_pivots | Arm pivots | Pivotes de los brazos | hinge | drop_height, apart, bore
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, every part where it works, both arms raised: the wheel's axis at the origin, the arms' pivots up on +y, the back legs on z = 0. The wheel turns clockwise seen from +z. The fly has its own drawing, its hub on z = 0.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja, con los dos brazos arriba: el eje de la rueda en el origen, los pivotes de los brazos arriba sobre +y, las patas de atrás en z = 0. La rueda gira en el sentido del reloj vista desde +z. El volante de aire tiene su propio dibujo, con el cubo en z = 0.")
FIT = ("""
All three moving parts share the wheel's frame, so they go together as they come. The arms hang from two arbors at `(±apart / 2, drop_height)`, one on each side of the pendulum's spring, in the layer between the two sets of legs.

Follow one swing to the right. The pendulum reaches the right arm and moves it a little further out; a front leg slips off its block; the wheel turns sixty degrees, and on the way one of its pins raises the left arm and a back leg stops on the left block. The pendulum comes back with the right arm resting on it, and the arm follows it down past the height from which it was picked up. That extra fall is the push. Then the same on the left.

A leg presses its block straight toward the arm's own pivot, so it neither lifts the arm nor lets it drop. The fly turns with the wheel and drags through the air: without it the legs would strike hard enough to bounce.
""", """
Las tres piezas que se mueven comparten el marco de la rueda, así que van juntas tal como salen. Los brazos cuelgan de dos ejes en `(±apart / 2, drop_height)`, uno a cada lado del resorte del péndulo, en la capa que queda entre los dos juegos de patas.

Sigue una oscilación a la derecha. El péndulo llega al brazo derecho y lo aparta un poco más; una pata de adelante se suelta de su tope; la rueda gira sesenta grados, y en el camino una de sus clavijas levanta el brazo izquierdo y una pata de atrás se detiene en el tope izquierdo. El péndulo regresa con el brazo derecho apoyado en él, y el brazo lo acompaña más abajo de donde fue recogido. Esa caída de más es el empuje. Después, lo mismo a la izquierda.

La pata aprieta su tope justo hacia el pivote del brazo, así que ni lo levanta ni lo deja caer. El volante de aire gira con la rueda y se arrastra en el aire: sin él las patas golpearían tan fuerte que rebotarían.
""")
CODE = '''
L, H = leg_length, drop_height
HOLD = math.degrees(math.acos(L / H))         # where a leg rests: square to the line to the arm's pivot
CRANK = H * math.tan(math.radians(lift))      # radius of the ring of pins
SHIFT = 10.0                                  # the pins push from 40 degrees before the top to 20 past it
MIDDLE = thickness + 0.5                      # the layer of the arms, between the two sets of legs
FRONT = 2.0 * thickness + 1.0
PIN = pin_dia / 2.0


def clock_point(radius, clock):
    """`clock` degrees clockwise from +y."""
    return polar(radius, 90.0 - clock)


def leg_points(clock):
    """A leg whose leading corner is at the tip, `clock` degrees round."""
    ux, uy = clock_point(1.0, clock)
    tx, ty = uy, -ux                          # the way the wheel turns
    def at(out, ahead):
        return (out * ux + ahead * tx, out * uy + ahead * ty)
    w = leg_width
    return [at(0.0, 0.5 * w), at(0.8 * L, 0.0), at(L, 0.0), at(L, -0.22 * w), at(0.8 * L, -0.4 * w), at(0.0, -0.5 * w)]


def block_points(side):
    """The stop on the right (1) or left (-1) arm; its flat side meets the leg."""
    ux, uy = clock_point(1.0, side * HOLD)
    tx, ty = uy, -ux
    def at(out, ahead):
        return (out * ux + ahead * tx, out * uy + ahead * ty)
    w = max(3.0, 0.045 * L)
    return [at(L - lock, 0.0), at(L + 0.03 * L, 0.0), at(L + 0.03 * L, w), at(L - lock + 0.12 * w, w)]


def finger_points(side):
    """The lifting pallet, a finger that reaches in from the arm to the ring of pins."""
    end = 30.0 - SHIFT                        # a pin lets go of it here
    x, y = CRANK * math.sin(math.radians(end)) + PIN, CRANK * math.cos(math.radians(end)) - 0.12 * PIN
    points = [(x, y + 0.2 * PIN), (x + 0.35 * PIN, y), (knee()[0], y), (knee()[0], y + 1.6 * PIN + 1.0), (x, y + 1.6 * PIN + 1.0)]
    return points if side > 0 else [(-px, -py) for px, py in points]


def knee():
    """Where the right arm turns in toward the axis."""
    return (0.36 * L, CRANK + 0.5 * arm_width)


def wheel():
    body = None
    for z, first in ((FRONT, HOLD), (0.0, -HOLD - 60.0)):
        for k in range(3):
            leg = flat(leg_points(first + 120.0 * k), thickness, z)
            body = leg if body is None else body.union(leg)
        body = body.union(disc(1.25 * leg_width, thickness, z))
    for k in range(3):
        body = body.union(disc(pin_dia, FRONT + thickness, 0.0, *clock_point(CRANK, 30.0 - SHIFT + 120.0 * k)))
    for z in (0.0, FRONT):
        body = body.union(disc(2.0 * CRANK + 2.0 * pin_dia, thickness, z))
    body = body.union(disc(min(bore + 1.6, 2.0 * CRANK - 2.0 * pin_dia), FRONT, 0.0))
    return drill(body, bore)


def arm(side):
    """One arm in the middle layer, its block standing out into the layer of its own legs."""
    pivot = (side * apart / 2.0, H)
    slab = block_points(side)
    hold = tuple((slab[1][i] + slab[2][i]) / 2.0 for i in (0, 1))
    out = clock_point(L + 0.03 * L + 0.5 * arm_width, side * HOLD)
    bend = (side * knee()[0], side * (knee()[1] + 0.2 * pin_dia))
    beat = (side * 0.5 * L, -0.34 * L)
    elbow = (side * 0.62 * L, 0.1 * L)
    body = disc(bore + 3.0, thickness, MIDDLE, *pivot)
    for a, b in ((pivot, out), (out, hold), (out, elbow), (elbow, bend), (elbow, beat)):
        body = body.union(capsule(a, b, arm_width if b != beat else 0.7 * arm_width, thickness, MIDDLE))
    body = body.union(flat(finger_points(side), thickness, MIDDLE))
    body = body.union(flat(slab, thickness + 0.5 + 0.5 * thickness, MIDDLE + 0.5 * thickness if side > 0 else 0.0))
    # The pendulum meets the arm on this pin.
    body = body.union(disc(1.2 * arm_width, thickness, MIDDLE, *beat))
    return drill(body, bore, *pivot)


def right_arm():
    return arm(1)


def left_arm():
    return arm(-1)


def fly():
    half, thin = fly_length / 2.0, max(0.8, 0.35 * thickness)
    body = disc(2.4 * bore + 3.0, 0.5 * fly_height)
    body = body.union(cq.Workplane("XY").box(fly_length, 2.0 * thin, 0.3 * fly_height, centered=(True, True, False)))
    for side in (-1.0, 1.0):
        vane = cq.Workplane("XY").box(0.55 * half, thin, fly_height, centered=(True, True, False))
        body = body.union(vane.translate((side * 0.725 * half, 0, 0)))
    return drill(body, bore)
'''
