NAME = ("Balance and Hairspring", "Volante y espiral")
DESC = ("What keeps the beat in a watch: a wheel that swings back and forth, and the flat spiral spring that always brings it back to the middle. The family holds the plain balance, the cut balance of two metals that corrects for heat, the staff they turn on, the flat spring with its collet and stud, the tall spring of a marine chronometer, and the index whose two pins shorten the spring to make the watch go faster.",
        "Lo que marca el compás en un reloj: una rueda que oscila de ida y vuelta, y el resorte plano en espiral que siempre la regresa al centro. La familia tiene el volante liso, el volante cortado de dos metales que corrige el calor, el eje sobre el que giran, la espiral plana con su virola y su pitón, el resorte alto del cronómetro marino, y la raqueta cuyos dos pasadores acortan la espiral para adelantar el reloj.")
BENEFIT = ("The balance of a real watch is smaller than a coin and never still. Ten times larger, its rule can be seen: whatever the swing, the spring sets the time.",
           "El volante de un reloj real es menor que una moneda y nunca está quieto. Diez veces mayor se ve su regla: sea cual sea la oscilación, el resorte pone el tiempo.")
TAGS = ["balance-wheel", "hairspring", "bimetallic-balance", "balance-staff", "regulator-index", "watch"]
MODES = """
balance | Balance | Volante | #c9a24a | A closed rim with its timing screws | Un aro cerrado con sus tornillos de ajuste
cut_balance | Cut balance | Volante cortado | #d8b866 | A rim of two metals, cut in two places, that curls inward in the heat | Un aro de dos metales, cortado en dos lugares, que se cierra con el calor
staff | Staff | Eje | #8fa7c4 | The arbor of the balance, with a seat for every part on it | El eje del volante, con un asiento para cada pieza
hairspring | Hairspring | Espiral | #6f86a8 | The flat spring, with its collet and its stud | La espiral plana, con su virola y su pitón
tall_spring | Tall spring | Resorte alto | #5f7698 | The cylindrical spring of a marine chronometer | El resorte cilíndrico de un cronómetro marino
index | Index | Raqueta | #a9b7c6 | The lever with two pins that sets how much of the spring works | La palanca con dos pasadores que fija cuánto resorte trabaja
"""
PARAMS = """
#rim | Rim | Aro
rim_dia | 70 | 30..160/1 | Diameter | Diámetro | Outside the rim, without the screws | Por fuera del aro, sin los tornillos
rim_width | 4 | 1.5..12/0.5 | Rim width | Ancho del aro | Toward the staff | Hacia el eje
rim_height | 4 | 1.5..12/0.5 | Rim height | Altura del aro | Along the staff | A lo largo del eje
arms | 2# | 2..4/1 | Arms | Brazos | Of the plain balance; the cut balance always has two | Del volante liso; el cortado siempre tiene dos
screws | 12# | 0..24/2 | Screws | Tornillos | Around the rim, for poise and timing | Alrededor del aro, para equilibrar y ajustar
screw_dia | 3 | 1.5..6/0.5 | Screw heads | Cabezas de los tornillos | Diameter | Diámetro
hub_dia | 12 | 6..30/0.5 | Hub | Cubo | Round the staff | Alrededor del eje
#staff | Staff | Eje
staff_dia | 5 | 2..12/0.1 | Balance seat | Asiento del volante | Where the balance is pressed on | Donde va prensado el volante
pivot_dia | 1.2 | 0.6..4/0.1 | Pivots | Pivotes | At both ends | En los dos extremos
staff_length | 44 | 20..100/1 | Length | Largo | From pivot to pivot | De pivote a pivote
#spring | Spring | Resorte
collet_dia | 9 | 5..24/0.5 | Collet | Virola | Split ring that holds the inner end | Aro partido que sujeta el extremo interior
coils | 8# | 3..14/1 | Coils | Espiras | Turns of the spring | Vueltas del resorte
coil_pitch | 2.4 | 1.4..6/0.1 | Coil spacing | Separación | From one turn to the next | De una vuelta a la siguiente
strip | 0.6 | 0.4..2/0.1 | Strip thickness | Espesor de la cinta | Of the spring | Del resorte
strip_height | 2 | 0.8..8/0.1 | Strip height | Altura de la cinta | Along the staff | A lo largo del eje
tall_dia | 22 | 12..60/1 | Tall spring | Resorte alto | Its diameter | Su diámetro
"""
RULES = """
rim_dia / 2 - rim_width >= hub_dia / 2 + 3 ;; The rim runs into the hub ;; El aro llega al cubo
staff_dia + 3 <= hub_dia ;; The hub is too thin around the staff ;; El cubo queda muy delgado alrededor del eje
collet_dia / 2 + coils * coil_pitch + 4 <= rim_dia / 2 ;; The spring is wider than the balance: use fewer coils or closer ones ;; El resorte es más ancho que el volante: usa menos espiras o más juntas
coil_pitch >= strip + 0.8 ;; The coils would touch ;; Las espiras se tocarían
collet_dia >= 0.8 * staff_dia + 2.4 ;; The collet is too thin around the staff ;; La virola queda muy delgada alrededor del eje
pivot_dia <= 0.5 * staff_dia ;; The pivots are too thick for this staff ;; Los pivotes son muy gruesos para este eje
0.56 * (staff_length - 4 * pivot_dia) >= 0.5 * rim_height + strip_height + 3 ;; The staff is too short to carry the balance and the spring ;; El eje es muy corto para llevar el volante y el resorte
screws * (screw_dia + 0.8) <= 2.2 * rim_dia ;; Too many screws for this rim ;; Demasiados tornillos para este aro
screw_dia <= 1.25 * rim_height ;; The screws are too large for this rim ;; Los tornillos son muy grandes para este aro
"""
PRESETS = """
plain-ring | balance | Smooth rim, three arms | Aro liso, tres brazos | screws=0, arms=3
chronometer | cut_balance | Chronometer balance | Volante de cronómetro | rim_dia=90, rim_width=6, rim_height=6, screws=8, screw_dia=5
fine-spring | hairspring | Many close coils | Muchas espiras juntas | coils=12, coil_pitch=1.6, strip=0.5, rim_dia=80
"""
IFACES = """
balance_seat | Balance seat | Asiento del volante | boss | staff_dia
pivots | Pivots | Pivotes | boss | pivot_dia, staff_length
collet_bore | Collet bore | Barreno de la virola | socket | staff_dia, collet_dia
stud | Outer end of the spring | Extremo exterior del resorte | custom | coils, coil_pitch, collet_dia
"""
PARTS = "clock_wheels clock_springs"
FRAME = ("millimetres, every part on the balance's axis: z = 0 is the lower face of the balance, which is the top of the staff's flange. The spring's stud lies on +x. The flat spring stands on its own lower face.",
         "milímetros, todas las piezas en el eje del volante: z = 0 es la cara inferior del volante, que es la cara superior de la brida del eje. El pitón de la espiral queda sobre +x. La espiral plana se apoya en su propia cara inferior.")
