NAME = ("Clock arbors and click", "Ejes y trinquete de reloj")
DESC = ("What the wheels of a movement turn on, and what keeps its mainspring wound: arbors with a pivot at each end and a collar for the wheel, a long one that passes through the plate to carry a hand, the post of the minute wheel, and the ratchet wheel with its click and spring.",
        "Lo que sostiene a las ruedas de una máquina y lo que mantiene su cuerda dada: ejes con un pivote en cada punta y un collar para la rueda, uno largo que atraviesa la platina para llevar una manecilla, el poste de la rueda de minutos, y el rochete con su trinquete y su muelle.")
BENEFIT = ("The small pieces that turn a handful of printed wheels into a movement that holds together and stays wound.",
           "Las piezas pequeñas que convierten un puñado de ruedas impresas en una máquina que se sostiene y conserva la cuerda.")
TAGS = ["arbor", "pivot", "ratchet-wheel", "click", "mainspring", "going-train", "clock", "watch"]
MODES = """
train_arbor | Arbor | Eje | #a9b0b8 | Between the plates, a pivot at each end | Entre las platinas, con un pivote en cada punta
long_arbor | Long arbor | Eje largo | #8fa7c4 | Its lower pivot passes through the plate and carries a hand | Su pivote de abajo atraviesa la platina y lleva una manecilla
minute_post | Post | Poste | #7d8794 | Pressed in the plate; the minute wheel turns on it | Va a presión en la platina; en él gira la rueda de minutos
ratchet_wheel | Ratchet wheel | Rochete | #c9a24a | On the square of the barrel's arbor | En el cuadrado del árbol del barrilete
click | Click | Trinquete | #a8402f | Lets the wheel turn one way only | Deja girar la rueda hacia un solo lado
click_spring | Click spring | Muelle del trinquete | #d8b866 | A blade that keeps the click in the teeth | Una hoja que mantiene el trinquete entre los dientes
click_post | Click post | Poste del trinquete | #7d8794 | Pressed in the bridge | Va a presión en el puente
"""
PARAMS = """
#arbor | Arbors | Ejes
between | 26 | 6..160/0.5 | Between plates | Entre platinas | Free height | Altura libre
arbor_dia | 3 | 1.2..16/0.1 | Arbor | Eje | Fits the bore of wheel and pinion | Entra en el barreno de la rueda y del piñón
pivot_dia | 1.8 | 0.6..12/0.1 | Pivots | Pivotes | At both ends | En las dos puntas
pivot_long | 5 | 1..20/0.5 | Pivot length | Largo del pivote | Into the plate | Dentro de la platina
collar_at | 8 | 0..150/0.5 | Collar | Collar | Height at which the wheel rests | Altura a la que descansa la rueda
play | 0.2 | 0.05..0.8/0.05 | Play | Juego | Along the arbor, and in every hole | A lo largo del eje y en cada orificio
#dial | Dial side | Lado de la carátula
through | 24 | 2..90/0.5 | Through the plate | A través de la platina | How far the long pivot goes down | Cuánto baja el pivote largo
post_dia | 3 | 1..12/0.1 | Post | Poste | For the minute wheel | Para la rueda de minutos
post_long | 9 | 2..50/0.5 | Post length | Largo del poste | Outside the plate | Fuera de la platina
#click | Ratchet wheel | Rochete
ratchet_teeth | 36# | 20..80/1 | Teeth | Dientes | They mesh with the crown wheel | Engranan con la rueda de corona
module | 1.4 | 0.5..4/0.1 | Module | Módulo | Pitch diameter over teeth | Diámetro primitivo entre dientes
square | 4.5 | 1.5..16/0.1 | Square | Cuadrado | Of the barrel's arbor | Del árbol del barrilete
thickness | 3 | 1..10/0.1 | Thickness | Espesor | Of wheel, click and spring | De rueda, trinquete y muelle
"""
RULES = """
pivot_dia <= 0.8 * arbor_dia ;; The pivots need a shoulder to rest on ;; Los pivotes necesitan un hombro donde apoyarse
collar_at <= between - 2 - 0.3 * arbor_dia ;; The collar would touch the upper plate ;; El collar tocaría la platina de arriba
play <= 0.04 * between ;; The arbors would rattle ;; Los ejes quedarían sueltos
play <= 0.15 * module ;; Too much play for these teeth ;; Demasiado juego para estos dientes
square <= 0.32 * module * ratchet_teeth ;; The square is too large for this wheel ;; El cuadrado es muy grande para esta rueda
thickness <= 3 * module ;; The wheel is too thick for its teeth ;; La rueda es muy gruesa para sus dientes
post_dia >= 4 * play ;; The post is too thin for this play ;; El poste es muy delgado para este juego
"""
PRESETS = """
clock | train_arbor | Mantel clock | Reloj de mesa | between=50, arbor_dia=5, pivot_dia=3, pivot_long=4, collar_at=20, module=2, square=6, thickness=4, through=40
"""
IFACES = """
bore | Wheel seat | Asiento de la rueda | boss | arbor_dia | clock-gears, lever-escapement, contrate-wheel
pivots | Pivots | Pivotes | hinge | pivot_dia, pivot_long, between | movement-plates, jewel-bearing
hand | Long pivot | Pivote largo | boss | pivot_dia, through | motion-work, watch-hands
square | Square hole | Orificio cuadrado | socket | square | mainspring-barrel
teeth | Ratchet teeth | Dientes del rochete | spline | module, ratchet_teeth | keyless-works
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the back of the watch. The arbors stand on the lower plate's upper face, z = 0. The post hangs under its plate, from z = 0 down. Ratchet wheel, click, spring and click post share one frame: the barrel's axis at the origin and their lower faces at z = 0, the click's nose on +x",
         "milímetros, +z hacia el fondo del reloj. Los ejes se paran sobre la cara superior de la platina inferior, z = 0. El poste cuelga debajo de su platina, de z = 0 hacia abajo. El rochete, el trinquete, su muelle y su poste comparten un marco: el eje del barrilete en el origen y sus caras inferiores en z = 0, la punta del trinquete sobre +x")
FIT = ("""
**Arbors.** Press or glue the wheel down to the collar and the pinion where the next wheel needs it; both have the bore `arbor_dia`. Change `collar_at` for each arbor: no two wheels of a train can lie at the same height where they cross. Drill the plates a little larger than the pivots.

