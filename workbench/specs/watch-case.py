NAME = ("Watch case", "Caja de reloj de pulso")
DESC = ("The body of a watch, round or rectangular, that keeps water out: a middle with lugs, a glass on a gasket, a back that screws in or is held by four screws, and the rings that seal it. It takes the dial from behind, against a ledge, with room above for the hands and below for the movement.",
        "El cuerpo de un reloj de pulso, redondo o rectangular, que no deja entrar el agua: una carrura con asas, un cristal sobre su junta, un fondo que se enrosca o va con cuatro tornillos, y los aros que lo sellan. Recibe la carátula por atrás, contra una cornisa, con espacio arriba para las manecillas y abajo para la máquina.")
BENEFIT = ("Gives every watch model a body that closes like a real one, so people can take it apart and see where water is stopped.",
           "Le da a cada modelo de reloj un cuerpo que cierra como uno de verdad, para poder desarmarlo y ver dónde se detiene el agua.")
TAGS = ["watch-case", "case-back", "gasket", "crystal", "lugs", "water-resistance", "spring-bar", "watch"]
MODES = """
round_case | Round case | Caja redonda | #a7b0ba | With lugs, a thread for the back and holes for crown, buttons and valve | Con asas, rosca para el fondo y orificios para corona, pulsadores y válvula
screw_back | Screw back | Fondo roscado | #8d97a3 | Six notches for the key | Seis muescas para la llave
back_seal | Back gasket | Junta del fondo | #c0504d | Lies in the back's groove | Va en la ranura del fondo
round_glass | Round glass | Cristal redondo | #bcdcec | Pressed into its gasket | Entra a presión en su junta
glass_seal | Glass gasket | Junta del cristal | #e6e2d6 | Under and around the glass | Debajo y alrededor del cristal
square_case | Rectangular case | Caja rectangular | #5b6672 | For a digital watch, with four buttons | Para un reloj digital, con cuatro pulsadores
square_back | Rectangular back | Fondo rectangular | #77828f | Four screws, one gasket | Cuatro tornillos y una junta
square_seal | Rectangular gasket | Junta rectangular | #b5443f | Runs inside the screws | Pasa por dentro de los tornillos
square_glass | Rectangular glass | Cristal rectangular | #a9cfe2 | Cemented into its recess | Se pega en su hueco
spring_bar | Spring bar | Pasador de resorte | #c9ccd1 | Holds the strap between the lugs | Sujeta la correa entre las asas
"""
PARAMS = """
#round | Round case | Caja redonda
case_dia | 172 | 80..420/1 | Diameter | Diámetro | Without lugs and crown | Sin asas ni corona
dial_dia | 120 | 50..320/1 | Dial | Carátula | Its diameter | Su diámetro
#square | Rectangular case | Caja rectangular
square_wide | 150 | 70..320/1 | Width | Ancho | From nine to three | De las nueve a las tres
square_long | 176 | 70..320/1 | Length | Largo | From twelve to six, without lugs | De las doce a las seis, sin asas
#room | Room inside | Espacio interior
below | 44 | 16..140/1 | Under the dial | Bajo la carátula | For the movement | Para la máquina
above | 14 | 4..50/0.5 | Over the dial | Sobre la carátula | For the hands | Para las manecillas
dial_thick | 2.8 | 1..8/0.1 | Dial thickness | Espesor de la carátula | With its raised marks, which rest on a ledge | Con sus marcas en relieve, que descansan en una cornisa
#holes | Holes | Orificios
stem_down | 18 | 6..80/0.5 | Stem | Tija | Its axis, below the dial | Su eje, bajo la carátula
tube_dia | 14 | 4..36/0.5 | Crown tube | Tubo de la corona | Hole in the case | Orificio en la caja
button_dia | 8 | 3..24/0.5 | Buttons | Pulsadores | Hole in the case | Orificio en la caja
buttons | 0# | 0..1/1 | Chronograph buttons | Pulsadores de cronógrafo | 1 drills two beside the crown | 1 perfora dos junto a la corona
valve_dia | 0 | 0..36/0.5 | Helium valve | Válvula de helio | Hole opposite the crown, 0 for none | Orificio frente a la corona, 0 para no ponerlo
#fit | Closing | Cierre
pitch | 4 | 2..10/0.5 | Thread | Rosca | Advance of the back in one turn | Avance del fondo en una vuelta
glass | 6 | 2..16/0.5 | Glass | Cristal | Thickness | Espesor
seal | 2.4 | 1.2..6/0.1 | Gaskets | Juntas | Thickness | Espesor
back | 5 | 2.5..14/0.5 | Back | Fondo | Thickness | Espesor
screw_dia | 3 | 1.5..8/0.1 | Screws | Tornillos | Of the rectangular back | Del fondo rectangular
play | 0.25 | 0.1..0.6/0.05 | Play | Juego | Between parts that slide or turn | Entre piezas que deslizan o giran
#strap | Strap | Correa
strap_width | 88 | 30..240/1 | Strap width | Ancho de la correa | Between the lugs | Entre las asas
lug | 12 | 4..36/0.5 | Lugs | Asas | Thickness | Espesor
bar_dia | 6 | 2..16/0.5 | Spring bar | Pasador | Diameter | Diámetro
"""
RULES = """
case_dia >= dial_dia + 0.7 * pitch + 3 * seal + 4 * play + 16 ;; The case is too small for its dial, thread and gasket ;; La caja es muy chica para su carátula, su rosca y su junta
below >= stem_down + 0.5 * tube_dia + 3 * pitch + 2 ;; The crown's hole would cut the thread of the back: go deeper ;; El orificio de la corona cortaría la rosca del fondo: dale más profundidad
stem_down >= 0.5 * tube_dia + 1 ;; The crown's hole would come up under the dial ;; El orificio de la corona saldría bajo la carátula
below >= stem_down + 0.5 * valve_dia + 3 * pitch + 2 ;; The valve's hole would cut the thread of the back ;; El orificio de la válvula cortaría la rosca del fondo
stem_down >= 0.5 * valve_dia + 1 ;; The valve's hole would come up under the dial ;; El orificio de la válvula saldría bajo la carátula
button_dia <= tube_dia ;; The buttons are wider than the crown's tube ;; Los pulsadores son más anchos que el tubo de la corona
tube_dia <= 0.14 * case_dia ;; The crown's tube is too wide for this case ;; El tubo de la corona es muy ancho para esta caja
valve_dia <= 0.14 * case_dia ;; The valve is too wide for this case ;; La válvula es muy ancha para esta caja
pitch >= 4 * play ;; Too much play for this thread ;; Demasiado juego para esta rosca
strap_width + 2 * lug <= 0.76 * case_dia ;; The lugs stand outside the round case ;; Las asas se salen de la caja redonda
strap_width + 2 * lug <= square_wide ;; The lugs stand outside the rectangular case ;; Las asas se salen de la caja rectangular
square_long >= 0.7 * square_wide ;; The rectangular case is too short ;; La caja rectangular es muy corta
below >= 5 * screw_dia + 4 ;; The screws are too long for this depth ;; Los tornillos son muy largos para esta profundidad
square_wide >= 8 * screw_dia + 7 * seal + 40 ;; No room is left inside the rectangular case ;; No queda espacio dentro de la caja rectangular
back >= seal + 1 ;; The back is thinner than its gasket's groove needs ;; El fondo es más delgado de lo que pide la ranura de su junta
glass >= 0.03 * dial_dia ;; The glass is too thin for its width ;; El cristal es muy delgado para su ancho
lug >= bar_dia ;; The lugs are too thin for the bar ;; Las asas son muy delgadas para el pasador
below >= 3 * bar_dia ;; The case is too flat for this bar ;; La caja es muy plana para este pasador
"""
PRESETS = """
diver | round_case | Dive watch | Reloj de buceo | case_dia=196, below=52, glass=9, seal=3, valve_dia=14, back=7
chronograph | round_case | Chronograph | Cronógrafo | case_dia=184, below=60, buttons=1, stem_down=24
digital | square_case | Digital watch | Reloj digital | square_wide=150, square_long=170, below=36, above=6, stem_down=16, tube_dia=8, pitch=3
"""
IFACES = """
dial | Dial seat | Asiento de la carátula | pocket | dial_dia, dial_thick | watch-dial
crown | Crown and stem | Corona y tija | pocket | tube_dia, stem_down | watch-seals, keyless-works
strap | Strap | Correa | hinge | strap_width, bar_dia | watch-strap
"""
PARTS = "clock_wheels clock_bars clock_cases"
FRAME = ("millimetres, +z toward the viewer, the dial's underside in the plane z = 0 with its middle at the origin, twelve o'clock on +y, the crown on +x",
         "milímetros, +z hacia quien mira, el revés de la carátula en el plano z = 0 con su centro en el origen, las doce hacia +y, la corona hacia +x")