FIT = ("""
The balance is pressed on the staff down to the flange. The collet goes on above it, half the rim's height up, and grips a seat of `0.8 * staff_dia`. The index stands above the spring on the same axis, and its two pins hang down on either side of the outer coil, just before the stud. The roller of a `lever-escapement` goes on the staff below the flange, on a seat of `0.6 * staff_dia`.

A balance beats evenly because its spring pushes back in proportion to how far it has turned. A heavier or wider rim beats slower; a stiffer or shorter spring, faster. Turning the index moves the pins along the coil, which shortens or lengthens the part that works.

Heat makes a steel spring weaker, so a plain balance loses time in summer. The cut balance answers with two metals, the outer of which grows more: its loose ends curl in, the rim gets smaller, and it beats faster by about as much as the spring lost.
""", """
El volante va prensado en el eje hasta la brida. Encima va la virola, a media altura del aro, y aprieta un asiento de `0.8 * staff_dia`. La raqueta va sobre el resorte, en el mismo eje, y sus dos pasadores bajan a los lados de la espira exterior, justo antes del pitón. El platillo de un `lever-escapement` va en el eje debajo de la brida, en un asiento de `0.6 * staff_dia`.

Un volante oscila parejo porque su resorte empuja en proporción a cuánto ha girado. Un aro más pesado o más ancho va más lento; un resorte más rígido o más corto, más rápido. Al mover la raqueta, los pasadores recorren la espira y acortan o alargan la parte que trabaja.

El calor debilita un resorte de acero, y por eso un volante liso se atrasa en verano. El volante cortado responde con dos metales, y el de afuera crece más: sus extremos libres se cierran, el aro se hace menor y va más rápido, más o menos lo que el resorte perdió.
""")
CODE = '''
SEAT = 0.5 * rim_height                       # thickness of the arms, and height of the collet's seat
GRIP = 0.8 * staff_dia                        # where the collet sits
RIM = rim_dia / 2.0
CROSSINGS = spiral_distances(collet_dia / 2.0 + 1.0, coil_pitch, 2 * coils)
HOLD = 0.55 * (coil_pitch - strip)            # the index's pins


def screw(angle):
    """A timing screw standing out from the rim, its shank inside it."""
    head = cq.Workplane("YZ").circle(screw_dia / 2.0).extrude(0.9 * screw_dia + 0.5).translate((RIM - 0.5, 0, rim_height / 2.0))
    slot = cq.Workplane("XY").box(0.6, 2.0 * screw_dia, 0.22 * screw_dia).translate((RIM + 0.9 * screw_dia, 0, rim_height / 2.0))
    return head.cut(slot).rotate((0, 0, 0), (0, 0, 1), angle)


def balance():
    body = disc(hub_dia, SEAT)
    for k in range(arms):
        body = body.union(capsule((0, 0), (RIM - 0.6 * rim_width, 0), 0.4 * hub_dia, SEAT).rotate((0, 0, 0), (0, 0, 1), 360.0 * k / arms))
    body = body.intersect(disc(rim_dia - rim_width, SEAT + 1.0)).union(tube(rim_dia, rim_dia - 2.0 * rim_width, rim_height))
    for k in range(screws):
        body = body.union(screw(360.0 * (k + 0.5) / screws))
    return drill(body, staff_dia)


def cut_balance():
    body = disc(hub_dia, SEAT).union(capsule((-RIM + 0.6 * rim_width, 0), (RIM - 0.6 * rim_width, 0), 0.5 * hub_dia, SEAT))
    body = body.intersect(disc(rim_dia - rim_width, SEAT + 1.0))
    root = math.degrees(0.25 * hub_dia / RIM) + 1.0
    side = max(1, screws // 2)
    for turn_ in (0.0, 180.0):
        arc = sector(RIM - rim_width, RIM, -root, 166.0 - root, rim_height)
        # The outer metal stands a little higher than the inner one, so that both can be seen.
        arc = arc.cut(sector(RIM - rim_width - 1.0, RIM - 0.6 * rim_width, -root - 5.0, 171.0 - root, 2.0, 0.85 * rim_height))
        for k in range(side if screws else 0):
            arc = arc.union(screw(12.0 + (148.0 - root) * (k + 0.5) / side))
        body = body.union(arc.rotate((0, 0, 0), (0, 0, 1), turn_))
    return drill(body, staff_dia)


def staff():
    tip = 2.0 * pivot_dia
    body = staff_length - 2.0 * tip
    flange = max(1.0, 0.04 * body)
    low, high = 0.4 * body, 0.6 * body - flange - SEAT - strip_height - 1.0
    return arbor([(pivot_dia, tip), (0.6 * staff_dia, low), (staff_dia + 2.5, flange), (staff_dia, SEAT), (GRIP, strip_height + 1.0), (0.6 * staff_dia, high), (pivot_dia, tip)],
                 -flange - low - tip)


def block(x0, x1, y0, y1, height, z=0.0):
    return flat([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], height, z)


def hairspring():
    first, (last, _) = CROSSINGS[0], spiral_end(CROSSINGS)
    ring = tube(collet_dia, GRIP, strip_height).cut(block(-collet_dia, 0.0, -0.4, 0.4, strip_height + 2.0, -1.0))
    body = ring.union(block(0.35 * collet_dia + 0.1 * GRIP, first + strip / 2.0, -1.2, 0.4, strip_height))
    body = body.union(coil(CROSSINGS, strip, strip_height))
    return body.union(block(last - 1.5, last + 1.5, -0.4, 2.6, strip_height + 1.5))


def tall_spring():
    wire = 1.5 * strip
    path = cq.Workplane(obj=cq.Wire.makeHelix(coil_pitch + strip, coils * (coil_pitch + strip), tall_dia / 2.0))
    body = cq.Workplane("XZ").center(tall_dia / 2.0, 0).circle(wire / 2.0).sweep(path, isFrenet=True)
    end = 2.4 * wire
    for z, y in ((0.0, -end + 0.3), (coils * (coil_pitch + strip), -0.3)):
        body = body.union(cq.Workplane("XY").box(end, end, end, centered=(True, False, True)).translate((tall_dia / 2.0, y, z)))
    return body


def index():
    before, last = CROSSINGS[-2], CROSSINGS[-1]
    middle, radius, at = (last - before) / 2.0, (last + before) / 2.0, math.radians(-28.0)
    away = (strip + HOLD) / 2.0 + 0.1
    pins = [(middle + r * math.cos(at), r * math.sin(at)) for r in (radius - away, radius + away)]
    ring, thick = hub_dia + 4.0, 1.5
    far = math.hypot(*pins[1])
    lean = math.atan2(pins[1][1], pins[1][0])
    end = ((far + 1.0) * math.cos(lean), (far + 1.0) * math.sin(lean))
    tail = (-0.75 * (ring + far) * math.cos(lean), -0.75 * (ring + far) * math.sin(lean))
    body = disc(ring, thick).union(capsule((0, 0), end, 2.0 * away + HOLD + 1.6, thick)).union(capsule((0, 0), tail, 2.0, thick))
    for x, y in pins:
        body = body.union(disc(HOLD, strip_height + 1.6, -strip_height - 0.8, x, y))
    return drill(body, hub_dia)
'''
UNDER = ["index"]
