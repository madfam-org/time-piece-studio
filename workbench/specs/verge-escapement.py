NAME = ("Verge Escapement", "Escape de paletas")
DESC = ("The first mechanical escapement, the one that drove clocks for four centuries: a crown wheel whose teeth stand up like a saw's, and a staff, the verge, with two flags that catch them in turn on opposite sides of the wheel. It carries a foliot, a bar with a weight at each end that is moved along its notches to make the clock run faster or slower. The length of the flags is computed from the wheel, the angle between them and the drop.",
        "El primer escape mecánico, el que movió los relojes durante cuatro siglos: una rueda catalina con los dientes de pie como los de una sierra, y un eje, la verga, con dos paletas que los detienen por turno en lados opuestos de la rueda. Lleva un foliot, una barra con una pesa en cada extremo que se mueve por sus muescas para que el reloj ande más rápido o más lento. El largo de las paletas se calcula a partir de la rueda, el ángulo entre ellas y la caída.")
BENEFIT = ("Every mechanical clock descends from this one. It has no swing of its own to keep time by, and handling it shows at once why the pendulum was such an advance.",
           "Todo reloj mecánico desciende de éste. No tiene una oscilación propia que marque el compás, y al tenerlo en la mano se entiende de inmediato por qué el péndulo fue tan gran avance.")
TAGS = ["verge", "foliot", "crown-wheel", "escapement", "tower-clock", "clock"]
MODES = """
crown_wheel | Crown wheel | Rueda catalina | #c9a24a | The escape wheel, with its teeth standing along the axis | La rueda de escape, con los dientes de pie a lo largo del eje
verge | Verge | Verga | #9aa3ad | The staff with its two flags, and a square on which the foliot sits | El eje con sus dos paletas, y un cuadrado donde asienta el foliot
foliot | Foliot | Foliot | #8a6f52 | The bar, notched along the top, with its square hole | La barra, con muescas arriba, y su orificio cuadrado
weight | Weight | Pesa | #6d7780 | One of the two weights that hang from the notches | Una de las dos pesas que cuelgan de las muescas
"""
PARAMS = """
#wheel | Crown wheel | Rueda catalina
teeth | 13# | 9..31/2 | Teeth | Dientes | Always an odd number, so that a tooth on one side faces a gap on the other | Siempre un número impar, para que un diente de un lado quede frente a un hueco del otro
wheel_dia | 70 | 40..160/1 | Diameter | Diámetro | Outside the ring of teeth | Por fuera del anillo de dientes
wall | 3 | 1.5..8/0.1 | Wall | Pared | Thickness of the ring the teeth are cut in | Espesor del anillo donde se cortan los dientes
tooth_height | 10 | 4..24/0.5 | Tooth height | Altura del diente | From the ring up to the tip | Del anillo a la punta
band | 5 | 2..20/0.5 | Band | Banda | Height of the ring under the teeth | Altura del anillo debajo de los dientes
#verge | Verge | Verga
staff_dia | 4 | 2..12/0.1 | Staff | Eje | Diameter of the verge | Diámetro de la verga
flag_angle | 100° | 85..115/1 | Angle between the flags | Ángulo entre las paletas | A right angle or a little more | Un ángulo recto o un poco más
drop | 0.6 | 0.3..2/0.1 | Drop | Caída | Free run of a tooth before the other flag stops it | Recorrido libre de un diente antes de que lo detenga la otra paleta
flag_width | 8 | 4..24/0.5 | Flag width | Ancho de las paletas | Along the staff | A lo largo del eje
#foliot | Foliot | Foliot
bar_length | 130 | 60..320/2 | Bar length | Largo de la barra | From end to end | De punta a punta
notches | 7# | 3..12/1 | Notches | Muescas | On each side; a weight further out makes the clock slower | De cada lado; una pesa más afuera hace más lento el reloj
weight_dia | 14 | 8..40/1 | Weight | Pesa | Diameter of each weight | Diámetro de cada pesa
#body | Bodies | Cuerpos
hub_dia | 12 | 5..40/0.5 | Hub diameter | Diámetro del cubo | Of the crown wheel | De la rueda catalina
bore | 4 | 1..12/0.1 | Bore | Barreno | Hole for the wheel's arbor | Orificio para el eje de la rueda
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of the wheel's floor, the flags and the bar | Del fondo de la rueda, de las paletas y de la barra
"""
RULES = """
tooth_height >= 0.5 * 3.1416 * (wheel_dia - wall) / teeth + 0.15 * staff_dia + 0.5 ;; The teeth are too short: a flag would reach the ring ;; Los dientes son muy cortos: una paleta llegaría al anillo
tooth_height <= 1.4 * 3.1416 * (wheel_dia - wall) / teeth ;; The teeth are too long and thin ;; Los dientes son muy largos y delgados
staff_dia <= 0.4 * 3.1416 * (wheel_dia - wall) / teeth ;; The staff is too thick for teeth this close ;; El eje es muy grueso para dientes tan juntos
staff_dia >= 0.16 * 3.1416 * (wheel_dia - wall) / teeth ;; The staff is too thin for this wheel ;; El eje es muy delgado para esta rueda
drop <= 0.12 * 3.1416 * (wheel_dia - wall) / teeth ;; Too much drop for this pitch of teeth ;; Demasiada caída para este paso de dientes
thickness <= 0.3 * 3.1416 * (wheel_dia - wall) / teeth ;; The flags are too thick for teeth this close ;; Las paletas son muy gruesas para dientes tan juntos
flag_width >= wall + 0.16 * 9.87 * (wheel_dia - wall) / teeth / teeth * 4 ;; The flags are too narrow: a tooth would slip past the edge as the wheel turns ;; Las paletas son muy angostas: un diente se saldría por la orilla al girar la rueda
flag_width <= 0.3 * wheel_dia ;; The flags are too wide for this wheel ;; Las paletas son muy anchas para esta rueda
wheel_dia / 2 - wall >= hub_dia / 2 + 5 ;; The hub fills the wheel ;; El cubo llena la rueda
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
bar_length >= 2 * (notches + 2) * 6 ;; The bar is too short for this many notches ;; La barra es muy corta para tantas muescas
bar_length >= 1.2 * wheel_dia ;; The foliot must reach beyond the wheel ;; El foliot debe pasar más allá de la rueda
"""
PRESETS = """
tower | crown_wheel | Tower clock, one fifth | Reloj de torre, un quinto | teeth=15, wheel_dia=90, tooth_height=11, hub_dia=16, bore=5, flag_width=9
large-foliot | foliot | Long foliot | Foliot largo | bar_length=200, notches=11
"""
IFACES = """
crown_teeth | Crown teeth | Dientes de la catalina | spline | teeth, wheel_dia, tooth_height
arbor_bore | Arbor bore | Barreno del eje | socket | bore
foliot_square | Foliot square | Cuadrado del foliot | boss | staff_dia
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres. The crown wheel's axis is z, its floor stands on z = 0 and its teeth point to +z. The verge's axis is z too, with the middle of the lower flag at z = 0, that flag pointing to +x and the foliot's square at the top. The foliot lies flat on z = 0 with its hole at the origin and its bar along x; the weight hangs along -z from its hook.",
         "milímetros. El eje de la rueda catalina es z, su fondo asienta en z = 0 y sus dientes apuntan a +z. El eje de la verga también es z, con el centro de la paleta inferior en z = 0, esa paleta hacia +x y el cuadrado del foliot arriba. El foliot está acostado en z = 0, con su orificio en el origen y la barra a lo largo de x; la pesa cuelga hacia -z desde su gancho.")
FIT = ("""
The verge lies across the crown wheel, square to its axis and through it, `staff_dia / 2 + 0.4` above the tips of the teeth. One flag meets the teeth on one side and the other on the opposite side, `wheel_dia - wall` away along the staff.

