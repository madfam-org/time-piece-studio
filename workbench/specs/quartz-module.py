NAME = ("Quartz Watch Electronics", "Electrónica de un reloj de cuarzo")
DESC = ("What sits between the battery and the motor or the screen. A board with a bed for the crystal, the chip that halves the crystal's 32,768 beats fifteen times until one is left each second, and the parts that let a watch charge itself or set itself: a dial made of solar cells, a cell that stores the charge, a rod that hears the long-wave time signal, a square antenna that hears the satellites, and the small computer of a connected watch.",
        "Lo que está entre la pila y el motor o la pantalla. Una placa con una cama para el cristal, el chip que parte a la mitad quince veces los 32,768 latidos del cristal hasta que queda uno por segundo, y las piezas con las que un reloj se carga o se ajusta solo: una carátula de celdas solares, una celda que guarda la carga, una barra que oye la señal horaria de onda larga, una antena cuadrada que oye a los satélites, y la pequeña computadora de un reloj conectado.")
BENEFIT = ("One set of parts covers the plain quartz watch and the solar, radio, satellite and connected ones, so the difference between them can be seen.",
           "Un solo juego de piezas cubre el reloj de cuarzo sencillo y los solares, de radio, de satélite y conectados, y así se ve en qué se diferencian.")
TAGS = ["quartz", "circuit", "radio-controlled", "solar-watch", "gps", "smartwatch", "watch"]
MODES = """
circuit_board | Board | Placa | #2f6b4f | With a bed for the crystal, a place for the chip and tracks between them | Con una cama para el cristal, un lugar para el chip y pistas entre ellos
clock_chip | Chip | Chip | #2b2e35 | It counts the crystal down to one beat a second and drives the motor or the screen | Cuenta el cristal hasta un latido por segundo y mueve el motor o la pantalla
radio_antenna | Radio rod | Barra de radio | #8a5a34 | A ferrite rod with its winding, for the time signal | Una barra de ferrita con su bobinado, para la señal horaria
sky_antenna | Satellite antenna | Antena de satélite | #d9d2c0 | A ceramic tile with a metal square on top | Una loseta cerámica con un cuadro de metal encima
solar_dial | Solar dial | Carátula solar | #27324a | Cells side by side under a see-through dial | Celdas una junto a otra debajo de una carátula traslúcida
storage_cell | Storage cell | Celda de carga | #aab4bd | It keeps the charge for months in the dark | Guarda la carga por meses en la oscuridad
watch_computer | Small computer | Computadora pequeña | #6f7f92 | The module of a connected watch, with its shield, its aerial and the light that reads the pulse | El módulo de un reloj conectado, con su blindaje, su antena y la luz que lee el pulso
"""
PARAMS = """
#board | Board | Placa
board_dia | 70 | 36..180/1 | Board | Placa | Its diameter | Su diámetro
board | 1.6 | 0.8..4/0.1 | Thickness | Espesor | Of the board | De la placa
chip_side | 14 | 6..40/0.5 | Chip | Chip | Side of its body | Lado de su cuerpo
leads | 16# | 8..32/4 | Leads | Patas | Half on each side | La mitad de cada lado
can_dia | 8 | 3..24/0.5 | Crystal can | Cápsula del cristal | Its bed lies along the edge of the board | Su cama va a lo largo del borde de la placa
#antennas | Antennas | Antenas
rod_dia | 7 | 3..20/0.5 | Ferrite rod | Barra de ferrita | Diameter | Diámetro
rod_long | 46 | 20..160/1 | Rod length | Largo de la barra | From end to end | De punta a punta
patch_side | 22 | 10..60/0.5 | Satellite antenna | Antena de satélite | Side of the tile | Lado de la loseta
#power | Power | Energía
solar_dia | 96 | 40..240/1 | Solar dial | Carátula solar | Its diameter | Su diámetro
cells | 6# | 1..12/1 | Solar cells | Celdas solares | In series, so that their small voltages add up | En serie, para que se sumen sus voltajes pequeños
cell_dia | 24 | 10..70/0.5 | Storage cell | Celda de carga | Its diameter | Su diámetro
"""
RULES = """
board_dia >= 2.3 * chip_side + 2.6 * can_dia ;; The chip and the crystal do not fit on this board ;; El chip y el cristal no caben en esta placa
rod_long >= 4 * rod_dia ;; The rod is too short for its winding ;; La barra es muy corta para su bobinado
solar_dia >= 40 ;; The dial is too small for its cells ;; La carátula es muy chica para sus celdas
chip_side / leads >= 0.5 ;; The leads are too close together: use fewer, or a larger chip ;; Las patas quedan muy juntas: usa menos, o un chip mayor
"""
PRESETS = """
solar-radio | radio_antenna | Solar and radio | Solar y de radio | rod_long=60, rod_dia=8, cells=4
"""
IFACES = """
crystal_bed | Crystal bed | Cama del cristal | pocket | can_dia, board | tuning-fork
chip_leads | Chip leads | Patas del chip | grid | chip_side, leads
dial_hole | Hole for the hands | Orificio para las manecillas | socket | solar_dia | watch-dial, watch-hands
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, every part flat on z = 0 and centred, with its face up. The board's flat edge looks toward −y, and the crystal's bed lies along it.",
         "milímetros, cada pieza acostada en z = 0 y centrada, con la cara hacia arriba. El borde recto de la placa mira hacia −y, y la cama del cristal va a lo largo de él.")
FIT = ("""
**The plain quartz watch.** Board, chip and crystal, a button battery, and a stepping motor or a segment display. The crystal and its can come from the tuning fork family, the motor from the stepping motor family.