**The long arbor** is the centre wheel's: its lower pivot passes through the plate and the cannon pinion of `motion-work` grips it, tight enough to drive the hands and loose enough to let them be set. A fourth wheel on another one carries the seconds hand.

**The click.** The ratchet wheel sits on the square of the barrel's arbor over the bridge. Winding turns it clockwise, seen from above, as `mainspring-barrel` needs, and each tooth lifts the click. For a spring wound the other way, turn the click and its spring over. Let go, the spring of the barrel pushes the wheel back, the tooth meets the straight side of the nose and pulls it deeper in. The click's post stands outside the line of that push; put it inside and the click would slip.
""", """
**Ejes.** Mete a presión o pega la rueda hasta el collar, y el piñón donde lo necesite la rueda siguiente; los dos llevan el barreno `arbor_dia`. Cambia `collar_at` en cada eje: dos ruedas de un rodaje no pueden ir a la misma altura donde se cruzan. Barrena las platinas un poco más grandes que los pivotes.

**El eje largo** es el de la rueda de centro: su pivote de abajo atraviesa la platina y lo aprieta el piñón de cañón de `motion-work`, lo bastante firme para mover las manecillas y lo bastante suelto para ponerlas en hora. En otro igual, la rueda cuarta lleva el segundero.

**El trinquete.** El rochete va en el cuadrado del árbol del barrilete, encima del puente. Al dar cuerda gira en el sentido del reloj, visto desde arriba, como lo pide `mainspring-barrel`, y cada diente levanta el trinquete. Si el muelle se enrolla al revés, voltea el trinquete y su muelle. Al soltar, el muelle del barrilete empuja la rueda de regreso, el diente topa con el lado recto de la punta y la jala hacia adentro. El poste del trinquete queda por fuera de la línea de ese empuje; por dentro, el trinquete se zafaría.
""")
CODE = '''
def blunt_outline(count):
    """A wheel that meets a pinion at a right angle: straight, slim teeth, as crown wheels have."""
    pitch, out = module * count / 2.0, []
    for k in range(count):
        for along, beyond in ((-0.6, -1.3), (-0.6, 0.0), (-0.2, 0.85), (0.2, 0.85), (0.6, 0.0), (0.6, -1.3)):
            out += turn([(pitch + beyond * module, along * module)], 360.0 * k / count)
    return out


COLLAR = arbor_dia + 2.0
FLANGE = 0.3 * arbor_dia + 0.5                # height of the collar
PITCH = module * ratchet_teeth / 2.0
WHEEL = blunt_outline(ratchet_teeth)
TIP = max(math.hypot(*p) for p in WHEEL)
STEP = 360.0 / ratchet_teeth
ARM = max(2.4 * module, 3.0)                  # width of the click's arm
DEEP = PITCH - 0.35 * module                  # how far in the nose reaches
LONG = max(0.62 * TIP, 7.0 * module)          # from the click's post to its nose
POST = 0.55 * ARM                             # diameter of the click's post
BOSS = POST + 1.1 * ARM
PIVOT = (max(TIP + 0.5 * ARM + 0.3 * module, 0.0), LONG)
NOSE = 0.42 * module                          # half the width of the nose where it meets the pitch circle
BACK = PIVOT[0] + 0.5 * ARM                   # outer side of the click
BLADE = max(0.8, 0.45 * module)
FOOT = (BACK + 2.7 * ARM, 0.35 * LONG)       # the spring's screw


def stepped(low, high):
    """An arbor whose lower pivot is `low` long."""
    z = -low
    return arbor([(pivot_dia, low + play), (arbor_dia, max(0.2, collar_at - FLANGE - play)), (COLLAR, FLANGE), (arbor_dia, between - play - max(collar_at, FLANGE + play + 0.2)), (pivot_dia, high + play)], z)


def train_arbor():
    return stepped(pivot_long, pivot_long)


def long_arbor():
    return stepped(through, pivot_long)


def minute_post():
    return disc(post_dia, post_long + pivot_long, -post_long).union(disc(post_dia + 2.0, 0.6, -0.6))


def ratchet_wheel():
    body = flat(turn(WHEEL, STEP / 2.0), thickness).union(disc(1.7 * square + 2.0, 1.2 * thickness))
    side = square + 0.5 * play
    return body.cut(cq.Workplane("XY").rect(side, side).extrude(2.0 * thickness))


def nose_points():
    """The nose lies in a space of the wheel. Its lower side is radial and holds; its upper side leans and slides."""
    root = TIP + 0.25 * module
    return [(DEEP, -NOSE), (DEEP, 0.5 * NOSE), (root, NOSE + 0.5 * (root - DEEP)), (root + 0.8 * ARM, 2.4 * module), (root + 0.8 * ARM, -NOSE - 0.3 * module), (root, -NOSE)]


def click():
    body = disc(BOSS, thickness, 0.0, *PIVOT).union(capsule(PIVOT, (PIVOT[0], 0.4 * module), ARM, thickness)).union(flat(nose_points(), thickness))
    return drill(body, POST + play, *PIVOT)


def click_spring():
    """A foot under its screw, and a blade that leans on the click's back near the nose."""
    lean = (BACK + 0.5 * BLADE + 0.05, 0.12 * LONG)
    far = (FOOT[0], FOOT[1] + 0.9 * LONG)
    near = (lean[0] + 0.55 * ARM, far[1] - 0.12 * LONG)
    body = disc(1.7 * ARM, thickness, 0.0, *FOOT).union(capsule(FOOT, far, 1.4 * BLADE, 0.8 * thickness))
    body = body.union(capsule(far, near, 1.4 * BLADE, 0.8 * thickness)).union(capsule(near, lean, BLADE, 0.8 * thickness))
    return drill(body, POST + play, *FOOT)


def click_post():
    """Its head keeps the click down."""
    return disc(POST, thickness + play + pivot_long, -pivot_long, *PIVOT).union(disc(0.9 * BOSS, 0.5 * thickness, thickness + play, *PIVOT))
'''
