NAME = ("Movement Plates", "Platinas")
DESC = ("What holds a movement together and every arbor at its true distance from the next. For a watch, a round main plate with a train bridge and a balance cock; for a clock, two upright plates held apart by pillars. The holes are not placed by hand: each one follows from the teeth and the module of the wheels it must keep in mesh.",
        "Lo que mantiene unida una máquina y a cada eje a su distancia exacta del siguiente. Para un reloj de pulso, una platina redonda con su puente de rodaje y su puente de volante; para uno de péndulo, dos platinas verticales separadas por pilares. Los orificios no se ponen a mano: cada uno sale de los dientes y el módulo de las ruedas que debe mantener engranadas.")
BENEFIT = ("The plate is where most first clocks fail. Change a wheel here and its hole moves with it.",
           "En la platina fallan casi todos los primeros relojes. Cambia una rueda aquí y su orificio se mueve con ella.")
TAGS = ["movement-plate", "bridge", "balance-cock", "pillar", "going-train", "clock", "watch"]
MODES = """
main_plate | Main plate | Platina | #c9ccd1 | Round, for a watch: barrel, four wheels, lever and balance | Redonda, para reloj de pulso: barrilete, cuatro ruedas, áncora y volante
train_bridge | Train bridge | Puente de rodaje | #b4bac2 | Holds the upper pivots, from the barrel to the escape wheel | Sostiene los pivotes de arriba, del barrilete a la rueda de escape
balance_cock | Balance cock | Puente de volante | #a9b0b8 | One foot, one arm, one jewel: the balance hangs under it | Un pie, un brazo, un rubí: debajo cuelga el volante
lever_bridge | Lever bridge | Puente de áncora | #9aa2ab | The small bridge over the lever | El puente pequeño sobre el áncora
clock_plate | Clock plate | Platina de reloj de péndulo | #d8b866 | Upright, for a clock: great wheel at the bottom, escape wheel at the top | Vertical, para reloj de péndulo: la rueda mayor abajo, la de escape arriba
pillar | Pillar | Pilar | #b98f3e | Keeps the two clock plates apart | Separa las dos platinas del reloj de péndulo
"""
PARAMS = """
#train | Going train | Rodaje
module | 1 | 0.5..3/0.1 | Module | Módulo | Pitch diameter over teeth | Diámetro primitivo entre dientes
barrel_teeth | 88# | 70..96/1 | First wheel | Primera rueda | Barrel or great wheel | Barrilete o rueda mayor
centre_leaves | 12# | 8..14/1 | Its pinion | Su piñón | On the centre wheel's arbor | En el eje de la rueda de centro
centre_teeth | 90# | 60..96/1 | Centre wheel | Rueda de centro | Turns once an hour | Da una vuelta por hora
third_leaves | 12# | 8..14/1 | Third pinion | Piñón tercero | Driven by the centre wheel | Lo mueve la rueda de centro
third_teeth | 80# | 60..90/1 | Third wheel | Rueda tercera | Between centre and seconds | Entre el centro y los segundos
fourth_leaves | 10# | 8..14/1 | Fourth pinion | Piñón cuarto | Driven by the third wheel | Lo mueve la rueda tercera
fourth_teeth | 80# | 60..90/1 | Fourth wheel | Rueda cuarta | Turns once a minute | Da una vuelta por minuto
escape_leaves | 8# | 6..12/1 | Escape pinion | Piñón de escape | Driven by the fourth wheel | Lo mueve la rueda cuarta
#escapement | Escapement | Escape
lever_distance | 46.2 | 20..100/0.1 | Escape to lever | Escape a áncora | From the drawing of the escapement | Sale del dibujo del escape
balance_distance | 65.8 | 30..160/0.1 | Lever to balance | Áncora a volante | From the drawing of the escapement | Sale del dibujo del escape
lever_bend | 0° | -90..90/5 | Lever's bend | Quiebre del áncora | Angle between pallets and fork, the same as the lever's own | Ángulo entre las paletas y la horquilla, el mismo de la pieza del áncora
balance_dia | 76 | 30..170/1 | Room for the balance | Lugar del volante | With its screws | Con sus tornillos
#winding | Winding and hands | Cuerda y manecillas
ratchet_teeth | 36# | 20..60/1 | Ratchet wheel | Rueda de trinquete | Its click stands on the train bridge | Su trinquete va sobre el puente de rodaje
ratchet_module | 1.4 | 0.6..3/0.1 | Its module | Su módulo | The same as the ratchet wheel's | El mismo de la rueda de trinquete
minute_distance | 28.8 | 8..80/0.1 | Centre to minute wheel | Centro a rueda de minutos | From the motion work, under the dial | Del rodaje de las manecillas, bajo la carátula
post_dia | 3 | 1..10/0.1 | Minute wheel's post | Poste de la rueda de minutos | Pressed into the main plate from below | A presión en la platina, por debajo
#body | Plates | Platinas
thickness | 5 | 2..14/0.5 | Plate thickness | Espesor de las platinas | Main plate and clock plates | Platina y platinas verticales
bridge | 4 | 2..12/0.5 | Bridge thickness | Espesor de los puentes | Bridges and cock | Puentes de rodaje, áncora y volante
between | 26 | 12..90/1 | Between plates | Entre platinas | Room for the wheels | Lugar para las ruedas
pivot_dia | 2 | 0.8..8/0.1 | Pivot holes | Orificios de pivote | For the train | Del rodaje
jewel_dia | 10 | 4..30/0.5 | Jewel seats | Asientos de rubí | For the escapement and the balance | Del escape y del volante
screw_dia | 3.5 | 1.5..10/0.5 | Screws | Tornillos | They hold bridges and pillars | Sujetan puentes y pilares
"""
RULES = """
lever_distance + balance_distance >= balance_dia / 2 + 30 ;; The balance would reach the escape wheel's arbor ;; El volante llegaría al eje de la rueda de escape
balance_distance >= balance_dia / 2 + jewel_dia / 2 + 3 ;; The balance would cover the lever's bridge ;; El volante taparía el puente del áncora
jewel_dia >= pivot_dia + 2 ;; The jewel seats are too small for these pivots ;; Los asientos de rubí son muy chicos para estos pivotes
module * (fourth_teeth + escape_leaves) / 2 >= jewel_dia + pivot_dia + 4 ;; The escape wheel's jewel is too close to the fourth wheel's hole ;; El rubí de la rueda de escape queda muy cerca del orificio de la cuarta
centre_leaves + barrel_teeth - centre_teeth >= 5 + 2 * pivot_dia / module ;; The centre wheel would touch the barrel's arbor: give the barrel more teeth or the centre wheel fewer ;; La rueda de centro tocaría el árbol del barrilete: pon más dientes en el barrilete o menos en la de centro
third_leaves + centre_teeth - third_teeth >= 4 + pivot_dia / module ;; The third wheel would touch the centre arbor ;; La rueda tercera tocaría el eje de centro
0.87 * lever_distance + pivot_dia / 2 + 0.6 * module + 0.5 <= module * (fourth_teeth + escape_leaves) / 2 ;; The escape wheel would touch the fourth arbor: use a smaller escapement or more teeth ;; La rueda de escape tocaría el eje de la cuarta: usa un escape menor o más dientes
fourth_leaves + third_teeth - fourth_teeth >= 4 + pivot_dia / module ;; The fourth wheel would touch the third arbor ;; La rueda cuarta tocaría el eje de la tercera
0.59 * ratchet_module * ratchet_teeth + 3.5 * ratchet_module + pivot_dia + 3 <= module * (barrel_teeth + centre_leaves) / 2 ;; The click would stand on the centre arbor: use a smaller ratchet wheel ;; El trinquete quedaría sobre el eje de centro: usa una rueda de trinquete menor
ratchet_module * ratchet_teeth >= 6 * pivot_dia + 4 ;; The ratchet wheel is too small for the barrel's arbor ;; La rueda de trinquete es muy chica para el árbol del barrilete
minute_distance >= post_dia + 2 * pivot_dia + 4 ;; The minute wheel's post is too close to the centre arbor ;; El poste de la rueda de minutos queda muy cerca del eje de centro
minute_distance <= module * (barrel_teeth + centre_leaves) / 2 ;; The minute wheel's post would leave the plate ;; El poste de la rueda de minutos se saldría de la platina
module * (centre_teeth + third_leaves) / 2 >= 4 * screw_dia + 6 ;; The holes are too close for these screws ;; Los orificios quedan muy cerca para estos tornillos
between >= 6 * module + 4 ;; There is no room for the wheels between the plates ;; No caben las ruedas entre las platinas
lever_distance >= jewel_dia + 6 ;; The two jewels of the escapement are too close ;; Los dos rubíes del escape quedan muy cerca
barrel_teeth + centre_leaves >= 0.75 * (centre_teeth + third_leaves) ;; The first wheel is too small for this layout ;; La primera rueda es muy chica para este acomodo
screw_dia <= 0.9 * thickness + 1 ;; The screws are too large for these plates ;; Los tornillos son muy grandes para estas platinas
"""
PRESETS = """
clock | clock_plate | Clock, module two | Reloj de péndulo, módulo dos | module=2, between=50, thickness=4, pivot_dia=3, screw_dia=4
side-lever | main_plate | Watch with a side lever | Reloj con áncora en escuadra | lever_bend=90
"""
IFACES = """
train_holes | Train holes | Orificios del rodaje | bolt_pattern | module, barrel_teeth, centre_leaves, centre_teeth, third_leaves, third_teeth, fourth_leaves, fourth_teeth, escape_leaves | clock-gears
jewel_seats | Jewel seats | Asientos de rubí | socket | jewel_dia, lever_distance, balance_distance | jewel-bearing
bridge_screws | Bridge screws | Tornillos de los puentes | threaded_socket | screw_dia, between
click_seat | Click's seat | Lugar del trinquete | bolt_pattern | ratchet_teeth, ratchet_module | clock-arbors
minute_post | Minute wheel's post | Poste de la rueda de minutos | socket | minute_distance, post_dia | motion-work, clock-arbors
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer. The watch's parts share one frame: the centre wheel's arbor at the origin, the main plate's upper face on z = 0 and the bridges over it, where they work. The clock's parts share another: the centre arbor at the origin, the first wheel straight below and the train straight up; the plate and the pillar both stand on z = 0.",
         "milímetros, +z hacia quien mira. Las piezas del reloj de pulso comparten un marco: el eje de la rueda de centro en el origen, la cara superior de la platina en z = 0 y los puentes encima, donde trabajan. Las del reloj de péndulo comparten otro: el eje del centro en el origen, la primera rueda derecho abajo y el rodaje derecho arriba; la platina y el pilar descansan en z = 0.")
FIT = ("""
**Where the holes are.** Two wheels in mesh stand `module * (teeth + leaves) / 2` apart. That gives the four distances of the train; `lever_distance` and `balance_distance` are the two that `lever-escapement` states in its own README, and `lever_bend` is its `bend`. The angles are found each time: the part folds the train into the smallest circle round the centre wheel in which no wheel covers another's arbor and the balance swings clear of the barrel. Change a wheel and the layout may turn over; it is the same layout for the same numbers.