**Counting down.** The crystal rings 32,768 times a second. That is two multiplied by itself fifteen times, so fifteen halvings, one after another, leave exactly one beat a second.

**Solar.** Light through the dial charges the storage cell, which takes the place of the battery. **Radio.** The rod lies near the edge, away from the metal case, and listens at night, when long waves travel far. **Satellite.** The tile lies under the dial with a clear view of the sky; from four satellites a watch learns the hour and also where it is. **By phone.** The small computer asks the phone what time it is.

**Rotor that makes electricity.** Turn the magnet of the stepping motor with a rotor and a gear train, and its coil gives current instead of taking it: the same three parts, read backwards.
""", """
**El reloj de cuarzo sencillo.** Placa, chip y cristal, una pila de botón, y un motor paso a paso o una pantalla de segmentos. El cristal y su cápsula vienen de la familia del diapasón, y el motor de la familia del motor paso a paso.

**La cuenta.** El cristal suena 32,768 veces por segundo. Eso es dos multiplicado por sí mismo quince veces, así que quince mitades, una tras otra, dejan exactamente un latido por segundo.

**Solar.** La luz que pasa por la carátula carga la celda, que toma el lugar de la pila. **De radio.** La barra va cerca del borde, lejos de la caja de metal, y escucha de noche, cuando las ondas largas llegan lejos. **De satélite.** La loseta va debajo de la carátula con el cielo a la vista; con cuatro satélites un reloj sabe la hora y también dónde está. **Por teléfono.** La computadora pequeña le pregunta la hora al teléfono.

