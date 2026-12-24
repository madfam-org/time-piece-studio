NAME = ("Movement Plates", "Platinas")
DESC = ("What holds a movement together and every arbor at its true distance from the next. For a watch, a round main plate with a train bridge and a balance cock; for a clock, two upright plates held apart by pillars. The holes are not placed by hand: each one follows from the teeth and the module of the wheels it must keep in mesh.",
        "Lo que mantiene unida una máquina y a cada eje a su distancia exacta del siguiente. Para un reloj de pulso, una platina redonda con su puente de rodaje y su puente de volante; para uno de péndulo, dos platinas verticales separadas por pilares. Los orificios no se ponen a mano: cada uno sale de los dientes y el módulo de las ruedas que debe mantener engranadas.")
BENEFIT = ("The plate is where most first clocks fail. Change a wheel here and its hole moves with it.",
           "En la platina fallan casi todos los primeros relojes. Cambia una rueda aquí y su orificio se mueve con ella.")
TAGS = ["movement-plate", "bridge", "balance-cock", "pillar", "going-train", "clock", "watch"]
MODES = """
main_plate | Main plate | Platina | #c9ccd1 | Round, for a watch: barrel, four wheels, lever and balance | Redonda, para reloj de pulso: barrilete, cuatro ruedas, áncora y volante
train_bridge | Train bridge | Puente de rodaje | #b4bac2 | Holds the upper pivots of barrel and train | Sostiene los pivotes de arriba del barrilete y el rodaje
balance_cock | Balance cock | Puente de volante | #a9b0b8 | One foot, one arm, one jewel: the balance hangs under it | Un pie, un brazo, un rubí: debajo cuelga el volante
lever_bridge | Lever bridge | Puente de áncora | #9aa2ab | The small bridge over the lever | El puente pequeño sobre el áncora
clock_plate | Clock plate | Platina de reloj de péndulo | #d8b866 | Upright, for a clock: great wheel at the bottom, escape wheel at the top | Vertical, para reloj de péndulo: la rueda mayor abajo, la de escape arriba
pillar | Pillar | Pilar | #b98f3e | Keeps the two clock plates apart | Separa las dos platinas del reloj de péndulo
"""
PARAMS = """
#train | Going train | Rodaje
module | 1 | 0.5..3/0.1 | Module | Módulo | Pitch diameter over teeth | Diámetro primitivo entre dientes
barrel_teeth | 80# | 48..120/1 | First wheel | Primera rueda | Barrel or great wheel | Barrilete o rueda mayor
centre_leaves | 10# | 6..16/1 | Its pinion | Su piñón | On the centre wheel's arbor | En el eje de la rueda de centro
centre_teeth | 80# | 40..120/1 | Centre wheel | Rueda de centro | Turns once an hour | Da una vuelta por hora
third_leaves | 10# | 6..16/1 | Third pinion | Piñón tercero | Driven by the centre wheel | Lo mueve la rueda de centro
third_teeth | 75# | 40..120/1 | Third wheel | Rueda tercera | Between centre and seconds | Entre el centro y los segundos
fourth_leaves | 10# | 6..16/1 | Fourth pinion | Piñón cuarto | Driven by the third wheel | Lo mueve la rueda tercera
fourth_teeth | 80# | 40..120/1 | Fourth wheel | Rueda cuarta | Turns once a minute | Da una vuelta por minuto
escape_leaves | 8# | 6..16/1 | Escape pinion | Piñón de escape | Driven by the fourth wheel | Lo mueve la rueda cuarta
#escapement | Escapement | Escape
lever_distance | 46.2 | 20..100/0.1 | Escape to lever | Escape a áncora | From the drawing of the escapement | Sale del dibujo del escape
balance_distance | 66 | 30..160/0.1 | Lever to balance | Áncora a volante | From the drawing of the escapement | Sale del dibujo del escape
balance_dia | 74 | 30..170/1 | Room for the balance | Lugar del volante | With its screws | Con sus tornillos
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
module * (centre_teeth + third_leaves) / 2 >= 4 * screw_dia + 6 ;; The holes are too close for these screws ;; Los orificios quedan muy cerca para estos tornillos
between >= 6 * module + 4 ;; There is no room for the wheels between the plates ;; No caben las ruedas entre las platinas
lever_distance >= jewel_dia + 6 ;; The two jewels of the escapement are too close ;; Los dos rubíes del escape quedan muy cerca
barrel_teeth + centre_leaves >= 0.75 * (centre_teeth + third_leaves) ;; The first wheel is too small for this layout ;; La primera rueda es muy chica para este acomodo
screw_dia <= 0.9 * thickness + 1 ;; The screws are too large for these plates ;; Los tornillos son muy grandes para estas platinas
"""
PRESETS = """
clock | clock_plate | Clock, module two | Reloj de péndulo, módulo dos | module=2, between=50, thickness=4, pivot_dia=3, screw_dia=4
"""
IFACES = """
train_holes | Train holes | Orificios del rodaje | bolt_pattern | module, barrel_teeth, centre_leaves, centre_teeth, third_leaves, third_teeth, fourth_leaves, fourth_teeth, escape_leaves | clock-gears
jewel_seats | Jewel seats | Asientos de rubí | socket | jewel_dia, lever_distance, balance_distance | jewel-bearing
bridge_screws | Bridge screws | Tornillos de los puentes | threaded_socket | screw_dia, between
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer. The watch's parts share one frame: the centre wheel's arbor at the origin, the main plate's upper face on z = 0 and the bridges over it, where they work. The clock's parts share another: the centre arbor at the origin, the first wheel straight below and the train straight up; the plate and the pillar both stand on z = 0.",
         "milímetros, +z hacia quien mira. Las piezas del reloj de pulso comparten un marco: el eje de la rueda de centro en el origen, la cara superior de la platina en z = 0 y los puentes encima, donde trabajan. Las del reloj de péndulo comparten otro: el eje del centro en el origen, la primera rueda derecho abajo y el rodaje derecho arriba; la platina y el pilar descansan en z = 0.")
FIT = ("""
**Where the holes are.** Two wheels in mesh stand `module * (teeth + leaves) / 2` apart. That gives the four distances of the train; `lever_distance` and `balance_distance` are the two that `lever-escapement` states in its own README. The angles are chosen so that everything fits in a circle: the train folds round the centre and the balance comes back beside the barrel.