With ninety teeth driving twelve leaves, eighty driving ten, and eighty driving eight, the centre turns once an hour, the fourth wheel sixty times and the escape wheel six hundred. A fifteen-tooth escape wheel then lets 18,000 beats an hour pass.

**The watch.** The train bridge's feet and the cock's foot stand on the main plate and take two screws each; two steady pins would keep them from shifting. The jewels are `jewel-bearing`, pressed in. The ratchet wheel turns over the bridge on the barrel's arbor; the bridge has the holes for its click and the click's spring, both in `clock-arbors`. On the dial side the main plate takes the post of the minute wheel. A lever with its fork at a right angle to its pallets makes the plate smaller: a straight one puts escape wheel, lever and balance in one line.

**The clock.** Use the clock plate twice, the second one turned to face the first, with four pillars at the corners. In a clock the escape wheel stands at the top and the pallets go over it.
""", """
**Dónde van los orificios.** Dos ruedas engranadas quedan a `module * (dientes + hojas del piñón) / 2`. Eso da las cuatro distancias del rodaje; `lever_distance` y `balance_distance` son las dos que `lever-escapement` da en su propio README, y `lever_bend` es su `bend`. Los ángulos se buscan cada vez: la pieza dobla el rodaje en el círculo más pequeño alrededor de la rueda de centro en el que ninguna rueda tapa el eje de otra y el volante gira sin tocar el barrilete. Si cambias una rueda, el acomodo puede voltearse; con los mismos números siempre es el mismo.

