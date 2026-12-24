NAME = ("Tuning Fork", "Diapasón")
DESC = ("The part that beats in place of a pendulum in two kinds of watch. In a quartz watch it is a fork of crystal in a small sealed can, which hums 32,768 times a second when a current pushes it. In the electric watches of the nineteen sixties it was a steel fork that hummed 360 times a second and pushed a wheel of very fine teeth with a tiny finger, one tooth at each beat.",
        "La pieza que late en lugar del péndulo en dos clases de reloj de pulso. En uno de cuarzo es una horquilla de cristal en un bote sellado, que vibra 32 768 veces por segundo cuando la empuja una corriente. En los relojes eléctricos de los años sesenta era una horquilla de acero que zumbaba 360 veces por segundo y empujaba con un dedo diminuto una rueda de dientes finísimos, un diente en cada vibración.")
BENEFIT = ("The crystal is in every phone, computer and cheap watch, sealed where nobody sees it. Here is its shape, large enough to hold.",
           "El cristal está en cada teléfono, computadora y reloj barato, sellado donde nadie lo ve. Aquí está su forma, tan grande que cabe en la mano.")
TAGS = ["tuning-fork", "quartz-crystal", "oscillator", "electric-watch", "index-wheel"]
MODES = """
crystal | Quartz crystal | Cristal de cuarzo | #cfe3ea | A fork cut from quartz, with metal traces on its tines | Una horquilla cortada en cuarzo, con trazos de metal en sus brazos
can | Can | Bote | #b4bac2 | The sealed tube around the crystal, opened on one side | El tubo sellado que rodea el cristal, abierto por un lado
header | Header | Base | #7d858f | Closes the can and carries the two leads | Cierra el bote y lleva las dos patas
steel_fork | Steel fork | Horquilla de acero | #a9b0b8 | With a magnet cup at the end of each tine | Con una copa imantada en la punta de cada brazo
drive_coil | Drive coil | Bobina de impulso | #b5652f | Stands still inside a cup and pushes it | Está quieta dentro de una copa y la empuja
index_wheel | Index wheel | Rueda de trinquete | #c9a24a | Fine leaning teeth, one passed at each beat | Dientes finos e inclinados; pasa uno en cada vibración
index_finger | Index finger | Dedo de trinquete | #b8324a | A thin spring with a jewel at its tip | Un resorte delgado con un rubí en la punta
"""
PARAMS = """
#crystal | Crystal | Cristal
tine_length | 60 | 20..160/1 | Tines | Brazos | Longer tines hum lower | Más largos, vibran más grave
tine_width | 7 | 2..24/0.5 | Tine width | Ancho de los brazos | In the plane of the fork | En el plano de la horquilla
slot | 5 | 1.5..16/0.5 | Slot | Ranura | Between the tines | Entre los brazos
crystal_thickness | 4 | 1..10/0.5 | Thickness | Espesor | Of the crystal | Del cristal
can_wall | 1 | 0.6..4/0.1 | Can | Bote | Wall thickness | Espesor de la pared
lead_dia | 1.6 | 0.8..5/0.1 | Leads | Patas | Thickness | Grueso
#steel | Steel fork | Horquilla de acero
fork_length | 90 | 40..200/1 | Fork | Horquilla | From the bend to the cups | De la curva a las copas
fork_gap | 44 | 20..120/1 | Between tines | Entre brazos | From middle to middle | De centro a centro
fork_strip | 6 | 2..16/0.5 | Tines | Brazos | Their thickness, across the fork | Su espesor, a lo ancho de la horquilla
cup_dia | 22 | 10..60/1 | Magnet cups | Copas imantadas | Outside diameter | Diámetro exterior
#index | Index wheel | Rueda de trinquete
index_teeth | 60# | 24..160/1 | Teeth | Dientes | The real wheels had 300 | Las ruedas reales tenían 300
index_dia | 36 | 14..90/1 | Diameter | Diámetro | Over the teeth | Sobre los dientes
index_bore | 3 | 1..10/0.1 | Bore | Barreno | Hole for its arbor | Orificio para su eje
finger | 1 | 0.5..3/0.1 | Finger | Dedo | Thickness of the spring | Espesor del resorte
"""
RULES = """
tine_length >= 5 * tine_width ;; The crystal's tines are too short for their width ;; Los brazos del cristal son muy cortos para su ancho
can_wall <= 0.3 * (2 * tine_width + slot) ;; The can's wall is too thick ;; La pared del bote es muy gruesa
lead_dia <= 0.3 * (2 * tine_width + slot) - 0.8 ;; The leads are too thick for this can ;; Las patas son muy gruesas para este bote
fork_gap >= cup_dia + 4 ;; The two cups would touch ;; Las dos copas se tocarían
fork_gap >= 4 * fork_strip ;; The tines are too thick for this fork ;; Los brazos son muy gruesos para esta horquilla
fork_length >= 1.4 * fork_gap ;; The fork is too short for its width ;; La horquilla es muy corta para su ancho
cup_dia >= 1.3 * fork_strip + 6 ;; The cups are too small for these tines ;; Las copas son muy chicas para estos brazos
index_dia >= 0.3 * index_teeth ;; The teeth are too fine for this wheel ;; Los dientes son muy finos para esta rueda
index_dia >= 5 * index_bore ;; The bore is too large for this wheel ;; El barreno es muy grande para esta rueda
finger <= 0.05 * index_dia ;; The finger is too thick for this wheel ;; El dedo es muy grueso para esta rueda
"""
PRESETS = """
clock-crystal | crystal | Slim crystal | Cristal delgado | tine_length=90, tine_width=6, slot=3
fine-wheel | index_wheel | Finer index wheel | Rueda más fina | index_teeth=150, index_dia=60
"""
IFACES = """
crystal_seat | Crystal seat | Asiento del cristal | pocket | tine_width, slot, crystal_thickness, can_wall
leads | Leads | Patas | port | lead_dia | quartz-module
cup_gap | Gap in the cup | Hueco de la copa | socket | cup_dia
index_teeth | Index teeth | Dientes de trinquete | spline | index_teeth, index_dia, finger
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, two groups. Crystal, can and header share one frame: the foot of the tines at the origin, the tines along +y, the middle of the crystal on z = 0. The steel fork, its coil, the wheel and the finger share another: the middle of the bend at the origin, the tines along +y, the middle of the fork on z = 0. The wheel stands by the right tine, the finger lies on it.",
         "milímetros, en dos grupos. Cristal, bote y base comparten un marco: el pie de los brazos en el origen, los brazos a lo largo de +y, el centro del cristal en z = 0. La horquilla de acero, su bobina, la rueda y el dedo comparten otro: el centro de la curva en el origen, los brazos a lo largo de +y, el centro de la horquilla en z = 0. La rueda está junto al brazo derecho y el dedo descansa en ella.")
FIT = ("""
**Quartz.** Squeeze quartz and it gives a voltage; give it a voltage and it bends. The metal traces put opposite voltages on the two sides of each tine, so the tines swing apart and together and the foot stays still. The crystal is glued to the header by its foot, and the can, with no air in it, closes over both. A chip from `quartz-module` keeps it humming and counts.