With eighty teeth driving ten leaves, seventy-five driving ten, and eighty driving eight, the centre turns once an hour, the fourth wheel sixty times and the escape wheel six hundred. A fifteen-tooth escape wheel then lets 18,000 beats an hour pass.

**The watch.** The train bridge's feet and the cock's foot stand on the main plate and take two screws each; two steady pins would keep them from shifting. The jewels are `jewel-bearing`, pressed in.

**The clock.** Use the clock plate twice, the second one turned to face the first, with four pillars at the corners. In a clock the escape wheel stands at the top and the pallets go over it.
""", """
**Dónde van los orificios.** Dos ruedas engranadas quedan a `module * (dientes + hojas del piñón) / 2`. Eso da las cuatro distancias del rodaje; `lever_distance` y `balance_distance` son las dos que `lever-escapement` da en su propio README. Los ángulos se eligen para que todo quepa en un círculo: el rodaje se dobla alrededor del centro y el volante regresa junto al barrilete.

Con ochenta dientes que mueven diez, setenta y cinco que mueven diez, y ochenta que mueven ocho, el centro da una vuelta por hora, la rueda cuarta sesenta y la de escape seiscientas. Una rueda de escape de quince dientes deja pasar entonces 18 000 golpes por hora.

**El reloj de pulso.** Los pies del puente de rodaje y el del volante descansan en la platina y llevan dos tornillos cada uno; dos pernos de posición evitarían que se muevan. Los rubíes son `jewel-bearing`, a presión.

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