Con noventa dientes que mueven doce, ochenta que mueven diez, y ochenta que mueven ocho, el centro da una vuelta por hora, la rueda cuarta sesenta y la de escape seiscientas. Una rueda de escape de quince dientes deja pasar entonces 18 000 golpes por hora.

**El reloj de pulso.** Los pies del puente de rodaje y el del volante descansan en la platina y llevan dos tornillos cada uno; dos pernos de posición evitarían que se muevan. Los rubíes son `jewel-bearing`, a presión. La rueda de trinquete gira sobre el puente, en el árbol del barrilete; el puente trae los orificios del trinquete y de su muelle, los dos en `clock-arbors`. Del lado de la carátula, la platina recibe el poste de la rueda de minutos. Un áncora con la horquilla en escuadra hace más chica la platina: una recta pone en línea la rueda de escape, el áncora y el volante.

**El reloj de péndulo.** Usa la platina vertical dos veces, la segunda volteada hacia la primera, con cuatro pilares en las esquinas. En un reloj de péndulo la rueda de escape queda arriba y las paletas van encima.
""")
CODE = '''
D1 = module * (barrel_teeth + centre_leaves) / 2.0
D2 = module * (centre_teeth + third_leaves) / 2.0
D3 = module * (third_teeth + fourth_leaves) / 2.0
D4 = module * (fourth_teeth + escape_leaves) / 2.0
ROOM = between


def step_from(point, distance, degrees):
    a = math.radians(degrees)
    return (point[0] + distance * math.cos(a), point[1] + distance * math.sin(a))


REACH = {"barrel": module * (0.5 * barrel_teeth + 1.5), "centre": module * (0.5 * centre_teeth + 1.5), "third": module * (0.5 * third_teeth + 1.5),
         "fourth": module * (0.5 * fourth_teeth + 1.5), "escape": 0.9 * lever_distance, "lever": 0.5 * jewel_dia, "balance": 0.5 * balance_dia}
ARBOR = 0.5 * pivot_dia + 0.6 * module
STEPS = [("fourth", "third", D3), ("barrel", "centre", D1), ("escape", "fourth", D4), ("lever", "escape", lever_distance), ("balance", "lever", balance_distance)]
MESH = [{"barrel", "centre"}, {"centre", "third"}, {"third", "fourth"}, {"fourth", "escape"}, {"escape", "lever"}]


def clear(name, spot, placed):
    """No wheel over another's arbor, and the balance past the barrel."""
    for other, there in placed.items():
        apart = math.hypot(spot[0] - there[0], spot[1] - there[1])
        if {name, other} == {"barrel", "balance"} and apart < REACH[name] + REACH[other]:
            return False
        if {name, other} not in MESH and apart < ARBOR + max(REACH[name] if name != "lever" else 0.0, REACH[other] if other != "lever" else 0.0):
            return False
    return True


