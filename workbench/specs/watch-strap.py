NAME = ("Watch strap", "Correa de reloj")
DESC = ("What holds a watch on the wrist: the two halves of a strap with their loop, the buckle with its tongue, and the link and pin of a metal bracelet. Both kinds hang on the spring bars of the case.",
        "Lo que sujeta un reloj a la muñeca: las dos mitades de una correa con su pasador, la hebilla con su aguja, y el eslabón y el perno de un brazalete de metal. Los dos tipos cuelgan de los pasadores de resorte de la caja.")
BENEFIT = ("Completes any watch model, from the case to the wrist, with parts that print flat.",
           "Completa cualquier modelo de reloj, de la caja a la muñeca, con piezas que se imprimen planas.")
TAGS = ["strap", "bracelet", "buckle", "tang-buckle", "link", "spring-bar", "wrist", "watch"]
MODES = """
strap_long | Long half | Mitad larga | #7a4a2e | With the holes and the tip | Con los orificios y la punta
strap_short | Short half | Mitad corta | #6b3f27 | Carries the buckle | Lleva la hebilla
strap_loop | Loop | Pasador | #8a5a3c | Keeps the tip down | Mantiene la punta abajo
tang_buckle | Buckle | Hebilla | #c9ccd1 | A frame that turns on its bar | Un marco que gira sobre su barra
buckle_tongue | Tongue | Aguja | #a7b0ba | Goes through a hole and rests on the frame | Pasa por un orificio y descansa en el marco
buckle_bar | Buckle bar | Barra de la hebilla | #7f8c9a | Through frame, tongue and strap | A través del marco, la aguja y la correa
bracelet_link | Bracelet link | Eslabón | #b4bac2 | Each takes the next one's cheeks beside its middle | Cada uno recibe las mejillas del siguiente a los lados de su centro
link_pin | Link pin | Perno de eslabón | #5b6672 | Joins two links | Une dos eslabones
"""
PARAMS = """
#strap | Strap | Correa
strap_width | 86 | 28..238/1 | Width | Ancho | At the case | En la caja
tail_width | 72 | 20..220/1 | Width at the buckle | Ancho en la hebilla | The strap narrows to this | La correa se angosta hasta aquí
thickness | 5 | 2..14/0.5 | Thickness | Espesor | Of the strap | De la correa
long_half | 300 | 80..700/5 | Long half | Mitad larga | From the bar to the tip | Del pasador a la punta
short_half | 170 | 50..450/5 | Short half | Mitad corta | From bar to buckle | Del pasador a la hebilla
holes | 7# | 3..14/1 | Holes | Orificios | In the long half | En la mitad larga
hole_step | 18 | 6..50/1 | Between holes | Entre orificios | Along the strap | A lo largo de la correa
#bars | Bars | Barras
bar_dia | 6 | 2..16/0.5 | Bars | Barras | At the case and in the buckle | En la caja y en la hebilla
frame | 7 | 2..20/0.5 | Frame | Marco | Thickness of the buckle | Grosor de la hebilla
#link | Bracelet | Brazalete
link_long | 34 | 10..100/1 | Link | Eslabón | From one pin to the next | De un perno al siguiente
link_thick | 11 | 4..30/0.5 | Link thickness | Espesor del eslabón | At its pins | En sus pernos
play | 0.3 | 0.1..0.8/0.05 | Play | Juego | Round bars and between links | Alrededor de las barras y entre eslabones
"""
RULES = """
tail_width <= strap_width ;; The strap would widen toward the buckle ;; La correa se ensancharía hacia la hebilla
tail_width >= 0.5 * strap_width ;; The strap narrows too much ;; La correa se angosta demasiado
holes * hole_step <= 0.55 * long_half ;; The holes come too near the case ;; Los orificios llegan muy cerca de la caja
hole_step >= 1.8 * bar_dia ;; The holes run into one another ;; Los orificios se tocan
tail_width >= 7 * bar_dia ;; The strap is too narrow for its buckle ;; La correa es muy angosta para su hebilla
short_half >= 1.2 * strap_width ;; The short half is too short ;; La mitad corta es demasiado corta
long_half >= 1.4 * strap_width ;; The long half is too short ;; La mitad larga es demasiado corta
frame >= 0.8 * bar_dia + 1 ;; The frame is too thin for its bar ;; El marco es muy delgado para su barra
link_thick >= bar_dia + 3 ;; The links are too thin for their pins ;; Los eslabones son muy delgados para sus pernos
link_long >= 2.4 * link_thick + 4 ;; The links are too short to bend ;; Los eslabones son muy cortos para doblarse
strap_width >= 8 * play + 24 ;; The links are too narrow ;; Los eslabones son muy angostos
"""
PRESETS = """
bracelet | bracelet_link | Wide bracelet | Brazalete ancho | strap_width=100, tail_width=80, link_long=40, link_thick=13
"""
IFACES = """
case | Spring bars | Pasadores de resorte | hinge | strap_width, bar_dia | watch-case
"""
PARTS = "clock_wheels clock_bars clock_cases"
FRAME = ("millimetres, +z away from the wrist, each strap half and link with the bar at the case along x through the origin, running toward +y. Buckle, tongue and bar have the buckle's own bar on the x axis, the frame toward +y.",
         "milímetros, +z alejándose de la muñeca, cada mitad de la correa y cada eslabón con el pasador de la caja a lo largo de x por el origen, y hacia +y. La hebilla, la aguja y la barra tienen la barra de la hebilla en el eje x, con el marco hacia +y.")
