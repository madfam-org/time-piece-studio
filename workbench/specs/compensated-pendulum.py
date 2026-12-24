NAME = ("Compensated Pendulum", "Péndulo compensado")
DESC = ("Two ways to keep a pendulum the same length in summer and winter. A steel rod grows when it warms, and the clock loses. In the gridiron, steel rods let the bob down while brass rods, which grow more, lift it back up: with the right lengths nothing moves. In the mercury pendulum the bob is a jar, and the mercury climbs in it as the rod grows. The lengths come from how much each metal grows.",
        "Dos maneras de que un péndulo mida lo mismo en verano y en invierno. Una barra de acero crece cuando se calienta, y el reloj se atrasa. En el péndulo de parrilla, barras de acero bajan la lenteja mientras barras de latón, que crecen más, la suben: con los largos correctos nada se mueve. En el de mercurio la lenteja es un frasco, y el mercurio sube en él conforme crece la barra. Los largos salen de cuánto crece cada metal.")
BENEFIT = ("Change the two metals and see the rods change length: the idea behind every precise clock for two hundred years.",
           "Cambia los dos metales y mira cómo cambian los largos: la idea detrás de todo reloj de precisión por doscientos años.")
TAGS = ["pendulum", "gridiron", "mercury", "compensation", "thermal-expansion", "clock"]
MODES = """
outer_down | Outer frame, down | Marco exterior, baja | #7f93ab | Steel: it hangs from the suspension and carries the rest | Acero: cuelga de la suspensión y carga lo demás
outer_up | Outer pair, up | Par exterior, sube | #c9a24a | Brass: it stands on the outer frame | Latón: se apoya en el marco exterior
inner_down | Inner pair, down | Par interior, baja | #8fa7c4 | Steel: it hangs from the outer pair | Acero: cuelga del par exterior
inner_up | Inner pair, up | Par interior, sube | #d8b866 | Brass: it stands on the inner pair | Latón: se apoya en el par interior
centre_rod | Centre rod | Barra central | #6f86a8 | Steel: it hangs from the last pair and carries the bob | Acero: cuelga del último par y lleva la lenteja
jar | Jar | Frasco | #bcd3dc | For the mercury, with a line at the height that keeps time | Para el mercurio, con una línea a la altura que mantiene la hora
jar_stirrup | Stirrup | Estribo | #b98a3a | It holds the jar under a steel rod | Sostiene el frasco debajo de una barra de acero
"""
PARAMS = """
#pendulum | Pendulum | Péndulo
length | 360 | 150..1100/5 | Length | Largo | From the top of the frame to the middle of the bob | De lo alto del marco al centro de la lenteja
rod_dia | 5 | 2..16/0.5 | Rods | Barras | Diameter of each | Diámetro de cada una
bar | 6 | 3..20/0.5 | Cross bars | Travesaños | Height of each | Altura de cada uno
play | 0.3 | 0.1..1/0.1 | Play | Juego | Where a rod passes through a bar that is not its own | Donde una barra pasa por un travesaño que no es suyo
#metals | Metals | Metales
down_growth | 115# | 5..180/1 | Growth of the rods that go down | Crecimiento de las barras que bajan | In ten-millionths of their length for each degree: steel 115, invar about 12 | En diezmillonésimas de su largo por cada grado: acero 115, invar cerca de 12
up_growth | 190# | 100..320/1 | Growth of the rods that go up | Crecimiento de las barras que suben | The same: brass 190, aluminium 231, zinc 302 | Lo mismo: latón 190, aluminio 231, zinc 302
#jar | Mercury jar | Frasco de mercurio
jar_dia | 46 | 16..120/1 | Jar | Frasco | Outside diameter | Diámetro exterior
glass | 1.8 | 0.8..5/0.1 | Glass | Vidrio | Its thickness | Su espesor
"""
RULES = """
up_growth >= down_growth + 60 ;; The rods that go up must be of a metal that grows much more ;; Las barras que suben deben ser de un metal que crezca mucho más
length * down_growth >= (up_growth - down_growth) * 0.3 * length ;; These metals need almost no brass: one steel rod would do ;; Estos metales casi no necesitan latón: bastaría una barra de acero
length * down_growth + 10.2 * bar * (up_growth - down_growth) <= 1.76 * length * (up_growth - down_growth) ;; The grid would reach below the bob: use a metal that grows more, or a longer pendulum ;; La parrilla llegaría más abajo que la lenteja: usa un metal que crezca más, o un péndulo más largo
length >= 26 * bar + 12 * rod_dia ;; The bars are too tall for so short a pendulum ;; Los travesaños son muy altos para un péndulo tan corto
bar >= 0.8 * rod_dia ;; The bars are too thin for these rods ;; Los travesaños son muy delgados para estas barras
jar_dia >= 8 * glass + 6 ;; The jar has no room inside ;; El frasco no tiene lugar adentro
jar_dia <= 0.3 * length ;; The jar is too wide for its height ;; El frasco es muy ancho para su altura
"""
PRESETS = """
steel-zinc | outer_down | Steel and zinc | Acero y zinc | up_growth=302
seconds | outer_down | Beats seconds | Bate segundos | length=994, rod_dia=9, bar=12, jar_dia=70, glass=2.5
"""
IFACES = """
suspension_eye | Suspension eye | Ojo de la suspensión | socket | rod_dia, bar | pendulum
bob_rod | Rod for the bob | Barra para la lenteja | boss | rod_dia | pendulum
jar_seat | Jar seat | Asiento del frasco | socket | jar_dia, play
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, drawn hanging, +y up and +z toward the viewer. The top of the outer frame lies on y = 0, and the middle of the bob, or of the mercury, on y = −`length`. All the rods lie in the plane z = 0.",
         "milímetros, dibujado colgando, +y hacia arriba y +z hacia quien mira. Lo alto del marco exterior queda en y = 0, y el centro de la lenteja, o del mercurio, en y = −`length`. Todas las barras quedan en el plano z = 0.")
FIT = ("""
**The gridiron.** Lay the outer frame flat, open side up. Each pair drops into the one before it from the front: the notches in the bars are open on that side. Brass feet stand in the shallow seats, steel heads hang over the bars. A pin or a drop of glue at the front keeps them in.

