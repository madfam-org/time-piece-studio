NAME = ("Flip Display", "Reloj de láminas")
DESC = ("Numbers printed in halves on hinged leaves. A drum carries the leaves round. The edge of a window holds the front leaf upright by its tip; the drum lowers its hinge a little each minute until the tip slips out, and the leaf falls and shows the next number in one instant.",
        "Números partidos en mitades sobre láminas con bisagra. Un tambor lleva las láminas en ronda. El borde de una ventana sostiene de la punta a la lámina de enfrente; el tambor baja su bisagra un poco cada minuto hasta que la punta se zafa, y la lámina cae y muestra el número siguiente en un instante.")
BENEFIT = ("Large raised numbers that change with a click serve people who see little, and need no light and no screen.",
           "Números grandes en relieve que cambian con un clic sirven a quien ve poco, y no necesitan luz ni pantalla.")
TAGS = ["flip-clock", "split-flap", "digital-mechanical", "display", "clock"]
MODES = """
flip_drum | Drum | Tambor | #4a5058 | Two rims with a hole for every hinge | Dos aros con un hoyo para cada bisagra
flip_leaf | Leaf | Lámina | #e9e4d6 | The upper half of one number in front, the lower half of the next behind | Adelante la mitad de arriba de un número, atrás la mitad de abajo del siguiente
flip_frame | Frame | Marco | #2f3338 | The axle's two cheeks, and the window whose upper edge holds the leaves | Las dos mejillas del eje y la ventana cuyo borde de arriba sostiene las láminas
"""
PARAMS = """
#leaf | Leaves | Láminas
leaves | 12# | 7..60/1 | Leaves | Láminas | 12 or 24 for hours, 60 for minutes, 7 for week days | 12 o 24 para horas, 60 para minutos, 7 para los días
first | 1# | 0..1/1 | First number | Primer número | 0 for minutes, 1 for hours or days | 0 para minutos, 1 para horas o días
figure | 7# | 0..60/1 | Number on this leaf | Número de esta lámina | Its upper half stands in front | Su mitad de arriba va adelante
leaf_width | 44 | 14..140/1 | Leaf width | Ancho de la lámina | Between the rims | Entre los aros
leaf_height | 32 | 10..120/1 | Leaf height | Alto de la lámina | From its hinge to its tip | De la bisagra a la punta
leaf_thick | 1 | 0.4..2.5/0.1 | Leaf thickness | Grueso de la lámina | Without the figures | Sin los números
figure_size | 40 | 8..150/1 | Figures | Números | Height of the letters' size, both halves | Tamaño de la letra, las dos mitades
relief | 0.4 | 0.2..1/0.1 | Relief | Relieve | Of the figures | De los números
#drum | Drum | Tambor
hinge_dia | 48 | 12..160/1 | Hinge circle | Círculo de bisagras | Where the leaves hang | Donde cuelgan las láminas
pin_dia | 2 | 0.8..5/0.1 | Hinge pins | Pernos | Of every leaf | De cada lámina
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of rims and frame | De los aros y el marco
bore | 6 | 2..20/0.5 | Axle | Eje | Of the drum | Del tambor
play | 0.4 | 0.15..1/0.05 | Play | Juego | Round pins and beside leaves | Alrededor de los pernos y junto a las láminas
"""
RULES = """
3.1 * hinge_dia >= leaves * (pin_dia + play + 0.8) ;; The hinges would run into each other: fewer leaves or a larger circle ;; Las bisagras se encimarían: menos láminas o un círculo más grande
3.1 * hinge_dia >= leaves * (leaf_thick + 2 * relief) ;; The leaves do not fit round the drum ;; Las láminas no caben alrededor del tambor
hinge_dia >= 2 * bore + 2 * pin_dia + 8 ;; The hinge circle is too close to the axle ;; El círculo de bisagras queda muy cerca del eje
pin_dia >= leaf_thick ;; The pins must be at least as thick as the leaves ;; Los pernos deben ser al menos tan gruesos como las láminas
leaf_height >= 0.42 * figure_size + 2 ;; The figure is too tall for its leaf ;; El número es muy alto para su lámina
leaf_width >= 1.24 * figure_size - 6 ;; The figure is too wide for its leaf ;; El número es muy ancho para su lámina
figure < leaves + first ;; This number is not on the drum ;; Ese número no está en el tambor
figure >= first ;; This number is not on the drum ;; Ese número no está en el tambor
leaf_width >= 0.4 * leaf_height ;; The leaf is too slender for two hinges ;; La lámina es muy angosta para dos bisagras
"""
PRESETS = """
minutes | flip_drum | Sixty minutes | Sesenta minutos | leaves=60, first=0, figure=59, hinge_dia=90, leaf_thick=0.8, relief=0.3, pin_dia=1.4
"""
IFACES = """
drum_axle | Drum axle | Eje del tambor | socket | bore | clock-gears
leaf_hinge | Leaf hinge | Bisagra de la lámina | hinge | pin_dia, hinge_dia, leaves
window | Window | Ventana | screen | leaf_width, leaf_height
"""
PARTS = "clock_wheels clock_marks"
FRAME = ("millimetres, +z toward the viewer, +y up: the drum's axle runs along x through the origin. The leaf is drawn upright with its hinge along x through the origin; move it by half the hinge circle toward the viewer to put it on the drum. The frame is drawn round the drum.",
         "milímetros, +z hacia quien mira, +y hacia arriba: el eje del tambor corre a lo largo de x por el origen. La lámina está dibujada de pie, con su bisagra a lo largo de x por el origen; muévela medio círculo de bisagras hacia quien mira para ponerla en el tambor. El marco está dibujado alrededor del tambor.")
