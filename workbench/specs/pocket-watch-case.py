NAME = ("Pocket watch case", "Caja de reloj de bolsillo")
DESC = ("A case for a watch carried on a chain: a middle that holds dial and movement, a pendant with its bow and crown, a bezel that snaps on over the glass, and two hinged covers. With the front cover it is a hunter; leave it off and it is open-faced.",
        "Una caja para un reloj que se lleva con cadena: un cuerpo que sostiene la carátula y la máquina, un pendiente con su argolla y su corona, un bisel que entra a presión sobre el vidrio y dos tapas con bisagra. Con la tapa delantera es un saboneta; sin ella queda de cara descubierta.")
BENEFIT = ("Gives a pocket movement a home that opens front and back without a tool.",
           "Da a una máquina de bolsillo una caja que se abre por delante y por detrás sin herramienta.")
TAGS = ["pocket-watch", "hunter-case", "open-face", "pendant", "bow", "crown", "hinge", "watch"]
MODES = """
middle | Middle | Cuerpo | #c9a14a | Holds the movement; hinges at one end, pendant at the other | Sostiene la máquina; bisagras en un extremo y pendiente en el otro
bow | Bow | Argolla | #d1a24a | Swings in the pendant | Gira en el pendiente
crown | Crown | Corona | #a77a30 | At the end of the pendant, on the stem | Al final del pendiente, sobre la tija
bezel | Bezel | Bisel | #d9b45c | Snaps on over the glass | Entra a presión sobre el vidrio
glass | Glass | Vidrio | #bcdcec | Flat, held by the bezel | Plano, sujeto por el bisel
front_cover | Front cover | Tapa delantera | #c4983f | For a hunter; leave it off for an open face | Para un saboneta; sin ella queda descubierto
back_cover | Back cover | Tapa trasera | #b98a3b | Opens to show the movement | Se abre para ver la máquina
hinge_pin | Hinge pin | Perno de bisagra | #59636e | Two alike | Dos iguales
"""
PARAMS = """
#inside | Inside | Adentro
dial_dia | 120 | 40..300/1 | Dial | Carátula | Diameter | Diámetro
dial_thick | 2 | 1..6/0.1 | Dial thickness | Espesor de la carátula | It lies on the ledge | Se apoya en el escalón
above | 10 | 5..30/0.5 | In front | Al frente | From dial to glass, for the hands | De la carátula al vidrio, para las manecillas
below | 26 | 10..80/0.5 | Behind | Atrás | From the dial's face to the back, for the movement | De la cara de la carátula al fondo, para la máquina
#case | Case | Caja
band | 18 | 10..50/0.5 | Middle | Cuerpo | Height between the covers | Altura entre las tapas
wall | 2 | 1..6/0.1 | Covers | Tapas | Thickness | Espesor
glass_thick | 2 | 1..5/0.1 | Glass | Vidrio | Thickness | Espesor
#top | Pendant | Pendiente
pendant_dia | 14 | 6..40/0.5 | Pendant | Pendiente | Diameter | Diámetro
stem_dia | 4 | 1.5..12/0.1 | Stem | Tija | Diameter | Diámetro
bow_dia | 54 | 20..140/1 | Bow | Argolla | Outer diameter | Diámetro exterior
bow_thick | 5 | 2..14/0.5 | Bow thickness | Grosor de la argolla | Of its bar | De su barra
play | 0.2 | 0.05..0.5/0.05 | Play | Juego | Of hinges, stem and bezel | De bisagras, tija y bisel
"""
RULES = """
pendant_dia <= band - 2 ;; The pendant is thicker than the middle ;; El pendiente es más grueso que el cuerpo
stem_dia <= 0.45 * pendant_dia ;; The stem is too thick for this pendant ;; La tija es muy gruesa para este pendiente
band >= above + dial_thick + 2 ;; The middle is too low to hold the dial ;; El cuerpo es muy bajo para sostener la carátula
below >= band - above + 10 ;; The back cover would be flat: give the movement more room ;; La tapa trasera quedaría plana: da más espacio a la máquina
bow_dia >= 1.9 * pendant_dia + 2.4 * bow_thick + 6 ;; The bow does not clear the crown ;; La argolla no libra la corona
bow_dia <= 0.8 * dial_dia ;; The bow is too large for this watch ;; La argolla es muy grande para este reloj
bow_thick <= 0.6 * pendant_dia ;; The bow is thicker than the pendant can hold ;; La argolla es más gruesa de lo que aguanta el pendiente
wall <= 0.03 * dial_dia ;; The covers are too thick ;; Las tapas son muy gruesas
"""
PRESETS = """
flat_dress | middle | Thin open face | Cara descubierta delgada | above=6, below=17, band=12, dial_dia=130, pendant_dia=10, bow_dia=44, bow_thick=4, stem_dia=3
"""
IFACES = """
stem | Stem | Tija | hinge | stem_dia, play | keyless-works
dial | Dial seat | Asiento de la carátula | pocket | dial_dia, dial_thick, play | watch-dial, movement-plates
"""
PARTS = "clock_teeth clock_wheels clock_drives clock_bars clock_cases"
FRAME = ("millimetres, the dial's face at z = 0, +z toward the viewer, the pendant toward +y. The covers are drawn closed",
         "milímetros, la cara de la carátula en z = 0, +z hacia quien mira, el pendiente hacia +y. Las tapas se dibujan cerradas")
