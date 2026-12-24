NAME = ("Chronometer gimbal", "Cardán de cronómetro")
DESC = ("The bowl, ring and box that keep a ship's clock level while the ship rolls. The bowl swings on one axis inside the ring and the ring on another inside the box, so together they follow every tilt. There is room all round for the bowl to turn right over, which is how it is wound from below.",
        "El cuenco, el aro y la caja que mantienen a nivel un reloj de barco mientras el barco se mece. El cuenco gira sobre un eje dentro del aro y el aro sobre otro dentro de la caja, así que juntos siguen cualquier inclinación. Hay espacio alrededor para que el cuenco se voltee por completo, que es como se le da cuerda por debajo.")
BENEFIT = ("Shows in the hand why a clock at sea could keep time well enough to find a ship's place.",
           "Muestra en la mano por qué un reloj pudo marchar en el mar tan bien como para ubicar un barco.")
TAGS = ["chronometer", "gimbal", "marine", "ship", "longitude", "navigation", "box", "clock"]
MODES = """
bowl | Bowl | Cuenco | #d1a24a | Holds the movement; heavy at the bottom, with a hole for the key | Sostiene la máquina; pesado abajo, con un orificio para la llave
gimbal_ring | Ring | Aro | #b98a3b | Between bowl and box, with its two axes at right angles | Entre el cuenco y la caja, con sus dos ejes en ángulo recto
bowl_pin | Bowl pin | Perno del cuenco | #c0504d | Two hold the bowl in the ring | Dos sostienen el cuenco en el aro
ring_pin | Ring pin | Perno del aro | #9c3f3c | Two hold the ring in the box | Dos sostienen el aro en la caja
box | Box | Caja | #8a5a3c | With a post in one corner for the stay | Con un poste en una esquina para el seguro
box_lid | Lid | Tapa | #6e4630 | Hollow, so that the bowl may tilt under it | Hueca, para que el cuenco pueda inclinarse debajo
stay | Stay | Seguro | #5a7ba6 | Swings in to grip the ring for carrying | Gira hacia adentro y sujeta el aro para transportarlo
"""
PARAMS = """
#bowl | Bowl | Cuenco
bore | 84 | 40..200/1 | Room for the movement | Espacio para la máquina | Inside the bowl | Dentro del cuenco
depth | 44 | 20..120/1 | Depth | Profundidad | Inside the bowl | Dentro del cuenco
wall | 2.4 | 1.6..6/0.1 | Wall | Pared | Of the bowl | Del cuenco
ballast | 8 | 3..24/0.5 | Floor | Fondo | Thick, to weigh the bowl down | Grueso, para dar peso al cuenco
hang | 32 | 12..120/1 | Below the axis | Bajo el eje | How far the bowl hangs under its axis | Cuánto cuelga el cuenco bajo su eje
#ring | Ring and pins | Aro y pernos
ring_width | 5 | 3..14/0.5 | Ring width | Ancho del aro | Outward | Hacia afuera
ring_height | 10 | 5..30/0.5 | Ring height | Altura del aro | Along its axis | A lo largo de su eje
pin_dia | 4 | 2..10/0.2 | Pins | Pernos | Diameter | Diámetro
#box | Box | Caja
box_wall | 6 | 3..14/0.5 | Box wall | Pared de la caja | Of box and lid | De la caja y de la tapa
gap | 1.5 | 0.8..5/0.1 | Room to move | Espacio para moverse | Round everything that swings | Alrededor de todo lo que gira
play | 0.25 | 0.1..0.6/0.05 | Play | Juego | Of pins and stay | De los pernos y del seguro
"""
RULES = """
ring_height >= pin_dia + 3 ;; The ring is too low for its pins ;; El aro es muy bajo para sus pernos
ring_width >= 0.8 * pin_dia ;; The ring is too thin to hold its pins ;; El aro es muy delgado para sostener sus pernos
depth <= 0.75 * bore ;; The bowl is too deep: its ring would be huge ;; El cuenco es muy hondo: su aro sería enorme
depth + ballast >= 3 * ring_height ;; The ring is too tall for this bowl ;; El aro es muy alto para este cuenco
bore + 2 * wall >= 14 * ring_width ;; The ring is too wide for this bowl ;; El aro es muy ancho para este cuenco
hang >= 0.55 * (depth + ballast) ;; The axis is too low: the bowl would turn over ;; El eje está muy abajo: el cuenco se voltearía
hang <= depth + ballast - pin_dia ;; The axis lies too near the bowl's edge ;; El eje queda muy cerca del borde del cuenco
ballast <= 0.4 * depth ;; The floor leaves too little room ;; El fondo deja muy poco espacio
"""
PRESETS = """
deck | box | Deck watch | Reloj de cubierta | bore=60, depth=26, ballast=5, hang=20, ring_width=4, ring_height=8, pin_dia=3
"""
IFACES = """
movement | Movement seat | Asiento de la máquina | pocket | bore, depth | movement-plates, detent-escapement
pivots | Pivots | Pivotes | hinge | pin_dia, play | -
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, +z toward the viewer, both axes in the plane z = 0 and crossing at the origin: the bowl turns about x, the ring about y",
         "milímetros, +z hacia quien mira, los dos ejes en el plano z = 0 y se cruzan en el origen: el cuenco gira sobre x, el aro sobre y")
FIT = ("""
**Putting it together.** Set the bowl inside the ring and push a bowl pin through each of the ring's holes on the x axis: they are tight in the ring and free in the bowl. Lower both into the box and push the ring pins through its walls: tight in the box, free in the ring, with their heads outside.