The two sides of a turning wheel move in opposite directions. So when a tooth pushes one flag aside, the staff turns and brings the other flag down in front of a tooth across the wheel, which is pushed back a little before it can push in its turn. That step back is the recoil.

The foliot sits on the square at the end of the staff. Moving both weights out one notch makes every swing slower.
""", """
La verga se acuesta sobre la rueda catalina, a escuadra con su eje y pasando por él, `staff_dia / 2 + 0.4` por encima de las puntas de los dientes. Una paleta encuentra los dientes de un lado y la otra los del lado opuesto, a `wheel_dia - wall` a lo largo del eje.

Los dos lados de una rueda que gira se mueven en sentidos contrarios. Por eso, cuando un diente aparta una paleta, el eje gira y baja la otra frente a un diente del lado opuesto, que retrocede un poco antes de poder empujar a su vez. Ese paso atrás es el retroceso.

El foliot asienta en el cuadrado al extremo del eje. Mover las dos pesas una muesca hacia afuera hace más lenta cada oscilación.
""")
CODE = '''
RING = (wheel_dia - wall) / 2.0               # radius at the middle of the teeth
PITCH = 2.0 * math.pi * RING / teeth
ABOVE = staff_dia / 2.0 + 0.4                 # the verge's axis above the tips
SQUARE = 0.68 * staff_dia                     # the square the foliot sits on
BAR = max(6.0, 1.2 * staff_dia + 3.0)         # width of the foliot's bar


def flag_length():
    """Length of a flag from the verge's axis, found from the drop.

    A tooth leaves a flag where its tip reaches the flag's end. The other flag, `flag_angle`
    behind, must then stand `drop` in front of the tooth half a pitch away on the far side."""
    def free(length):
        leave = math.sqrt(length * length - ABOVE * ABOVE)
        other = math.radians(flag_angle) - math.acos(ABOVE / length)
        return ABOVE * math.tan(other) - leave + PITCH / 2.0
    low, high = 1.02 * ABOVE, ABOVE + PITCH
    for _ in range(60):
        middle = (low + high) / 2.0
        if free(middle) > drop:
            low = middle
        else:
            high = middle
    return low


def gap_points():
    """What is cut away between two tips: an almost upright face, and a hollow back to the next tip.

    The back is hollow because the flag comes down close behind each tooth it lets go."""
    height, land = band + tooth_height, min(0.1 * PITCH, 1.2)
    lean, foot = 0.18 * tooth_height, 0.42 * PITCH
    back = [(PITCH - (PITCH - foot) * (1.0 - k / 6.0) ** 2.2, band + tooth_height * k / 6.0) for k in range(7)]
    return [(land, height + 1.0), (land, height), (land + lean, band)] + back + [(PITCH, height + 1.0)]


def flag_points(side):
    """A flag seen along the staff, pointing to +x; its body lies on the `side` of the pushing face, thinned toward the end."""
    length, blade = flag_length(), min(thickness, 0.5 * staff_dia)
    return [(0, 0), (length, 0), (length, side * 0.3 * blade), (0.5 * length, side * blade), (0, side * blade)]


def crown_wheel():
    floor = disc(wheel_dia, thickness)
    floor = cut_all(floor, crossings(hub_dia / 2.0 + 1.0, wheel_dia / 2.0 - wall - 1.0, 4, 0.28 * hub_dia + 1.5, thickness))
    height = band + tooth_height
    ring = tube(wheel_dia, wheel_dia - 2.0 * wall, height)
    outline = gap_points()
    for k in range(teeth):
        gap = (cq.Workplane("XZ").polyline(outline).close()
               .extrude(4.0 * wall + 0.3 * wheel_dia).translate((0, wheel_dia / 2.0 + 2.0 * wall + 0.15 * wheel_dia, 0)))
        gap = gap.intersect(cq.Workplane("XY").box(2.0 * PITCH + 4.0, 3.0 * wall + 2.0, 3.0 * height, centered=(True, True, True)).translate((0, RING, 0)))
        ring = ring.cut(gap.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth))
    return drill(floor.union(ring), bore)


def verge():
    span = 2.0 * RING
    end = flag_width / 2.0 + 1.5 * staff_dia
    staff = arbor([(0.5 * staff_dia, staff_dia), (staff_dia, span + 2.0 * end)], -end - staff_dia)
    top = span + end
    staff = staff.union(cq.Workplane("XY").rect(SQUARE, SQUARE).extrude(1.5 * thickness + 1.0).translate((0, 0, top - 0.5)))
    staff = staff.union(disc(0.5 * staff_dia, staff_dia, top + 1.5 * thickness))
    lower = flat(flag_points(1), flag_width, -flag_width / 2.0)
    upper = flat(flag_points(-1), flag_width, span - flag_width / 2.0).rotate((0, 0, 0), (0, 0, 1), -flag_angle)
    return staff.union(lower).union(upper)


def foliot():
    half = bar_length / 2.0
    step = (half - BAR - 5.0) / notches
    top = [(half, BAR / 2.0)]
    for k in range(notches):
        x = half - 3.0 - k * step
        top += [(x, BAR / 2.0), (x - 1.0, BAR / 2.0 - 1.6), (x - 2.0, BAR / 2.0)]
    outline = [(-x, y) for x, y in top] + [(-half, -BAR / 2.0), (half, -BAR / 2.0)]
    body = flat(outline[:len(top)] + [(-3.0, BAR / 2.0), (3.0, BAR / 2.0)] + list(reversed(top)) + [(half, -BAR / 2.0), (-half, -BAR / 2.0)], thickness)
    body = body.union(disc(1.5 * BAR, thickness))
    return body.cut(cq.Workplane("XY").rect(SQUARE + 0.3, SQUARE + 0.3).extrude(thickness + 2.0).translate((0, 0, -1.0)))


def weight():
    tall = 1.3 * weight_dia
    bob = turned([(0.0, -tall), (weight_dia / 2.0, -tall), (weight_dia / 2.0, -0.18 * tall), (0.16 * weight_dia, 0.0), (0.0, 0.0)])
    inner = BAR + 1.0
    hook = (cq.Workplane("XZ").rect(thickness + 4.0, inner + 4.0).extrude(1.8).translate((0, 0.9, inner / 2.0 + 1.0))
            .cut(cq.Workplane("XZ").rect(thickness + 0.8, inner).extrude(6.0).translate((0, 3.0, inner / 2.0 + 1.0))))
    # Open on one side, so that it lifts over the bar.
    return bob.union(hook.cut(cq.Workplane("XY").box(4.0, 6.0, inner * 0.72).translate((thickness / 2.0 + 1.4, 0, 1.0 + inner * 0.42))))
'''
