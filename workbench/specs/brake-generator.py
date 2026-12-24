NAME = ("Brake generator", "Generador de freno")
DESC = ("The last wheel of a watch that is driven by a mainspring and held to time by quartz. Two discs full of small magnets turn on either side of flat coils. The coils feed the circuit, and when the wheel runs ahead the circuit shorts them for an instant and the wheel is braked without being touched.",
        "La última rueda de un reloj movido por un muelle y llevado a tiempo por el cuarzo. Dos discos llenos de imanes pequeños giran a ambos lados de unas bobinas planas. Las bobinas alimentan el circuito, y cuando la rueda se adelanta el circuito las pone en corto un instante y la frena sin tocarla.")
BENEFIT = ("Shows a regulator with no escapement: a wheel that only ever turns forward, and a brake that is nothing but current.",
           "Muestra un regulador sin escape: una rueda que sólo gira hacia adelante y un freno que no es más que corriente.")
TAGS = ["electromagnetic-brake", "generator", "glide-wheel", "axial-flux", "coil", "magnet", "quartz-regulated", "watch"]
MODES = """
glide_wheel | Wheel | Rueda | #c9ccd1 | Lower disc with staff and pinion | Disco inferior con eje y piñón
upper_disc | Upper disc | Disco superior | #a7b0ba | Pressed on to the staff's flat | Entra a presión en la cara plana del eje
magnet | Magnet | Imán | #3f4a56 | North and south by turns round each disc | Norte y sur alternados en cada disco
coil | Coil | Bobina | #b8683a | One for each pair of magnets | Una por cada par de imanes
coil_bridge | Coil bridge | Puente de bobinas | #2f6b4f | Holds the coils between the discs | Sostiene las bobinas entre los discos
"""
PARAMS = """
#wheel | Wheel | Rueda
wheel_dia | 90 | 40..240/1 | Discs | Discos | Diameter | Diámetro
pairs | 3# | 2..6/1 | Magnet pairs | Pares de imanes | On each disc; as many coils | En cada disco; hay igual número de bobinas
magnet_dia | 16 | 4..40/0.5 | Magnets | Imanes | Diameter | Diámetro
disc_thick | 4 | 2..12/0.1 | Disc thickness | Espesor de los discos | The magnets are let in | Los imanes van embutidos
staff_dia | 8 | 3..24/0.1 | Staff | Eje | Diameter between the discs | Diámetro entre los discos
#coils | Coils | Bobinas
coil_thick | 5 | 2..16/0.1 | Coils | Bobinas | Thickness | Espesor
gap | 1 | 0.3..4/0.1 | Air gap | Entrehierro | Between coils and discs | Entre bobinas y discos
#train | Train | Rodaje
leaves | 8# | 6..14/1 | Pinion | Piñón | Number of leaves | Número de alas
module | 1.6 | 0.6..5/0.1 | Module | Módulo | Pitch diameter divided by the leaves | Diámetro de paso entre las alas
wheel_teeth | 72# | 30..150/1 | Driving wheel | Rueda motriz | Teeth of the wheel that drives it | Dientes de la rueda que la mueve
play | 0.2 | 0.05..0.5/0.05 | Play | Juego | Of coils, magnets and disc | De bobinas, imanes y disco
"""
RULES = """
2.8 * (wheel_dia - magnet_dia - 4) >= 2 * pairs * (magnet_dia + 2) ;; The magnets touch one another: use fewer or smaller ones ;; Los imanes se tocan: usa menos o más chicos
wheel_dia - 2.6 * magnet_dia >= staff_dia + 12 ;; The coils reach the staff ;; Las bobinas llegan al eje
module * leaves <= 0.4 * wheel_dia ;; The pinion is too large ;; El piñón es muy grande
staff_dia >= 0.5 * module * leaves ;; The staff is too thin for this pinion ;; El eje es muy delgado para este piñón
staff_dia <= 0.3 * wheel_dia ;; The staff is too thick ;; El eje es muy grueso
disc_thick <= 0.12 * wheel_dia ;; The discs are too heavy for a wheel that must stop and start easily ;; Los discos son muy pesados para una rueda que debe arrancar y frenar con facilidad
"""
PRESETS = """
six_coils | glide_wheel | Six coils | Seis bobinas | wheel_dia=120, pairs=6, magnet_dia=14, staff_dia=8
"""
IFACES = """
pinion | Pinion | Piñón | profile | leaves, module, wheel_teeth | clock-gears
staff | Pivots | Pivotes | hinge | staff_dia | jewel-bearing, movement-plates
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, the staff on z, the middle of the coils at z = 0, the pinion below. The magnet and the coil are drawn on the x axis, the magnet in the lower disc",
         "milímetros, el eje en z, la mitad de las bobinas en z = 0, el piñón abajo. El imán y la bobina se dibujan sobre el eje x, el imán en el disco inferior")
FIT = ("""
**How it keeps time.** A `mainspring-barrel` and an ordinary train drive the pinion. Left alone the wheel would run faster and faster. Its magnets pass the coils and make a voltage, which feeds a quartz circuit (`quartz-module`). The circuit counts the passing pairs against the crystal; when the wheel is ahead it closes the coils on themselves for part of a turn, the current pulls against the magnets, and the wheel slows. It never stops, so the seconds hand glides.

