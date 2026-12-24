NAME = ("Air-Wound Clock Capsule", "Cápsula de un reloj movido por el aire")
DESC = ("What winds a clock that nobody winds. A sealed capsule with waved walls swells when the room warms or the air thins, and shrinks when it cools or the air grows heavy. A soft spring keeps pushing it back. Each swelling moves a rod a few millimetres, a chain turns that into part of a turn of the mainspring's arbor, and a ratchet keeps it.",
        "Lo que le da cuerda a un reloj al que nadie le da cuerda. Una cápsula sellada de paredes onduladas se hincha cuando el cuarto se calienta o el aire se aligera, y se encoge cuando se enfría o el aire pesa más. Un resorte suave la empuja de regreso. Cada hinchazón mueve una barra unos milímetros, una cadena la convierte en parte de una vuelta del árbol del muelle real, y un trinquete la guarda.")
BENEFIT = ("The same waved capsule is inside every dial barometer, so one part explains two instruments.",
           "La misma cápsula ondulada está dentro de todo barómetro de aguja, así que una sola pieza explica dos instrumentos.")
TAGS = ["aneroid", "bellows", "diaphragm", "barometer", "atmospheric-clock", "winding"]
MODES = """
diaphragm | Half capsule | Media cápsula | #c8b273 | A thin waved shell: two of them, rim to rim, make the capsule | Una concha delgada y ondulada: dos, borde con borde, forman la cápsula
capsule_cup | Cup | Copa | #b98a3a | It holds the capsule and lets the air of the room reach it | Sostiene la cápsula y deja que le llegue el aire del cuarto
push_rod | Push rod | Barra de empuje | #8fa7c4 | The plate that rides on the capsule, with the rod that comes out through the lid | El plato que va sobre la cápsula, con la barra que sale por la tapa
return_spring | Return spring | Resorte de regreso | #5f7698 | It pushes the capsule shut again | Vuelve a cerrar la cápsula
cup_lid | Lid | Tapa | #d8b866 | It holds the spring down and guides the rod | Detiene el resorte y guía la barra
"""
PARAMS = """
#capsule | Capsule | Cápsula
capsule_dia | 80 | 40..200/1 | Capsule diameter | Diámetro de la cápsula | At its rim | En su borde
skin | 0.8 | 0.4..2/0.1 | Skin | Pared | Thickness of the shell, measured upright | Espesor de la concha, medido en vertical
waves | 3# | 2..6/1 | Waves | Ondas | From the rim to the middle: with more of them the capsule bends more easily | Del borde al centro: con más ondas la cápsula cede con más facilidad
wave_height | 2.5 | 1..8/0.1 | Wave height | Altura de la onda | From trough to crest | Del valle a la cresta
dome | 5 | 2..20/0.5 | Rise | Alzado | How much higher the middle stands than the rim | Cuánto más alto está el centro que el borde
stub_dia | 14 | 6..40/0.5 | Middle boss | Apoyo central | It takes the push | Recibe el empuje
#cup | Cup and rod | Copa y barra
travel | 8 | 3..30/0.5 | Travel | Recorrido | How far the rod may move | Cuánto puede moverse la barra
wall | 2.5 | 1.2..8/0.1 | Wall | Pared de la copa | Of cup, plate and lid | De la copa, el plato y la tapa
rod_dia | 6 | 3..20/0.5 | Rod | Barra | Its diameter | Su diámetro
play | 0.3 | 0.1..1/0.1 | Play | Juego | Between moving parts | Entre piezas que se mueven
#spring | Spring | Resorte
strip | 1.6 | 0.8..5/0.1 | Strip | Tira | Side of the spring's square section | Lado de la sección cuadrada del resorte
coils | 4# | 3..8/1 | Coils | Espiras | Free turns between the two flat ends | Vueltas libres entre los dos extremos planos
"""
RULES = """
4 * waves * wave_height <= capsule_dia - 2 * stub_dia ;; The waves are too steep: use fewer or lower ones, or a larger capsule ;; Las ondas son muy empinadas: usa menos o más bajas, o una cápsula mayor
capsule_dia >= 3 * stub_dia + 10 ;; The boss leaves no room for the waves ;; El apoyo no deja lugar para las ondas
2.5 * dome <= capsule_dia - stub_dia ;; The capsule is too tall for its width ;; La cápsula es muy alta para su ancho
rod_dia >= 0.5 * stub_dia - 3 ;; The rod is thinner than the peg under it: use a smaller boss ;; La barra es más delgada que la espiga de abajo: usa un apoyo menor
rod_dia + 8 * strip + 6 <= 0.9 * capsule_dia ;; The spring does not fit between the rod and the cup ;; El resorte no cabe entre la barra y la copa
"""
PRESETS = """
barometer | diaphragm | Barometer capsule | Cápsula de barómetro | capsule_dia=60, waves=4, wave_height=1.4, dome=2.5, skin=0.6, stub_dia=10
"""
IFACES = """
capsule_rim | Rim, to be soldered | Borde, para soldar | flange | capsule_dia, skin
rod_end | Hole for the chain | Orificio para la cadena | socket | rod_dia | fusee-and-chain, automatic-winding
rod_guide | Rod guide | Guía de la barra | socket | rod_dia, play
"""
PARTS = "clock_bars clock_wheels"
FRAME = ("millimetres, every part on one upright axis and at the height it works at, with the capsule at its smallest: z = 0 is the bottom of the cup. The half capsule is drawn on its own rim, z = 0, with its middle up.",
         "milímetros, todas las piezas en un mismo eje vertical y a la altura a la que trabajan, con la cápsula en su tamaño menor: z = 0 es el fondo de la copa. La media cápsula está dibujada sobre su propio borde, z = 0, con el centro hacia arriba.")
