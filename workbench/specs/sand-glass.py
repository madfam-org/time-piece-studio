NAME = ("Sand glass", "Reloj de arena")
DESC = ("Two glass bulbs neck to neck with a pierced plate between them, held in a frame of two boards and turned posts. The hole is worked out from the minutes, the size of the grains and the size of the bulbs, and the sand is drawn at any moment of its fall.",
        "Dos ampollas de vidrio cuello con cuello y entre ellas una placa perforada, dentro de un armazón de dos tablas y postes torneados. La cantidad de arena sale de los minutos, el orificio y el tamaño del grano, y la arena se dibuja en cualquier momento de su caída.")
BENEFIT = ("Tells how much sand to weigh out for the minutes you want, and shows it above and below at any moment.",
           "Dice cuánta arena hace falta para los minutos que quieras, y la muestra arriba y abajo en cualquier momento.")
TAGS = ["sand-glass", "hourglass", "sand-timer", "granular-flow", "ship", "ancient", "clock"]
MODES = """
bulb | Bulb | Ampolla | #bcdcec | Two alike, open at the neck | Dos iguales, abiertas en el cuello
neck_plate | Neck plate | Placa del cuello | #c9a14a | Pierced; the sand falls through it | Perforada; por ella cae la arena
neck_ring | Neck ring | Anillo del cuello | #a8653d | Two halves that clamp the necks | Dos mitades que aprietan los cuellos
end_board | End board | Tabla | #7a4a2b | Two alike, with a seat for the bulb and holes for the posts | Dos iguales, con asiento para la ampolla y orificios para los postes
post | Post | Poste | #8c5836 | Turned, with a pin at each end | Torneado, con un perno en cada extremo
sand_above | Sand above | Arena de arriba | #d9b36a | What is left | La que falta por caer
sand_below | Sand below | Arena de abajo | #d9b36a | What has fallen | La que ya cayó
"""
PARAMS = """
#time | Time | Tiempo
minutes | 3 | 0.5..60/0.5 | Minutes | Minutos | For all the sand to fall | Para que caiga toda la arena
hole | 1.7 | 0.8..8/0.1 | Hole | Orificio | Diameter | Diámetro
grain | 0.35 | 0.1..1.2/0.05 | Grain | Grano | Diameter | Diámetro
passed | 0.4 | 0.05..0.95/0.05 | Fallen | Caída | Share of the sand already below | Parte de la arena que ya está abajo
#glass | Glass | Vidrio
bulb_dia | 44 | 20..200/1 | Bulbs | Ampollas | Inner diameter | Diámetro interior
glass | 1.6 | 0.8..6/0.1 | Glass | Vidrio | Thickness | Espesor
#frame | Frame | Armazón
posts | 4# | 3..6/1 | Posts | Postes | Number | Número
post_dia | 9 | 4..30/0.5 | Post | Poste | Diameter | Diámetro
board | 9 | 4..30/0.5 | Boards | Tablas | Thickness | Espesor
play | 0.2 | 0.05..0.8/0.05 | Play | Juego | Of the pins and the plate | De los pernos y la placa
"""
RULES = """
hole >= 4 * grain ;; The grains would jam in this hole ;; Los granos se atorarían en este orificio
hole >= 2.4 * grain + 0.3 ;; The grains would jam in this hole ;; Los granos se atorarían en este orificio
1722 * minutes * (hole - 1.4 * grain) * (hole - 1.4 * grain) * (hole - 1.4 * grain + 1) <= 0.28 * bulb_dia * bulb_dia * bulb_dia ;; That much sand does not fit: make the hole smaller or the bulbs larger ;; Tanta arena no cabe: haz más chico el orificio o más grandes las ampollas
1722 * minutes * (hole - 1.4 * grain) * (hole - 1.4 * grain) * (hole - 1.4 * grain + 1) >= 0.02 * bulb_dia * bulb_dia * bulb_dia ;; There is hardly any sand: make the bulbs smaller or the hole larger ;; Casi no hay arena: haz más chicas las ampollas o más grande el orificio
hole <= 0.12 * bulb_dia ;; The hole is too large for these necks ;; El orificio es muy grande para estos cuellos
glass <= 0.08 * bulb_dia ;; The glass is too thick for bulbs this small ;; El vidrio es muy grueso para ampollas tan chicas
post_dia <= 0.35 * bulb_dia ;; The posts are too thick ;; Los postes son muy gruesos
board >= 0.5 * post_dia ;; The boards are too thin for these posts ;; Las tablas son muy delgadas para estos postes
"""
PRESETS = """
half_hour | bulb | Ship's half hour | Media hora de barco | minutes=30, hole=2.3, grain=0.5, bulb_dia=110, glass=3, post_dia=16, board=16
"""
IFACES = """
neck | Neck | Cuello | flange | bulb_dia, glass, play | -
posts | Post holes | Orificios de los postes | bolt_pattern | posts, post_dia, bulb_dia, board | -
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +y up and +z toward the viewer, the neck plate at the origin. The upper bulb, the upper board and one post are drawn; the lower ones are the same turned upside down",
         "milímetros, +y hacia arriba y +z hacia quien mira, la placa del cuello en el origen. Se dibujan la ampolla y la tabla de arriba y un poste; las de abajo son las mismas de cabeza")
FIT = ("""
**The time.** Sand does not run like water: its flow through a hole hardly depends on how much lies above, which is why the glass keeps an even pace. It goes with the hole's diameter, less 1.4 grains, to the power of two and a half. From that and the minutes comes the volume of sand; weigh out a little more, time it, and take some away.

