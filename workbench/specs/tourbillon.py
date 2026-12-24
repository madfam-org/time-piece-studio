NAME = ("Tourbillon", "Torbellino")
DESC = ("A cage that carries balance, lever and escape wheel round and round, so that no position lasts long enough to spoil the rate. The escape wheel's pinion rolls on a wheel that stands still, and that is what drives it. With a toothed cage for a carousel, and an outer cage that turns the whole thing about a second axis.",
        "Una jaula que lleva dando vueltas al volante, al áncora y a la rueda de escape, para que ninguna posición dure lo bastante como para echar a perder la marcha. El piñón de la rueda de escape rueda sobre una rueda quieta, y eso es lo que lo mueve. Con una jaula dentada para un carrusel, y una jaula exterior que gira todo sobre un segundo eje.")
BENEFIT = ("Takes apart the most admired mechanism in a watch, so that anyone can turn it slowly and see that it is a wheel rolling round another.",
           "Desarma el mecanismo más admirado de un reloj, para que cualquiera pueda girarlo despacio y ver que es una rueda que gira alrededor de otra.")
TAGS = ["tourbillon", "carousel", "karrusel", "cage", "fixed-wheel", "double-axis", "watch", "escapement"]
MODES = """
cage_base | Cage base | Base de la jaula | #5a7ba6 | Three pillars, an arm for the escapement and the pinion that turns it all | Tres pilares, un brazo para el escape y el piñón que lo gira todo
cage_bridge | Cage bridge | Puente de la jaula | #7f9cc0 | Closes the cage from above | Cierra la jaula por arriba
escape_pinion | Escape pinion | Piñón de escape | #c0504d | Rolls round the fixed wheel | Rueda alrededor de la rueda fija
fixed_wheel | Fixed wheel | Rueda fija | #d1a24a | Screwed down on three feet; it never turns | Atornillada en tres pies; nunca gira
tourbillon_bridge | Bridge | Puente | #a7b0ba | Holds the cage's upper pivot | Sostiene el pivote superior de la jaula
carousel_base | Carousel base | Base del carrusel | #6f8f76 | The same base with teeth round its rim | La misma base con dientes en la orilla
outer_cage | Outer cage | Jaula exterior | #7c6a9c | Turns the tourbillon about a second axis | Gira el torbellino sobre un segundo eje
still_crown | Still crown | Corona quieta | #e0bd6b | As the outer cage turns, the inner one rolls on it | Al girar la jaula exterior, la interior rueda en ella
"""
PARAMS = """
#escapement | Escapement | Escape
escape_at | 71.2 | 40..200/0.1 | To the escape wheel | A la rueda de escape | From the balance's axis | Desde el eje del volante
lever_at | 42.3 | 20..150/0.1 | To the lever | Al áncora | From the balance's axis | Desde el eje del volante
cage_height | 34 | 14..100/1 | Inside height | Altura interior | Between base and bridge | Entre la base y el puente
#wheels | Wheels | Ruedas
fixed_teeth | 80# | 48..120/1 | Fixed wheel | Rueda fija | Teeth | Dientes
leaves | 8# | 6..12/1 | Escape pinion | Piñón de escape | Leaves | Alas
drive_leaves | 14# | 10..24/1 | Cage pinion | Piñón de la jaula | Leaves | Alas
rim_teeth | 132# | 80..200/1 | Carousel | Carrusel | Teeth round its rim | Dientes en su orilla
#make | Making | Fabricación
thickness | 3 | 1.6..8/0.1 | Thickness | Espesor | Of plates and wheels | De placas y ruedas
gap | 0.6 | 0.3..2/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
post_dia | 2 | 1.2..6/0.1 | Pivots | Pivotes | Of balance, lever and escape wheel | Del volante, del áncora y de la rueda de escape
play | 0.15 | 0.05..0.4/0.05 | Play | Juego | Of all pivots | De todos los pivotes
"""
RULES = """
lever_at <= 0.72 * escape_at ;; The lever's arbor lies too near the escape wheel ;; El eje del áncora queda muy cerca de la rueda de escape
lever_at >= 0.4 * escape_at ;; The lever's arbor lies too near the balance ;; El eje del áncora queda muy cerca del volante
rim_teeth >= 1.45 * (fixed_teeth + leaves) ;; The escape wheel would reach past the carousel's teeth: give it more ;; La rueda de escape saldría de los dientes del carrusel: ponle más
rim_teeth <= 1.75 * (fixed_teeth + leaves) ;; The carousel is needlessly wide ;; El carrusel es demasiado ancho
drive_leaves * escape_at / (fixed_teeth + leaves) >= 2.2 * post_dia + 5 ;; The cage pinion is too small for its axis: give it more leaves ;; El piñón de la jaula es muy chico para su eje: ponle más alas
(leaves - 3.5) * escape_at / (fixed_teeth + leaves) >= 0.5 * post_dia + 0.6 ;; The escape pinion is too small for its arbor ;; El piñón de escape es muy chico para su eje
drive_leaves <= 0.4 * fixed_teeth ;; The cage pinion would touch the fixed wheel's feet ;; El piñón de la jaula tocaría los pies de la rueda fija
escape_at >= 16 * thickness ;; The parts are too thick for this cage ;; Las piezas son muy gruesas para esta jaula
0.5 * cage_height >= 3 * thickness ;; The cage is too low for its parts ;; La jaula es muy baja para sus piezas
cage_height <= 0.8 * escape_at ;; The cage is too tall for its width ;; La jaula es muy alta para su ancho
"""
PRESETS = """
carousel | carousel_base | Carousel | Carrusel | rim_teeth=150
large | cage_base | For the large escapement | Para el escape grande | escape_at=112, lever_at=65.8, cage_height=50, thickness=4, post_dia=3
"""
IFACES = """
escapement | Escapement axes | Ejes del escape | bolt_pattern | escape_at, lever_at, post_dia | lever-escapement
balance | Balance axis | Eje del volante | hinge | post_dia, cage_height | balance-and-spring
drive | Cage pinion | Piñón de la jaula | spline | drive_leaves, escape_at, fixed_teeth | clock-gears
plate | Feet | Pies | bolt_pattern | escape_at, post_dia | movement-plates
"""
PARTS = "clock_teeth clock_wheels clock_drives"
FRAME = ("millimetres, +z toward the viewer, the balance's axis at the origin, the upper face of the fixed wheel a gap below z = 0, where the cage's base begins. The escape wheel's arbor lies toward -y, the lever's on the same line. The outer cage turns about an axis along x.",
         "milímetros, +z hacia quien mira, el eje del volante en el origen, la cara superior de la rueda fija un poco debajo de z = 0, donde empieza la base de la jaula. El eje de la rueda de escape queda hacia -y, el del áncora en la misma línea. La jaula exterior gira sobre un eje a lo largo de x.")