**The magnets** face each other north to south across the gap, and alternate round each disc. Every coil then sees the same thing at the same moment, and all of them can be joined in series.

**Eight turns a second** is a usual speed. With three pairs of magnets that gives 24 waves a second, and the crystal's 32 768 are divided down to match.

**The watch charged by its rotor** uses the same idea without the brake: the swinging weight of `automatic-winding` spins a small magnet through a fast train, and the coils fill the cell of `quartz-module`. A `stepping-motor` turned by hand is such a generator too.

**Real magnets** are sold in these shapes; the drawn ones only show the place. Wind each coil with fine wire on a peg and glue it into its hole, with the two ends led out along the bridge.
""", """
**Cómo lleva el tiempo.** Un `mainspring-barrel` y un rodaje común mueven el piñón. Sola, la rueda iría cada vez más rápido. Sus imanes pasan frente a las bobinas y producen un voltaje que alimenta un circuito de cuarzo (`quartz-module`). El circuito cuenta los pares que pasan y los compara con el cristal; cuando la rueda se adelanta, cierra las bobinas sobre sí mismas durante parte de una vuelta, la corriente jala contra los imanes y la rueda se frena. Nunca se detiene, así que el segundero se desliza.

**Los imanes** se miran norte con sur a través del hueco y se alternan alrededor de cada disco. Así todas las bobinas ven lo mismo al mismo tiempo y se pueden unir en serie.

**Ocho vueltas por segundo** es una velocidad usual. Con tres pares de imanes da 24 ondas por segundo, y las 32 768 del cristal se dividen hasta igualarlas.

**El reloj que se carga con su rotor** usa la misma idea sin el freno: la masa oscilante de `automatic-winding` hace girar un imán pequeño mediante un rodaje rápido, y las bobinas llenan la celda de `quartz-module`. Un `stepping-motor` movido a mano también es un generador así.

**Los imanes de verdad** se venden con estas formas; los dibujados sólo muestran el lugar. Enrolla cada bobina con alambre fino en una clavija y pégala en su orificio, con las dos puntas llevadas hacia afuera por el puente.
""")
CODE = '''
CIRCLE = wheel_dia / 2.0 - magnet_dia / 2.0 - 2.0     # where the magnets pass
LOW = -coil_thick / 2.0 - gap                 # upper face of the lower disc
HIGH = coil_thick / 2.0 + gap                 # lower face of the upper disc
DEEP = 0.75 * disc_thick                      # of the magnets
WIRE = 1.5 * magnet_dia                       # outer diameter of a coil
EYE = 0.6 * magnet_dia                        # and of the hole in it
TENON = 0.8 * staff_dia                       # the upper disc sits on this
PIVOT = 0.3 * staff_dia
TALL = 3.0 * module + 2.0                     # length of the pinion
FOOT = LOW - disc_thick - TALL                # lower end of the pinion
FRAME = wheel_dia / 2.0 + 8.0                 # radius of the bridge


def pocketed(body, z):
    for k in range(2 * pairs):
        x, y = polar(CIRCLE, 180.0 * k / pairs)
        body = body.cut(disc(magnet_dia + play, DEEP + 1.0, z, x, y))
    return body


def lightened(body, z):
    """Holes between the magnets' circle and the hub, where there is room."""
    room = CIRCLE - magnet_dia / 2.0 - 0.8 * staff_dia - 3.0
    if room > 4.0:
        for k in range(2 * pairs):
            x, y = polar(0.8 * staff_dia + 1.5 + room / 2.0, 180.0 * (k + 0.5) / pairs)
            size = min(0.8 * room, 1.2 * math.pi * (0.8 * staff_dia + 1.5 + room / 2.0) / (2.0 * pairs))
            body = body.cut(disc(size, disc_thick + 2.0, z - 1.0, x, y))
    return body


