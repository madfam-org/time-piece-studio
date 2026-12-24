NAME = ("Carriage clock case", "Caja de reloj de viaje")
DESC = ("A small brass case with glass on every side, made to travel: a moulded base, four posts with grooves for the panes, a top with a window over the escapement, a door behind for the key, and a handle that folds down.",
        "Una caja pequeña de latón con vidrio por todos lados, hecha para viajar: una base moldurada, cuatro postes con ranuras para los vidrios, una tapa con una ventana sobre el escape, una puerta atrás para la llave y un asa que se abate.")
BENEFIT = ("Shows a whole movement from every side while keeping the dust and fingers out.",
           "Deja ver una máquina completa por todos lados sin que entren el polvo ni los dedos.")
TAGS = ["clock-case", "carriage-clock", "travel-clock", "glazed", "brass", "handle", "platform", "clock"]
MODES = """
base | Base | Base | #c9a14a | Moulded, with four sockets and a groove along three sides | Moldurada, con cuatro cajas y una ranura por tres lados
top_frame | Top | Tapa | #d1a24a | The same sockets upside down, and a window | Las mismas cajas al revés, y una ventana
corner_post | Post | Poste | #b98a3b | Four alike, with two grooves each | Cuatro iguales, con dos ranuras cada uno
front_glass | Front glass | Vidrio delantero | #bcdcec | Before the dial | Delante de la carátula
side_glass | Side glass | Vidrio lateral | #a9cfe2 | Two alike | Dos iguales
top_glass | Top glass | Vidrio de la tapa | #cfe6f1 | Over the escapement | Sobre el escape
rear_door | Rear door | Puerta trasera | #a77a30 | Turns on two pins held by base and top | Gira en dos pernos sostenidos por la base y la tapa
handle | Handle | Asa | #e0bd6b | Folds down behind | Se abate hacia atrás
handle_screw | Handle screw | Tornillo del asa | #7f8c9a | One at each side | Uno a cada lado
"""
PARAMS = """
#size | Size | Tamaño
wide | 96 | 40..260/1 | Width | Ancho | Across the posts | De poste a poste, por fuera
high | 124 | 50..340/1 | Height | Alto | Between base and top | Entre la base y la tapa
deep | 84 | 36..240/1 | Depth | Fondo | Across the posts | De poste a poste, por fuera
front | 16 | 6..50/1 | In front of the dial | Frente a la carátula | Room for the hands, from the case's front | Espacio para las manecillas, desde el frente de la caja
#metal | Metal | Metal
post | 9 | 4..24/0.5 | Posts | Postes | Square | Cuadrados
base_high | 15 | 6..50/0.5 | Base | Base | Height | Altura
top_high | 11 | 5..40/0.5 | Top | Tapa | Height | Altura
bar | 5 | 2..16/0.5 | Handle | Asa | Thickness | Grosor
#glass | Glass | Vidrio
glass | 2 | 1..5/0.1 | Glass | Vidrio | Thickness | Espesor
play | 0.3 | 0.1..0.8/0.05 | Play | Juego | Of panes, posts and door | De vidrios, postes y puerta
"""
RULES = """
post >= 2 * glass + 4 * play + 2 ;; The posts are too thin for their grooves ;; Los postes son muy delgados para sus ranuras
wide >= 6 * post ;; The posts take up the whole width ;; Los postes ocupan todo el ancho
deep >= 6 * post ;; The posts take up the whole depth ;; Los postes ocupan todo el fondo
base_high >= 0.9 * post + 2 ;; The base is too low for its sockets ;; La base es muy baja para sus cajas
top_high >= 0.8 * post + 2 ;; The top is too thin for its sockets ;; La tapa es muy delgada para sus cajas
bar <= 0.8 * post ;; The handle is thicker than the posts allow ;; El asa es más gruesa de lo que permiten los postes
bar <= 0.7 * top_high ;; The handle is too thick for the top ;; El asa es muy gruesa para la tapa
front >= post + 1 ;; The dial would lie among the posts ;; La carátula quedaría entre los postes
front <= 0.4 * deep ;; No room is left behind the dial ;; No queda espacio detrás de la carátula
high >= 0.8 * wide ;; The case is too low ;; La caja es muy baja
"""
PRESETS = """
tall | base | Tall case | Caja alta | wide=90, high=150, deep=80
"""
IFACES = """
dial | Dial | Carátula | pocket | wide, high, front | watch-dial
movement | Movement | Máquina | pocket | wide, deep, high | movement-plates, contrate-wheel
"""
PARTS = "clock_wheels clock_bars clock_cases"
FRAME = ("millimetres, +y up and +z toward the viewer, the middle of the case's height and width at the origin, the dial's front in the plane z = 0",
         "milímetros, +y hacia arriba y +z hacia quien mira, el centro de la altura y del ancho de la caja en el origen, el frente de la carátula en el plano z = 0")
