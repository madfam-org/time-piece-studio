NAME = ("Nixie Tube", "Tubo nixie")
DESC = ("A glass tube with ten figures of wire, one behind the other, in a little neon gas. The figure that is given a current glows orange along its own shape, and the rest stay dark. This is a model to take apart and look at: its parts are the glass, the figures, the grid in front of them and the base with its pins.",
        "Un tubo de vidrio con diez números de alambre, uno detrás de otro, en un poco de gas neón. El número que recibe corriente brilla en naranja a lo largo de su propia forma, y los demás quedan apagados. Es un modelo para desarmar y mirar: sus piezas son el vidrio, los números, la rejilla de enfrente y la base con sus patas.")
BENEFIT = ("The figures can be told apart by touch, and the model shows how a lamp became a number long before screens.",
           "Los números se distinguen con el dedo, y el modelo enseña cómo una lámpara se volvió número mucho antes de las pantallas.")
TAGS = ["nixie", "neon", "numeric-display", "teaching-model", "display", "clock"]
MODES = """
tube_figure | Figure | Número | #e0803a | One number with its lead | Un número con su alambre
tube_grid | Grid | Rejilla | #9aa7b5 | Stands in front and behind; the current comes from it | Va adelante y atrás; de ella sale la corriente
tube_base | Base | Base | #3a3f46 | A slot for every lead, and the pins | Una ranura para cada alambre, y las patas
tube_glass | Glass | Vidrio | #cfe3ee | Closed at the top, with the tip where the air was drawn out | Cerrado arriba, con la punta por donde se sacó el aire
"""
PARAMS = """
#figure | Figures | Números
figure | 5# | 0..9/1 | Figure | Número | Which one to make | Cuál hacer
figure_size | 30 | 10..90/1 | Size | Tamaño | Height of the letters' size | Tamaño de la letra
wire | 1 | 0.6..3/0.1 | Thickness | Grueso | Of figures and grid | De los números y la rejilla
between | 1.2 | 0.6..4/0.1 | Space | Espacio | Between two figures | Entre dos números
#tube | Tube | Tubo
tube_dia | 44 | 20..140/1 | Diameter | Diámetro | Of the glass, outside | Del vidrio, por fuera
wall | 1.2 | 0.8..4/0.1 | Wall | Pared | Of the glass | Del vidrio
base_height | 8 | 3..30/0.5 | Base | Base | Height | Altura
pin_dia | 1.6 | 0.8..4/0.1 | Pins | Patas | Diameter | Diámetro
pin_length | 7 | 2..30/0.5 | Pin length | Largo de las patas | Below the base | Debajo de la base
"""
RULES = """
tube_dia >= 2 * wall + 1.3 * figure_size + 1 ;; The figures do not fit in the glass ;; Los números no caben en el vidrio
tube_dia >= 2 * wall + 15 * (wire + between) + 4 ;; Ten figures and two grids do not fit one behind the other ;; Diez números y dos rejillas no caben uno tras otro
3.14 * (tube_dia - 2 * wall) >= 34 * pin_dia ;; The pins would touch each other ;; Las patas se tocarían
wire >= 0.03 * figure_size ;; Figures this large need thicker wire ;; Números tan grandes piden alambre más grueso
wire <= 0.09 * figure_size ;; The wire is too thick for these figures ;; El alambre es muy grueso para estos números
base_height >= 2 * wall + 1.5 ;; The base is too low to hold the glass ;; La base es muy baja para sujetar el vidrio
"""
PRESETS = """
desk | tube_glass | Large, to look at | Grande, para mirarlo | tube_dia=84, figure_size=58, wire=2, between=2, wall=2, base_height=14, pin_dia=3, pin_length=12
"""
IFACES = """
pins | Eleven pins | Once patas | bolt_pattern | tube_dia, pin_dia, pin_length
figure_face | Figure | Número | screen | figure_size
"""
PARTS = "clock_wheels clock_marks"
FRAME = ("millimetres, the tube upright: +z up, the viewer on the -y side, the top of the base on z = 0. The base, the glass and the grid stand where they work; the figure stands in the place that belongs to it.",
         "milímetros, el tubo de pie: +z hacia arriba, quien mira del lado de -y, la cara de arriba de la base en z = 0. La base, el vidrio y la rejilla están donde trabajan; el número está en el lugar que le toca.")
