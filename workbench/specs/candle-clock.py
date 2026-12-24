NAME = ("Candle and incense clock", "Reloj de vela y de incienso")
DESC = ("Two clocks that burn. A candle ringed at every hour, with small weights pinned into the wax that drop and ring in the dish as their hour melts away. And a tray whose winding groove is filled with powdered incense, a trail that smoulders from hour peg to hour peg.",
        "Dos relojes que arden. Una vela con un anillo en cada hora y pesas pequeñas clavadas en la cera, que caen y suenan en el plato cuando se derrite su hora. Y una bandeja con un surco en vueltas que se llena de incienso en polvo, un rastro que arde de clavija en clavija.")
BENEFIT = ("Sets the rings and the pegs from one test burn of your own candle and your own incense.",
           "Coloca los anillos y las clavijas a partir de una sola prueba con tu propia vela y tu propio incienso.")
TAGS = ["candle-clock", "incense-clock", "fire-clock", "incense-seal", "maze", "ancient", "clock"]
MODES = """
candle | Candle | Vela | #efe3c4 | Ringed at every hour; its wick stands on top | Con un anillo por hora; la mecha sale arriba
holder | Holder | Candelero | #c9a14a | A dish that rings, with a socket and a loop | Un plato que suena, con cubo y argolla
hour_weight | Hour weight | Pesa de hora | #8d97a3 | Its pin goes into the wax at a ring | Su clavo entra en la cera en un anillo
incense_tray | Incense tray | Bandeja de incienso | #8d4f34 | One groove from end to end | Un solo surco de principio a fin
incense_lid | Pierced lid | Tapa calada | #a8653d | Lets the smoke out and the air in | Deja salir el humo y entrar el aire
hour_peg | Hour peg | Clavija de hora | #d1a24a | Stands beside the groove at every hour | Va junto al surco en cada hora
"""
PARAMS = """
#candle | Candle | Vela
candle_dia | 22 | 8..80/0.5 | Candle | Vela | Diameter | Diámetro
burn | 22 | 6..60/0.5 | Burns | Arde | Height lost in an hour | Altura que pierde en una hora
hours | 6# | 2..12/1 | Hours | Horas | Of a new candle | De una vela nueva
burnt | 0 | 0..11/0.5 | Already burnt | Ya ardió | In hours | En horas
ball_dia | 8 | 4..24/0.5 | Weights | Pesas | Diameter | Diámetro
dish_dia | 110 | 50..300/1 | Dish | Plato | Diameter | Diámetro
#incense | Incense | Incienso
tray | 130 | 60..300/1 | Tray | Bandeja | Side of the square | Lado del cuadrado
groove | 6 | 3..16/0.5 | Groove | Surco | Width | Ancho
trail | 120 | 30..400/5 | Trail | Rastro | Length burnt in an hour | Largo que arde en una hora
#make | Making | Fabricación
wall | 3 | 1.5..8/0.1 | Walls | Paredes | Thickness | Espesor
play | 0.3 | 0.1..0.8/0.05 | Play | Juego | Of lid, pegs and candle | De tapa, clavijas y vela
"""
RULES = """
burnt <= hours - 0.5 ;; The candle has burnt out ;; La vela ya se acabó
dish_dia >= candle_dia + 5 * ball_dia ;; The weights would miss the dish ;; Las pesas caerían fuera del plato
ball_dia <= 0.6 * burn ;; The weights of two hours would touch ;; Las pesas de dos horas se tocarían
wall <= 0.2 * candle_dia ;; The walls are too thick ;; Las paredes son muy gruesas
wall <= 0.06 * tray ;; The walls are too thick for this tray ;; Las paredes son muy gruesas para esta bandeja
wall <= groove ;; The walls between the turns are thicker than the groove ;; Las paredes entre vueltas son más gruesas que el surco
tray >= 5 * (groove + wall) + 4 * wall ;; The tray holds too few turns ;; La bandeja tiene muy pocas vueltas
trail <= 3 * tray ;; One hour would fill the whole tray ;; Una hora llenaría toda la bandeja
wall >= 5 * play ;; The pegs would be loose ;; Las clavijas quedarían flojas
"""
PRESETS = """
night | candle | Twelve hours | Doce horas | hours=12, burn=24, candle_dia=30, dish_dia=150, tray=200, groove=7, trail=160
"""
IFACES = """
socket | Socket | Cubo | socket | candle_dia, play | -
pegs | Peg holes | Orificios de las clavijas | pocket | wall, groove, trail | -
"""
PARTS = "clock_teeth clock_wheels clock_cases"
FRAME = ("millimetres, +y up and +z toward the viewer. The candle clock stands on y = 0 with its axis at the origin; the hour weight is pinned at the first ring. The tray has its own origin in the middle of its underside, with the lid on top and the peg in the first hour's hole",
         "milímetros, +y hacia arriba y +z hacia quien mira. El reloj de vela se para en y = 0 con su eje en el origen; la pesa está clavada en el primer anillo. La bandeja tiene su propio origen en el centro de su cara inferior, con la tapa puesta y la clavija en el orificio de la primera hora")