FIT = ("""
**Material.** Print the strap's halves and the loop in a flexible filament, lying flat; buckle, tongue, links and pins in a hard one.

**On the case.** The loops at the ends take the `spring_bar` of `watch-case`, with `strap_width` a little less than the case's own.

**The buckle.** Slide the tongue into the notch of the short half and push the bar through the frame's cheeks, the strap and the tongue. The loop goes on the short half before the buckle does.

**A bracelet.** Link after link goes on, with a pin through each pair. Count ten or eleven a side at the defaults. The links bend one way and the other by about thirty degrees.
""", """
**Material.** Imprime las mitades de la correa y el pasador en filamento flexible, acostados; la hebilla, la aguja, los eslabones y los pernos en uno duro.

**En la caja.** Los extremos reciben el `spring_bar` de `watch-case`, con un `strap_width` un poco menor que el de la caja.

**La hebilla.** Mete la aguja en la muesca de la mitad corta y pasa la barra por las mejillas del marco, la correa y la aguja. El pasador de tela o piel entra en la mitad corta antes que la hebilla.

**Un brazalete.** Va eslabón tras eslabón, con un perno en cada par. Con los valores iniciales son diez u once por lado. Los eslabones se doblan hacia un lado y hacia el otro unos treinta grados.
""")
NOTIME = False
CODE = '''
HOLE = bar_dia + 2.0 * play
EYE = max(HOLE + 3.2, thickness)              # thickness of the loops round the bars
W, N = strap_width / 2.0, tail_width / 2.0
NOTCH = 1.1 * bar_dia + 2.0 * play            # width of the slot for the tongue


def rod(diameter, half, y=0.0, z=0.0):
    """A bar along x, from -half to half."""
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(2.0 * half).translate((-half, y, z))


def ribbon(length, tip):
    """The strap's flat part: it narrows until 0.6 of its length and may end in a point."""
    knee = 0.6 * length
    end = [(N, length - 0.7 * N), (0.72 * N, length - 0.28 * N), (0.36 * N, length - 0.06 * N), (0.12 * N, length)] if tip else [(N, length)]
    right = [(W, 0.0), (W, 0.8 * EYE), (N, knee)] + end
    return flat(right + [(-x, y) for x, y in reversed(right)], thickness, -thickness / 2.0)


def strap_long():
    body = ribbon(long_half, True).union(rod(EYE, W)).cut(rod(HOLE, W + 1.0))
    last = long_half - 0.7 * N - 0.6 * hole_step
    for k in range(holes):
        body = body.cut(disc(bar_dia, thickness + 2.0, -thickness / 2.0 - 1.0, 0.0, last - k * hole_step))
    return body


def strap_short():
    body = ribbon(short_half, False).union(rod(EYE, W)).union(rod(EYE, N, short_half))
    body = body.cut(rod(HOLE, W + 1.0)).cut(rod(HOLE, W + 1.0, short_half))
    return body.cut(slab((-NOTCH / 2.0, NOTCH / 2.0), (short_half - 1.6 * EYE, short_half + EYE), (-EYE, EYE)))


def strap_loop():
    """A flat tube; the strap and its tip pass through it one on the other."""
    room, high = N + 1.5, 2.0 * thickness + 1.6
    skin = max(1.6, 0.4 * thickness)
    return slab((-room - skin, room + skin), (-0.16 * tail_width, 0.0), (-skin, high + skin)).cut(slab((-room, room), (-tail_width, 1.0), (0.0, high)))


CHEEK = N + play + 0.4                        # inner face of the frame's sides
FAR = 0.62 * tail_width                       # how far the frame reaches


def tang_buckle():
    z = 0.5 * frame
    body = slab((-CHEEK - frame, CHEEK + frame), (0.0, FAR + frame), (-z, z)).cut(slab((-CHEEK, CHEEK), (-1.0, FAR), (-z - 1.0, z + 1.0)))
    for s in (-1.0, 1.0):
        x = CHEEK if s > 0 else -CHEEK - frame
        body = body.union(cq.Workplane("YZ").circle(z).extrude(frame).translate((x, 0, 0)))
    return body.cut(rod(0.5 * bar_dia + 2.0 * play, CHEEK + 0.6 * frame))


def buckle_bar():
    """Thinner at its ends, which snap into the frame's cheeks."""
    return rod(bar_dia, CHEEK - 0.3).union(rod(0.5 * bar_dia, CHEEK + 0.5 * frame))


def buckle_tongue():
    """It lies on the far side of the frame, bent up by the frame's half thickness."""
    wide, thick = 0.55 * bar_dia, 0.4 * bar_dia
    rest = 0.5 * frame + 0.1
    side = [(0.0, 0.5 * HOLE + 0.2), (FAR - 2.0, rest), (FAR + 0.9 * frame, rest), (FAR + 0.9 * frame, rest + 0.6 * thick), (FAR - 2.0, rest + thick), (0.0, 0.5 * EYE)]
    blade = cq.Workplane("YZ").polyline(side).close().extrude(2.0 * wide * 0.9).translate((-0.9 * wide, 0, 0))
    return blade.union(rod(EYE, 0.5 * NOTCH - play)).cut(rod(HOLE, NOTCH))


TURN = link_thick / 2.0
GAP = 1.6 * play
TAB = strap_width / 6.0                       # half the width of a link's middle


def bar_side(first, last, half_from, half_to):
    """A flat bar with round ends seen from the side, lying between two distances from the middle."""
    body = cq.Workplane("YZ").circle(TURN).extrude(half_to - half_from).translate((half_from, first, 0))
    body = body.union(cq.Workplane("YZ").circle(TURN).extrude(half_to - half_from).translate((half_from, last, 0)))
    return body.union(slab((half_from, half_to), (first, last), (-TURN, TURN)))


def bracelet_link():
    low, high = 2.0 * TURN + GAP, link_long - 2.0 * TURN - GAP      # here all three bars are one
    body = bar_side(low + 0.8 * TURN, link_long, -TAB, TAB)
    for side in ((TAB + GAP / 2.0, W), (-W, -TAB - GAP / 2.0)):
        body = body.union(bar_side(0.0, high - 0.8 * TURN, *side))
    wide = TAB + 0.4 * (W - TAB)
    middle = slab((-wide, wide), (TURN + GAP + 0.1 * TURN, link_long - TURN - GAP - 0.1 * TURN), (-0.8 * TURN, 0.8 * TURN))
    body = body.union(middle)
    return body.cut(rod(HOLE, W + 1.0)).cut(rod(HOLE, W + 1.0, link_long))


def link_pin():
    return rod(bar_dia, W - 0.5)
'''
