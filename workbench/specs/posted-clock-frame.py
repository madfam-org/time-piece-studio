NAME = ("Posted clock frame", "Armazón de reloj de postes")
DESC = ("The open frame of the oldest clocks: four corner posts between two plates, with upright bars in the middle that carry the wheels. With turned posts, a bell on top and pierced frets it is a lantern clock; with plain posts, a church clock.",
        "El armazón abierto de los relojes más antiguos: cuatro postes entre dos placas, con barras verticales en medio que llevan las ruedas. Con postes torneados, una campana arriba y crestas caladas es un reloj de linterna; con postes lisos, uno de iglesia.")
BENEFIT = ("Lets a wheel be taken out by lifting a single bar, which is why this frame served for five hundred years.",
           "Permite sacar una rueda levantando una sola barra, y por eso este armazón sirvió durante quinientos años.")
TAGS = ["lantern-clock", "tower-clock", "turret-clock", "frame", "posted-frame", "birdcage", "verge", "clock"]
MODES = """
corner_post | Post | Poste | #c9a14a | Turned or plain, with a pin at each end | Torneado o liso, con un perno en cada extremo
end_plate | Plate | Placa | #b98a3b | Two alike, above and below, slotted for the bars | Dos iguales, arriba y abajo, con ranuras para las barras
upright_bar | Bar | Barra | #7f8c9a | Three alike: front, middle and back, with the wheels' holes | Tres iguales: delantera, central y trasera, con los orificios de las ruedas
bar_wedge | Wedge | Cuña | #5b6672 | Holds a bar's upper end | Sujeta el extremo superior de una barra
foot | Foot | Pata | #a77a30 | Four, under the lower plate | Cuatro, bajo la placa inferior
finial | Finial | Remate | #d1a24a | Four, over the upper plate | Cuatro, sobre la placa superior
bell_arch | Bell arch | Arco de la campana | #8d97a3 | Two crossed, from finial to finial | Dos cruzados, de remate a remate
fret | Fret | Cresta | #e0bd6b | Pierced, between two finials | Calada, entre dos remates
side_door | Side door | Puerta lateral | #c0953f | Turns on two pins between the plates | Gira en dos pernos entre las placas
"""
PARAMS = """
#size | Size | Tamaño
wide | 110 | 50..600/1 | Width | Ancho | Between the posts' axes | Entre los ejes de los postes
deep | 110 | 50..600/1 | Depth | Fondo | Between the posts' axes | Entre los ejes de los postes
high | 130 | 60..700/1 | Height | Alto | Between the plates | Entre las placas
#posts | Posts | Postes
turned_posts | 1# | 0..1/1 | Turned | Torneados | 1 for a lantern clock, 0 plain for a tower | 1 para un reloj de linterna, 0 lisos para una torre
post_dia | 14 | 6..80/0.5 | Post | Poste | Diameter | Diámetro
foot_high | 18 | 6..100/1 | Feet | Patas | Height | Altura
finial_high | 34 | 12..180/1 | Finials | Remates | Height | Altura
#works | For the wheels | Para las ruedas
plate | 5 | 2..30/0.5 | Plates | Placas | Thickness | Espesor
bar | 14 | 6..80/0.5 | Bars | Barras | Width | Ancho
pivots | 3# | 1..6/1 | Holes | Orificios | In each bar | En cada barra
pivot_dia | 3 | 1..16/0.1 | Hole size | Tamaño del orificio | For the pivots | Para los pivotes
spread | 40 | 12..260/1 | Between holes | Entre orificios | Upward | Hacia arriba
#top | Bell | Campana
bell_high | 62 | 16..400/1 | Room for the bell | Espacio para la campana | Over the finials | Sobre los remates
play | 0.3 | 0.1..1/0.05 | Play | Juego | Of tenons and pins | De espigas y pernos
"""
RULES = """
post_dia <= 0.2 * wide ;; The posts are too thick for this width ;; Los postes son muy gruesos para este ancho
post_dia <= 0.2 * deep ;; The posts are too thick for this depth ;; Los postes son muy gruesos para este fondo
bar <= 0.3 * wide ;; The bars are too wide ;; Las barras son muy anchas
plate >= 0.25 * post_dia ;; The plates are too thin for these posts ;; Las placas son muy delgadas para estos postes
0.14 * deep >= 0.8 * plate + play + 1 ;; The bars are too thick for this depth ;; Las barras son muy gruesas para este fondo
(pivots - 1) * spread <= high - 2 * bar ;; The holes run out of the bars: bring them closer ;; Los orificios se salen de las barras: acércalos
spread >= pivot_dia + 4 ;; The holes run into one another ;; Los orificios se tocan
pivot_dia <= 0.5 * bar ;; The holes are too large for the bars ;; Los orificios son muy grandes para las barras
high >= 0.7 * wide ;; The frame is too low ;; El armazón es muy bajo
finial_high >= 1.6 * post_dia ;; The finials are too short for their thickness ;; Los remates son muy cortos para su grosor
foot_high >= 0.7 * post_dia ;; The feet are too short ;; Las patas son muy cortas
play <= 0.06 * post_dia ;; Too much play for posts this thin ;; Demasiado juego para postes tan delgados
"""
PRESETS = """
tower | corner_post | Tower clock | Reloj de torre | wide=260, deep=200, high=220, turned_posts=0, post_dia=18, plate=8, bar=24, pivots=3, spread=70, pivot_dia=8, foot_high=20, finial_high=32
"""
IFACES = """
pivots | Wheel holes | Orificios de las ruedas | hinge | pivots, spread, pivot_dia | clock-gears, verge-escapement
bell | Bell | Campana | pocket | bell_high, wide | striking-works
"""
PARTS = "clock_teeth clock_wheels clock_bars clock_cases"
FRAME = ("millimetres, +y up and +z toward the viewer, the middle of the frame at the origin, the wheels' arbors along z",
         "milímetros, +y hacia arriba y +z hacia quien mira, el centro del armazón en el origen, los ejes de las ruedas a lo largo de z")
