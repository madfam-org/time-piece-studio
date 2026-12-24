NAME = ("Bracket clock case", "Caja de reloj de mesa")
DESC = ("The box of a table clock with a spring: glazed doors before and behind, a domed top with a handle to carry it by, and four feet. Openings in the sides let the bell be heard.",
        "La caja de un reloj de mesa con resorte: puertas con vidrio adelante y atrás, un remate curvo con un asa para llevarlo y cuatro patas. Las aberturas a los lados dejan oír la campana.")
BENEFIT = ("Turns a spring-driven movement into a clock that stands on a shelf and can be carried from room to room.",
           "Convierte una máquina de resorte en un reloj que se pone en una repisa y se puede llevar de un cuarto a otro.")
TAGS = ["clock-case", "bracket-clock", "table-clock", "mantel", "cabinet", "verge", "fusee", "clock"]
MODES = """
body | Body | Cuerpo | #6b3f27 | Open before and behind, with a sill for the movement | Abierto adelante y atrás, con un apoyo para la máquina
front_door | Front door | Puerta delantera | #8a5a3c | Lifts off its hinges | Se saca de sus bisagras hacia arriba
back_door | Back door | Puerta trasera | #7a4a2e | The key goes in here | Por aquí entra la llave
door_glass | Door glass | Vidrio de puerta | #bcdcec | Two alike | Dos iguales
top | Top | Remate | #5f3821 | Bell-shaped, hollow underneath | En forma de campana, hueco por abajo
handle | Handle | Asa | #d1a24a | Swings on two pins | Gira en dos pernos
handle_post | Handle post | Poste del asa | #b98a3b | Two hold the handle on the top | Dos sostienen el asa en el remate
foot | Foot | Pata | #a77a30 | Four, turned | Cuatro, torneadas
"""
PARAMS = """
#dial | Dial | Carátula
dial_wide | 130 | 60..400/1 | Dial width | Ancho de la carátula | Opening of the doors | Abertura de las puertas
dial_high | 150 | 60..520/1 | Dial height | Alto de la carátula | Opening of the doors | Abertura de las puertas
front | 18 | 8..70/1 | In front of the dial | Frente a la carátula | Room for the hands | Espacio para las manecillas
depth | 90 | 30..320/1 | Behind the dial | Detrás de la carátula | Room for the movement | Espacio para la máquina
#wood | Boards | Tablas
board | 6 | 3..24/0.1 | Boards | Tablas | Thickness | Espesor
glass | 2 | 1..6/0.1 | Glass | Vidrio | Thickness | Espesor
#top | Top and feet | Remate y patas
top_high | 44 | 14..200/1 | Top | Remate | Its height | Su altura
bar_dia | 7 | 3..24/0.5 | Handle | Asa | Thickness of the bar | Grosor de la barra
foot_high | 14 | 5..60/1 | Feet | Patas | Height | Altura
play | 0.4 | 0.2..1/0.1 | Play | Juego | Between pieces that come apart | Entre piezas que se separan
"""
RULES = """
board <= 0.07 * dial_wide ;; The boards are too thick for this dial ;; Las tablas son muy gruesas para esta carátula
board <= 0.07 * dial_high ;; The boards are too thick for this dial ;; Las tablas son muy gruesas para esta carátula
front >= 1.5 * board ;; The hands would touch the glass ;; Las manecillas tocarían el vidrio
glass <= 0.45 * board ;; The glass is too thick for its frame ;; El vidrio es muy grueso para su marco
top_high >= 5 * board ;; The top is too low for its curve ;; El remate es muy bajo para su curva
top_high <= 0.6 * dial_wide ;; The top is too tall ;; El remate es muy alto
depth + front >= 0.55 * dial_wide ;; The clock would fall over: give it more depth ;; El reloj se caería: dale más fondo
bar_dia <= 0.07 * dial_wide ;; The handle is too thick ;; El asa es muy gruesa
play <= 0.12 * board ;; Too much play for boards this thin ;; Demasiado juego para tablas tan delgadas
dial_high <= 2 * dial_wide ;; The case is too tall for its width ;; La caja es muy alta para su ancho
"""
PRESETS = """
small | body | Small mantel clock | Reloj pequeño de repisa | dial_wide=90, dial_high=96, depth=60, front=12, board=4, top_high=26, bar_dia=5, foot_high=9, glass=1.5
"""
IFACES = """
dial | Dial | Carátula | pocket | dial_wide, dial_high, front | watch-dial
movement | Movement | Máquina | pocket | depth, dial_wide | movement-plates, fusee-and-chain, striking-works
"""
PARTS = "clock_wheels clock_bars clock_cases"
FRAME = ("millimetres, +y up and +z toward the viewer, the middle of the dial at the origin with its front in the plane z = 0",
         "milímetros, +y hacia arriba y +z hacia quien mira, el centro de la carátula en el origen y su frente en el plano z = 0")