FIT = ("""
**Putting it together.** Stand the four posts in the base with their grooves toward each other. Slide the front and side panes down the grooves. Set the door's lower pin in its hole at the back, then press on the top, which takes the posts, the panes and the door's upper pin at once. The top pane lies in its rebate.

**Holding it.** In the original, screws come up through the base into the posts. Drill the sockets through and tap the posts if you want that; glue does it too.

**The movement** stands on the base, with its escapement on a platform on top, under the window. The arbor there is turned through a right angle by a `contrate-wheel`.
""", """
**Armado.** Pon los cuatro postes en la base con las ranuras viéndose entre sí. Desliza el vidrio delantero y los laterales por las ranuras. Mete el perno inferior de la puerta en su orificio de atrás y luego presiona la tapa, que recibe a la vez los postes, los vidrios y el perno superior de la puerta. El vidrio de arriba descansa en su rebaje.

**Sujeción.** En el original, unos tornillos suben por la base hasta los postes. Si lo quieres así, perfora las cajas y machuela los postes; con pegamento también queda.

**La máquina** va sobre la base, con el escape en una plataforma arriba, bajo la ventana. Una `contrate-wheel` hace girar en ángulo recto el eje que llega ahí.
""")
NOTIME = False
CODE = '''
# Everything is built standing, with z up and the front toward -y, and turned at the end.
X, H = wide / 2.0, high / 2.0
NEAR, REAR = -front, deep - front             # front and back of the posts
MIDDLE = (NEAR + REAR) / 2.0
Y = deep / 2.0
DEEP = 0.28 * post                            # of the grooves
SLOT = glass + 2.0 * play
SOCKET = 0.7 * post                           # how deep the posts stand in base and top
SINK = 0.35 * post                            # and the panes


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def centres():
    return [(sx * (X - post / 2.0), MIDDLE + sy * (Y - post / 2.0)) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]


def seats(body, z):
    """Sockets for the posts, and grooves for the panes at the front and at both sides."""
    a = post / 2.0 + play
    half = SLOT / 2.0
    for x, y in centres():
        body = body.cut(slab((x - a, x + a), (y - a, y + a), (z - SOCKET, z + SOCKET)))
    body = body.cut(slab((-X + 0.5 * post, X - 0.5 * post), (NEAR + 0.5 * post - half, NEAR + 0.5 * post + half), (z - SINK, z + SINK)))
    for s in (-1.0, 1.0):
        x = s * (X - 0.5 * post)
        body = body.cut(slab((x - half, x + half), (NEAR + 0.5 * post, REAR - 0.5 * post), (z - SINK, z + SINK)))
    return body


HINGE = (X - post - 0.7 * post, REAR - 0.5 * post)        # the rear door turns about this line
PIVOT = 0.22 * post


def base():
    b = base_high
    body = moulding(X, Y, [(0.35 * post, -H - b), (0.35 * post, -H - 0.72 * b), (0.12 * post, -H - 0.6 * b), (0.04 * post, -H - 0.38 * b), (0.14 * post, -H - 0.24 * b), (0.14 * post, -H)]).translate((0, MIDDLE, 0))
    body = body.cut(slab((-X + 2.0 * post, X - 2.0 * post), (NEAR + 2.0 * post, REAR - 2.0 * post), (-H - b - 1.0, -H - 0.35 * b)))
    return stand(drill(seats(body, -H), 2.0 * PIVOT + play, *HINGE).union(slab((HINGE[0] - post / 2.0, HINGE[0] + post / 2.0), (HINGE[1] - post / 2.0, HINGE[1] + post / 2.0), (-H - b, -H - SOCKET))))


def top_frame():
    t = top_high
    body = moulding(X, Y, [(0.14 * post, H), (0.14 * post, H + 0.3 * t), (0.04 * post, H + 0.42 * t), (0.1 * post, H + 0.7 * t), (-0.1 * post, H + t)]).translate((0, MIDDLE, 0))
    a, b = X - 1.7 * post, Y - 1.7 * post
    lip = 0.35 * post
    body = body.cut(slab((-a, a), (MIDDLE - b, MIDDLE + b), (H - 1.0, H + t + 1.0))).cut(slab((-a - lip, a + lip), (MIDDLE - b - lip, MIDDLE + b + lip), (H + t - glass - play, H + t + 1.0)))
    body = seats(body, H)
    body = body.cut(disc(2.0 * PIVOT + play, SOCKET, H - 0.5, *HINGE))
    for s in (-1.0, 1.0):
        body = body.cut(cq.Workplane("YZ").circle(0.25 * bar).extrude(1.2 * post).translate((s * X - (0.6 * post if s > 0 else 0.6 * post), MIDDLE, H + 0.56 * t)))
    return stand(body)


def corner_post():
    """Drawn at the front on the left. Turned by quarter turns about its own axis it fits every corner."""
    x, y = centres()[0]
    a, half = post / 2.0, SLOT / 2.0
    low = H + SOCKET - play
    body = slab((-a, a), (-a, a), (-low, low))
    body = body.cut(slab((a - DEEP, a + 1.0), (-half, half), (-low - 1.0, low + 1.0))).cut(slab((-half, half), (a - DEEP, a + 1.0), (-low - 1.0, low + 1.0)))
    return stand(body.translate((x, y, 0)))


PANE = H + SINK - play


def front_glass():
    a = X - post + DEEP - play
    y = NEAR + 0.5 * post
    return stand(slab((-a, a), (y - glass / 2.0, y + glass / 2.0), (-PANE, PANE)))


def side_glass():
    """Drawn on the left."""
    b, x = Y - post + DEEP - play, -X + 0.5 * post
    return stand(slab((x - glass / 2.0, x + glass / 2.0), (MIDDLE - b, MIDDLE + b), (-PANE, PANE)))


def top_glass():
    a, b = X - 1.7 * post + 0.35 * post - play, Y - 1.7 * post + 0.35 * post - play
    return stand(slab((-a, a), (MIDDLE - b, MIDDLE + b), (H + top_high - glass, H + top_high)))


def rear_door():
    """A frame with its pane in one piece; the pins stand on the line of its left post, seen from behind."""
    a, rail, h = X - post - 2.0 * play, 0.8 * post, H - 2.0 * play
    y = HINGE[1]
    half = 0.32 * post
    body = slab((-a, a), (y - half, y + half), (-h, h)).cut(slab((-a + rail, a - rail), (y - half - 1.0, y - glass / 2.0), (-h + rail, h - rail))).cut(slab((-a + rail, a - rail), (y + glass / 2.0, y + half + 1.0), (-h + rail, h - rail)))
    body = body.cut(slab((HINGE[0], a + 1.0), (y - post, y + post), (-h - 1.0, h + 1.0))).union(disc(2.0 * half, 2.0 * h, -h, *HINGE))
    body = body.union(disc(2.0 * PIVOT, 2.0 * H + 2.0 * SOCKET - 4.0 * play - 2.0, -H - SOCKET + 2.0 * play + 1.0, *HINGE))
    return stand(body.union(disc(0.4 * post, 0.8 * post, 0.0, -a + 0.5 * rail, y + half + 0.1 * post)))


REACH = X + 0.14 * post + play                # inner face of the handle's ends
PIN_Z = H + 0.56 * top_high


SPAN = REACH + bar / 2.0                      # half the handle's width
TALL = 0.44 * top_high + 0.3 * wide           # its height over the screws
ARM = TALL * (0.62 + 0.3 * min(1.0, (SPAN - bar / 2.0 - X + 0.1 * post) / (0.2 * SPAN))) - 0.7 * bar     # the part that comes down on the top first
FOLD = math.degrees(math.acos((0.44 * top_high + 0.5) / math.hypot(ARM, bar / 2.0)) - math.atan2(bar / 2.0, ARM))     # and how far it folds


def handle():
    """Upright. It folds back on its two screws until it lies on the top."""
    a, tall = SPAN, TALL
    line = [(a, 0.0), (a, 0.62 * tall), (0.8 * a, 0.92 * tall), (0.5 * a, tall)]
    line = line + [(-x, y) for x, y in reversed(line)]
    body = None
    for p, q in zip(line, line[1:]):
        piece = capsule(p, q, bar, bar, -bar / 2.0)
        body = piece if body is None else body.union(piece)
    body = body.rotate((0, 0, 0), (1, 0, 0), 90.0)
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("YZ").circle(0.8 * bar).extrude(bar).translate((REACH if s > 0 else -REACH - bar, 0, 0)))
    body = body.cut(cq.Workplane("YZ").circle(0.25 * bar + play).extrude(2.0 * REACH + 4.0 * bar).translate((-REACH - 2.0 * bar, 0, 0)))
    return stand(body.translate((0, MIDDLE, PIN_Z)))


def handle_screw():
    """Drawn on the right."""
    body = cq.Workplane("YZ").circle(0.25 * bar).extrude(REACH + bar + play - (X - 0.5 * post)).translate((X - 0.5 * post, 0, 0))
    head = cq.Workplane("YZ").circle(0.7 * bar).extrude(0.4 * bar).translate((REACH + bar + play, 0, 0))
    slot = slab((REACH + bar + play + 0.2 * bar, REACH + 2.0 * bar), (-0.1 * bar, 0.1 * bar), (-bar, bar))
    return stand(body.union(head).cut(slot).translate((0, MIDDLE, PIN_Z)))
'''