FIT = ("""
**Putting it together.** Lay the movement in from the front until the dial rests on the ledge. Put the glass in the bezel and press the bezel over the neck: a bead clicks into a groove. Set each cover's outer knuckles beside the middle's and push a pin through. Spring the bow open and let its ends into the two dimples of the pendant.

**Hunter or open face.** In a hunter the crown is worn at three o'clock, opposite the hinge, so the dial is turned a quarter to match. In an open-faced watch it is at twelve. The case is the same.

**Keeping it shut.** The covers are held by nothing but their fit. Real ones have a steel spring in the middle, a tongue that hooks the cover's edge and lets go when the crown is pressed; glue a sliver of spring steel there if you build this one.

**Size.** The parts are drawn about two and a half times the size of a real pocket watch, so that they can be printed.
""", """
**Armado.** Mete la máquina por delante hasta que la carátula se apoye en el escalón. Pon el vidrio en el bisel y aprieta el bisel sobre el cuello: un cordón entra en una ranura. Coloca los nudillos de cada tapa junto a los del cuerpo y pasa un perno. Abre un poco la argolla y deja que sus puntas entren en los dos huecos del pendiente.

**Saboneta o cara descubierta.** En un saboneta la corona se lleva a las tres, frente a la bisagra, así que la carátula se gira un cuarto. En uno descubierto está a las doce. La caja es la misma.

**Para que quede cerrada.** Las tapas se sostienen sólo por su ajuste. Las de verdad tienen un resorte de acero en el cuerpo, una lengüeta que engancha la orilla de la tapa y suelta cuando se aprieta la corona; pega ahí una tirita de acero de resorte si construyes ésta.

**Tamaño.** Las piezas se dibujan unas dos veces y media más grandes que un reloj de bolsillo de verdad, para que se puedan imprimir.
""")
NOTIME = False
CODE = '''
BORE = dial_dia / 2.0 + play                  # the dial goes in here
LIP = 0.95 * BORE                             # and rests on this ledge
NECK = BORE + 2.2                             # the bezel snaps on to this wall
STEP = 4.0                                    # height of the neck
T = above - STEP                              # the front cover closes on this plane
ZB = T - band                                 # and the back cover on this one
RING = NECK + play + 2.4                      # outer radius of the bezel
TURN = 2.5                                    # inner rounding of the covers
RM = RING + TURN + wall                       # radius of the middle
MID = (T + ZB) / 2.0                          # height of the stem
SHUT = above + 0.1 + glass_thick + 0.05 + 1.4     # front face of the bezel

K = min(0.17 * band, 0.04 * RM + 0.6)         # radius of the hinges' knuckles
AXIS = RM + K + play + 0.2                    # the hinges lie this far below the middle
WIDE = 0.5 * RM                               # length of a hinge
LONG = pendant_dia                            # length of the pendant
PIVOT = RM + 0.55 * LONG                      # the bow turns here
BEAD = play + 0.25                            # how far the bezel's bead stands out


def middle():
    z = above - 0.55 * STEP
    body = turned([(BORE, above), (NECK - 0.3, above), (NECK, above - 0.3), (NECK, z + 0.6), (NECK - 0.3 - play, z), (NECK, z - 0.6), (NECK, T), (RM, T), (RM, ZB), (LIP, ZB), (LIP, -dial_thick), (BORE, -dial_thick)])
    neck = arbor([(pendant_dia, LONG + 3.0)], RM - 3.0).union(disc(1.25 * pendant_dia, 0.18 * LONG, RM + 0.12 * LONG))
    neck = neck.union(disc(1.15 * pendant_dia, 0.12 * LONG, RM + 0.88 * LONG))
    body = body.union(neck.intersect(cq.Workplane("XY").box(4.0 * RM, band - 0.6, 6.0 * RM)).rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, 0, MID)))
    body = body.cut(disc(stem_dia + 2.0 * play, 2.0 * RM, 0.5 * BORE).rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, 0, MID)))
    body = body.cut(cq.Workplane("YZ").circle(0.3 * bow_thick + play).extrude(2.0 * pendant_dia, both=True).translate((0, PIVOT, MID))
                    .cut(slab((-DIMPLE, DIMPLE), (PIVOT - bow_thick, PIVOT + bow_thick), (MID - bow_thick, MID + bow_thick))))
    for z, s in ((T, -1.0), (ZB, 1.0)):
        a = WIDE / 6.0 - play
        tab = slab((-a, a), (-AXIS, -RM + 2.0), tuple(sorted((z + 0.05 * s, z + s * K))))
        body = body.union(tab.union(cq.Workplane("YZ").circle(K).extrude(2.0 * a).translate((-a, -AXIS, z)))).cut(cq.Workplane("YZ").circle(0.45 * K).extrude(4.0 * a).translate((-2.0 * a, -AXIS, z)))
    return body


DIMPLE = pendant_dia / 2.0 - 0.18 * pendant_dia     # the bow's ends reach this near the stem


def lid(room):
    """A cover with its inner floor `room` over the plane it closes on, drawn on z = 0 and opening round its hinge at -y."""
    r = RM - wall - TURN
    rise = 0.03 * RM
    def way(out):
        corner = [(r + (TURN + out) * math.cos(math.radians(a)), room - TURN + (TURN + out) * math.sin(math.radians(a))) for a in range(0, 91, 15)]
        return corner + [(0.5 * r, room + out + rise), (0.0, room + out + rise)]
    body = turned([(RM - wall, 0.05), (RM, 0.05)] + way(wall) + way(0.0)[::-1])
    for s in (-1.0, 1.0):
        x = sorted((s * (WIDE / 6.0 + play), s * WIDE / 2.0))
        knuckle = slab(tuple(x), (-AXIS, -0.8 * RM), (0.05, K)).union(cq.Workplane("YZ").circle(K).extrude(x[1] - x[0]).translate((x[0], -AXIS, 0)))
        body = body.union(knuckle.cut(disc(2.0 * RM - wall, 4.0 * K, -2.0 * K)))
    body = body.cut(cq.Workplane("YZ").circle(0.45 * K).extrude(2.0 * WIDE).translate((-WIDE, -AXIS, 0)))
    return body.cut(slab((-0.12 * RM, 0.12 * RM), (RM - 0.35 * wall, RM + 1.0), (0.0, 1.2)))     # a notch for the thumbnail


def front_cover():
    return lid(SHUT + 1.0 - T).translate((0, 0, T))


def back_cover():
    return lid(ZB + below).rotate((0, 0, 0), (0, 1, 0), 180.0).translate((0, 0, ZB))


def bezel():
    z, top = above - 0.55 * STEP, above + 0.1 + glass_thick + 0.05
    r = NECK + play
    return turned([(r, T + 0.05), (RING, T + 0.05), (RING, SHUT - 1.2), (RING - 1.2, SHUT), (BORE - 1.0, SHUT), (BORE - 2.2, top + 0.4), (BORE - 2.2, top), (r, top), (r, z + 0.6), (r - BEAD, z), (r, z - 0.6)])


def glass():
    return disc(2.0 * NECK, glass_thick, above + 0.1)


def bow():
    mid = bow_dia / 2.0 - bow_thick / 2.0
    end = pendant_dia / 2.0 * 1.25 + play + 0.3 + bow_thick / 2.0
    b = math.degrees(math.asin(end / mid))
    cy = PIVOT + mid * math.cos(math.radians(b))
    body = sector(mid - bow_thick / 2.0, mid + bow_thick / 2.0, -90.0 + b, 270.0 - b, 0.8 * bow_thick, -0.4 * bow_thick).translate((0, cy, 0))
    for s in (-1.0, 1.0):
        body = body.union(disc(1.1 * bow_thick, 0.8 * bow_thick, -0.4 * bow_thick, s * end, PIVOT))
        x = sorted((s * (DIMPLE + play), s * end))
        body = body.union(cq.Workplane("YZ").circle(0.3 * bow_thick).extrude(x[1] - x[0]).translate((x[0], PIVOT, 0)))
    return body.translate((0, 0, MID))


def crown():
    high = 0.6 * pendant_dia
    body = knurled(1.7 * pendant_dia, high, 24, 0.05 * pendant_dia, 0.0)
    body = body.union(disc(1.1 * pendant_dia, 0.12 * high, high)).cut(disc(stem_dia, 0.75 * high, -0.01))
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, RM + LONG + 0.4, MID))


def hinge_pin():
    """In the front hinge."""
    return cq.Workplane("YZ").circle(0.45 * K - 0.5 * play).extrude(WIDE).translate((-WIDE / 2.0, -AXIS, T))
'''
