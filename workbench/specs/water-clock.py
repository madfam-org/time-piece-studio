NAME = ("Water clock", "Clepsidra")
DESC = ("The two old ways to tell time by water. A bowl that empties through a small hole, its wall curved so that the level sinks evenly past the marks. And a tank kept always full, whose thin jet raises a float in a jar, with a pointer that climbs an hour scale.",
        "Las dos formas antiguas de medir el tiempo con agua. Un cuenco que se vacía por un orificio pequeño, con la pared curvada para que el nivel baje parejo frente a las marcas. Y un tanque siempre lleno, cuyo chorro delgado levanta un flotador en una jarra, con un índice que sube por una escala de horas.")
BENEFIT = ("Gives the size of the hole for the hours you want, in a jet you can drill, change and correct.",
           "Da el tamaño del orificio para las horas que quieras, en una boquilla que se puede perforar, cambiar y corregir.")
TAGS = ["water-clock", "clepsydra", "outflow", "inflow", "float", "constant-head", "ancient", "clock"]
MODES = """
bowl | Bowl | Cuenco | #b9774a | Empties through its jet; the marks are inside | Se vacía por su boquilla; las marcas van por dentro
bowl_jet | Bowl's jet | Boquilla del cuenco | #c9a14a | Its bore sets how long the bowl lasts | Su orificio fija cuánto dura el cuenco
tank | Tank | Tanque | #a8653d | An overflow pipe keeps its level | Un tubo de rebose mantiene su nivel
tank_jet | Tank's jet | Boquilla del tanque | #d1a24a | Its bore sets how fast the float rises | Su orificio fija qué tan rápido sube el flotador
pedestal | Pedestal | Pedestal | #8c5836 | Holds the tank and takes the overflow | Sostiene el tanque y recibe el rebose
jar | Jar | Jarra | #b8d3dc | Collects the hours | Junta las horas
jar_lid | Lid | Tapa | #7f5a3c | Guides the rod and holds the scale | Guía la varilla y sostiene la escala
water_float | Float | Flotador | #d9cfb4 | Hollow, closed by the rod's foot | Hueco, lo cierra el pie de la varilla
float_rod | Rod and pointer | Varilla e índice | #59636e | Rises with the water | Sube con el agua
hour_scale | Hour scale | Escala de horas | #e6dcc2 | One figure for each hour | Un número por hora
"""
PARAMS = """
#bowl | Bowl | Cuenco
bowl_dia | 150 | 60..400/1 | Bowl | Cuenco | Diameter at the rim | Diámetro en la orilla
bowl_high | 100 | 50..300/1 | Water | Agua | Depth when full | Profundidad cuando está lleno
hours | 1 | 0.25..6/0.25 | Lasts | Dura | Hours from full to empty | Horas de lleno a vacío
marks | 6# | 2..12/1 | Marks | Marcas | Even parts of that time | Partes iguales de ese tiempo
#inflow | Float clock | Reloj de flotador
jar_dia | 100 | 50..300/1 | Jar | Jarra | Diameter | Diámetro
jar_high | 190 | 80..500/1 | Jar height | Alto de la jarra | Inside | Por dentro
rise | 40 | 10..120/1 | Rise | Subida | Of the float in an hour | Del flotador en una hora
head | 60 | 30..200/1 | Head | Carga | Of water over the tank's jet | De agua sobre la boquilla del tanque
#make | Making | Fabricación
wall | 4 | 1.6..12/0.1 | Walls | Paredes | Thickness | Espesor
jet_dia | 8 | 4..16/0.5 | Jets | Boquillas | Outer diameter | Diámetro exterior
rod_dia | 6 | 3..16/0.5 | Rod | Varilla | Diameter | Diámetro
play | 0.4 | 0.1..1/0.05 | Play | Juego | Of the rod and the lid | De la varilla y la tapa
"""
RULES = """
(bowl_dia - 2 * wall) * (bowl_dia - 2 * wall) >= 6000 * hours ;; The bowl is too small for so many hours: its hole would be too fine ;; El cuenco es muy pequeño para tantas horas: su orificio sería demasiado fino
(jar_dia - 2 * wall) * (jar_dia - 2 * wall) * rise >= 300000 ;; The float rises too slowly for this jar: the hole would be too fine ;; El flotador sube muy despacio para esta jarra: el orificio sería demasiado fino
jar_high >= 1.5 * rise + 0.3 * jar_dia + 10 ;; The jar holds less than an hour and a half ;; La jarra no alcanza para hora y media
jar_high <= 13 * rise ;; The scale would need more than twelve hours ;; La escala necesitaría más de doce horas
wall <= 0.08 * jar_dia ;; The walls are too thick for this jar ;; Las paredes son muy gruesas para esta jarra
wall <= 0.06 * bowl_dia ;; The walls are too thick for this bowl ;; Las paredes son muy gruesas para este cuenco
rod_dia <= 0.12 * jar_dia ;; The rod is too thick for this jar ;; La varilla es muy gruesa para esta jarra
jet_dia <= 0.12 * jar_dia ;; The jets are too large for this jar ;; Las boquillas son muy grandes para esta jarra
jet_dia <= 0.1 * bowl_dia ;; The jet is too large for this bowl ;; La boquilla es muy grande para este cuenco
rod_dia >= 6 * play ;; The rod would rattle in the lid ;; La varilla bailaría en la tapa
head >= 2.5 * jet_dia + 6 ;; There is too little water over the jet ;; Hay muy poca agua sobre la boquilla
"""
PRESETS = """
long_watch | tank | Eight hours on a tall jar | Ocho horas en una jarra alta | jar_dia=140, jar_high=300, rise=30, head=80
"""
IFACES = """
jets | Jet seats | Asientos de las boquillas | socket | jet_dia, wall, play | -
rod | Float rod | Varilla del flotador | hinge | rod_dia, play | -
"""
PARTS = "clock_teeth clock_wheels clock_marks clock_cases"
FRAME = ("millimetres, +y up and +z toward the viewer. The bowl stands on y = 0 with its axis at the origin and its jet in front. The float clock has its own origin: the jar stands on y = 0 with its axis there and its float on the floor; the tank on its pedestal stands behind, with the jet over the jar",
         "milímetros, +y hacia arriba y +z hacia quien mira. El cuenco se para en y = 0 con su eje en el origen y su boquilla al frente. El reloj de flotador tiene su propio origen: la jarra se para en y = 0 con su eje ahí y el flotador en el fondo; el tanque en su pedestal queda detrás, con la boquilla sobre la jarra")
