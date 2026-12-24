NAME = ("Glass dome", "Fanal de vidrio")
DESC = ("The bell of glass that keeps dust and draughts off an open movement: a skeleton clock, a torsion clock, a mystery clock. It stands in the groove of a moulded base, on a soft cushion, round a raised bed for the clock.",
        "La campana de vidrio que protege del polvo y del aire a una máquina descubierta: un reloj esqueleto, uno de torsión, uno misterioso. Se para en la ranura de una base moldurada, sobre un cojín suave, alrededor de una cama elevada para el reloj.")
BENEFIT = ("Covers any open clock model from its own width and height.",
           "Cubre cualquier modelo de reloj abierto a partir de su propio ancho y alto.")
TAGS = ["glass-dome", "bell-jar", "skeleton-clock", "torsion-clock", "plinth", "display", "clock"]
MODES = """
dome | Dome | Fanal | #bcdcec | Straight wall, round shoulder, small flat on top | Pared recta, hombro redondo y un plano pequeño arriba
plinth | Base | Base | #6b3f2a | Moulded, with a groove for the glass | Moldurada, con una ranura para el vidrio
cushion | Cushion | Cojín | #a83a3a | Lies in the groove under the edge of the glass | Va en la ranura, bajo la orilla del vidrio
bed | Bed | Cama | #c9a14a | Raised plate that carries the clock | Placa elevada que lleva el reloj
bun_foot | Foot | Pata | #59636e | Three, under the base | Tres, bajo la base
"""
PARAMS = """
#clock | The clock inside | El reloj de adentro
clock_dia | 150 | 40..500/1 | Clock width | Ancho del reloj | Widest measure | Medida mayor
clock_high | 220 | 60..700/1 | Clock height | Alto del reloj | Over the bed | Sobre la cama
air | 8 | 3..40/0.5 | Room | Espacio | Between clock and glass | Entre el reloj y el vidrio
#glass | Glass | Vidrio
glass | 2.5 | 1.2..8/0.1 | Glass | Vidrio | Thickness | Espesor
#base | Base | Base
base_high | 26 | 10..80/0.5 | Base | Base | Height | Altura
bed_high | 5 | 2..30/0.5 | Bed | Cama | Thickness | Espesor
foot_dia | 18 | 6..60/0.5 | Feet | Patas | Diameter | Diámetro
play | 0.6 | 0.2..2/0.05 | Play | Juego | Of the glass in its groove | Del vidrio en su ranura
"""
RULES = """
clock_high >= 0.5 * clock_dia ;; A dome lower than half its width would need another shape ;; Un fanal más bajo que la mitad de su ancho pediría otra forma
glass <= 0.05 * clock_dia ;; The glass is too thick for this size ;; El vidrio es muy grueso para este tamaño
base_high >= 3 * glass + 5 ;; The base is too low for its groove ;; La base es muy baja para su ranura
foot_dia <= 0.3 * clock_dia ;; The feet are too large ;; Las patas son muy grandes
play <= 0.5 * glass ;; The glass would rattle in its groove ;; El vidrio bailaría en su ranura
"""
PRESETS = """
torsion | dome | Over a torsion clock | Para un reloj de torsión | clock_dia=120, clock_high=260, base_high=20
"""
IFACES = """
bed | Clock's place | Lugar del reloj | flange | clock_dia, clock_high | torsion-pendulum, mystery-dial, movement-plates
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, +y up and +z toward the viewer, the upper face of the bed at y = 0 with its middle at the origin",
         "milímetros, +y hacia arriba y +z hacia quien mira, la cara de arriba de la cama en y = 0 con su centro en el origen")
FIT = ("""
**Real domes** are blown glass and are bought by their inner width and height; measure yours, take the room off and write the rest as the clock's size. A clear bottle or an acrylic tube with a flat lid does for a model.

**The cushion** is a cord of chenille or felt, so that the glass does not ring on the base and dust stays out. The drawn ring shows its place.

**The flat on top** is small and is there so that the shape can be printed and measured without a sharp point at the middle.

**Lifting it.** Take the dome with both hands, straight up, past the top of the clock before moving it aside.
""", """
**Los fanales de verdad** son de vidrio soplado y se compran por su ancho y alto interiores; mide el tuyo, réstale el espacio y escribe lo demás como el tamaño del reloj. Para un modelo sirve una botella transparente o un tubo de acrílico con tapa plana.