def heading(start, end):
    return math.degrees(math.atan2(end[1] - start[1], end[0] - start[0]))


def lever_foot(escape, lever):
    """The lever's bridge stands beside the lever, half way between its fork and the pallet arm that is farther from it."""
    side = 0.5 * lever_bend - 60.0 if lever_bend >= 0 else 0.5 * lever_bend + 60.0
    return step_from(lever, 0.5 * jewel_dia + 1.5 * screw_dia + 4.0, heading(escape, lever) + side)


def foot_clear(placed):
    foot = lever_foot(placed["escape"], placed["lever"])
    return all(math.hypot(foot[0] - placed[k][0], foot[1] - placed[k][1]) >= REACH[k] + 1.1 * screw_dia for k in ("barrel", "centre", "third", "fourth"))


def fold(placed, best, every=12):
    """The train folded round the centre wheel into the smallest circle: every angle is tried, near ones first."""
    if len(placed) == 7:
        return (placed, max(math.hypot(*placed[k]) + REACH[k] for k in placed)) if foot_clear(placed) else (None, best)
    name, origin, distance = STEPS[len(placed) - 2]
    if name == "balance":                     # the lever's own shape says where
        spots = [step_from(placed[origin], distance, heading(placed["escape"], placed["lever"]) + lever_bend)]
    else:
        spots = [step_from(placed[origin], distance, a) for a in range(0, 360, every)]
    kept = None
    for spot in sorted(spots, key=lambda q: math.hypot(*q)):
        if math.hypot(*spot) + REACH[name] >= best:
            break
        if clear(name, spot, placed):
            found, size = fold({**placed, name: spot}, best, every)
            if found and size < best:
                kept, best = found, size
    return kept, best