FIT = ("""
**The capsule.** Print or press two halves and join them rim to rim. In a real clock they are thin brass, soldered shut with a gas inside that swells a great deal for each degree. Printed ones show the shape and the travel and hold no gas for long.

**Going together.** The lower half's peg goes into the floor of the cup, the push rod's plate onto the upper half's peg, the spring over the rod, and the lid over all of it. The windows in the cup are part of the machine: without them the capsule would feel only the air shut in with it.

**The way out.** The hole at the end of the rod takes a short chain. It goes once round the outer ring of a one-way wheel, like the hub and rim of the automatic winding family, on the arbor of the mainspring. The rod pulls it when the capsule shrinks; when it swells, a small spring takes up the slack and the ratchet holds the arbor.

**How much it gives.** Very little at a time, which is why these clocks beat with a torsion pendulum, the most frugal one there is.
""", """
**La cápsula.** Imprime o prensa dos mitades y únelas borde con borde. En un reloj de verdad son de latón delgado, soldadas, con un gas adentro que se hincha mucho por cada grado. Las impresas enseñan la forma y el recorrido y no guardan gas por mucho tiempo.

**Cómo van juntas.** La espiga de la mitad de abajo entra en el fondo de la copa, el plato de la barra en la espiga de la mitad de arriba, el resorte alrededor de la barra, y la tapa encima de todo. Las ventanas de la copa son parte de la máquina: sin ellas la cápsula sólo sentiría el aire encerrado con ella.

**La salida.** El orificio en la punta de la barra recibe una cadena corta. Da una vuelta al aro de una rueda de un solo sentido, como el cubo y el aro de la familia de cuerda automática, en el árbol del muelle real. La barra la jala cuando la cápsula se encoge; cuando se hincha, un resorte chico recoge lo flojo y el trinquete detiene el árbol.

**Cuánto da.** Muy poco cada vez, y por eso estos relojes laten con un péndulo de torsión, el más ahorrador que hay.
""")
CODE = '''
RIM = capsule_dia / 2.0
SEAM = max(2.0, 0.04 * capsule_dia)                    # flat rim where the two halves are joined
SHOULDER = max(1.5 * skin, wave_height + 0.3)          # the boss stands higher than the last wave
HALF = dome + skin + SHOULDER                          # from the seam to the shoulder of the boss
PEG = 0.5 * stub_dia
SEAMS = wall + HALF                                    # height of the seam
PLATE = wall + 2.0 * HALF                              # underside of the push rod's plate
INSIDE = RIM + max(1.0, 3.0 * play)                    # of the cup
COIL = 0.5 * rod_dia + 2.0 * strip + 0.12 * capsule_dia          # middle of the spring's strip, radius
FLAT = 1.06 * strip                                    # rise of one flat coil at each end
SOLID = (coils + 3.0) * FLAT                           # height of the spring when it is pressed shut
SPRING = SOLID + travel + 1.0
LID = PLATE + wall + SPRING                            # underside of the lid


def wave(u):
    """Height of the shell's underside, from the seam (0) to the boss (1)."""
    return dome * u + wave_height * (1.0 - math.cos(2.0 * math.pi * waves * u)) / 2.0


def diaphragm():
    first, last = RIM - SEAM, stub_dia / 2.0
    count = 8 * waves
    under = [(first + (last - first) * k / count, wave(k / count)) for k in range(count + 1)]
    over = [(r, z + skin) for r, z in under]
    top = HALF
    shape = (cq.Workplane("XZ").moveTo(0, dome).lineTo(*under[-1]).spline(under[-2::-1], includeCurrent=True).lineTo(RIM, 0).lineTo(RIM, skin).lineTo(*over[0])
             .spline(over[1:], includeCurrent=True).lineTo(last, top).lineTo(PEG / 2.0, top).lineTo(PEG / 2.0, top + wall - 0.3).lineTo(0, top + wall - 0.3).close())
    return shape.revolve(360.0, (0, 0, 0), (0, 1, 0))


def capsule_cup():
    body = turned([(0.0, 0.0), (INSIDE + wall, 0.0), (INSIDE + wall, LID), (INSIDE, LID), (INSIDE, wall), (0.0, wall)])
    sill, lintel = wall + 1.0, LID - 0.2 * (LID - wall) - 2.0
    for k in range(6):
        body = body.cut(sector(INSIDE - 1.0, INSIDE + wall + 1.0, 60.0 * k + 12.0, 60.0 * k + 48.0, lintel - sill, sill))
    for k in range(6):                                 # the floor breathes too
        body = body.cut(disc(0.16 * capsule_dia, wall + 2.0, -1.0, 0.3 * capsule_dia * math.cos(math.radians(60.0 * k)), 0.3 * capsule_dia * math.sin(math.radians(60.0 * k))))
    return drill(body, PEG + play)


def push_rod():
    r = min(COIL + strip + 1.5, INSIDE - 2.0)
    top = LID + wall + travel + 2.0 * rod_dia
    body = disc(2.0 * r, wall, PLATE).union(disc(rod_dia, top - PLATE - wall + 0.5, PLATE + wall - 0.5))
    body = body.cut(disc(PEG + play, 1.0 + wall - 0.3, PLATE - 1.0))
    hole = cq.Workplane("XZ").circle(0.22 * rod_dia).extrude(2.0 * rod_dia).translate((0, rod_dia, top - 0.8 * rod_dia))
    return body.cut(hole)


def height_of(turn):
    """The spring's middle line: a flat coil, the free ones, another flat coil."""
    rise = (SPRING - 2.0 * FLAT - strip) / coils
    low = min(turn, 1.0) * FLAT
    free = max(0.0, min(turn - 1.0, coils)) * rise
    return low + free + max(0.0, turn - 1.0 - coils) * FLAT


def return_spring():
    count = 16 * (coils + 2)
    along = [(coils + 2.0) * k / count for k in range(count + 1)]
    z = PLATE + wall
    return bent_bar([bar_corners(COIL, 360.0 * t, z + strip / 2.0 + height_of(t), strip, strip) for t in along])


def cup_lid():
    body = disc(2.0 * (INSIDE + wall), wall, LID).union(tube(2.0 * INSIDE - 0.3, 2.0 * INSIDE - 0.3 - 2.0 * wall, 0.6 * wall + 0.2, LID - 0.6 * wall))
    for k in range(6):
        body = body.cut(disc(0.14 * capsule_dia, wall + 2.0, LID - 1.0, 0.36 * capsule_dia * math.cos(math.radians(60.0 * k + 30.0)), 0.36 * capsule_dia * math.sin(math.radians(60.0 * k + 30.0))))
    return drill(body, rod_dia + 2.0 * play)
'''
NOTIME = False