FIT = ("""
**The bowl.** Water leaves faster the deeper it stands, so in a straight vessel the marks crowd together toward the end. Here the wall narrows as the fourth root of the depth, and the level sinks evenly. Fill it to the rim's inner step, open the jet, read the marks downward.

**The float clock.** The tank has to run over all the time: a thin stream comes in on top, more than the jet lets out, and the rest goes down the pipe inside the pedestal and out at its foot. The level over the jet never changes, so neither does the jet, and the float climbs evenly.

**The two holes** are worked out from the depth with a flow factor of 0.62, the usual one for a small sharp-edged hole. They are fractions of a millimetre: leave the jet closed, drill it with a needle drill, time it against a clock, and widen it if it is slow. Cold water runs slower through holes this small. Strain the water.

**The float** is glued shut by the round foot of the rod. The pointer runs in front of the scale, which stands in the lid's slot; the lid has an opening for the jet. To start again, empty the jar.
""", """
**El cuenco.** El agua sale más rápido cuanto más honda está, así que en un vaso recto las marcas se amontonan hacia el final. Aquí la pared se cierra como la raíz cuarta de la profundidad, y el nivel baja parejo. Llénalo hasta el escalón interior de la orilla, abre la boquilla y lee las marcas hacia abajo.

**El reloj de flotador.** El tanque tiene que rebosar todo el tiempo: arriba entra un hilo de agua, más de lo que deja salir la boquilla, y el resto baja por el tubo dentro del pedestal y sale por su pie. El nivel sobre la boquilla nunca cambia, así que tampoco cambia el chorro, y el flotador sube parejo.

**Los dos orificios** se calculan con la profundidad y un factor de flujo de 0.62, el usual para un orificio pequeño de canto vivo. Son fracciones de milímetro: deja la boquilla cerrada, perfórala con una broca de aguja, compárala con un reloj y ábrela si va lenta. El agua fría pasa más despacio por orificios tan pequeños. Cuela el agua.

**El flotador** lo cierra, pegado, el pie redondo de la varilla. El índice corre frente a la escala, que se para en la ranura de la tapa; la tapa tiene una abertura para el chorro. Para empezar de nuevo, vacía la jarra.
""")
CODE = '''
# Everything is built standing, with z up and the front toward -y, and turned at the end.
FLOW = 0.62                                   # share of the ideal flow that a small hole lets through
G = 9810.0                                    # mm/s2
STUB = 0.8 * jet_dia                          # radius of the bosses that hold the jets

BOWL = bowl_dia / 2.0 - wall                  # inner radius at the full level
BASE = 1.4 * STUB + wall                      # height of the bowl's floor over the table
BOWL_BORE = 2.0 * math.sqrt(BOWL ** 2 * bowl_high / (hours * 3600.0 * FLOW * math.sqrt(2.0 * G * bowl_high)))

JAR = jar_dia / 2.0 - wall
FLOAT_HIGH = 0.3 * jar_dia
TANK = 0.8 * JAR                              # inner radius of the tank
TANK_BORE = 2.0 * math.sqrt(JAR ** 2 * rise / (3600.0 * FLOW * math.sqrt(2.0 * G * head)))

FLOOR = wall                                  # the jar's floor over the table
LID = FLOOR + jar_high                        # the lid lies here
COVER = LID + wall                            # and this is its upper face
TRAVEL = jar_high - FLOAT_HIGH - 2.0          # the float's way up
HOURS = int(TRAVEL / rise)
POINTER = COVER + 2.0 * play + 0.5 * rod_dia  # height of the pointer at the start
TOP = COVER + 1.4 * rod_dia + TRAVEL + 0.06 * jar_dia     # top of the scale
PLINTH = COVER + 1.2 * STUB                   # the tank stands at this height
BEHIND = JAR + 2.0 * wall + 3.0 * play + TANK + wall     # its axis behind the jar's
ARM = PLINTH + wall + STUB + 1.0              # height of the arm that reaches over the jar
MOUTH = ARM - STUB - 0.25 * jet_dia           # its jet points down and ends here
SPOT = (1.4 * JAR - wall - 1.0) / 2.0         # over the opening in the lid
BRIM = MOUTH + head                           # the overflow keeps the water here
PIPE = 0.28 * TANK                            # outer radius of the overflow pipe


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def round_y(diameter, length, y, z):
    """A bar along y, from `y` toward the viewer."""
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(length).translate((0, y, z))


def bowl_radius(share):
    """Inner radius at a share of the full depth over the jet's axis: the level then sinks evenly."""
    return BOWL * max(share, 0.02) ** 0.25


def bowl():
    floor, zero = BASE, BASE + STUB + 0.5      # the jet's axis is the end of the scale
    inner = [(0.0, floor), (bowl_radius(0.0), floor), (bowl_radius(0.02), zero + 0.02 * bowl_high)]
    cut = 0.25 * wall
    for k in range(1, 25):
        share = k / 24.0
        inner.append((bowl_radius(share), zero + share * bowl_high))
    out = []
    for k in range(1, marks):                  # a groove at every mark
        z = zero + bowl_high * k / marks
        out.append((z, bowl_radius(k / marks)))
    full = zero + bowl_high
    rim = full + 0.08 * bowl_high
    wall_ = inner[1:] + [(BOWL + 0.35 * wall, full), (BOWL + 0.35 * wall, rim)]
    outside = [(BOWL + wall, rim)] + [(r + wall, z) for r, z in reversed(inner[2:])] + [(bowl_radius(0.0) + wall, floor - 0.4 * wall)]
    body = turned([(0.0, floor)] + wall_ + outside + [(0.72 * BOWL, 0.0), (0.72 * BOWL - 1.5 * wall, 0.0), (0.3 * BOWL, floor - wall), (0.0, floor - wall)])
    for z, r in out:
        body = body.cut(tube(2.0 * (r + cut), 2.0 * (r - 2.0 * wall), 0.35 * wall, z - 0.175 * wall))
    y = -bowl_radius(0.0) - wall
    body = body.union(round_y(2.0 * STUB, bowl_radius(0.0) + 0.6 * jet_dia, -0.5 * bowl_radius(0.0) + 0.0, zero).cut(turned([(0.0, floor - 1.0)] + [(r, z) for r, z in [(bowl_radius(0.0), floor - 1.0)] + inner[2:14]] + [(0.0, inner[13][1])])))
    return stand(body.cut(round_y(jet_dia, 3.0 * BOWL, 0.0, zero)))


BOWL_JET = -1.5 * bowl_radius(0.0) - 0.6 * jet_dia     # front of the bowl's boss


def jet(bore, long):
    """A plug that points down: its flange lies under z = 0, its stem goes up. The hole is fine only through the flange."""
    body = disc(jet_dia - 0.1, long, 0.0).union(disc(1.5 * jet_dia, 0.25 * jet_dia, -0.25 * jet_dia))
    return drill(body.cut(disc(0.55 * jet_dia, long + 1.0, 0.0)), bore)


def bowl_jet():
    plug = jet(BOWL_BORE, wall + 0.9 * jet_dia).rotate((0, 0, 0), (1, 0, 0), -90.0)
    return stand(plug.translate((0, BOWL_JET, BASE + STUB + 0.5)))


def tank():
    low, high = PLINTH, BRIM + 0.35 * TANK
    body = turned([(0.0, low), (TANK + wall, low), (TANK + wall, high), (TANK, high), (TANK, low + wall), (0.0, low + wall)])
    body = body.union(disc(2.0 * PIPE, BRIM - low + wall, low - wall))
    spot = SPOT - BEHIND
    body = body.union(slab((-STUB, STUB), (spot - STUB, -TANK - 0.3 * wall), (ARM - STUB, ARM + STUB)).cut(disc(2.0 * TANK + wall, 4.0 * STUB, ARM - 2.0 * STUB)))
    body = body.cut(round_y(0.6 * jet_dia, -TANK + 0.5 * wall - spot + 0.3 * jet_dia, -TANK + 0.5 * wall, ARM)).cut(disc(jet_dia, STUB, ARM - STUB - 0.001, 0.0, spot))
    return stand(drill(body, 2.0 * PIPE - 1.2 * wall if PIPE > 1.1 * wall else PIPE).translate((0, BEHIND, 0)))


def tank_jet():
    return stand(jet(TANK_BORE, 0.9 * STUB).translate((0, SPOT, ARM - STUB)))


def pedestal():
    r = TANK + wall
    body = turned([(r - 1.6 * wall, 0.0), (r, 0.0), (r, 1.5 * wall), (r - 0.6 * wall, 2.5 * wall), (r - 0.6 * wall, PLINTH - 2.0 * wall), (r, PLINTH - wall), (r, PLINTH), (PIPE + play, PLINTH), (PIPE + play, PLINTH - wall), (r - 1.6 * wall, PLINTH - 2.5 * wall)])
    arch = min(r, 0.35 * PLINTH)
    door = cq.Workplane("XZ").rect(0.8 * r, 2.0 * arch).extrude(-2.0 * r).union(cq.Workplane("XZ").center(0.0, arch).circle(0.4 * r).extrude(-2.0 * r))
    return stand(body.cut(door).translate((0, BEHIND, 0)))


def jar():
    return stand(turned([(0.0, 0.0), (JAR + wall, 0.0), (JAR + wall, LID), (JAR, LID), (JAR, FLOOR), (0.0, FLOOR)]))


SLOT = -0.55 * JAR                            # where the scale stands, before the rod
SCALE = 0.7 * JAR                             # its width


def jar_lid():
    body = disc(2.0 * (JAR + wall), wall, LID).union(tube(2.0 * (JAR - play), 2.0 * (JAR - wall), wall + 0.5, LID - wall))
    body = drill(body, rod_dia + 2.0 * play).union(tube(rod_dia + 2.0 * play + 2.0 * wall, rod_dia + 2.0 * play, 2.0 * wall, LID - wall))
    body = body.cut(slab((-0.25 * JAR, 0.25 * JAR), (0.45 * JAR, 0.95 * JAR - wall - 1.0), (LID - 2.0 * wall, COVER + 1.0)))
    a, t = SCALE / 2.0, 0.6 * wall
    return stand(body.cut(slab((-a + wall - play, a - wall + play), (SLOT - t / 2.0 - 0.5 * play, SLOT + t / 2.0 + 0.5 * play), (LID - 1.0, COVER + 1.0))))


FLOAT = JAR - 0.05 * jar_dia


def water_float():
    r, z, t = FLOAT, FLOOR, 0.5 * wall
    return stand(turned([(0.0, z), (0.7 * r, z), (r, z + 0.3 * r), (r, z + FLOAT_HIGH), (0.45 * r, z + FLOAT_HIGH), (0.45 * r, z + FLOAT_HIGH - t), (r - t, z + FLOAT_HIGH - t), (r - t, z + 0.3 * r + 0.4 * t), (0.7 * r - 0.4 * t, z + t), (0.0, z + t)]))


def float_rod():
    """Its foot closes the float; the pointer reaches forward past the scale."""
    low = FLOOR + FLOAT_HIGH
    body = disc(rod_dia, POINTER + 0.5 * rod_dia - low, low).union(disc(0.9 * FLOAT - 0.2, 0.5 * wall, low - 0.5 * wall)).union(disc(1.1 * FLOAT, 0.25 * wall, low))
    a = SCALE / 2.0 + 0.6 * rod_dia
    z, t = (POINTER - 0.35 * rod_dia, POINTER + 0.35 * rod_dia), 0.6 * wall
    before = SLOT - t / 2.0 - 2.0 * play - 0.6 * rod_dia
    body = body.union(slab((-0.35 * rod_dia, a + 0.7 * rod_dia), (-0.35 * rod_dia, 0.35 * rod_dia), z)).union(slab((a, a + 0.7 * rod_dia), (before, 0.35 * rod_dia), z))
    tip = cq.Workplane("XY").polyline([(a + 0.5 * rod_dia, before), (a + 0.5 * rod_dia, before + 0.6 * rod_dia), (0.0, before + 0.35 * rod_dia), (0.0, before + 0.25 * rod_dia)]).close().extrude(z[1] - z[0]).translate((0, 0, z[0]))
    return stand(body.union(tip))


def hour_scale():
    """The pointer starts at the lowest line."""
    a, t = SCALE / 2.0, 0.6 * wall
    body = slab((-a, a), (SLOT - t / 2.0, SLOT + t / 2.0), (COVER, TOP)).union(slab((-a + wall, a - wall), (SLOT - t / 2.0, SLOT + t / 2.0), (LID + 0.2, COVER + 0.5)))
    size = min((0.36 if HOURS < 10 else 0.26) * SCALE, 0.6 * rise)
    cut = None
    for k in range(HOURS + 1):
        z = POINTER + k * rise
        line = slab((-0.05 * SCALE, a - 0.06 * SCALE), (SLOT - t, SLOT - 0.2 * t), (z - 0.25, z + 0.25))
        cut = line if cut is None else cut.add(line)
        if k:
            cut = cut.add(cq.Workplane("XZ").text(str(k), size, 0.8 * t, font=DIAL_FONT, kind="bold", combine=False).translate((-0.28 * SCALE, SLOT - 0.2 * t, z)))
    return stand(body.cut(cut))
'''
