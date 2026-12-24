NAME = ("Fusee and Chain", "Caracol y cadena")
DESC = ("The oldest way to even out a spring. A wound spring pulls hard and a spent one pulls weakly, so the chain pulls first on the thin end of a cone and last on its wide end: what the spring loses, the longer arm gives back. The groove follows the curve that keeps the turning force the same for a spring whose pull grows evenly with each turn. The chain is made of three small plates, like a bicycle chain with no rollers.",
        "La forma más antigua de emparejar un resorte. Un resorte con cuerda jala fuerte y uno gastado jala poco, así que la cadena jala primero del extremo delgado de un cono y al final del ancho: lo que pierde el resorte lo devuelve el brazo más largo. El surco sigue la curva que mantiene igual la fuerza de giro con un resorte cuyo tirón crece parejo en cada vuelta. La cadena es de tres placas chicas, como una de bicicleta sin rodillos.")
BENEFIT = ("Before good springs and good escapements this cone was what let a spring clock keep the hour, and marine chronometers used it to the end.",
           "Antes de los buenos resortes y los buenos escapes, este cono era lo que permitía a un reloj de resorte dar bien la hora, y los cronómetros marinos lo usaron hasta el final.")
TAGS = ["fusee", "chain", "mainspring", "chronometer", "clock", "constant-force"]
MODES = """
fusee | Fusee | Caracol | #c9a24a | The cone with its groove, its arbor and the winding square | El cono con su surco, su eje y el cuadrado de cuerda
chain_barrel | Barrel | Tambor | #b98a3a | A plain drum: the chain winds on it as the clock runs, and the mainspring lives inside | Un tambor liso: la cadena se enrolla en él mientras el reloj camina, y adentro vive el muelle real
chain_pins | Plate with pins | Placa con pernos | #5f7698 | An outside plate with its two rivets | Una placa de afuera con sus dos remaches
chain_middle | Middle plate | Placa de en medio | #8fa7c4 | It joins one pair of plates to the next | Une un par de placas con el siguiente
chain_cap | Closing plate | Placa de cierre | #6f86a8 | The other outside plate: it goes on the rivets | La otra placa de afuera: entra en los remaches
"""
PARAMS = """
#fusee | Fusee | Caracol
large_dia | 48 | 30..120/1 | Wide end | Extremo ancho | Diameter of the first turn of chain | Diámetro de la primera vuelta de cadena
small_dia | 28 | 14..90/1 | Thin end | Extremo delgado | Diameter of the last turn. The spring, wound, may pull as many times harder as this is smaller | Diámetro de la última vuelta. El resorte con cuerda puede jalar tantas veces más como éste sea menor
turns | 5# | 3..8/1 | Turns | Vueltas | Of chain on the cone | De cadena en el cono
land | 1.2 | 0.6..4/0.1 | Wall between turns | Pared entre vueltas | Metal left between one turn of the groove and the next | Metal que queda entre una vuelta del surco y la siguiente
#chain | Chain | Cadena
plate | 1 | 0.6..3/0.1 | Plate thickness | Espesor de placa | There are three in the chain's height | Hay tres en la altura de la cadena
plate_wide | 3.6 | 2..10/0.1 | Plate width | Ancho de placa | At the rivets | En los remaches
link_pitch | 6 | 3..20/0.1 | Link length | Largo del eslabón | From one rivet to the next | De un remache al siguiente
play | 0.15 | 0.1..0.4/0.05 | Play | Juego | Between plates, and round the chain in its groove | Entre placas, y alrededor de la cadena en su surco
#barrel | Barrel | Tambor
barrel_dia | 50 | 26..130/1 | Barrel diameter | Diámetro del tambor | Outside, where the chain lies | Por fuera, donde descansa la cadena
wall | 2 | 1..6/0.1 | Wall and floor | Pared y fondo | Of the barrel | Del tambor
#arbor | Arbor | Eje
journal_dia | 7 | 3..24/0.5 | Journals | Muñones | Of the fusee's arbor, and the hole in the barrel's floor | Del eje del caracol, y el orificio en el fondo del tambor
square | 4.5 | 2..16/0.1 | Winding square | Cuadrado de cuerda | Across its flats | Entre caras
"""
RULES = """
large_dia >= 1.15 * small_dia ;; The cone needs a wide end and a thin end ;; El cono necesita un extremo ancho y uno delgado
large_dia <= 2.6 * small_dia ;; The cone is too steep for its chain ;; El cono es muy empinado para su cadena
small_dia >= 1.3 * plate_wide + journal_dia + 3 ;; The thin end leaves no metal round the arbor ;; El extremo delgado no deja metal alrededor del eje
link_pitch >= 1.2 * plate_wide ;; The rivets are too close together for these plates ;; Los remaches quedan muy juntos para estas placas
link_pitch * link_pitch <= 1.3 * plate_wide * small_dia / 2 ;; The links are too long to lie round the thin end ;; Los eslabones son muy largos para rodear el extremo delgado
barrel_dia * (3 * plate + 4 * play + land) >= large_dia * (3 * plate + 3 * play) ;; The turns of chain would climb on one another on the barrel: use a larger barrel or a thicker wall ;; Las vueltas de cadena se encimarían en el tambor: usa un tambor mayor o una pared más gruesa
barrel_dia >= 2 * wall + 2.4 * journal_dia + 6 ;; The barrel is too small for a spring ;; El tambor es muy chico para un muelle
1.42 * square <= journal_dia ;; The square is larger than its journal ;; El cuadrado es mayor que su muñón
"""
PRESETS = """
chronometer-fusee | fusee | Marine chronometer | Cronómetro marino | large_dia=56, small_dia=36, turns=7, plate=0.8, plate_wide=3, link_pitch=5
bracket-clock | fusee | Table clock | Reloj de mesa | large_dia=80, small_dia=42, turns=6, plate=1.4, plate_wide=5, link_pitch=8, land=1.8, barrel_dia=84, journal_dia=10, square=6
"""
IFACES = """
winding_square | Winding square | Cuadrado de cuerda | boss | square
fusee_journals | Fusee journals | Muñones del caracol | boss | journal_dia
chain_joint | Chain joint | Unión de la cadena | hinge | plate_wide, plate, play
barrel_floor | Barrel floor | Fondo del tambor | socket | journal_dia, barrel_dia | mainspring-barrel
"""
PARTS = "clock_wheels"
FRAME = ("millimetres. The fusee stands on the origin with its wide end down, and the barrel stands to its left at the same height, so the chain runs level from one to the other. The three plates of the chain are drawn round the origin, between two rivets on the x axis, each at its height in the chain.",
         "milímetros. El caracol está en el origen con el extremo ancho abajo, y el tambor a su izquierda a la misma altura, para que la cadena corra a nivel de uno a otro. Las tres placas de la cadena están dibujadas alrededor del origen, entre dos remaches sobre el eje x, cada una a su altura en la cadena.")