**Steel.** Each cup holds a magnet with a gap around it, and a fixed coil stands in the gap. A pulse pushes the two tines out together. One tine carries the index finger; its jewel pushes one tooth of the index wheel, and slides back over the next while a second, fixed finger keeps the wheel from following. Turn the drawing of the finger over for that second one, and set it half a tooth away.

The finger must move more than half a tooth and less than one and a half. Anywhere between, exactly one tooth passes.
""", """
**Cuarzo.** Si aprietas cuarzo, da un voltaje; si le das un voltaje, se dobla. Los trazos de metal ponen voltajes opuestos en los dos lados de cada brazo, así que los brazos se abren y se cierran y el pie se queda quieto. El cristal va pegado a la base por el pie, y el bote, sin aire adentro, cierra sobre los dos. Un circuito de `quartz-module` lo mantiene vibrando y cuenta.

**Acero.** Cada copa lleva un imán con un hueco alrededor, y en el hueco hay una bobina fija. Un pulso empuja los dos brazos hacia afuera a la vez. Un brazo lleva el dedo de trinquete; su rubí empuja un diente de la rueda y regresa resbalando sobre el siguiente, mientras un segundo dedo, fijo, evita que la rueda lo siga. Voltea el dibujo del dedo para ese segundo, y ponlo a medio diente de distancia.