FIT = ("""
Print the ten figures by changing the number: each one comes in its own place, so they stack as they are. Push each lead into its slot, then the two legs of the grid, then lower the glass over the base.

**Why the order is odd.** From front to back the figures stand 1, 0, 2, 9, 3, 4, 8, 5, 7, 6. Two that look alike never stand next to each other, so that a dark one hides as little as possible of the one that glows.

**It does not light.** A real tube needs about 170 volts and must be sealed with neon inside. This one shows how the parts are placed. For a glow, put a strip of orange light behind a figure of clear plastic.

**The grid** is the other end of the lamp. In a working tube the glow sits only on the figure, since that is the side the current flows to.
""", """
Imprime los diez números cambiando la cifra: cada uno sale en su propio lugar, así que se acomodan tal como salen. Mete cada alambre en su ranura, luego las dos patas de la rejilla, y baja el vidrio sobre la base.

**Por qué el orden es raro.** De adelante hacia atrás los números van 1, 0, 2, 9, 3, 4, 8, 5, 7, 6. Dos que se parecen nunca quedan juntos, para que uno apagado tape lo menos posible del que brilla.

**No enciende.** Un tubo de verdad necesita unos 170 volts y va sellado con neón adentro. Este enseña cómo van puestas las piezas. Para que brille, pon una tira de luz naranja detrás de un número de plástico transparente.

**La rejilla** es el otro extremo de la lámpara. En un tubo que funciona el brillo se pega sólo al número, porque es el lado hacia donde fluye la corriente.
""")
CODE = '''
ORDER = (1, 0, 2, 9, 3, 4, 8, 5, 7, 6)                 # from front to back
EVERY = wire + between
INSIDE = tube_dia / 2.0 - wall
LIFT = 0.28 * figure_size                              # the foot of the figures over the base
TALL = 0.74 * figure_size                              # what a figure measures
CROWN = LIFT + TALL + 0.16 * figure_size               # where the glass begins to close
LEAD = max(1.2 * wire, 1.0)
DEEP = min(0.6 * base_height, 0.5 * base_height + 1.0)  # how far a lead goes into the base


def place(figure_):
    """(distance behind the tube's middle, place of the lead from side to side)."""
    k = ORDER.index(figure_)
    return ((k - 4.5) * EVERY, (k % 5 - 2.0) * 0.11 * figure_size)


def upright(plate, y):
    """A flat piece drawn on the xy plane, stood up facing the viewer, its front face at `y`."""
    return plate.rotate((0, 0, 0), (1, 0, 0), 90.0).translate((0, y + wire, 0))


def bar(x0, x1, z0, z1):
    return cq.Workplane("XY").rect(x1 - x0, z1 - z0).extrude(wire).translate(((x0 + x1) / 2.0, (z0 + z1) / 2.0, 0))


def tube_figure():
    y, x = place(figure)
    text = cq.Workplane("XY").text(str(figure), figure_size, wire, font=DIAL_FONT, combine=False)
    box = text.val().BoundingBox()
    text = text.translate((-(box.xmin + box.xmax) / 2.0, LIFT - box.ymin, 0))
    half = (box.xmax - box.xmin) / 2.0
    low = LIFT - 0.4 * LEAD
    body = text.union(bar(min(-half, x) - 0.3, max(half, x) + 0.3, low, low + 0.9 * LEAD))
    body = body.union(bar(x - LEAD / 2.0, x + LEAD / 2.0, -DEEP, low + 0.2))
    return upright(body, y - wire / 2.0)


GRID = 6.6 * EVERY                                     # from the middle to each grid
GRID_HALF = min(0.36 * figure_size, math.sqrt(max(1.0, (INSIDE - 0.8) ** 2 - (GRID + wire) ** 2)))


def tube_grid():
    """Two gratings joined by a bar over the figures, with a leg in front and one behind."""
    low, high = LIFT - 0.06 * figure_size, LIFT + TALL + 0.06 * figure_size
    edge = max(1.0, 1.1 * wire)
    face = bar(-GRID_HALF, GRID_HALF, low, high)
    columns, rows_ = 4, 6
    wide, tall = (2.0 * GRID_HALF - edge) / columns, (high - low - edge) / rows_
    holes = None
    for i in range(columns):
        for j in range(rows_):
            hole = cq.Workplane("XY").rect(wide - edge, tall - edge).extrude(wire + 2.0).translate((-GRID_HALF + edge / 2.0 + wide * (i + 0.5), low + edge / 2.0 + tall * (j + 0.5), -1.0))
            holes = hole if holes is None else holes.add(hole)
    face = face.cut(holes).union(bar(-LEAD / 2.0, LEAD / 2.0, -DEEP, low + 0.5 * edge))
    front, back = upright(face, -GRID - wire / 2.0), upright(face, GRID - wire / 2.0)
    bridge = cq.Workplane("XY").rect(2.0 * edge, 2.0 * GRID + wire).extrude(edge).translate((0, 0, high - 0.5 * edge))
    return front.union(back).union(bridge)


def tube_base():
    body = disc(tube_dia + 2.0 * wall, 0.45 * base_height, -base_height).union(disc(2.0 * INSIDE - 0.4, base_height, -base_height))
    slots = None
    for k in range(10):
        y, x = place(k)
        slot = cq.Workplane("XY").rect(LEAD + 0.3, wire + 0.3).extrude(DEEP + 1.0).translate((x, y, -DEEP - 0.3))
        slots = slot if slots is None else slots.add(slot)
    for y in (-GRID, GRID):
        slots = slots.add(cq.Workplane("XY").rect(LEAD + 0.3, wire + 0.3).extrude(DEEP + 1.0).translate((0, y, -DEEP - 0.3)))
    body = body.cut(slots)
    ring = INSIDE - 1.2 * pin_dia
    pins = None
    for k in range(11):
        a = 2.0 * math.pi * (k + 1.0) / 12.0 - math.pi / 2.0        # the gap shows how to plug it
        pin = disc(pin_dia, pin_length + 0.5, -base_height - pin_length, ring * math.cos(a), ring * math.sin(a))
        pins = pin if pins is None else pins.add(pin)
    return body.union(pins)


def tube_glass():
    r, inner = tube_dia / 2.0, INSIDE
    low = -0.55 * base_height + 0.05
    dome = 0.55 * r
    outer = [(r, low), (r, CROWN)] + [(r * math.cos(a), CROWN + dome * math.sin(a)) for a in (math.radians(9.0 * i) for i in range(1, 10))]
    tip = CROWN + dome
    outer += [(0.12 * r, tip + 0.1 * r), (0.06 * r, tip + 0.22 * r), (0.0, tip + 0.22 * r)]
    under = [(0.0, tip - wall), (0.05 * r, tip - wall)] + [(inner * math.cos(a), CROWN + (dome - wall) * math.sin(a)) for a in (math.radians(9.0 * i) for i in range(9, 0, -1))] + [(inner, CROWN), (inner, low)]
    return turned(outer + under)
'''
NOTIME = False