**The sand** has to be round, dry and sifted to one size. The hole must be at least four grains wide, or the grains wedge across it.

**Putting it together.** Fill one bulb, lay the neck plate on it, set the other bulb on top, and close the two halves of the ring round both flanges with thread, wax or glue. The bulbs' flat ends sit in the boards on a scrap of felt, and the posts' pins hold the boards apart.

**A half-hour glass** counted the watches on ships: eight turnings to a watch, one stroke of the bell more each time.
""", """
**El tiempo.** La arena no corre como el agua: su paso por un orificio casi no depende de cuánta hay encima, y por eso el reloj lleva un ritmo parejo. Va con el diámetro del orificio, menos 1.4 granos, elevado a dos y medio. De ahí y de los minutos sale el volumen de arena; pesa un poco de más, mídelo y quita.

**La arena** debe ser redonda, seca y cernida a un solo tamaño. El orificio debe medir al menos cuatro granos, o los granos se acuñan en él.

**Armado.** Llena una ampolla, pon encima la placa del cuello, coloca la otra ampolla y cierra las dos mitades del anillo sobre ambos bordes con hilo, cera o pegamento. Los extremos planos de las ampollas se asientan en las tablas sobre un trozo de fieltro, y los pernos de los postes mantienen las tablas separadas.