FIT = ("""
**Inside the cage** go the wheel, lever and roller of `lever-escapement` and a balance from `balance-and-spring` with a rim smaller than `escape_at`. The distances fit the wheel of 50 mm with a 36 mm fork at the defaults, and the one of 80 mm with a 56 mm fork in the large preset. The spring's stud sits on the cage bridge.

**How it runs.** The train turns the small pinion under the cage. The cage carries the escape pinion round the fixed wheel, which makes it roll, and the escapement lets it go on one tooth at a time. With 80 and 8 teeth and an escape wheel of fifteen, the cage goes round once in 300 beats: one minute at five beats a second.

**A flying tourbillon** leaves out the upper bridge and gives the lower axis a longer bearing.

**A carousel** is driven at its rim. Let the central wheel turn too, on a tube of its own, and the cage may go round as slowly as you like.

**A second axis.** Screw the feet of the fixed wheel to the outer cage and use the carousel base. The still crown is held from outside, through the bore of the upright; when the outer cage turns, the rim rolls on the crown and the inner cage goes round as well.
""", """
**Dentro de la jaula** van la rueda, el áncora y el platillo de `lever-escapement` y un volante de `balance-and-spring` con un aro más chico que `escape_at`. Las distancias corresponden a la rueda de 50 mm con horquilla de 36 mm en los valores iniciales, y a la de 80 mm con horquilla de 56 mm en el ajuste grande. El pitón de la espiral va en el puente de la jaula.

**Cómo marcha.** El rodaje gira el piñón pequeño bajo la jaula. La jaula lleva el piñón de escape alrededor de la rueda fija, eso lo hace rodar, y el escape lo deja avanzar un diente a la vez. Con 80 y 8 dientes y una rueda de escape de quince, la jaula da una vuelta en 300 golpes: un minuto a cinco golpes por segundo.

**Un torbellino volante** no lleva el puente superior y su eje inferior tiene un cojinete más largo.

**Un carrusel** se mueve por la orilla. Si la rueda central también gira, en un tubo propio, la jaula puede dar la vuelta tan despacio como se quiera.

**Un segundo eje.** Se atornillan los pies de la rueda fija a la jaula exterior y se usa la base del carrusel. La corona quieta se sujeta desde afuera, a través del orificio del montante; cuando la jaula exterior gira, la orilla rueda en la corona y la jaula interior también da vueltas.
""")
CODE = '''
E = escape_at
T, G, H = thickness, gap, cage_height
HOLE = post_dia + play
M = 2.0 * E / (fixed_teeth + leaves)          # the module, so that pinion and fixed wheel meet
NECK = 2.2 * post_dia + 2.0                   # diameter of the cage's own axis
PIVOT = 0.8 * NECK
BOSS = 0.06 * E + HOLE                        # radius round a pivot hole
FLOOR = -2.0 * T - 3.0 * G                    # the plate that carries the fixed wheel's feet begins here, going down
UP = T + H                                    # the cage bridge begins here
OVER = UP + T + G                             # and here the tourbillon's own bridge
PILLARS = (90.0, 210.0, 330.0)
FEET = 0.62 * M * fixed_teeth / 2.0


def spider(z, ring):
    """Hub, three arms for the pillars and one for lever and escape wheel."""
    body = disc(0.36 * E, T, z).union(disc(2.0 * BOSS, T, z, 0.0, -lever_at)).union(disc(2.0 * BOSS, T, z, 0.0, -E))
    for a in PILLARS + (270.0,):
        body = body.union(capsule((0.0, 0.0), polar(E, a), 0.14 * E, T, z))
        if a != 270.0:
            body = body.union(disc(0.2 * E, T, z, *polar(E, a)))
    return body.union(tube(2.0 * E + 0.14 * E, 2.0 * E - 0.02 * E, T, z)) if ring else body


def bores(body):
    """Holes for the three pivots."""
    return drill(drill(drill(body, HOLE), HOLE, 0.0, -lever_at), HOLE, 0.0, -E)


def base(body, low):
    """Adds the pillars above and the cage's axis below, and drills the holes."""
    for a in PILLARS:
        x, y = polar(E, a)
        body = body.union(disc(0.12 * E, H + 0.5 * T, 0.5 * T, x, y)).union(disc(0.07 * E, 1.5 * T, UP - 0.5 * T, x, y))
    body = body.union(disc(NECK, 1.0 * T - low, low)).union(disc(PIVOT, T - (FLOOR - T), FLOOR - T))
    return bores(body)


def cage_base():
    low = -2.0 * T - 2.0 * G
    third = int(round(6.0 * drive_leaves))
    return base(spider(0.0, True).union(flat(clock_pinion_outline(drive_leaves, M, third), T, low)), low)


def carousel_base():
    """A crown of `crown_count()` teeth, or any clock pinion of the module, drives the rim."""
    rim = flat(clock_wheel_outline(rim_teeth, M, crown_count()), T).cut(disc(2.0 * E + 0.1 * E, T + 2.0, -1.0))
    body = spider(0.0, True).union(rim)
    return base(body, -T - 2.0 * G)


def cage_bridge():
    body = spider(UP, False).union(disc(NECK, 2.0 * T + G, UP))
    for a in PILLARS:
        body = drill(body, 0.07 * E + play, *polar(E, a))
    return bores(body)


SEAT = T + 0.2 * H                            # the escape wheel sits at this height


def escape_pinion():
    """Pinion below the base, a shoulder for the wheel, a pivot at the top. It is drawn in mesh."""
    phase = 270.0 + 180.0 + 180.0 / leaves + 270.0 * fixed_teeth / leaves
    body = flat(turn(clock_pinion_outline(leaves, M, fixed_teeth), phase), T, -G - T)
    body = body.union(disc(post_dia, UP + T + 0.5 * T, -0.5 * T - G)).union(disc(2.0 * post_dia, SEAT - T - 0.2, T + 0.2))
    return body.translate((0, -E, 0))


def fixed_wheel():
    rim = M * fixed_teeth / 2.0 - 1.9 * M
    hub = NECK / 2.0 + 0.6 + play
    body = flat(clock_wheel_outline(fixed_teeth, M, leaves), T, -G - T).cut(crossings(hub + 0.05 * E, rim - 0.07 * E, 3, 0.16 * E, T + 2.0, -G - T - 1.0))
    body = body.cut(disc(2.0 * hub, T + 2.0, -G - T - 1.0))
    for a in (0.0, 120.0, 240.0):
        x, y = polar(FEET, a)
        body = drill(body.union(disc(0.15 * E, -G - FLOOR, FLOOR, x, y)), HOLE, x, y)
    return body


WIDE = 1.5 * E                                # from the axis to the bridge's columns


def tourbillon_bridge():
    body = capsule((-WIDE, 0.0), (WIDE, 0.0), 0.2 * E, T, OVER).union(disc(0.34 * E, T, OVER))
    for s in (-1.0, 1.0):
        body = body.union(disc(0.2 * E, OVER - FLOOR + 0.5 * T, FLOOR, s * WIDE, 0.0))
        body = drill(body, 1.4 * HOLE, s * WIDE, 0.0)
    return drill(body, NECK + play)


def crown_count():
    """As many teeth as bring the second axis to the middle of the cage."""
    return int(round((H + T) / M))


CROWN = M * int(round((H + T) / M)) / 2.0     # its pitch radius
AXIS = T / 2.0 + CROWN                        # height of the second axis
RIM = M * rim_teeth / 2.0
BACK = RIM + 1.45 * M                         # the crown's teeth stand on this plane, pointing to the cage
PLATE = 1.2 * T                               # thickness behind them
TUBE = NECK + 3.0                             # the crown's tube, which passes through the upright
OUTER = BACK + PLATE + G                      # inner face of the uprights
CEILING = max(OVER, AXIS + CROWN + T / 2.0 + 1.0 + G)


def along_x(diameter, long, x):
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(long).translate((x, 0, AXIS))


def still_crown():
    """A tooth looks straight down at the rim, which has a gap there when the cage is as drawn."""
    n = crown_count()
    body = crown_teeth(n, CROWN - T / 2.0, CROWN + T / 2.0, 2.25 * M, 1.0 * M, 0.0, 0.4)
    body = body.union(disc(2.0 * CROWN + T + 2.0, PLATE, -PLATE)).union(disc(TUBE, PLATE + G + 4.0 * T, -PLATE - G - 4.0 * T))
    body = drill(body, PIVOT + play).rotate((0, 0, 0), (0, 1, 0), -90.0)
    first = 180.0 / n if n % 2 else 0.0
    return body.rotate((0, 0, 0), (1, 0, 0), 270.0 + first).translate((BACK, 0, AXIS))


def outer_cage():
    """A floor, a ceiling and two uprights; an axle on the left, a bore for the crown's tube on the right."""
    wall, wide = 1.5 * T, 0.36 * E
    span = 2.0 * (OUTER + wall)
    body = cq.Workplane("XY").box(span, wide, T, centered=(True, True, False)).translate((0, 0, FLOOR - T)).union(disc(2.0 * FEET + 0.24 * E, T, FLOOR - T))
    body = body.union(cq.Workplane("XY").box(span, 0.2 * E, T, centered=(True, True, False)).translate((0, 0, CEILING))).union(disc(0.34 * E, CEILING + T - OVER, OVER))
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("XY").box(wall, wide, CEILING + T - (FLOOR - T), centered=(True, True, False)).translate((s * (OUTER + wall / 2.0), 0, FLOOR - T)))
    body = body.union(along_x(TUBE + play + 0.16 * E, wall, OUTER)).cut(along_x(TUBE + play, wall + 2.0, OUTER - 1.0))
    body = body.union(along_x(TUBE, wall + 4.0 * T, -OUTER - wall - 4.0 * T))
    for a in (0.0, 120.0, 240.0):
        body = body.cut(disc(HOLE, T + 2.0, FLOOR - T - 1.0, *polar(FEET, a)))
    return body.cut(disc(NECK + play, CEILING + T, OVER - 1.0)).cut(disc(PIVOT + play, T + 2.0, FLOOR - T - 1.0))
'''
