NAME = ("Contrate wheel", "Rueda de corona")
DESC = ("A wheel whose teeth stand up from its face, and the pinion that meets it at a right angle. It is how a train of flat wheels comes to drive an upright shaft: the crown wheel of a verge watch, the platform of a carriage clock.",
        "Una rueda cuyos dientes se levantan de su cara, y el piñón que la encuentra en ángulo recto. Así un rodaje de ruedas planas llega a mover un eje vertical: la rueda de corona de un reloj de paletas, la plataforma de un reloj de viaje.")
BENEFIT = ("Lets any clock model turn its motion through a right angle with teeth of the same family as the rest of its train.",
           "Permite que cualquier modelo de reloj gire su movimiento en ángulo recto con dientes de la misma familia que el resto de su rodaje.")
TAGS = ["contrate-wheel", "crown-wheel", "right-angle", "verge", "carriage-clock", "gear", "cycloidal", "clock"]
MODES = """
contrate_wheel | Contrate wheel | Rueda de corona | #d1a24a | Teeth on the face, toward its edge | Dientes en la cara, junto a la orilla
cross_pinion | Cross pinion | Piñón cruzado | #7f8c9a | On an arbor that crosses the wheel's | En un eje que cruza el de la rueda
"""
PARAMS = """
#teeth | Teeth | Dientes
teeth | 48# | 24..96/1 | Wheel | Rueda | Number of teeth | Número de dientes
leaves | 8# | 6..16/1 | Pinion | Piñón | Number of leaves | Número de alas
module | 2 | 0.8..6/0.1 | Module | Módulo | Pitch diameter divided by the teeth | Diámetro de paso entre los dientes
face | 6 | 2..24/0.5 | Tooth length | Largo del diente | Toward the axis | Hacia el eje
backlash | 0.2 | 0..0.6/0.05 | Slack | Holgura | Taken off every tooth of the wheel | Se quita a cada diente de la rueda
#wheel | Wheel | Rueda
thickness | 3 | 1.5..10/0.1 | Thickness | Espesor | Of the disc under the teeth | Del disco bajo los dientes
spokes | 4# | 3..6/1 | Arms | Brazos | Between hub and rim | Entre el cubo y el aro
hub_dia | 14 | 6..40/0.5 | Hub | Cubo | Diameter | Diámetro
bore | 5 | 2..16/0.1 | Bore | Barreno | For the wheel's arbor | Para el eje de la rueda
#pinion | Pinion | Piñón
arbor_dia | 5 | 1.5..16/0.1 | Arbor | Eje | Of the pinion | Del piñón
arbor_length | 60 | 16..200/1 | Arbor length | Largo del eje | Outward from the wheel's rim | De la orilla de la rueda hacia afuera
"""
RULES = """
teeth >= 4 * leaves ;; The pinion is too big for this wheel ;; El piñón es muy grande para esta rueda
face <= 0.07 * module * teeth ;; Teeth this long would jam at their inner end: shorten them ;; Dientes tan largos se trabarían en su extremo interior: acórtalos
0.5 * module * teeth - face >= 0.5 * hub_dia + 4 ;; The hub runs into the teeth ;; El cubo llega a los dientes
hub_dia >= bore + 4 ;; The hub is too thin ;; El cubo es muy delgado
arbor_dia <= module * (leaves - 3.4) ;; The arbor is thicker than the pinion's root ;; El eje es más grueso que la raíz del piñón
backlash <= 0.15 * module ;; Too much slack for teeth this small ;; Demasiada holgura para dientes tan pequeños
arbor_length >= 2 * face ;; The arbor is too short to be held ;; El eje es muy corto para sostenerlo
"""
PRESETS = """
platform | contrate_wheel | Carriage clock platform | Plataforma de reloj de viaje | teeth=64, module=1.4, face=5, leaves=7, arbor_dia=3
"""
IFACES = """
mesh | Mesh | Engrane | profile | teeth, leaves, module | verge-escapement, clock-gears
bore | Wheel arbor | Eje de la rueda | hinge | bore | clock-gears, movement-plates
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, the wheel's axis on z, its teeth pointing to +z with their pitch line at z = 0; the pinion's axis along x at y = 0, half its pitch diameter above",
         "milímetros, el eje de la rueda en z, los dientes hacia +z con su línea de paso en z = 0; el eje del piñón a lo largo de x en y = 0, a medio diámetro de paso por encima")
FIT = ("""
**The two axes** cross at a right angle, and the pinion's lies `module * leaves / 2` above the pitch line. A little less depth is better than a little more.