# The watch. The centre wheel's arbor is the origin and the third wheel lies to its right.
CENTRE = (0.0, 0.0)
START = {"centre": CENTRE, "third": (D2, 0.0)}
FOLDED, _ = fold(START, 1e9)
if FOLDED is None:                      # finer steps
    FOLDED, _ = fold(START, 1e9, 5)
SPOTS = FOLDED
if SPOTS is None:                       # nothing clears: the plain spiral
    SPOTS = dict(START)
    for (wheel, origin, distance), degrees in zip(STEPS, (241.0, 60.0, 184.0, 207.0, 207.0 + lever_bend)):
        SPOTS[wheel] = step_from(SPOTS[origin], distance, degrees)
BARREL, THIRD, FOURTH, ESCAPE, LEVER, BALANCE = (SPOTS[k] for k in ("barrel", "third", "fourth", "escape", "lever", "balance"))
LEVER_FEET = [lever_foot(ESCAPE, LEVER)]
HOLES = [CENTRE, THIRD, FOURTH]
JEWELS = [ESCAPE, LEVER, BALANCE]
WIDE = max(3.0 * screw_dia, 2.4 * pivot_dia + 6.0)
MIDDLE = CENTRE
RADIUS = 1.5 * WIDE + max(max(math.hypot(*SPOTS[k]) + REACH[k] for k in SPOTS), math.hypot(*LEVER_FEET[0]))


def outward(point, far):
    """From `point` away from the middle of the plate, out to the radius `far`."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0])
    return (MIDDLE[0] + far * math.cos(a), MIDDLE[1] + far * math.sin(a))


EDGE = RADIUS - 0.62 * WIDE
FEET = [outward(BARREL, EDGE), outward(THIRD, EDGE), outward(FOURTH, EDGE)]
NEAR = math.degrees(2.8 * WIDE / EDGE)        # two feet need this much of the edge between them
TURNED = (heading(CENTRE, FOURTH) - heading(CENTRE, THIRD) + 180.0) % 360.0 - 180.0
if abs(TURNED) < NEAR:
    FEET[2] = step_from(CENTRE, EDGE, heading(CENTRE, THIRD) + math.copysign(NEAR, TURNED))
FOOT = outward(BALANCE, EDGE)


def beside(point, way):
    """Two screws in a foot, one on each side along the plate's edge."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0]) + way * 0.75 * WIDE / EDGE
    return (MIDDLE[0] + EDGE * math.cos(a), MIDDLE[1] + EDGE * math.sin(a))


# The ratchet wheel's click stands on the web from barrel to centre, its spring's screw beside it, as `clock-arbors` draws them.
CLICK_ARM = max(2.4 * ratchet_module, 3.0)
CLICK_TIP = math.hypot(ratchet_module * (0.5 * ratchet_teeth + 0.85), 0.2 * ratchet_module)
CLICK_LONG = max(0.62 * CLICK_TIP, 7.0 * ratchet_module)
CLICK_PLACES = [(CLICK_TIP + 0.5 * CLICK_ARM + 0.3 * ratchet_module, -CLICK_LONG), (CLICK_TIP + 3.7 * CLICK_ARM + 0.3 * ratchet_module, -0.35 * CLICK_LONG)]
CLICK_TURN = heading(BARREL, CENTRE) - math.degrees(math.atan2(CLICK_PLACES[0][1], CLICK_PLACES[0][0]))
CLICK, CLICK_FOOT = [(BARREL[0] + x, BARREL[1] + y) for x, y in turn(CLICK_PLACES, CLICK_TURN)]


def lonely(distance):
    """The spot at this distance from the centre that is farthest from every other hole."""
    others = [THIRD, FOURTH, ESCAPE, LEVER, BALANCE, BARREL] + LEVER_FEET
    return max([step_from(CENTRE, distance, a) for a in range(0, 360, 15)], key=lambda q: min(math.hypot(q[0] - o[0], q[1] - o[1]) for o in others))


MINUTE = lonely(minute_distance)


def pierced(body, points, diameter):
    for x, y in points:
        body = drill(body, diameter, x, y)
    return body