FIT = ("""
**Putting it together.** Glue the feet under the body and the top on it. The posts go into the holes of the top from above, with the handle's ends between them. Movement and dial slide in from behind and are screwed to the sill.

**The doors** lift off: raise them until the pins are free. The glass lies in a rebate on the inner side of each frame; two drops of glue hold it.

**A pendulum** for a table clock is short and hangs behind the back plate, inside the case. When the clock is carried, tie it down.
""", """
**Armado.** Pega las patas bajo el cuerpo y el remate encima. Los postes van en los orificios del remate, desde arriba, con los extremos del asa entre ellos. La máquina y la carátula entran por atrás y se atornillan al apoyo.

**Las puertas** se quitan: levántalas hasta que los pernos queden libres. El vidrio descansa en un rebaje del lado interior de cada marco; lo sostienen dos gotas de pegamento.

**El péndulo** de un reloj de mesa es corto y cuelga detrás de la platina trasera, dentro de la caja. Para llevar el reloj hay que amarrarlo.
""")
NOTIME = False
CODE = '''
# Everything is built standing, with z up and the front toward -y, and turned at the end.
DW, DH = dial_wide / 2.0, dial_high / 2.0
SIDE = 2.6 * board                            # of wood round the opening
HW = DW + SIDE
LOW, HIGH = -DH - SIDE, DH + SIDE             # underside and top of the body
FACE, REAR = -front - board, depth + board    # its front and back faces
MIDDLE = (FACE + REAR) / 2.0
HALF = (REAR - FACE) / 2.0                    # half its depth
PIN = 0.6 * board                             # radius of the hinges
CROWN = HIGH + top_high                       # top of the top
NARROW = 0.42 * HW                            # half the width of its flat


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def hinges(half, face, sense, *more):
    """Knuckles beside a door, or the room behind them: `sense` is -1 at the front, 1 at the back."""
    out = None
    for z in (-DH + PIN, DH - 6.0 * PIN):
        one = half(HW - PIN, face + 0.6 * sense * PIN, PIN, z, *more)
        out = one if out is None else out.union(one)
    return out


def body():
    shell = slab((-HW, HW), (FACE, REAR), (LOW, HIGH)).union(moulding(HW, HALF, [(board, LOW), (board, LOW + 0.8 * board), (0.0, LOW + 1.8 * board), (0.0, LOW + 2.0 * board)]).translate((0, MIDDLE, 0)))
    shell = shell.cut(slab((-HW + board, HW - board), (FACE + board, REAR - board), (LOW + board, HIGH - board)))
    shell = shell.cut(slab((-DW, DW), (FACE - 1.0, REAR + 1.0), (-DH, DH)))
    window = slab((-HW - 1.0, HW + 1.0), (0.2 * depth, 0.75 * depth), (-0.55 * DH, 0.35 * DH))
    arch = cq.Workplane("YZ").circle(0.275 * depth).extrude(2.0 * HW + 2.0).translate((-HW - 1.0, 0.475 * depth, 0.35 * DH))
    shell = shell.cut(window).cut(arch)
    for face, sense in ((FACE, -1.0), (REAR, 1.0)):
        shell = shell.cut(hinges(hinge_seat, face, sense, play)).union(hinges(hinge_low, face, sense))
    return stand(shell)


def door(face, sense):
    """A frame that lies on the body's face, with its glass let in from the inner side."""
    edge = HW - 2.6 * PIN
    near, far = face + sense * 0.1, face + sense * (0.1 + board)
    y = (min(near, far), max(near, far))
    out = slab((-edge, edge), y, (-DH - 0.28 * SIDE, DH + 0.8 * SIDE))     # above the moulding at the foot.cut(slab((-DW, DW), (y[0] - 1.0, y[1] + 1.0), (-DH, DH)))
    rebate = sorted((near - sense, near + sense * (glass + play)))
    out = out.cut(slab((-DW - 0.4 * board, DW + 0.4 * board), tuple(rebate), (-DH - 0.4 * board, DH + 0.4 * board)))
    for z in (-DH + PIN, DH - 6.0 * PIN):
        flat_ = sorted((face + sense * 0.6 * PIN, face + sense * 1.4 * PIN))
        leaf = slab((edge - 0.5, HW - PIN), tuple(flat_), (z + 2.4 * PIN + play, z + 4.8 * PIN + play)).cut(disc(1.6 * PIN, 6.0 * PIN, z, HW - PIN, face + 0.6 * sense * PIN))
        out = out.union(leaf).union(hinge_high(HW - PIN, face + 0.6 * sense * PIN, PIN, z, play))
    knob = cq.Workplane("XZ").circle(0.5 * board).extrude(1.2 * board).translate((-edge + 0.55 * (edge - DW), 1.2 * board if sense > 0 else 0.0, 0)).translate((0, far - sense * 0.2, 0))
    return stand(out.union(knob))


def front_door():
    return door(FACE, -1.0)


def back_door():
    return door(REAR, 1.0)


def door_glass():
    """Drawn in the front door."""
    a, b, y = DW + 0.4 * board - play, DH + 0.4 * board - play, FACE - 0.1 - 0.5 * play
    return stand(slab((-a, a), (y - glass, y), (-b, b)))


def top():
    """A bell in section: a moulded edge, a hollow, a round shoulder."""
    out = HW - NARROW                                   # it draws in this far at the sides, and as far before and behind
    draw = min(out, 0.72 * HALF)
    way = [(board, 0.0), (board, 0.05), (0.4 * board, 0.12), (0.0, 0.14)]
    way += [(-0.62 * draw * (k / 6.0) ** 0.6, 0.14 + 0.46 * k / 6.0) for k in range(1, 7)]
    way += [(-0.62 * draw - 0.38 * draw * math.sin(math.radians(15.0 * k)), 0.6 + 0.4 * (1.0 - math.cos(math.radians(15.0 * k)))) for k in range(1, 6)]
    way += [(-draw, 1.0)]
    solid = moulding(HW, HALF, [(o, HIGH + top_high * h) for o, h in way]).translate((0, MIDDLE, 0))
    solid = solid.cut(slab((-HW + draw + board, HW - draw - board), (MIDDLE - HALF + draw + board, MIDDLE + HALF - draw - board), (HIGH - 1.0, CROWN - 1.6 * board)))
    for s in (-1.0, 1.0):
        solid = solid.cut(disc(bar_dia + play, 1.4 * board + 1.0, CROWN - 1.4 * board, s * 0.7 * NARROW, MIDDLE))
    return stand(solid)


ARCH = 0.7 * NARROW - 1.2 * bar_dia           # half the handle's width at its pins
AXLE = CROWN + 1.1 * bar_dia                  # height of the pins


def handle_post():
    """Drawn on the left."""
    x = -0.7 * NARROW
    body = disc(bar_dia, 1.2 * board + 1.0, CROWN - 1.2 * board, x, MIDDLE).union(disc(1.7 * bar_dia, 0.3 * bar_dia, CROWN, x, MIDDLE)).union(disc(1.2 * bar_dia, 1.7 * bar_dia, CROWN, x, MIDDLE))
    return stand(body.cut(cq.Workplane("YZ").circle(0.3 * bar_dia + play).extrude(2.0 * bar_dia).translate((x - 0.25 * bar_dia, MIDDLE, AXLE))))


def handle():
    """A flat bow, with a pin at each end that turns in its post."""
    r, high = bar_dia / 2.0, 0.55 * NARROW
    line = [(ARCH, 0.0), (0.98 * ARCH, 0.5 * high), (0.8 * ARCH, 0.85 * high), (0.45 * ARCH, high)]
    line = line + [(-x, y) for x, y in reversed(line)]
    body = None
    for a, b in zip(line, line[1:]):
        bar = capsule(a, b, bar_dia, 0.8 * bar_dia, -0.4 * bar_dia)
        body = bar if body is None else body.union(bar)
    body = body.rotate((0, 0, 0), (1, 0, 0), 90.0)
    for s in (-1.0, 1.0):
        pin = cq.Workplane("YZ").circle(0.3 * bar_dia).extrude(1.2 * bar_dia)
        body = body.union(pin.translate((ARCH if s > 0 else -ARCH - 1.2 * bar_dia, 0, 0)))
    return stand(body.translate((0, MIDDLE, AXLE)))


def foot():
    """Drawn at the front, on the left."""
    r = 0.9 * foot_high
    shape = [(0.0, 0.0), (0.45 * r, 0.0), (0.8 * r, 0.12 * foot_high), (r, 0.4 * foot_high), (0.85 * r, 0.68 * foot_high), (0.5 * r, 0.8 * foot_high), (0.7 * r, 0.9 * foot_high), (0.7 * r, foot_high), (0.0, foot_high)]
    return stand(turned(shape).translate((-HW + 0.8 * r, FACE + 0.8 * r, LOW - foot_high)))
'''