FIT = ("""
**Putting it together.** Push the posts' pins through the corners of the lower plate and turn a foot on to each. Stand the three bars in their slots. Lower the upper plate over posts and bars, turn on the finials, and press a wedge through each bar where it comes out on top.

**Two trains.** The space before the middle bar takes the going train, the space behind it the striking train. Drill the holes where your wheels want them; the row given here is a start.

**Taking out a wheel.** Pull one wedge, lift that bar a little and tip it: the wheels behind it come free, and the rest stays where it is.

**On top.** The two arches cross over the bell and end on the finials, the upper one on washers a little thicker than the strip; the bell of `striking-works` hangs from their middle. The frets stand between the finials and hide it.
""", """
**Armado.** Mete los pernos de los postes por las esquinas de la placa inferior y pon una pata en cada uno. Para las tres barras en sus ranuras. Baja la placa superior sobre postes y barras, pon los remates y mete una cuña en cada barra donde sale por arriba.

**Dos rodajes.** El espacio delante de la barra central es para el rodaje de marcha; el de atrás, para el de sonería. Perfora donde tus ruedas lo pidan; la fila que viene aquí es un comienzo.

**Para sacar una rueda.** Quita una cuña, levanta un poco esa barra e inclínala: las ruedas de atrás quedan libres y lo demás no se mueve.

**Arriba.** Los dos arcos se cruzan sobre la campana y terminan en los remates, el de arriba sobre arandelas un poco más gruesas que la cinta; la campana de `striking-works` cuelga de su centro. Las crestas van entre los remates y la esconden.
""")
NOTIME = False
CODE = '''
# Everything is built standing, with z up and the front toward -y, and turned at the end.
X, Y, H = wide / 2.0, deep / 2.0, high / 2.0
R = post_dia / 2.0
PIN = 0.5 * R                                 # radius of the posts' pins
TOP = H + plate                               # upper face of the upper plate
THICK = 0.8 * plate                           # of the bars
BARS = (-0.36 * deep, 0.0, 0.36 * deep)       # where they stand, front to back
NECK = 0.6 * bar                              # width of a bar's upper tenon
LENGTH = 0.5 * finial_high                    # how far the posts' pins stand out on top
DROP = 0.6 * foot_high                        # and below


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def corner_post():
    """Drawn at the front on the left."""
    if turned_posts:
        half = [(R, H), (R, H - 0.35 * R), (0.75 * R, H - 0.5 * R), (0.75 * R, H - 0.9 * R), (R, H - 1.1 * R), (R, H - 1.4 * R), (0.7 * R, H - 1.9 * R), (0.62 * R, 0.5 * H)]
        shape = half + [(0.7 * R, 0.08 * H), (0.7 * R, -0.08 * H)] + [(r, -z) for r, z in reversed(half)]
    else:
        shape = [(R, H), (R, -H)]
    body = turned([(0.0, TOP + LENGTH), (PIN, TOP + LENGTH), (PIN, H)] + shape + [(PIN, -H), (PIN, -TOP - DROP), (0.0, -TOP - DROP)])
    return stand(body.translate((-X, -Y, 0)))


def end_plate():
    """Drawn above; the lower one is the same, moved down."""
    body = slab((-X - 0.9 * R, X + 0.9 * R), (-Y - 0.9 * R, Y + 0.9 * R), (H, TOP))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            body = drill(body.union(disc(3.0 * R, plate, H, sx * X, sy * Y)), 2.0 * PIN + play, sx * X, sy * Y)
        body = drill(body, 0.5 * plate + play, sx * (X - 0.2 * plate), Y - 1.9 * R)
    for y in BARS:
        body = body.cut(slab((-NECK / 2.0 - play, NECK / 2.0 + play), (y - THICK / 2.0 - play, y + THICK / 2.0 + play), (H - 1.0, TOP + 1.0)))
    for y in (BARS[0] / 2.0, BARS[2] / 2.0):           # openings for ropes and hammer
        for x in (-0.5 * X, 0.5 * X):
            body = body.cut(slab((x - 0.2 * X, x + 0.2 * X), (y - 0.1 * deep, y + 0.1 * deep), (H - 1.0, TOP + 1.0)))
    return stand(body)


WEDGE = 0.35 * bar                            # height of a wedge at its thick end


def upright_bar():
    """The middle one. Its shoulders stand on the lower plate; the upper tenon takes the wedge."""
    a, b = bar / 2.0, NECK / 2.0
    body = slab((-a, a), (-THICK / 2.0, THICK / 2.0), (-H, H - play)).union(slab((-b, b), (-THICK / 2.0, THICK / 2.0), (-TOP, TOP + 1.8 * WEDGE)))
    for k in range(pivots):
        z = (k - (pivots - 1) / 2.0) * spread
        body = body.cut(cq.Workplane("XZ").circle(pivot_dia / 2.0).extrude(THICK + 2.0).translate((0, THICK / 2.0 + 1.0, z)))
    return stand(body.cut(slab((-0.25 * NECK, 0.25 * NECK), (-THICK, THICK), (TOP - play, TOP + WEDGE))))


def bar_wedge():
    """Drawn in the middle bar, driven in from the front."""
    a, long = 0.25 * NECK - play, 1.6 * THICK
    side = [(-long, TOP + 0.05), (long, TOP + 0.05), (long, TOP + 0.7 * WEDGE), (-long, TOP + 0.94 * WEDGE)]
    return stand(cq.Workplane("YZ").polyline(side).close().extrude(2.0 * a).translate((-a, 0, 0)))


def foot():
    """Drawn at the front on the left."""
    f, bore = foot_high, PIN + 0.5 * play
    shape = [(0.0, 0.0), (0.7 * R, 0.0), (1.2 * R, 0.2 * f), (1.25 * R, 0.45 * f), (0.95 * R, 0.72 * f), (0.8 * R, 0.8 * f), (1.1 * R, 0.88 * f), (1.1 * R, f), (bore, f), (bore, f - DROP - 1.0), (0.0, f - DROP - 1.0)]
    return stand(turned(shape).translate((-X, -Y, -TOP - f)))


def finial():
    """Drawn at the front on the left. The arch rests on its tip."""
    f, bore = finial_high, PIN + 0.5 * play
    shape = [(bore, 0.0), (1.1 * R, 0.0), (1.1 * R, 0.1 * f), (0.8 * R, 0.16 * f), (1.2 * R, 0.36 * f), (1.2 * R, 0.5 * f), (0.6 * R, 0.68 * f), (0.6 * R, 0.76 * f), (0.7 * R, 0.8 * f), (0.7 * R, 0.86 * f), (0.3 * R, 0.9 * f), (0.3 * R, f),
             (0.0, f), (0.0, LENGTH + 0.6), (bore, LENGTH + 0.6)]
    return stand(turned(shape).translate((-X, -Y, TOP)))


TIP = TOP + 0.9 * finial_high                 # where the arches rest
WASHER = 0.35 * plate + 0.6 * R * bell_high / math.hypot(X, Y) * 0.14 + 0.1      # under the feet of the upper one


def bell_arch():
    """From the front left finial to the back right one. The second one crosses it on washers."""
    span, thick, wide_ = math.hypot(X, Y), 0.35 * plate, 0.9 * R
    way = [polar(1.0, 180.0 - 15.0 * k) for k in range(13)]
    outer = [(span * x, bell_high * y) for x, y in way]
    inner = [((span - thick) * x, (bell_high - thick) * y) for x, y in way]
    body = cq.Workplane("XZ").polyline(outer + inner[::-1]).close().extrude(wide_).translate((0, wide_ / 2.0, 0))
    for s in (-1.0, 1.0):
        body = body.union(disc(1.5 * R, thick, 0.0, s * span, 0.0))
        body = body.cut(disc(0.6 * R + 2.0 * play, thick + 40.0, -20.0, s * span, 0.0).intersect(slab((-2.0 * span, 2.0 * span), (-R, R), (-1.0, thick + 0.5 * R))))
    body = body.cut(disc(max(1.5, 0.35 * R), 4.0 * thick, bell_high - 3.0 * thick))
    return stand(body.rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(Y, X))).translate((0, 0, TIP)))


def fret():
    """Drawn at the front: a crest that rises in the middle, with a leaf cut through on each side."""
    a, low, tall = X - 1.5 * R, TOP + 0.1, 0.8 * finial_high + 0.35 * bell_high
    edge = [(-a, low), (a, low), (a, low + 0.3 * tall), (0.8 * a, low + 0.42 * tall), (0.55 * a, low + 0.4 * tall), (0.4 * a, low + 0.62 * tall), (0.18 * a, low + 0.78 * tall), (0.0, low + tall)]
    edge = edge + [(-x, z) for x, z in reversed(edge[2:-1])]
    thick = 0.5 * plate
    y = -Y - 0.2 * R
    body = cq.Workplane("XZ").polyline(edge).close().extrude(thick).translate((0, y, 0))
    def leaf(points):
        return cq.Workplane("XZ").polyline(points).close().extrude(thick + 2.0).translate((0, y + 1.0, 0))
    for s in (-1.0, 1.0):
        body = body.cut(leaf([(s * 0.12 * a, low + 0.16 * tall), (s * 0.42 * a, low + 0.13 * tall), (s * 0.72 * a, low + 0.24 * tall), (s * 0.42 * a, low + 0.3 * tall)]))
    return stand(body.cut(leaf([(0.0, low + 0.34 * tall), (0.12 * a, low + 0.5 * tall), (0.0, low + 0.72 * tall), (-0.12 * a, low + 0.5 * tall)])))


def side_door():
    """Drawn on the left: a sheet with a pin above and below at its back edge."""
    thick, pin = 0.4 * plate, 0.25 * plate
    x, back = -X + 0.2 * plate, Y - 1.9 * R
    body = slab((x - thick / 2.0, x + thick / 2.0), (-Y + 1.3 * R, back), (-H + 2.0 * play, H - 2.0 * play)).union(disc(max(thick, 3.0 * pin), 2.0 * H - 4.0 * play, -H + 2.0 * play, x, back))
    body = body.union(disc(2.0 * pin, 2.0 * TOP - 0.6 * plate, -TOP + 0.3 * plate, x, back))
    return stand(body.union(cq.Workplane("YZ").circle(0.35 * R).extrude(0.7 * R).translate((x - thick / 2.0 - 0.6 * R, -Y + 2.0 * R, 0))))
'''