**In a verge clock** the contrate wheel is the last of the flat wheels, and the pinion shares its arbor with the crown wheel of `verge-escapement`. In a carriage clock the pinion's arbor carries the escape wheel of a `lever-escapement` lying on top of the plates.

**The teeth** are those of a clock wheel unrolled into a straight line. That is close, not exact: the wheel's edge bends away, so keep them short, as the rule asks.
""", """
**Los dos ejes** se cruzan en ángulo recto, y el del piñón queda `module * leaves / 2` arriba de la línea de paso. Es mejor un poco menos de profundidad que un poco más.

**En un reloj de paletas** la rueda de corona es la última de las ruedas planas, y el piñón comparte eje con la rueda de escape de `verge-escapement`. En un reloj de viaje, el eje del piñón lleva la rueda de escape de un `lever-escapement` acostado sobre las platinas.

**Los dientes** son los de una rueda de reloj desenrollados en línea recta. Es una aproximación: la orilla de la rueda se curva, así que conviene que sean cortos, como pide la regla.
""")
NOTIME = False
CODE = '''
PITCH = module * teeth / 2.0                  # radius to the middle of the teeth
MANY = 4000                                   # a wheel this large has a straight edge
HIGH = wheel_addendum(MANY, module, leaves)   # a tooth above the pitch line
DEEP = 1.57 * module                          # and below it
WIDE = 1.4 * face + 0.8 * module              # width of the rim


def tooth():
    """One tooth seen from the axis: (sideways, up) with the pitch line at height 0."""
    big = module * MANY / 2.0
    tip, point = epicycloid(MANY, module, leaves)
    side = [(math.pi * module / 4.0 - backlash / 2.0, -DEEP - 0.4)]
    for k in range(7):
        radius, angle = point(tip * k / 6.0)
        if radius - big > HIGH:
            break
        side.append((big * (math.pi / (2.0 * MANY) - angle) - backlash / 2.0, radius - big))
    side = [p for p in side if p[0] > 0.02 * module]
    return side + [(-x, y) for x, y in reversed(side)]


def contrate_wheel():
    blade = cq.Workplane("YZ").polyline(tooth()).close().extrude(face).translate((PITCH - face / 2.0, 0, 0))
    out = math.hypot(PITCH + face / 2.0, module) + 0.3      # the disc reaches just past the corners of the teeth
    body = disc(2.0 * out, thickness, -DEEP - thickness)
    body = body.cut(crossings(hub_dia / 2.0 - 0.3, out - WIDE, spokes, 0.5 * WIDE + 1.0, thickness + 2.0, -DEEP - thickness - 1.0))
    body = body.union(disc(hub_dia, thickness + 0.6 * DEEP, -DEEP - thickness))
    blades = [blade.val().rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), 360.0 * k / teeth) for k in range(teeth)]
    return drill(body.union(blade.newObject(blades)), bore)


def cross_pinion():
    """It is drawn with a space between two leaves over the tooth on the x axis."""
    body = flat(turn(clock_pinion_outline(leaves, module, MANY), 180.0 / leaves), 1.3 * face)
    body = body.union(disc(arbor_dia, arbor_length, 0.0)).union(disc(0.6 * arbor_dia, arbor_length + 0.8 * arbor_dia, -0.4 * arbor_dia))
    return body.translate((0, 0, PITCH - 0.65 * face)).rotate((0, 0, 0), (0, 1, 0), 90.0).translate((0, 0, module * leaves / 2.0))
'''