**The lengths.** Down through steel, up through brass, down, up, and down once more to the bob. Let `B` be the length of brass in the way and `length` the pendulum's: steel measures `length + B`. Nothing moves when `(length + B) × steel = B × brass`, so `B = length × steel ÷ (brass − steel)`. `family.py` divides it between the two brass pairs.

**The jar.** It stands in the stirrup and the stirrup hangs from a steel rod. Fill it to the line. Rod and stirrup go down with the heat, and the middle of the mercury goes up twice as slowly as its surface: the line is where the two cancel, a little over a seventh of the pendulum's length for a steel rod and a glass jar.

**Mercury is poisonous.** For a model use steel balls, or water with dye, and say that it only shows the idea.
""", """
**La parrilla.** Pon el marco exterior acostado, con el lado abierto hacia arriba. Cada par entra en el anterior por el frente: las muescas de los travesaños están abiertas de ese lado. Los pies de latón se paran en los asientos bajos, y las cabezas de acero cuelgan de los travesaños. Un perno o una gota de pegamento al frente los detiene.

**Los largos.** Baja por acero, sube por latón, baja, sube, y baja una vez más hasta la lenteja. Si `B` es el largo de latón en el camino y `length` el del péndulo, el acero mide `length + B`. Nada se mueve cuando `(length + B) × acero = B × latón`, así que `B = length × acero ÷ (latón − acero)`. `family.py` lo reparte entre los dos pares de latón.

**El frasco.** Va parado en el estribo, y el estribo cuelga de una barra de acero. Llénalo hasta la línea. La barra y el estribo bajan con el calor, y el centro del mercurio sube a la mitad de la velocidad que su superficie: la línea está donde los dos se cancelan, un poco más de un séptimo del largo del péndulo con barra de acero y frasco de vidrio.