def main_plate():
    body = disc(2.0 * RADIUS, thickness, -thickness, *MIDDLE)
    body = pierced(body, HOLES, pivot_dia)
    body = drill(body, 2.2 * pivot_dia, *BARREL)
    body = pierced(body, JEWELS, jewel_dia)
    small = 0.8 * screw_dia
    for foot in FEET + [FOOT]:
        body = pierced(body, [beside(foot, -1.0), beside(foot, 1.0)], small)
    return drill(pierced(body, LEVER_FEET, small), post_dia, *MINUTE)


def foot_block(foot):
    """A foot from the plate up through the bridge, long enough for two screws."""
    return capsule(beside(foot, -1.0), beside(foot, 1.0), 1.15 * WIDE, ROOM + bridge)


def train_bridge():
    web = 1.2 * WIDE
    paths = [(FEET[0], BARREL), (BARREL, CENTRE), (CENTRE, THIRD), (THIRD, FEET[1]), (THIRD, FOURTH), (FOURTH, FEET[2]), (FOURTH, ESCAPE)]
    body = disc(1.5 * WIDE, bridge, ROOM, *BARREL).union(disc(jewel_dia + 1.1 * WIDE, bridge, ROOM, *ESCAPE))
    for a, b in paths:
        body = body.union(capsule(a, b, web, bridge, ROOM))
    body = body.union(capsule(CLICK, CLICK_FOOT, 0.8 * web, bridge, ROOM))
    for foot in FEET:
        body = body.union(foot_block(foot))
        body = pierced(body, [beside(foot, -1.0), beside(foot, 1.0)], screw_dia)
    body = pierced(body, [CLICK, CLICK_FOOT], 0.55 * CLICK_ARM)
    return drill(drill(pierced(body, HOLES, pivot_dia), 2.2 * pivot_dia, *BARREL), jewel_dia, *ESCAPE)


def balance_cock():
    body = capsule(FOOT, BALANCE, 1.3 * WIDE, bridge, ROOM).union(disc(jewel_dia + 1.1 * WIDE, bridge, ROOM, *BALANCE)).union(foot_block(FOOT))
    body = pierced(body, [beside(FOOT, -1.0), beside(FOOT, 1.0)], screw_dia)
    return drill(body, jewel_dia, *BALANCE)


LOW = 0.42 * between                          # the lever's bridge is lower: the balance swings over it


def lever_bridge():
    foot = LEVER_FEET[0]
    body = capsule(LEVER, foot, 1.9 * screw_dia, 0.75 * bridge, LOW).union(disc(jewel_dia + 5.0, 0.75 * bridge, LOW, *LEVER))
    body = body.union(disc(2.2 * screw_dia, LOW + 0.75 * bridge, 0.0, *foot))
    return drill(drill(body, screw_dia, *foot), jewel_dia, *LEVER)


# The clock: the same distances, straight up.
HEIGHTS = [-D1, 0.0, D2, D2 + D3, D2 + D3 + D4]
CORNER = 1.6 * WIDE
HALF_WIDE = 0.34 * (HEIGHTS[-1] - HEIGHTS[0])
LOWEST, HIGHEST = HEIGHTS[0] - 1.8 * WIDE - 0.18 * module * barrel_teeth, HEIGHTS[-1] + 0.5 * module * fourth_teeth


def clock_plate():
    body = (cq.Workplane("XY").rect(2.0 * HALF_WIDE, HIGHEST - LOWEST).extrude(thickness).edges("|Z").fillet(0.5 * CORNER)
            .translate((0, (HIGHEST + LOWEST) / 2.0, 0)))
    body = drill(body, 2.5 * pivot_dia, 0.0, HEIGHTS[0])
    body = drill(body, 1.6 * pivot_dia, 0.0, 0.0)
    body = pierced(body, [(0.0, y) for y in HEIGHTS[2:]], pivot_dia)
    for x in (-1.0, 1.0):
        for y in (LOWEST + 0.6 * CORNER, HIGHEST - 0.6 * CORNER):
            body = drill(body, screw_dia, x * (HALF_WIDE - 0.6 * CORNER), y)
    return body


def pillar():
    r = 1.15 * screw_dia
    waist = 0.72 * r
    ring = 0.06 * between
    body = turned([(0.0, 0.0), (r, 0.0), (r, 2.0 * ring), (waist, 3.0 * ring), (0.8 * r, 0.5 * between), (waist, between - 3.0 * ring), (r, between - 2.0 * ring), (r, between), (0.0, between)])
    return drill(body, 0.8 * screw_dia)
'''