def meet(a, ra, b, rb, left):
    """The point at `ra` from a and `rb` from b, on the left or the right of the way from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = math.hypot(dx, dy)
    far_ = max(abs(ra - rb) + 0.01, min(far, ra + rb - 0.01))
    along = (ra * ra - rb * rb + far_ * far_) / (2.0 * far_)
    up = math.sqrt(max(0.0, ra * ra - along * along)) * (1.0 if left else -1.0)
    return (a[0] + (along * dx - up * dy) / far, a[1] + (along * dy + up * dx) / far)


# The watch: centre at the origin, barrel up and to the right, the train going round to the left and down.
CENTRE = (0.0, 0.0)
BARREL = step_from(CENTRE, D1, 60.0)
THIRD = step_from(CENTRE, D2, 172.0)
FOURTH = step_from(THIRD, D3, -58.0)
ESCAPE = step_from(FOURTH, D4, -8.0)
LEVER = step_from(ESCAPE, lever_distance, 28.0)
BALANCE = step_from(LEVER, balance_distance, 62.0)
HOLES = [CENTRE, THIRD, FOURTH]
JEWELS = [ESCAPE, LEVER, BALANCE]
WIDE = max(3.0 * screw_dia, 2.4 * pivot_dia + 6.0)


def around_all():
    """The smallest circle, by steps, that keeps every wheel inside the plate."""
    spots = [(BARREL, 0.5 * module * barrel_teeth + 2.0 * module), (THIRD, 0.5 * module * third_teeth), (FOURTH, 0.5 * module * fourth_teeth), (BALANCE, balance_dia / 2.0 + 2.0), (ESCAPE, lever_distance)]
    x = y = 0.0
    for i in range(400):
        far = max(spots, key=lambda s: math.hypot(s[0][0] - x, s[0][1] - y) + s[1])
        x, y = x + (far[0][0] - x) / (i + 2.0), y + (far[0][1] - y) / (i + 2.0)
    return (x, y), max(math.hypot(s[0][0] - x, s[0][1] - y) + s[1] for s in spots) + 1.5 * WIDE


MIDDLE, RADIUS = around_all()


def outward(point, far):
    """From `point` away from the middle of the plate, out to the radius `far`."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0])
    return (MIDDLE[0] + far * math.cos(a), MIDDLE[1] + far * math.sin(a))


EDGE = RADIUS - 0.62 * WIDE
FEET = [outward(BARREL, EDGE), outward(THIRD, EDGE), outward(FOURTH, EDGE)]
FOOT = outward(BALANCE, EDGE)


def beside(point, way):
    """Two screws in a foot, one on each side along the plate's edge."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0]) + way * 0.75 * WIDE / EDGE
    return (MIDDLE[0] + EDGE * math.cos(a), MIDDLE[1] + EDGE * math.sin(a))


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
    return pierced(body, LEVER_FEET, small)


def foot_block(foot):
    """A foot from the plate up through the bridge, long enough for two screws."""
    return capsule(beside(foot, -1.0), beside(foot, 1.0), 1.15 * WIDE, ROOM + bridge)


def train_bridge():
    web = 1.2 * WIDE
    paths = [(FEET[0], BARREL), (BARREL, CENTRE), (CENTRE, THIRD), (THIRD, FEET[1]), (THIRD, FOURTH), (FOURTH, FEET[2])]
    body = disc(1.5 * WIDE, bridge, ROOM, *BARREL)
    for a, b in paths:
        body = body.union(capsule(a, b, web, bridge, ROOM))
    for foot in FEET:
        body = body.union(foot_block(foot))
        body = pierced(body, [beside(foot, -1.0), beside(foot, 1.0)], screw_dia)
    return drill(pierced(body, HOLES, pivot_dia), 2.2 * pivot_dia, *BARREL)


def balance_cock():
    body = capsule(FOOT, BALANCE, 1.3 * WIDE, bridge, ROOM).union(disc(jewel_dia + 1.1 * WIDE, bridge, ROOM, *BALANCE)).union(foot_block(FOOT))
    body = pierced(body, [beside(FOOT, -1.0), beside(FOOT, 1.0)], screw_dia)
    return drill(body, jewel_dia, *BALANCE)


LOW = 0.42 * between                          # the lever's bridge is lower: the balance swings over it
LEVER_WAY = math.degrees(math.atan2(BALANCE[1] - LEVER[1], BALANCE[0] - LEVER[0])) - 90.0
LEVER_FEET = [step_from(LEVER, 0.5 * jewel_dia + 1.5 * screw_dia + 0.36 * lever_distance, LEVER_WAY)]


def lever_bridge():
    foot = LEVER_FEET[0]
    body = capsule(LEVER, foot, 2.2 * screw_dia, 0.75 * bridge, LOW).union(disc(jewel_dia + 5.0, 0.75 * bridge, LOW, *LEVER))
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