FIT = ("""
**Closing it.** The glass goes into its gasket and both are pressed into the case from the front. Dial and movement go in from behind until the dial meets the ledge; a ring from `movement-holder`, or a printed spacer, keeps them there. Grease the back's gasket, lay it in the groove and screw the back home.

**Where water is stopped.** At three places: under the glass, under the back and at the stem. A gasket is drawn at its squeezed height; make it a tenth thicker. The crown, the buttons and the helium valve have their own in `watch-seals`.

**The back** has a real thread, drawn as a ridge on each wall. Print it standing and turn it in by hand first.

**A rotating bezel.** The `case_seat` of `watch-bezel` is cemented on the front; choose its sizes so that its opening clears the glass.

**This is a model** at about ten times life size. It keeps out splashes at best and is no dive watch.
""", """
**Para cerrarla.** El cristal entra en su junta y los dos van a presión en la caja por el frente. La carátula y la máquina entran por atrás hasta que la carátula toca la cornisa; un aro de `movement-holder`, o un separador impreso, los mantiene ahí. Engrasa la junta del fondo, ponla en su ranura y enrosca el fondo hasta el tope.

**Dónde se detiene el agua.** En tres lugares: bajo el cristal, bajo el fondo y en la tija. Cada junta está dibujada ya apretada; hazla un décimo más gruesa. La corona, los pulsadores y la válvula de helio tienen las suyas en `watch-seals`.

**El fondo** tiene una rosca de verdad, dibujada como un filete en cada pared. Imprímelo de pie y primero enróscalo a mano.

**Un bisel giratorio.** El `case_seat` de `watch-bezel` se pega al frente; elige sus medidas para que su abertura libre el cristal.

**Es un modelo** de unas diez veces el tamaño real. Cuando mucho aguanta salpicaduras y no es un reloj de buceo.
""")
NOTIME = "water"
CODE = '''
R = case_dia / 2.0
BORE = dial_dia / 2.0 + play                  # where dial and movement go in
OPEN = 0.46 * dial_dia                        # the opening in front of the dial
LEDGE = dial_thick + 0.1                      # underside of the ledge
SEAT = dial_thick + above                     # where the glass's gasket lies
GLASS = OPEN + 0.02 * dial_dia + 1.5          # radius of the glass
HOLD = GLASS + seal                           # and of the gasket round it
FRONT = SEAT + seal + 0.6 * glass             # front face of the case
FLOOR = -below                                # the case's underside, and the back's inner face

DEPTH = 0.35 * pitch                          # of the thread
SKIRT_IN = BORE + 0.2
MALE = SKIRT_IN + 2.4                         # wall of the back's skirt
FEMALE = MALE + DEPTH + play                  # wall of the case's thread
SKIRT = 2.6 * pitch                           # height of the skirt
GROOVE = FEMALE + 1.2                         # the back's gasket begins here
GASKET = 1.4 * seal                           # its width
FLANGE = GROOVE + GASKET + 1.6                # the back's radius
SUNK = 0.7 * seal                             # how deep the gasket lies in the back; the rest in the case

KNUCKLE = bar_dia / 2.0 + 2.5                 # radius of a lug's end
BAR_Z = FLOOR + KNUCKLE + 1.0
SX, SY = square_wide / 2.0, square_long / 2.0
CORNER = 0.09 * square_wide
AT = max(screw_dia + 1.5, 0.3 * CORNER + 0.71 * (screw_dia + 1.3))     # the screws lie this far inside the outline, clear of its round corners
RIM = 1.8                                     # of metal outside the gasket
CUT = SX + SY - 2.0 * AT - math.sqrt(2.0) * (0.5 * screw_dia + play + 1.5)     # x + y where the gasket passes a screw
WALL = RIM + 1.4 * seal + 1.2


def octagon(inside):
    """The rectangle the gasket follows, its corners cut off so that it passes inside the screws."""
    x, y, cut = SX - RIM - inside, SY - RIM - inside, CUT - math.sqrt(2.0) * inside
    return [(x, cut - x), (cut - y, y), (y - cut, y), (-x, cut - x), (-x, x - cut), (y - cut, -y), (cut - y, -y), (x, x - cut)]


def lugs(edge, bar_y, high):
    """Four horns from `edge` (inside the body) to the bar's axis at `bar_y`."""
    side = [(edge, high), (bar_y + 0.5 * KNUCKLE, BAR_Z + 0.87 * KNUCKLE), (bar_y + KNUCKLE, BAR_Z), (bar_y + 0.7 * KNUCKLE, BAR_Z - 0.7 * KNUCKLE),
            (bar_y, BAR_Z - KNUCKLE), (edge, FLOOR + 1.0)]
    out = None
    for x in (strap_width / 2.0, -strap_width / 2.0 - lug):
        horn = cq.Workplane("YZ").polyline(side).close().extrude(lug).translate((x, 0, 0))
        out = horn if out is None else out.union(horn)
    return out.union(out.rotate((0, 0, 0), (0, 0, 1), 180.0))


def bar_holes(body, bar_y):
    reach = strap_width / 2.0 + 0.6 * lug
    for s in (-1.0, 1.0):
        body = body.cut(cq.Workplane("YZ").circle(0.25 * bar_dia + play).extrude(2.0 * reach).translate((-reach, s * bar_y, BAR_Z)))
    return body


def radial(diameter, start, end, degrees):
    """A drill toward the middle, at the stem's height."""
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(end - start).translate((start, 0, -stem_down)).rotate((0, 0, 0), (0, 0, 1), degrees)


def ports():
    """(diameter, direction) of each hole in the wall."""
    out = [(tube_dia, 0.0)]
    if buttons:
        out += [(button_dia, 28.0), (button_dia, -28.0)]
    if valve_dia > 0.5:
        out += [(valve_dia, 180.0)]
    return out


def flat_at(diameter):
    """Radius of the flat turned for a crown, a button or a valve."""
    return math.sqrt(R * R - (1.2 * diameter) ** 2)


def round_bar():
    return R + bar_dia / 2.0 + 0.05 * dial_dia + 2.0


def round_case():
    low, soft = 0.03 * R, 0.5 * (R - HOLD)
    shell = turned([(0.5 * OPEN, FLOOR), (R - low, FLOOR), (R, FLOOR + low), (R, FRONT - 1.2 * soft), (R - soft, FRONT), (0.5 * OPEN, FRONT)])
    body = shell.union(lugs(0.0, round_bar(), FRONT - 1.4 * soft))
    body = body.cut(turned([(0.0, FLOOR - 1.0), (FEMALE, FLOOR - 1.0), (FEMALE, FLOOR + 3.0 * pitch), (BORE, FLOOR + 3.0 * pitch), (BORE, LEDGE), (OPEN, LEDGE),
                            (OPEN, SEAT), (HOLD, SEAT), (HOLD, FRONT + 1.0), (0.0, FRONT + 1.0)]))
    body = body.cut(tube(2.0 * (GROOVE + GASKET), 2.0 * GROOVE, seal - SUNK + 1.0, FLOOR - 1.0))
    for wide, at in ports():
        body = body.cut(radial(wide, 0.5 * R, R + 1.0, at)).cut(radial(2.4 * wide, flat_at(wide), R + 1.0, at))
    body = body.union(screw_ridge(FEMALE, DEPTH, pitch, FLOOR + 0.9 * pitch, 1.6, play, False))
    return bar_holes(body, round_bar())


def screw_back():
    body = turned([(0.0, FLOOR - back), (FLANGE - 1.0, FLOOR - back), (FLANGE, FLOOR - back + 1.0), (FLANGE, FLOOR), (MALE, FLOOR), (MALE, FLOOR + SKIRT), (SKIRT_IN, FLOOR + SKIRT),
                   (SKIRT_IN, FLOOR), (0.0, FLOOR)])
    body = body.cut(tube(2.0 * (GROOVE + GASKET), 2.0 * GROOVE, SUNK + 1.0, FLOOR - SUNK))
    body = body.union(screw_ridge(MALE, DEPTH, pitch, FLOOR + 1.4 * pitch, 0.8, play))
    notch = slab((0.8 * SKIRT_IN, SKIRT_IN), (-0.06 * R, 0.06 * R), (FLOOR - back - 1.0, FLOOR - 0.5 * back))
    return body.cut(around(notch, 6))


def back_seal():
    return tube(2.0 * (GROOVE + GASKET) - 0.2, 2.0 * GROOVE + 0.2, seal, FLOOR - SUNK)


def round_glass():
    top, edge = SEAT + seal + glass, 0.2 * glass
    return turned([(0.0, SEAT + seal), (GLASS, SEAT + seal), (GLASS, top - edge), (GLASS - edge, top), (0.0, top)])


def glass_seal():
    return turned([(OPEN + 0.5, SEAT), (HOLD, SEAT), (HOLD, FRONT - 0.4), (GLASS, FRONT - 0.4), (GLASS, SEAT + seal), (OPEN + 0.5, SEAT + seal)])


def square_bar():
    return SY + bar_dia / 2.0 + 0.05 * dial_dia + 2.0


def corners():
    return [(sx * (SX - AT), sy * (SY - AT)) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]


WINDOW = (SX - WALL - 0.05 * square_wide, SY - WALL - 0.05 * square_wide)
SHEET = (WINDOW[0] + 0.02 * square_wide + 1.0, WINDOW[1] + 0.02 * square_wide + 1.0)     # half the glass
SHUT = SEAT + 0.8 * glass                     # front face of this case


def groove(low, high, spare=0.0):
    """The ring the gasket fills."""
    return flat(octagon(spare), high - low, low).cut(flat(octagon(GASKET - spare), high - low + 2.0, low - 1.0))


def square_case():
    bevel = 0.5 * (SX - SHEET[0])
    top = SHUT - 0.8 * bevel
    body = rounded(SX, SY, CORNER, (FLOOR, top)).union(moulding(SX, SY, [(0.0, top), (-bevel, SHUT)]).intersect(rounded(SX, SY, CORNER, (top - 1.0, SHUT + 1.0))))
    body = body.union(lugs(SY - 0.5 * RIM, square_bar(), top - 1.0))
    body = body.cut(flat(octagon(GASKET + 1.2), LEDGE - FLOOR + 1.0, FLOOR - 1.0)).cut(groove(FLOOR - 1.0, FLOOR + seal - SUNK))
    body = body.cut(rounded(WINDOW[0], WINDOW[1], 2.0, (LEDGE - 1.0, SEAT + 1.0))).cut(rounded(SHEET[0], SHEET[1], 2.5, (SEAT, SHUT + 1.0)))
    for x, y in corners():
        body = body.cut(disc(0.84 * screw_dia, 5.0 * screw_dia + 1.0, FLOOR - 1.0, x, y))
    for s in (-1.0, 1.0):
        for y in (-0.42 * SY, 0.42 * SY):
            body = body.cut(cq.Workplane("YZ").circle(button_dia / 2.0).extrude(WALL + 6.0).translate((s * SX - (WALL + 3.0), y, -stem_down)))
    return bar_holes(body, square_bar())


def square_back():
    body = rounded(SX, SY, CORNER, (FLOOR - back, FLOOR)).cut(groove(FLOOR - SUNK, FLOOR + 1.0))
    for x, y in corners():
        body = body.cut(disc(screw_dia + 2.0 * play, back + 2.0, FLOOR - back - 1.0, x, y)).cut(disc(2.0 * screw_dia, 0.45 * back + 1.0, FLOOR - back - 1.0, x, y))
    return body


def square_seal():
    return groove(FLOOR - SUNK, FLOOR + seal - SUNK, 0.1)


def square_glass():
    return rounded(SHEET[0] - play, SHEET[1] - play, 2.5 - play, (SEAT, SEAT + glass))


def spring_bar():
    """Drawn where it works, between the lugs of the round case at twelve."""
    half, y = strap_width / 2.0, round_bar()
    bar = cq.Workplane("YZ").circle(bar_dia / 2.0).extrude(2.0 * half - 1.0).translate((-half + 0.5, y, BAR_Z))
    return bar.union(cq.Workplane("YZ").circle(0.25 * bar_dia).extrude(2.0 * half + lug).translate((-half - 0.5 * lug, y, BAR_Z)))
'''