**Why it hangs level.** The axes lie above the middle of the bowl and its floor is thick. Check it with the movement in place: if the bowl leans, add weight low down rather than friction at the pins.

**The stay** stands on the post in the corner. Its fork takes the ring from the side, above and below. Turn it out before the clock goes to sea.

**The rate.** A gimbal does not make a clock exact; it keeps the balance from being tilted. The movement inside is a chronometer's, with a `detent-escapement` and a `fusee-and-chain`.
""", """
**Armado.** Pon el cuenco dentro del aro y mete un perno del cuenco por cada orificio del aro en el eje x: van justos en el aro y libres en el cuenco. Baja los dos a la caja y mete los pernos del aro por sus paredes: justos en la caja y libres en el aro, con la cabeza afuera.

**Por qué cuelga a nivel.** Los ejes pasan por arriba de la mitad del cuenco y su fondo es grueso. Compruébalo con la máquina puesta: si el cuenco se ladea, agrega peso abajo en lugar de fricción en los pernos.

**El seguro** va en el poste de la esquina. Su horquilla toma el aro por un lado, arriba y abajo. Hay que girarlo hacia afuera antes de zarpar.

**La marcha.** Un cardán no hace exacto a un reloj; evita que el volante se incline. La máquina de adentro es de cronómetro, con `detent-escapement` y `fusee-and-chain`.
""")
NOTIME = False
CODE = '''
BR = bore / 2.0 + wall                        # the bowl's outer radius
TALL = depth + ballast
DOWN = hang
UP = TALL - DOWN
REACH = math.hypot(BR, max(UP, DOWN))         # the farthest point of the turning bowl
RING_IN = REACH + gap
RING_OUT = RING_IN + ring_width
SWEEP = math.hypot(RING_OUT, ring_height / 2.0)   # and of the turning ring
HALF = SWEEP + gap                            # half the box's inside
BOSS = pin_dia + 4.0
SEAM = ring_height / 2.0 + 2.0                # where box and lid meet
LIP = 0.45 * box_wall


def across(diameter, start, end, axis="YZ"):
    """A bar along x (or, with "XZ", along y) from `start` to `end`."""
    low, high = min(start, end), max(start, end)
    bar = cq.Workplane("YZ").circle(diameter / 2.0).extrude(high - low).translate((low, 0, 0))
    return bar if axis == "YZ" else bar.rotate((0, 0, 0), (0, 0, 1), 90.0)


def block(half, low, high, corner):
    return cq.Workplane("XY").rect(2.0 * half, 2.0 * half).extrude(high - low).edges("|Z").fillet(corner).translate((0, 0, low))


GRIP = min(0.4 * wall + 0.8 * pin_dia + 2.0, RING_IN - gap - BR - 0.5)   # length of the pin inside the bowl's boss


def bowl():
    body = disc(2.0 * BR, TALL, -DOWN)
    for s in (-1.0, 1.0):
        body = body.union(across(BOSS, s * (BR - 0.5 * wall), s * (RING_IN - gap)))
    body = body.cut(disc(bore, depth + 1.0, UP - depth))
    for s in (-1.0, 1.0):
        body = body.cut(across(pin_dia + play, s * (RING_IN - gap - GRIP), s * RING_IN))
    return drill(body, 0.09 * bore, 0.0, -0.28 * bore)


def gimbal_ring():
    body = tube(2.0 * RING_OUT, 2.0 * RING_IN, ring_height, -ring_height / 2.0)
    for s in (-1.0, 1.0):
        body = body.cut(across(pin_dia, s * (RING_IN - 1.0), s * (RING_OUT + 1.0)))
        body = body.cut(across(pin_dia + play, s * (RING_IN - 1.0), s * (RING_OUT + 1.0), "XZ"))
    return body


HEAD = 0.5 * pin_dia


def bowl_pin():
    """No head: it ends flush with the ring, so that the ring can turn in the box."""
    return across(pin_dia, RING_OUT - ring_width - gap - GRIP + 0.3, RING_OUT)


def ring_pin():
    end = HALF + box_wall
    return across(pin_dia, RING_IN + 0.4, end, "XZ").union(across(1.8 * pin_dia, end, end + HEAD, "XZ"))


CORNER = 0.08 * HALF
POST = HALF - 0.55 * (HALF * math.sqrt(2.0) - SWEEP) / math.sqrt(2.0)     # x and y of the post in the corner
POST_R = 0.2 * (HALF * math.sqrt(2.0) - SWEEP)
ARM = 1.1 * POST_R                            # half the stay's width
LEVEL = ring_height / 2.0 + play              # half the fork's opening


def box():
    floor = -HALF
    body = block(HALF + box_wall, floor - box_wall, SEAM, CORNER + box_wall).cut(block(HALF, floor, SEAM + 1.0, CORNER))
    for s in (-1.0, 1.0):
        body = body.union(across(BOSS, s * (RING_OUT + gap), s * (HALF + 0.5 * box_wall), "XZ"))
    body = body.cut(block(HALF + LIP, SEAM - 0.5 * box_wall, SEAM + 1.0, CORNER + LIP))
    body = body.union(disc(2.0 * POST_R, -LEVEL - 0.35 * ring_height - play - floor + 0.5, floor - 0.5, POST, POST))
    body = body.union(disc(1.0 * POST_R, 2.0 * LEVEL + 0.7 * ring_height, -LEVEL - 0.35 * ring_height - play - 0.5, POST, POST))
    for s in (-1.0, 1.0):
        body = body.cut(across(pin_dia, s * RING_OUT, s * (HALF + box_wall + 1.0), "XZ"))
    return body


def box_lid():
    top = HALF
    body = block(HALF + box_wall, SEAM, top + box_wall, CORNER + box_wall)
    body = body.union(block(HALF + LIP - play, SEAM - 0.5 * box_wall + play, SEAM + 1.0, CORNER + LIP - play))
    return body.cut(block(HALF, SEAM - box_wall, top, CORNER))


def stay():
    """Drawn gripping the ring: an arm from the corner post toward the middle, forked at its end."""
    thick = 0.35 * ring_height
    far = POST * math.sqrt(2.0)
    long = far - (RING_IN + 0.15 * ring_width)
    body = capsule((0.0, 0.0), (long - ARM, 0.0), 2.0 * ARM, 2.0 * (LEVEL + thick), -LEVEL - thick)
    for a in range(0, 61, 10):                         # the slot also lets the ring by while the arm swings in
        body = body.cut(disc(2.0 * (RING_OUT + 2.0 * play), 2.0 * LEVEL, -LEVEL, far * math.cos(math.radians(a)), -far * math.sin(math.radians(a))))
    body = body.rotate((0, 0, 0), (0, 0, 1), 225.0).translate((POST, POST, 0))
    return drill(body, POST_R + play, POST, POST)
'''
UNDER = ["box"]