**Un reloj de media hora** contaba las guardias en los barcos: ocho vueltas por guardia, con un toque de campana más cada vez.
""")
CODE = '''
# Everything is built standing, with z up and the front toward -y, and turned at the end.
B = bulb_dia
R = B / 2.0
NECK = 0.12 * B                               # inner radius of the neck
SHEET = 0.8                                   # half the neck plate's thickness
FLANGE = NECK + 3.2 * glass                   # radius of the bulb's flange
RIM = 1.2 * glass                             # its thickness
START = SHEET + max(0.07 * B, 2.6 * glass + 2.0 * play)     # above here the bulb widens, clear of the ring
WIDEST = SHEET + 0.55 * B
CLOSE = SHEET + 0.86 * B
END = SHEET + B                               # inner face of the flat end
FACE = END + glass                            # outer face, on the board
FLOW = 0.58 * math.sqrt(9810.0) * (hole - 1.4 * grain) ** 2.5     # mm3 of sand in a second
SAND = FLOW * 60.0 * minutes                  # and in all
HEAP = 0.6                                    # slope at which sand comes to rest
CIRCLE = R + glass + 0.75 * post_dia          # where the posts stand


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def inner(z):
    """Inner radius of a bulb at a height over the neck plate."""
    if z <= START:
        return NECK
    if z <= WIDEST:
        return NECK + (R - NECK) * math.sin(math.radians(90.0 * (z - START) / (WIDEST - START)))
    if z <= CLOSE:
        return R - 0.03 * B * ((z - WIDEST) / (CLOSE - WIDEST)) ** 2
    u = min(1.0, (z - CLOSE) / (END - CLOSE))
    return 0.47 * B - 0.14 * B * (1.0 - math.sqrt(max(0.0, 1.0 - u * u)))


LEVELS = [SHEET, START] + [START + (WIDEST - START) * k / 12.0 for k in range(1, 13)] + [WIDEST + (CLOSE - WIDEST) * k / 6.0 for k in range(1, 7)] + [CLOSE + (END - CLOSE) * math.sin(math.radians(15.0 * k)) for k in range(1, 7)]


def volume(outline):
    """Of a solid of revolution, from its outline [(r, z)]."""
    total = 0.0
    for (r0, z0), (r1, z1) in zip(outline, outline[1:] + outline[:1]):
        total += (z1 - z0) * (r0 * r0 + r0 * r1 + r1 * r1)
    return abs(total) * math.pi / 3.0


def lying(height, below):
    """Outline of the sand whose surface meets the axis at `height` over its lowest point.

    Below, the sand lies on the flat end in a heap; above, it fills the neck and its surface dips.
    A height under 0 leaves a ring of sand round the hole."""
    slope = HEAP if below else -HEAP
    line = [(inner(END - z) if below else inner(z), z) for z in ([0.0] + [END - z for z in reversed(LEVELS[:-1])] if below else LEVELS)]
    low = line[0][1]
    top = low + height
    out = [(0.0, low)] if height > 0.0 else [(height / slope, low)]
    if top - slope * line[0][0] <= low:                   # a heap that does not reach the wall
        return out + [(height / slope, low), (0.4, top - 0.4 * slope), (0.0, top - 0.4 * slope)]
    for (r0, z0), (r1, z1) in zip(line, line[1:]):
        out.append((r0, z0))
        a, b = top - slope * r0 - z0, top - slope * r1 - z1
        if b <= 0.0:
            t = a / (a - b)
            if 0.001 < t < 0.999:
                out.append((r0 + t * (r1 - r0), z0 + t * (z1 - z0)))
            break
    return out + [(0.4, top - 0.4 * slope), (0.0, top - 0.4 * slope)] if height > 0.0 else out


def pile(amount, below):
    low, high = 0.05 if below else -0.95 * HEAP * NECK, END
    for _ in range(40):
        middle = (low + high) / 2.0
        if volume(lying(middle, below)) < amount:
            low = middle
        else:
            high = middle
    return lying(low, below)


def bulb():
    """The upper one."""
    g = glass
    inside = [(inner(z), z) for z in LEVELS]
    outside = [(NECK + g, SHEET + RIM), (NECK + g, START)]
    for z in LEVELS[2:-6]:
        outside.append((inner(z) + g, z))
    out = 0.47 * B + g
    outside += [(out - (0.14 * B) * (1.0 - math.cos(math.radians(15.0 * k))), CLOSE + (FACE - CLOSE) * math.sin(math.radians(15.0 * k))) for k in range(1, 7)]
    return stand(turned([(NECK, SHEET), (FLANGE, SHEET), (FLANGE, SHEET + RIM)] + outside + [(0.0, FACE), (0.0, END)] + inside[::-1][:-1]))


def neck_plate():
    """Countersunk from both sides, so that no grain rests on it."""
    a = hole / 2.0
    return stand(turned([(a, -0.15), (a + 1.6 * (SHEET - 0.15), -SHEET), (FLANGE, -SHEET), (FLANGE, SHEET), (a + 1.6 * (SHEET - 0.15), SHEET), (a, 0.15)]))


def neck_ring():
    """The half that is in front."""
    r, h, w = FLANGE + play, SHEET + RIM + play, 1.2 * glass
    out = r + 1.6 * glass
    body = turned([(r, -h), (NECK + glass + play, -h), (NECK + glass + play, -h - w), (out - 0.5 * w, -h - w), (out, -h), (out, h), (out - 0.5 * w, h + w), (NECK + glass + play, h + w), (NECK + glass + play, h), (r, h)])
    return stand(body.cut(cq.Workplane("XY").box(4.0 * B, 4.0 * B, 4.0 * B, centered=(True, False, True)).translate((0, -play / 2.0, 0))))


SEAT = 0.35 * board                           # how deep a bulb sits in its board


def end_board():
    """The upper one."""
    low, r = FACE - SEAT, CIRCLE + 0.9 * post_dia
    body = turned([(0.0, low), (r - 0.12 * board, low), (r, low + 0.2 * board), (r, low + 0.62 * board), (r - 0.3 * board, low + board), (0.0, low + board)])
    body = body.cut(disc(2.0 * (0.47 * B + glass + 2.0 * play), SEAT + 1.0, FACE - SEAT - 1.0))
    for k in range(posts):
        x, y = polar(CIRCLE, 90.0 + 180.0 / posts + 360.0 * k / posts)
        body = body.cut(disc(0.5 * post_dia + play, 0.6 * board + 1.0, low - 1.0, x, y))
    return stand(body)


def post():
    """The first one, counted from the back."""
    a, h, pin = post_dia / 2.0, FACE - SEAT, 0.55 * board
    half = [(a, h), (a, h - 0.6 * a), (0.7 * a, h - 1.0 * a), (0.7 * a, h - 1.4 * a), (a, h - 1.9 * a), (0.75 * a, h - 2.8 * a), (0.6 * a, 0.45 * h), (0.75 * a, 0.12 * h), (a, 0.05 * h)]
    shape = [(0.0, h + pin), (0.25 * post_dia, h + pin), (0.25 * post_dia, h)] + half
    x, y = polar(CIRCLE, 90.0 + 180.0 / posts)
    return stand(turned(shape + [(r, -z) for r, z in reversed(shape)]).translate((x, y, 0)))


def sand_above():
    return stand(turned(pile((1.0 - passed) * SAND, False)))


def sand_below():
    """Its lowest point lies on the lower bulb's end."""
    return stand(turned([(r, z - END) for r, z in pile(passed * SAND, True)]))
'''