**El cojín** es un cordón de chenilla o de fieltro, para que el vidrio no suene contra la base y no entre polvo. El anillo dibujado muestra su lugar.

**El plano de arriba** es pequeño y sirve para que la forma se pueda imprimir y medir sin una punta aguda en el centro.

**Para levantarlo.** Toma el fanal con las dos manos, derecho hacia arriba, hasta pasar la punta del reloj, y sólo entonces muévelo a un lado.
""")
NOTIME = False
CODE = '''
# Everything is built standing, with z up, and turned at the end.
R = clock_dia / 2.0 + air                     # inner radius of the glass
GROOVE = 1.4 * glass + 1.0                    # depth of the groove
FLOOR = -bed_high                             # upper face of the base
EDGE = FLOOR - GROOVE + 0.9 * glass           # the glass stands here, on the cushion
TALL = clock_high + air                       # the glass clears the clock by this height
ROUND = min(R, 0.8 * TALL)                    # height of the round shoulder
FLAT = 0.12 * R                               # radius of the small flat on top
OUT = R + glass + play                        # outer radius of the groove
WIDE = OUT + 0.6 * base_high                  # radius of the base at its foot
LOW = FLOOR - base_high


def stand(body):
    """From z up to y up."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def dome():
    def shell(out):
        r, h = R + out, ROUND + out
        last = math.degrees(math.acos(FLAT / r))
        return [(r * math.cos(math.radians(last * k / 20.0)), TALL - ROUND + h * math.sin(math.radians(last * k / 20.0)) / math.sin(math.radians(last))) for k in range(21)]
    inside = shell(0.0)
    return stand(turned([(R, EDGE), (R + glass, EDGE)] + shell(glass) + [(0.0, TALL + glass), (0.0, TALL)] + inside[::-1]))


def plinth():
    b, inner = base_high, R - play
    side = [(WIDE, LOW), (WIDE, LOW + 0.24 * b), (WIDE - 0.08 * b, LOW + 0.32 * b), (WIDE - 0.3 * b, LOW + 0.5 * b), (WIDE - 0.36 * b, LOW + 0.66 * b), (WIDE - 0.2 * b, LOW + 0.76 * b), (WIDE - 0.2 * b, LOW + 0.9 * b), (WIDE - 0.3 * b, FLOOR)]
    body = turned([(0.0, LOW)] + side + [(OUT, FLOOR), (OUT, FLOOR - GROOVE), (inner, FLOOR - GROOVE), (inner, FLOOR), (0.0, FLOOR)])
    for k in range(3):
        body = body.cut(disc(0.4 * foot_dia, 0.3 * b, LOW - 0.01, *place(k)))
    return stand(body)


def place(k):
    a = math.radians(90.0 + 120.0 * k)
    r = WIDE - 0.6 * foot_dia
    return (r * math.cos(a), r * math.sin(a))


def cushion():
    a, b, h = R - play + 0.1, OUT - 0.1, 0.9 * glass
    z = FLOOR - GROOVE
    e = 0.25 * min(h, b - a)
    return stand(turned([(a + e, z), (b - e, z), (b, z + e), (b, z + h - e), (b - e, z + h), (a + e, z + h), (a, z + h - e), (a, z + e)]))


def bed():
    r = min(clock_dia / 2.0, R - play - 1.0)
    return stand(turned([(0.0, -bed_high), (r, -bed_high), (r, -0.6 * bed_high), (r - 0.3 * bed_high, -0.3 * bed_high), (r - 0.3 * bed_high, 0.0), (0.0, 0.0)]))


def bun_foot():
    r, h, peg = foot_dia / 2.0, 0.6 * foot_dia, 0.2 * foot_dia - 0.1
    x, y = place(0)
    shape = [(0.0, 0.0), (0.6 * r, 0.0), (0.95 * r, 0.2 * h), (r, 0.45 * h), (0.85 * r, 0.75 * h), (0.6 * r, h), (peg, h), (peg, h + 0.28 * base_high), (0.0, h + 0.28 * base_high)]
    return stand(turned(shape).translate((x, y, LOW - h)))
'''