FIT = ("""
**The chain.** Lay a plate with pins, put the ends of two middle plates on its pins, close it with the third plate and rivet it. Then go on from the free end of the middle plate. `family.py` works out how many links the groove holds.

**The two ends.** A pin goes up through the base of the fusee and holds the first link in the groove. Another goes down through the top flange of the barrel and holds the last one.

**The curve.** If the spring pulls `large_dia / small_dia` times harder when it is wound than when it is spent, and its pull changes evenly with each turn of the barrel, the radius of the groove after a share `t` of the turns is the wide radius divided by the square root of `1 + (q² − 1) t`, where `q` is that number of times. Measure your spring and choose the two ends.

**The height.** Each link keeps its height all the time: what leaves the groove at one height lies on the barrel at the same height. That is why the barrel cannot be much smaller than the cone.

**The rest.** The great wheel turns loose on the arbor under the fusee, and a click between the two lets the fusee be wound; the one-way hub and rim of the automatic winding family do that. The spring, its arbor and the cover come from the mainspring and barrel family.
""", """
**La cadena.** Pon una placa con pernos, mete en ellos las puntas de dos placas de en medio, ciérrala con la tercera placa y remáchala. Sigue desde la punta libre de la placa de en medio. `family.py` calcula cuántos eslabones caben en el surco.

**Los dos extremos.** Un perno sube por la base del caracol y sujeta el primer eslabón en el surco. Otro baja por la brida de arriba del tambor y sujeta el último.

**La curva.** Si el resorte jala `large_dia / small_dia` veces más con cuerda que gastado, y su tirón cambia parejo con cada vuelta del tambor, el radio del surco después de una fracción `t` de las vueltas es el radio ancho entre la raíz cuadrada de `1 + (q² − 1) t`, donde `q` es ese número de veces. Mide tu resorte y elige los dos extremos.

**La altura.** Cada eslabón conserva su altura todo el tiempo: lo que sale del surco a cierta altura queda en el tambor a esa misma altura. Por eso el tambor no puede ser mucho más chico que el cono.

**Lo demás.** La rueda mayor gira suelta en el eje, debajo del caracol, y un trinquete entre los dos permite darle cuerda; de eso se encargan el cubo y el aro de un solo sentido de la familia de cuerda automática. El muelle, su árbol y la tapa vienen de la familia del muelle real y barrilete.
""")
CODE = '''
TALL = 3.0 * plate + 2.0 * play                        # height of the chain
GROOVE = TALL + 2.0 * play
RISE = GROOVE + land                                   # from one turn of the groove to the next
TIMES = large_dia / small_dia                          # how many times harder the spring pulls when it is wound
BASE = max(2.0, 2.0 * plate)                           # flange under the cone
FIRST = BASE + land + GROOVE / 2.0                     # height of the chain where it starts
TOP = FIRST + turns * RISE + GROOVE / 2.0 + land       # top of the cone
DEEP = plate_wide / 2.0 + 0.1                          # from the rivets to the bottom of the groove
LIP = 0.2 * plate_wide                                 # from the rivets to the outside of the cone
RIVET = 0.4 * plate_wide
SEAT = 1.4 * journal_dia + 2.0                         # the arbor under the cone: the great wheel and the plate
ROUND = barrel_dia / 2.0 + DEEP                        # the rivets, on the barrel
APART = large_dia / 2.0 + barrel_dia / 2.0 + 4.0 * plate_wide + 6.0
LINKS = int(2.0 * math.pi * turns * large_dia / (TIMES + 1.0) / link_pitch)      # in the groove


def reach(t):
    """Radius of the rivets after `t` turns: what the spring loses, the arm gains."""
    return large_dia / 2.0 / math.sqrt(1.0 + (TIMES ** 2 - 1.0) * max(0.0, min(1.0, t / turns)))


def level(t):
    return FIRST + RISE * t


def groove():
    """A bar bent along the chain's way: four ruled faces between four curves, and two ends."""
    count = 16 * turns
    along = [turns * k / count for k in range(count + 1)]

    def curve(out, up):
        points = []
        for t in along:
            a, r = 2.0 * math.pi * t, reach(t) + out
            points.append(cq.Vector(r * math.cos(a), r * math.sin(a), level(t) + up))
        return cq.Edge.makeSpline(points, parameters=along)

    half = GROOVE / 2.0
    edges = [curve(-DEEP, -half), curve(plate_wide, -half), curve(plate_wide, half), curve(-DEEP, half)]
    faces = [cq.Face.makeRuledSurface(edges[k], edges[(k + 1) % 4]) for k in range(4)]
    for end in ("startPoint", "endPoint"):
        faces.append(cq.Face.makeFromWires(cq.Wire.makePolygon([getattr(e, end)() for e in edges], close=True)))
    return cq.Workplane(obj=cq.Solid.makeSolid(cq.Shell.makeShell(faces)))


def fusee():
    skin = [(reach(turns * k / 12.0) + LIP, level(turns * k / 12.0)) for k in range(13)]
    cone = (cq.Workplane("XZ").moveTo(0, BASE - 0.5).lineTo(skin[0][0], BASE - 0.5).lineTo(*skin[0]).spline(skin[1:], includeCurrent=True)
            .lineTo(skin[-1][0], TOP).lineTo(0, TOP).close().revolve(360.0, (0, 0, 0), (0, 1, 0)))
    body = cone.union(disc(large_dia + 1.6 * plate_wide, BASE)).cut(groove())
    a = 0.55 * plate_wide / (large_dia / 2.0)          # the first link hangs on a pin that comes up through the base
    t = a / (2.0 * math.pi)
    body = body.cut(disc(RIVET, level(t) + GROOVE / 2.0 + 0.5 * land + 1.0, -1.0, reach(t) * math.cos(a), reach(t) * math.sin(a)))
    body = body.union(arbor([(journal_dia, SEAT + 1.0)], -SEAT)).union(arbor([(journal_dia, SEAT + 1.0)], TOP - 1.0))
    return body.union(cq.Workplane("XY").rect(square, square).extrude(2.0 * square + 0.5).translate((0, 0, TOP + SEAT - 0.5)))


def chain_barrel():
    r, rim = barrel_dia / 2.0, barrel_dia / 2.0 + 1.2 * plate_wide
    low, high = BASE, level(turns) + GROOVE / 2.0
    body = turned([(0.0, 0.0), (rim, 0.0), (rim, low), (r, low), (r, high), (rim, high), (rim, high + BASE), (0.0, high + BASE)])
    body = body.cut(disc(barrel_dia - 2.0 * wall, high + BASE, wall))
    hook = cq.Workplane("XY").box(2.0 + wall / 2.0, 1.6, 0.6 * high, centered=(False, False, False)).translate((r - wall - 2.0, 0.3, 0.2 * high))
    body = drill(body.union(hook), journal_dia + 0.3).cut(disc(RIVET, BASE + 2.0, high - 0.5 * land, 0.0, r + DEEP))
    return body.translate((-APART, 0, 0))


def chain_plate(z, hole):
    """Two round ends and a waist, so that it lies round the cone without touching the bottom of the groove."""
    x = link_pitch / 2.0
    body = disc(plate_wide, plate, z, -x, 0.0).union(disc(plate_wide, plate, z, x, 0.0)).union(capsule((-x, 0), (x, 0), 0.62 * plate_wide, plate, z))
    return drill(drill(body, hole, -x, 0.0), hole, x, 0.0) if hole else body


def chain_pins():
    x = link_pitch / 2.0
    body = chain_plate(-TALL / 2.0, 0.0)
    return body.union(disc(RIVET, TALL - 0.5 * plate, 0.5 * plate - TALL / 2.0, -x, 0.0)).union(disc(RIVET, TALL - 0.5 * plate, 0.5 * plate - TALL / 2.0, x, 0.0))


def chain_middle():
    return chain_plate(-plate / 2.0, RIVET + play)


def chain_cap():
    return chain_plate(TALL / 2.0 - plate, RIVET + 0.1)
'''
NOTIME = False