def tenon(size, height, z):
    """Round, with a flat on the +y side that keeps the poles of the two discs facing each other."""
    return disc(size, height, z).intersect(cq.Workplane("XY").box(2.0 * size, 2.0 * size, height, centered=(True, False, False)).translate((0, 0.32 * size - 2.0 * size, z)))


def glide_wheel():
    body = lightened(pocketed(disc(wheel_dia, disc_thick, LOW - disc_thick), LOW - DEEP), LOW - disc_thick)
    body = body.union(disc(staff_dia, HIGH - LOW + 0.5 * disc_thick, LOW - 0.5 * disc_thick))
    body = body.union(tenon(TENON, disc_thick + 0.5, HIGH - 0.5)).union(disc(PIVOT, 2.0 * PIVOT + disc_thick, HIGH + 0.5))
    body = body.union(flat(clock_pinion_outline(leaves, module, wheel_teeth), TALL + 0.5, FOOT))
    return body.union(disc(PIVOT, 2.0 * PIVOT + 1.0, FOOT - 2.0 * PIVOT))


def upper_disc():
    body = lightened(pocketed(disc(wheel_dia, disc_thick, HIGH), HIGH - 1.0), HIGH)
    return body.cut(tenon(TENON + 0.1, disc_thick + 2.0, HIGH - 1.0))


def magnet():
    e = 0.06 * magnet_dia
    r = magnet_dia / 2.0
    return turned([(0.0, LOW - DEEP), (r - e, LOW - DEEP), (r, LOW - DEEP + e), (r, LOW - e), (r - e, LOW), (0.0, LOW)]).translate((CIRCLE, 0, 0))


def coil():
    """Drawn as its turns: a ring with rounded edges and shallow grooves."""
    a, b, h = EYE / 2.0, WIRE / 2.0, coil_thick / 2.0
    e = 0.12 * coil_thick
    body = turned([(a + e, -h), (b - e, -h), (b, -h + e), (b, h - e), (b - e, h), (a + e, h), (a, h - e), (a, -h + e)])
    n = max(3, int((b - a) / 1.2))
    for k in range(1, n):
        r = a + (b - a) * k / n
        for z in (-h - 1.0, h - 0.15):
            body = body.cut(tube(2.0 * r + 0.3, 2.0 * r - 0.3, 1.15, z))
    return body.translate((CIRCLE, 0, 0))


def coil_bridge():
    """Three ears take the screws; every coil lies in its own hole, with a groove for its ends."""
    h = 0.8 * coil_thick
    body = disc(2.0 * FRAME, h, -h / 2.0)
    body = drill(body, max(1.6 * staff_dia, 2.0 * (CIRCLE - WIRE / 2.0 - 2.5) if CIRCLE - WIRE / 2.0 - 2.5 > 0.8 * staff_dia else 1.6 * staff_dia))
    for k in range(pairs):
        a = 360.0 * k / pairs
        body = drill(body, WIRE + play, *polar(CIRCLE, a))
        body = body.cut(cq.Workplane("XY").box(FRAME, 1.4, 0.4 * h, centered=(False, True, False)).translate((CIRCLE, 0, 0.2 * h)).rotate((0, 0, 0), (0, 0, 1), a))
    for k in range(3):
        a = 180.0 / pairs + 120.0 * k if pairs == 3 or pairs == 6 else 45.0 + 360.0 / pairs * int(k * pairs / 3.0)
        x, y = polar(FRAME + 2.0, a)
        body = drill(body.union(disc(12.0, h, -h / 2.0, x, y)), 4.0, x, y)
    return body
'''