FIT = ("""
**Fire.** Printed parts here are models and moulds. Make the holder and the tray of metal or fired clay, the candle of wax, and never leave either clock alone while it burns.

**The candle.** Burn one of your own for an hour away from draughts, measure what it lost and write it as `burn`. The rings then mark the hours. Warm a weight's pin and push it in at a ring: when the flame reaches it the wax lets go, and the weight rings in the dish.

**The incense.** Press the powder into the groove so that it makes one unbroken line, and light the end at the corner. Measure an hour of your own mixture and write it as `trail`; the pegs then stand where each hour ends. A trail of different scents tells the hour to the nose.

**The time they keep** depends on the wick, the wax, the powder and the air: they are for the length of a task or a night, not for the minute.
""", """
**Fuego.** Las piezas impresas son modelos y moldes. Haz el candelero y la bandeja de metal o de barro cocido, la vela de cera, y nunca dejes solo ninguno de los dos relojes mientras arde.

**La vela.** Quema una de las tuyas durante una hora, lejos de corrientes de aire, mide lo que perdió y escríbelo en `burn`. Los anillos marcan entonces las horas. Calienta el clavo de una pesa y mételo en un anillo: cuando llega la llama la cera suelta, y la pesa suena en el plato.

**El incienso.** Aprieta el polvo en el surco para que forme una línea sin cortes y enciende la punta de la esquina. Mide una hora de tu propia mezcla y escríbela en `trail`; las clavijas quedan donde termina cada hora. Un rastro de aromas distintos dice la hora con el olfato.

**El tiempo que dan** depende de la mecha, la cera, el polvo y el aire: sirven para el largo de una tarea o de una noche, no para el minuto.
""")
CODE = '''
# Everything is built standing, with z up and the front toward -y, and turned at the end.
C = candle_dia / 2.0
DEEP = 0.9 * candle_dia                       # of the holder's socket
SEAT = 1.5 * wall                             # the candle's foot stands at this height
LEFT = hours - burnt                          # hours of candle still standing
TIP = SEAT + DEEP + wall + LEFT * burn        # its top

HALF = tray / 2.0
EDGE = 1.5 * wall                             # the tray's outer wall
ROOM = tray - 2.0 * EDGE                      # inside it
TURNS = int((ROOM + wall) / (groove + wall))  # straight runs of the groove
PITCH = (ROOM - groove) / (TURNS - 1.0)       # from one run to the next
RUN = ROOM - groove                           # length of a run between the bends' axes
TRAIL = TURNS * RUN + (TURNS - 1) * PITCH     # length of the whole groove
FULL = int(TRAIL / trail)                     # whole hours in it
LOW = 1.6 * wall                              # floor of the groove
HIGH = LOW + 1.1 * groove                     # upper face of the tray
PEG = 0.5 * (PITCH - groove)                  # diameter of a peg's foot


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def candle():
    foot = SEAT + play
    body = disc(candle_dia, TIP - foot, foot)
    cut = 0.03 * candle_dia
    for k in range(1, int(LEFT - 0.25) + 1):
        body = body.cut(tube(candle_dia + 2.0, candle_dia - 2.0 * cut, 2.0 * cut, SEAT + DEEP + wall + k * burn - cut))
    return stand(body.union(disc(0.1 * candle_dia, 0.5 * candle_dia, TIP - 0.1 * candle_dia)))


def holder():
    r, c = dish_dia / 2.0, C + play
    lip = 1.6 * ball_dia + wall
    body = turned([(0.0, 0.0), (0.72 * r, 0.0), (0.8 * r, 0.12 * lip), (r - 0.4 * wall, lip), (r, lip + 0.5 * wall), (r - wall, lip + wall), (r - 1.4 * wall, lip), (0.8 * r - 0.9 * wall, 0.12 * lip + wall), (0.72 * r - 0.5 * wall, wall), (c + wall, wall), (c + wall, SEAT + DEEP), (c, SEAT + DEEP), (c, SEAT), (0.0, SEAT)])
    ring = min(0.75 * candle_dia, 1.2 * lip)
    loop = cq.Workplane("XZ").circle(ring / 2.0 + wall).circle(ring / 2.0).extrude(1.6 * wall).translate((r + ring / 2.0 + 0.4 * wall, 0.8 * wall, lip + 0.3 * wall))
    return stand(body.union(loop.cut(turned([(0.0, -4.0 * r), (0.0, 4.0 * r), (r - 0.8 * wall, 4.0 * r), (r - 0.8 * wall, lip), (0.8 * r - 0.4 * wall, 0.12 * lip + 0.5 * wall), (0.8 * r - 0.4 * wall, -4.0 * r)]))))


def hour_weight():
    """Pinned at the front, at the highest ring."""
    z = SEAT + DEEP + wall + int(LEFT - 0.25) * burn
    b, pin = ball_dia / 2.0, 0.16 * ball_dia
    a = math.degrees(math.asin(0.3))
    ball = [(b * math.cos(math.radians(t)), b * math.sin(math.radians(t))) for t in [-90.0 + a + (180.0 - 2.0 * a) * k / 14.0 for k in range(15)]]
    body = turned([(0.0, ball[0][1])] + ball + [(pin, ball[-1][1]), (pin, b + 0.25 * C), (0.35 * pin, b + 0.45 * C), (0.0, b + 0.45 * C)])      # the pin points up here
    return stand(body.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, -C - b - 0.1, z)))


def along(way):
    """The point of the groove at a distance from its start, and which side of it is free for a peg."""
    lap = RUN + PITCH
    k = min(int(way / lap), TURNS - 1)
    rest = way - k * lap
    right = 1.0 if k % 2 == 0 else -1.0
    y = -RUN / 2.0 + k * PITCH
    if rest <= RUN:
        return (right * (rest - RUN / 2.0), y)
    return (right * RUN / 2.0, y + rest - RUN)


def pegs():
    """Holes in the walls between two runs, or at the outer wall after the last."""
    out = []
    for k in range(1, FULL + 1):
        x, y = along(k * trail)
        row = min(TURNS - 2, int((y + RUN / 2.0) / PITCH + 0.001))
        x = max(-RUN / 2.0 + 0.5 * groove + PEG, min(RUN / 2.0 - 0.5 * groove - PEG, x))
        out.append((x, -RUN / 2.0 + (row + 0.5) * PITCH))
    return out


def incense_tray():
    body = slab((-HALF, HALF), (-HALF, HALF), (0.0, HIGH))
    a = RUN / 2.0 + groove / 2.0
    cut = None
    for k in range(TURNS):
        y = -RUN / 2.0 + k * PITCH
        run = slab((-a, a), (y - groove / 2.0, y + groove / 2.0), (LOW, HIGH + 1.0))
        cut = run if cut is None else cut.union(run)
        if k < TURNS - 1:
            x = RUN / 2.0 if k % 2 == 0 else -RUN / 2.0
            cut = cut.union(slab((x - groove / 2.0, x + groove / 2.0), (y - 0.1, y + PITCH + 0.1), (LOW, HIGH + 1.0)))
    body = body.cut(cut)
    for x, y in pegs():
        body = body.cut(disc(PEG + play, HIGH - LOW + 1.0, LOW, x, y))
    out = HALF + wall + play                            # a step for the lid
    body = body.union(slab((-out, out), (-out, out), (0.0, 1.2 * wall)))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            body = body.union(disc(4.0 * wall, 1.5 * wall + 0.2, -1.5 * wall, sx * (HALF - 2.0 * wall), sy * (HALF - 2.0 * wall)))
    return stand(body)


TALL = 2.2 * groove + 2.0 * wall              # room for the pegs under the lid


def incense_lid():
    out, inner, low = HALF + wall + play, HALF + play, 1.2 * wall + 0.1
    body = slab((-out, out), (-out, out), (low, HIGH + TALL + wall)).cut(slab((-inner, inner), (-inner, inner), (low - 1.0, HIGH + TALL)))
    cut = None
    for ring, count in ((0.3, 8), (0.62, 16)):          # slots like petals
        for k in range(count):
            piece = capsule((ring * HALF, 0.0), ((ring + 0.2) * HALF, 0.0), 0.075 * HALF, wall + 2.0, HIGH + TALL - 1.0).rotate((0, 0, 0), (0, 0, 1), 360.0 * k / count)
            cut = piece if cut is None else cut.add(piece)
    return stand(body.cut(cut).union(turned([(0.0, HIGH + TALL + 0.5 * wall), (0.1 * HALF, HIGH + TALL + 0.5 * wall), (0.07 * HALF, HIGH + TALL + 2.0 * wall), (0.13 * HALF, HIGH + TALL + 3.5 * wall), (0.1 * HALF, HIGH + TALL + 5.0 * wall), (0.0, HIGH + TALL + 5.0 * wall)])))


def hour_peg():
    x, y = pegs()[0]
    foot = PEG
    body = disc(foot, HIGH - LOW, LOW + 0.1, x, y).union(turned([(0.0, HIGH + 0.1), (0.75 * foot, HIGH + 0.1), (0.75 * foot, HIGH + 0.1 + 0.3 * foot), (0.35 * foot, HIGH + 0.7 * foot), (0.35 * foot, HIGH + 1.2 * groove), (0.6 * foot, HIGH + 1.5 * groove), (0.35 * foot, HIGH + 1.9 * groove), (0.0, HIGH + 1.9 * groove)]).translate((x, y, 0)))
    return stand(body)
'''