**El mercurio es venenoso.** Para un modelo usa balines de acero, o agua con color, y di que sólo enseña la idea.
""")
CODE = '''
GAP = 1.2 * bar                                        # between one cross bar and the next
STEP = bar + GAP
SEAT = 0.3 * bar                                       # the brass feet stand this deep
SIDE = 1.75 * rod_dia                                  # from one rod to the next
DEEP = 1.7 * rod_dia                                   # of the bars, front to back
BRASS = length * down_growth / float(up_growth - down_growth)      # in the way down to the bob
DROP = BRASS / 2.0 + 2.0 * STEP - SEAT                 # from the top of the grid to the top of its lowest bar
HEAD = 0.8 * GAP
MERCURY = 2.0 * down_growth * length / (1820.0 - 2.0 * 90.0 - down_growth)      # height of the column; glass grows 90, and mercury, in volume, 1820
FLOOR = -length - MERCURY / 2.0                        # inside of the jar's bottom
BASE = max(1.5 * glass, 2.5)                           # bottom of the jar
TALL = 1.3 * MERCURY + 4.0                             # inside of the jar


def beam(half, top, height=None):
    """A cross bar whose upper face lies at y = `top`."""
    return cq.Workplane("XY").box(2.0 * half, height or bar, DEEP).translate((0, top - (height or bar) / 2.0, 0))


def rod(x, top, low, diameter=None):
    return cq.Workplane("XZ").circle((diameter or rod_dia) / 2.0).extrude(top - low).translate((x, top, 0))


def notch(x, top, low):
    """Room for a rod that comes in from the front."""
    w = rod_dia + 2.0 * play
    slot = cq.Workplane("XY").box(w, top - low, DEEP, centered=(True, False, False)).translate((x, low, 0))
    return rod(x, top, low, w).union(slot)


def outer_down():
    half = 4.0 * SIDE + 0.9 * rod_dia
    body = beam(half, 0.0).union(beam(half, -DROP))
    for x in (-4.0 * SIDE, 4.0 * SIDE):
        body = body.union(rod(x, -0.5 * bar, -DROP - 0.5 * bar))
    for x in (-3.0 * SIDE, 3.0 * SIDE):
        body = body.cut(notch(x, 1.0 - DROP, -DROP - SEAT))
    body = body.cut(notch(0.0, 1.0 - DROP, -DROP - bar - 1.0))
    eye = cq.Workplane("XY").box(3.0 * rod_dia, 3.0 * rod_dia, DEEP, centered=(True, False, True)).translate((0, -0.5 * bar, 0))
    body = body.union(eye).cut(cq.Workplane("XY").box(0.35 * rod_dia, 2.4 * rod_dia, 2.0 * DEEP, centered=(True, False, True)).translate((0, max(0.0, 0.6 * rod_dia), 0)))
    return body.cut(cq.Workplane("YZ").circle(0.25 * rod_dia).extrude(4.0 * rod_dia).translate((-2.0 * rod_dia, 3.0 * rod_dia - 0.5 * bar - 0.7 * rod_dia, 0)))


def rising(side, top, foot):
    """A pair that stands on its feet, with a notch where the next pair hangs."""
    body = beam(side * SIDE + 0.9 * rod_dia, top)
    for x in (-side * SIDE, side * SIDE):
        body = body.union(rod(x, top - 0.5 * bar, foot))
    for x in ((-SIDE * (side - 1), SIDE * (side - 1)) if side > 1 else (0.0,)):
        body = body.cut(notch(x, top + 1.0, top - bar - 1.0))
    return body


def outer_up():
    return rising(3, -STEP, -DROP - SEAT)


def inner_up():
    return rising(1, -2.0 * STEP, -(DROP - STEP) - SEAT)


def hung(x, top, low):
    return rod(x, top + 0.5, low).union(rod(x, top + HEAD, top, 1.6 * rod_dia))


def inner_down():
    top = -(DROP - STEP)
    body = beam(2.0 * SIDE + 0.9 * rod_dia, top)
    for x in (-2.0 * SIDE, 2.0 * SIDE):
        body = body.union(hung(x, -STEP, top - 0.5 * bar))
    for x in (-SIDE, SIDE):
        body = body.cut(notch(x, top + 1.0, top - SEAT))
    return body.cut(notch(0.0, top + 1.0, top - bar - 1.0))


def centre_rod():
    return hung(0.0, -2.0 * STEP, -length - 8.0 * rod_dia)


def jar():
    r = jar_dia / 2.0
    s = r - glass
    round_ = 0.25 * r
    body = turned([(0.0, -BASE), (r - round_, -BASE), (r - 0.3 * round_, -BASE + 0.3 * round_), (r, -BASE + round_), (r, TALL), (s, TALL), (s, round_), (s - 0.3 * round_, 0.3 * round_), (s - round_, 0.0), (0.0, 0.0)])
    line = tube(2.0 * r + 1.0, 2.0 * r - 0.6 * glass, 0.25 * glass, MERCURY - 0.125 * glass)
    return upright(body.cut(line))


def upright(shape):
    """From a part turned about z to one that stands along y with the jar's floor in its place."""
    return shape.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, FLOOR, 0))


def jar_stirrup():
    r = jar_dia / 2.0 + play
    x = r + 0.5 + rod_dia / 2.0
    low, high = -BASE - bar, TALL + 0.6 * bar
    plate = 2.0 * (x + 0.9 * rod_dia)
    body = disc(jar_dia + 0.12 * jar_dia + 3.0, bar + 0.25 * BASE, low).union(cq.Workplane("XY").box(plate, 2.0 * rod_dia, bar, centered=(True, True, False)).translate((0, 0, low)))
    body = body.cut(disc(2.0 * r, bar + BASE, -BASE))
    body = body.union(cq.Workplane("XY").box(plate, 2.0 * rod_dia, bar, centered=(True, True, False)).translate((0, 0, high)))
    body = body.union(disc(2.6 * rod_dia, 2.0 * bar, high))
    for s in (-1.0, 1.0):
        body = body.union(disc(rod_dia, high - low, low + 0.5 * bar, s * x, 0.0))
    return upright(body.cut(disc(rod_dia + 0.2, 1.6 * bar + 1.0, high + 0.4 * bar)))
'''
NOTIME = False