El dedo debe moverse más de medio diente y menos de uno y medio. En cualquier punto intermedio pasa exactamente un diente.
""")
CODE = '''
ACROSS = 2.0 * tine_width + slot              # the crystal, from side to side
FOOT = 0.9 * ACROSS                           # height of the crystal's foot
INNER = 1.08 * math.hypot(ACROSS, crystal_thickness) + 1.2
OUTER = INNER + 2.0 * can_wall
CLIP = 0.22 * ACROSS                          # half the distance between the leads


def slab(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def along_y(diameter, start, stop, x=0.0, z=0.0):
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(-(stop - start)).translate((x, start, z))


def crystal():
    t = crystal_thickness / 2.0
    half, inner = ACROSS / 2.0, slot / 2.0
    points = [(-half, -FOOT), (half, -FOOT), (half, tine_length), (inner, tine_length), (inner, inner), (0.0, 0.0), (-inner, inner), (-inner, tine_length), (-half, tine_length)]
    body = flat(points, crystal_thickness, -t)
    lift, line = max(0.25, 0.08 * crystal_thickness), 0.34 * tine_width
    for side in (-1.0, 1.0):                  # a trace up each tine and a pad at the foot, on both faces
        x = side * (inner + tine_width / 2.0)
        for z in (-t - lift, t - 0.2):
            body = body.union(slab(x - line / 2.0, x + line / 2.0, -0.6 * FOOT, 0.8 * tine_length, z, z + lift + 0.2))
            body = body.union(slab(x - 0.8 * line, x + 0.8 * line, -0.95 * FOOT, -0.55 * FOOT, z, z + lift + 0.2))
    return body


LID = tine_length + 0.6 * tine_width
SKIRT = -FOOT - 0.5 * ACROSS                  # where the header begins


def can():
    body = along_y(OUTER, SKIRT, LID + can_wall).cut(along_y(INNER, SKIRT - 1.0, LID))
    return body.cut(slab(-OUTER, OUTER, SKIRT + 0.28 * ACROSS, LID - 0.5 * can_wall, 0.12 * OUTER, OUTER))


def header():
    body = along_y(INNER - 0.1, SKIRT, SKIRT + 0.24 * ACROSS)
    under = -crystal_thickness / 2.0 - 0.35 * crystal_thickness - lead_dia / 2.0
    for side in (-1.0, 1.0):
        body = body.union(along_y(lead_dia, SKIRT - 1.6 * ACROSS, SKIRT + 0.1, side * CLIP, 0.0))
        body = body.union(along_y(lead_dia, SKIRT + 0.1, -0.6 * FOOT, side * CLIP, under))
    return body


HALF = fork_gap / 2.0
CUP = 0.6 * cup_dia                           # depth of a cup
GAP = max(1.2, 0.1 * cup_dia)                 # room around the magnet, for the coil


def across_x(diameter, start, stop, y, z=0.0):
    low, high = min(start, stop), max(start, stop)
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(high - low).translate((low, y, z))


def steel_fork():
    wide = max(4.0, 0.36 * cup_dia)
    outer, inner = HALF + fork_strip / 2.0, HALF - fork_strip / 2.0
    ring = tube(2.0 * outer, 2.0 * inner, wide, -wide / 2.0).cut(slab(-2 * outer, 2 * outer, 0.0, 2 * outer, -wide, wide))
    body = ring
    for side in (-1.0, 1.0):
        x = side * HALF
        body = body.union(slab(x - fork_strip / 2.0, x + fork_strip / 2.0, -0.01, fork_length, -wide / 2.0, wide / 2.0))
        # The cup opens outward: a ring, a floor and the magnet in the middle.
        inside, out = side * (HALF - fork_strip / 2.0), side * (HALF - fork_strip / 2.0 + CUP)
        floor = side * (HALF - fork_strip / 2.0 + 0.3 * CUP)
        cup = across_x(cup_dia, inside, out, fork_length).cut(across_x(cup_dia - 0.2 * cup_dia, floor, out + side, fork_length))
        body = body.union(cup).union(across_x(0.8 * cup_dia - 2.0 * GAP, inside + side * 0.2, out, fork_length))
    foot = slab(-0.32 * fork_gap, 0.32 * fork_gap, -outer - 0.45 * fork_gap, -inner - 0.3 * fork_strip, -wide / 2.0, wide / 2.0)
    body = body.union(foot)
    for side in (-1.0, 1.0):
        body = drill(body, 0.13 * fork_gap, side * 0.18 * fork_gap, -outer - 0.22 * fork_gap)
    return body


def drive_coil():
    """Stands in the right-hand cup without touching it, fixed from outside."""
    start = HALF - fork_strip / 2.0 + 0.3 * CUP + 0.6
    stop = HALF - fork_strip / 2.0 + CUP + 0.35 * cup_dia
    thin = 0.4 * GAP
    middle = 0.8 * cup_dia - GAP
    body = across_x(middle + thin, start, stop, fork_length).cut(across_x(middle - thin, start - 1.0, stop + 1.0, fork_length))
    end = across_x(1.1 * cup_dia, stop, stop + 2.0, fork_length)
    return body.union(end)


PITCH = 360.0 / index_teeth
DEEP = min(0.62 * math.pi * index_dia / index_teeth, 0.12 * index_dia)
AT = 0.42 * fork_length                       # height of the finger on the tine
REACH = 0.55 * fork_gap                       # length of the finger
STAND = max(0.36 * cup_dia, 4.0) / 2.0 + 0.8  # the wheel turns over the fork
WHEEL = (HALF + fork_strip / 2.0 + REACH, AT - finger / 2.0 - index_dia / 2.0 + DEEP)
WIDE = max(1.2, 0.05 * index_dia)


def index_wheel():
    body = flat(saw_outline(index_teeth, index_dia / 2.0, index_dia / 2.0 - DEEP), WIDE, STAND)
    rim, hub = index_dia / 2.0 - DEEP - 0.09 * index_dia, 0.75 * index_bore + 0.05 * index_dia
    if rim > 1.7 * hub:
        body = cut_all(body, crossings(hub, rim, 4, 0.1 * index_dia, WIDE, STAND))
    # Turned so that a steep face stands just ahead of the finger's jewel.
    meet = math.degrees(math.atan2(index_dia / 2.0 - 0.3 * DEEP, -0.03 * index_dia)) - 0.03 * PITCH
    return drill(body, index_bore).rotate((0, 0, 0), (0, 0, 1), meet).translate((WHEEL[0], WHEEL[1], 0))


def index_finger():
    """The spring lies along x, over the wheel; its jewel stands in front of a tooth's steep face."""
    x0, x1 = HALF + fork_strip / 2.0, WHEEL[0] - 0.03 * index_dia
    y = WHEEL[1] + index_dia / 2.0 + 0.3
    body = slab(x0 + 0.1, x1, y, y + finger, STAND, STAND + WIDE)
    foot = slab(x0 + 0.1, x0 + 0.1 + 2.0 * finger + 1.0, y - 2.0 * finger - 3.0, y + finger, -1.0, STAND + WIDE)
    tip = slab(x1 - max(0.8, 0.4 * DEEP), x1, y - 0.5 * DEEP, y + 0.1, STAND, STAND + WIDE)
    return body.union(foot).union(tip)
'''