**Rotor que hace electricidad.** Haz girar el imán del motor paso a paso con un rotor y un rodaje, y su bobina da corriente en lugar de tomarla: las mismas tres piezas, leídas al revés.
""")
CODE = '''
CAN_LONG = min(2.6 * can_dia, 0.55 * board_dia)        # the bed of the crystal
EDGE = -0.4 * board_dia                                # the flat side of the board
CAN_Y = EDGE + 0.7 * can_dia
CHIP_Y = 0.12 * board_dia
HALF_LEADS = leads // 2
LEAD_STEP = 0.86 * chip_side / HALF_LEADS
LEAD = 0.5 * LEAD_STEP
CHIP_WIDE = 0.62 * chip_side                           # the body, across its rows of leads
REACH = 0.22 * chip_side                               # how far the leads stand out


def slab(x, y, wide, long, high, z=0.0):
    return cq.Workplane("XY").box(wide, long, high, centered=(True, True, False)).translate((x, y, z))


def circuit_board():
    body = disc(board_dia, board).cut(slab(0.0, EDGE - board_dia, 2.0 * board_dia, 2.0 * board_dia, 3.0 * board, -board))
    body = body.cut(slab(0.0, CAN_Y, CAN_LONG, 1.06 * can_dia, 3.0 * board, -board))
    raised = 0.25 * board
    for k in range(HALF_LEADS):                        # pads for the chip
        x = LEAD_STEP * (k - (HALF_LEADS - 1) / 2.0)
        for s in (-1.0, 1.0):
            body = body.union(slab(x, CHIP_Y + s * (CHIP_WIDE / 2.0 + 0.8 * REACH), 0.9 * LEAD, 0.7 * REACH, raised + 0.2, board - 0.2))
    low = CAN_Y + 0.75 * can_dia                       # two tracks from the crystal to the chip
    for s in (-1.0, 1.0):
        x = s * LEAD_STEP / 2.0
        top = CHIP_Y - CHIP_WIDE / 2.0 - 0.8 * REACH
        body = body.union(slab(x, (low + top) / 2.0, 0.6 * LEAD, top - low, raised + 0.2, board - 0.2))
        body = body.union(slab(s * (LEAD_STEP + CAN_LONG) / 4.0 + s * 0.15 * LEAD, low, abs(CAN_LONG - LEAD_STEP) / 2.0 + 0.9 * LEAD, 0.9 * LEAD, raised + 0.2, board - 0.2))
    for a in (30.0, 150.0, 90.0):
        body = body.cut(disc(0.05 * board_dia, 3.0 * board, -board, 0.43 * board_dia * math.cos(math.radians(a)), 0.43 * board_dia * math.sin(math.radians(a))))
    return body


def clock_chip():
    high = 0.16 * chip_side
    foot = 0.12 * high + 0.05
    thick = 0.16 * high + 0.1
    body = slab(0.0, 0.0, chip_side, CHIP_WIDE, high, foot).edges("|Z").chamfer(0.03 * chip_side)
    body = body.cut(disc(0.09 * chip_side, high, foot + 0.9 * high, -0.38 * chip_side, -0.3 * CHIP_WIDE))
    y, mid = CHIP_WIDE / 2.0, foot + 0.5 * high
    side = [(y - 0.5, mid), (y - 0.5, mid - thick), (y + 0.35 * REACH, mid - thick), (y + 0.55 * REACH, 0.0), (y + REACH, 0.0), (y + REACH, thick), (y + 0.55 * REACH + 0.8 * thick, thick), (y + 0.35 * REACH + 0.8 * thick, mid)]
    for k in range(HALF_LEADS):
        x = LEAD_STEP * (k - (HALF_LEADS - 1) / 2.0)
        lead = cq.Workplane("YZ").polyline(side).close().extrude(LEAD).translate((x - LEAD / 2.0, 0, 0))
        body = body.union(lead).union(lead.mirror("XZ"))
    return body


def radio_antenna():
    r, half = rod_dia / 2.0, rod_long / 2.0
    wound = 0.62 * rod_long
    count = max(6, int(wound / (0.22 * rod_dia)))
    step = wound / count
    outline = [(0.0, -half), (r, -half), (r, -wound / 2.0 - 0.3 * r), (1.6 * r, -wound / 2.0 - 0.3 * r), (1.6 * r, -wound / 2.0)]
    for k in range(count):                             # one layer of wire, drawn as rings
        z = -wound / 2.0 + step * k
        outline += [(1.2 * r, z), (1.36 * r, z + 0.3 * step), (1.36 * r, z + 0.7 * step), (1.2 * r, z + step)]
    outline += [(1.6 * r, wound / 2.0), (1.6 * r, wound / 2.0 + 0.3 * r), (r, wound / 2.0 + 0.3 * r), (r, half), (0.0, half)]
    clean = [p for k, p in enumerate(outline) if k == 0 or p != outline[k - 1]]
    return turned(clean).rotate((0, 0, 0), (0, 1, 0), 90.0).translate((0, 0, 1.6 * r))


def sky_antenna():
    s, high = patch_side, 0.17 * patch_side
    body = slab(0.0, 0.0, s, s, high).edges("|Z").chamfer(0.03 * s)
    p, c = 0.38 * s, 0.09 * s                          # two cut corners make it hear waves that turn
    patch = flat([(-p, -p), (p - c, -p), (p, -p + c), (p, p), (-p + c, p), (-p, p - c)], 0.04 * s + 0.1, high - 0.1)
    pin = disc(0.05 * s, high + 0.2 * s + 0.07 * s, -0.2 * s, 0.12 * s, 0.0)
    return body.union(patch).union(pin)


def solar_dial():
    r, base = solar_dia / 2.0, 0.012 * solar_dia + 0.4
    body = disc(solar_dia, base)
    gap = 0.012 * solar_dia
    if cells == 1:
        body = body.union(disc(solar_dia - 2.0 * gap, 0.5 * base, base - 0.1))
    else:
        for k in range(cells):
            a, half = 360.0 * k / cells + 90.0, 180.0 / cells
            near = 0.09 * solar_dia
            lean = math.degrees(math.asin(gap / 2.0 / near))
            body = body.union(sector(near, r - gap, a - half + lean, a + half - lean, 0.5 * base, base - 0.1))
    return drill(body, 0.09 * solar_dia)


def storage_cell():
    r, high = cell_dia / 2.0, 0.24 * cell_dia
    body = turned([(0.0, 0.0), (r - 0.06 * cell_dia, 0.0), (r, 0.06 * cell_dia), (r, 0.8 * high), (0.86 * r, 0.8 * high), (0.86 * r, high), (0.0, high)])
    thick, wide = max(0.4, 0.02 * cell_dia), 0.22 * cell_dia
    body = body.union(slab(0.75 * r, 0.0, 1.5 * r, wide, thick, high - 0.05)).union(slab(-0.75 * r, 0.0, 1.5 * r, wide, thick, 0.05 - thick))
    return body.translate((0, 0, thick - 0.05))


def watch_computer():
    d, base = 0.8 * board_dia, board
    can = 0.42 * d
    body = disc(d, base).union(slab(0.0, 0.06 * d, can, can, 0.1 * d + 0.1, base - 0.1).edges("|Z").fillet(0.06 * can))
    ring = tube(0.95 * d, 0.9 * d, 0.35 * base + 0.1, base - 0.1)       # the aerial runs along the edge, and stops short of closing
    body = body.union(ring.cut(slab(0.0, 0.5 * d, 0.12 * d, 0.3 * d, 3.0 * base, 0.0)))
    for x in (-0.11 * d, 0.0, 0.11 * d):               # two lights and an eye, on the side of the skin
        body = body.union(disc(0.07 * d, 0.6 * base + 0.1, -0.6 * base, x, -0.3 * d))
    return body.union(slab(0.0, -0.36 * d, 0.3 * d, 0.08 * d, 0.05 * d + 0.1, base - 0.1)).translate((0, 0, 0.6 * base))
'''
NOTIME = False