FIT = ("""
Print one leaf for each number: change only the number on this leaf. Spread the rims a little to put the pins in their holes.

**One turn of the drum is one round of all the numbers.** A drum of sixty turns once an hour, one of twelve once in twelve hours. The hinges in front move downward.

**When it falls.** The window's upper edge covers the tip of the upright leaf by about a third of a step of the hinge. The leaves behind lean on it. When its hinge has gone down that far the tip slips out under the edge, the leaf swings forward through the window, and hangs from its hinge with the lower half of the new number. The next leaf, already behind it, shows the upper half.

**Leave room in front.** A falling leaf reaches as far forward as it is tall. A glass must stand farther away than that.

The frame has no foot of its own: its two cheeks have a hole each at the back for a rod or for screws.
""", """
Imprime una lámina por cada número: cambia sólo el número de esta lámina. Abre un poco los aros para meter los pernos en sus hoyos.

**Una vuelta del tambor es una ronda de todos los números.** Un tambor de sesenta da una vuelta por hora, uno de doce una en doce horas. Las bisagras de enfrente se mueven hacia abajo.

**Cuándo cae.** El borde de arriba de la ventana tapa la punta de la lámina de pie más o menos un tercio de paso de la bisagra. Las láminas de atrás se recargan en ella. Cuando su bisagra ya bajó eso, la punta se zafa por debajo del borde, la lámina gira hacia adelante a través de la ventana y queda colgando de su bisagra con la mitad de abajo del número nuevo. La lámina siguiente, que ya estaba detrás, muestra la mitad de arriba.

**Deja lugar enfrente.** Una lámina que cae llega tan adelante como es de alta. Un vidrio tiene que ir más lejos que eso.

El marco no trae pie: sus dos mejillas tienen un hoyo cada una en la parte de atrás para una varilla o para tornillos.
""")
CODE = '''
R = hinge_dia / 2.0
STEP = 360.0 / leaves
BODY = leaf_width - 2.0 * play                         # width of a leaf
CHEEK = leaf_width / 2.0 + thickness + 1.0             # inner face of the frame's cheeks
HELD = R * math.sin(math.radians(0.35 * STEP))         # how much of the tip the window's edge covers
OUTER = R + 0.5 * (pin_dia + play) + max(1.0, 0.4 * thickness)     # radius of the rims
EDGE = R + leaf_thick / 2.0 + relief + 0.3             # where the tip of the upright leaf leans
FRONT = OUTER + 0.6                                    # inner face of the window


def along(diameter, start, stop, y=0.0, z=0.0):
    """A round bar along x."""
    return cq.Workplane("YZ").workplane(offset=start).center(y, z).circle(diameter / 2.0).extrude(stop - start)


def flip_drum():
    half = leaf_width / 2.0
    core = max(1.5 * bore, bore + 3.0)
    body = along(core, -half - 0.5, half + 0.5)
    for start in (-half - thickness, half):
        body = body.union(along(2.0 * OUTER, start, start + thickness))
    holes = None
    for k in range(leaves):
        a = math.radians(STEP * k)
        hole = along(pin_dia + play, -half - thickness - 1.0, half + thickness + 1.0, R * math.sin(a), R * math.cos(a))
        holes = hole if holes is None else holes.add(hole)
    return body.cut(holes).cut(along(bore, -half - thickness - 1.0, half + thickness + 1.0))


def half_figure(number, upper):
    """Half of a number, raised toward the viewer, cut a little short of the hinge."""
    text = cq.Workplane("XY").text(str(number), figure_size, relief + 0.1, font=DIAL_FONT, kind="bold", combine=False).translate((0, 0, leaf_thick / 2.0 - 0.1))
    gap = pin_dia / 2.0 + 0.3
    keep = cq.Workplane("XY").rect(BODY - 1.0, leaf_height - gap - 0.6).extrude(leaf_thick + 4.0).translate((0, (leaf_height + gap - 0.6) / 2.0 * (1.0 if upper else -1.0), -1.0))
    return text.intersect(keep)


def flip_leaf():
    """Upright, as it waits in the window."""
    low = pin_dia / 2.0 + 0.2
    body = cq.Workplane("XY").rect(BODY, leaf_height - low).extrude(leaf_thick).translate((0, (leaf_height + low) / 2.0, -leaf_thick / 2.0))
    neck = max(1.5, 0.12 * BODY)
    pin = leaf_width / 2.0 + thickness - 0.3
    for side in (-1.0, 1.0):
        inner = BODY / 2.0 - neck
        ends = sorted((side * inner, side * pin))
        body = body.union(along(pin_dia, ends[0], ends[1]))
        body = body.union(cq.Workplane("XY").rect(neck, low + 1.0).extrude(0.8 * leaf_thick).translate((side * (BODY / 2.0 - neck / 2.0), (low + 1.0) / 2.0, -0.4 * leaf_thick)))
    after = figure + 1 if figure + 1 < leaves + first else first
    body = body.union(half_figure(figure, True))
    return body.union(half_figure(after, False).rotate((0, 0, 0), (1, 0, 0), 180.0))


def flip_frame():
    top = leaf_height + HELD
    back, low, high = -R - 2.0 * thickness - pin_dia, -leaf_height - 2.0, top + 0.22 * leaf_height + 3.0
    wide = 2.0 * (CHEEK + thickness)
    face = cq.Workplane("XY").rect(wide, high - low + thickness).extrude(thickness).translate((0, (high + low - thickness) / 2.0, FRONT))
    window = cq.Workplane("XY").rect(leaf_width + 0.6, top - low).extrude(thickness + 2.0).translate((0, (top + low) / 2.0, FRONT - 1.0))
    body = face.cut(window)
    lip = cq.Workplane("XY").rect(leaf_width - 1.0, thickness).extrude(FRONT + 0.5 - EDGE).translate((0, top + thickness / 2.0, EDGE))
    body = body.union(lip)                             # it reaches back between the rims, to the leaves
    reach = R + pin_dia + play + 1.5
    for side in (-1.0, 1.0):
        start = CHEEK if side > 0 else -CHEEK - thickness
        cheek = cq.Workplane("YZ").workplane(offset=start).center(0.0, (FRONT + 0.5 + back) / 2.0).rect(2.0 * min(reach, leaf_height), FRONT + 0.5 - back).extrude(thickness)
        body = body.union(cheek)
    body = body.cut(along(bore + play, -wide, wide))
    return body.cut(along(max(2.0, 0.5 * bore), -wide, wide, 0.0, back + max(2.0, 0.5 * bore)))
'''
NOTIME = False
