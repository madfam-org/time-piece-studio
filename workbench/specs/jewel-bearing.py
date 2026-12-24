NAME = ("Jewel Bearing", "Cojinete de rubí")
DESC = ("Where a watch's arbors turn: a small ruby with a rounded hole and a cup that holds the oil. For the balance, the most delicate arbor of all, a second flat jewel takes the end of the pivot, and both sit in a loose cone held down by a spring. When the watch is dropped the cone slides aside, the thick part of the staff meets the metal block and the thin pivot is spared.",
        "Donde giran los ejes de un reloj: un rubí pequeño con un orificio redondeado y una copa que guarda el aceite. Para el volante, que tiene el eje más delicado, una segunda piedra plana recibe la punta del pivote, y las dos van en un cono suelto que sujeta un resorte. Cuando el reloj se cae, el cono se desliza, la parte gruesa del eje topa con el bloque de metal y el pivote delgado se salva.")
BENEFIT = ("It shows in the hand why a watch has jewels, and why a drop that broke watches a century ago no longer does.",
           "Deja ver en la mano por qué un reloj tiene rubíes, y por qué una caída que hace un siglo lo rompía ahora ya no.")
TAGS = ["jewel-bearing", "ruby", "shock-protection", "pivot", "watch"]
MODES = """
hole_jewel | Hole jewel | Rubí con orificio | #b8324a | The pivot turns in its rounded hole | El pivote gira en su orificio redondeado
cap_jewel | Cap jewel | Contrapivote | #d0506a | The end of the pivot rests on its flat face | La punta del pivote descansa en su cara plana
setting | Setting | Chatón | #c9a24a | The cone that carries both jewels | El cono que lleva los dos rubíes
block | Block | Bloque | #a9b0b8 | Fixed in the plate; the cone's seat and the staff's stop | Fijo en la platina; asiento del cono y tope del eje
spring | Spring | Resorte | #d8b866 | Presses the cap jewel and lets the cone come home | Aprieta el contrapivote y deja que el cono regrese
"""
PARAMS = """
#pivot | Pivot | Pivote
pivot_dia | 1.2 | 0.6..4/0.1 | Pivot | Pivote | Of the staff that turns here | Del eje que gira aquí
shoulder_dia | 3 | 1.5..10/0.1 | Staff | Eje | Its thickness behind the pivot | Su grueso detrás del pivote
play | 0.2 | 0.1..0.6/0.05 | Play | Juego | Around the pivot and along it | Alrededor del pivote y a lo largo
#jewels | Jewels | Rubíes
jewel_dia | 10 | 5..30/0.5 | Hole jewel | Rubí con orificio | Diameter | Diámetro
jewel_height | 3 | 1.5..9/0.1 | Its height | Su altura | With the oil cup | Con la copa del aceite
cap_height | 2.5 | 1..8/0.1 | Cap jewel | Contrapivote | Height of its dome | Altura de su domo
#mount | Mount | Montura
wall | 1.5 | 0.8..5/0.1 | Walls | Paredes | Of the setting and the block | Del chatón y del bloque
travel | 1.2 | 0.4..4/0.1 | Side travel | Recorrido lateral | How far the cone may slide in a shock | Cuánto puede deslizarse el cono en un golpe
strip | 0.8 | 0.4..2.5/0.1 | Spring | Resorte | Thickness of the strip it is cut from | Espesor de la tira de donde se corta
"""
RULES = """
shoulder_dia >= pivot_dia + 0.8 ;; The staff must be thicker than its pivot ;; El eje debe ser más grueso que su pivote
jewel_dia >= 3 * pivot_dia + 2 ;; The jewel is too small for this pivot ;; El rubí es muy pequeño para este pivote
jewel_dia >= shoulder_dia + 2 * travel + 1.5 ;; The jewel is too small for this staff ;; El rubí es muy pequeño para este eje
jewel_height >= pivot_dia + 0.6 ;; The jewel is too thin for this pivot ;; El rubí es muy delgado para este pivote
cap_height <= 0.4 * jewel_dia ;; The cap jewel is too tall ;; El contrapivote es muy alto
travel <= 1.2 * wall ;; The cone would slide off its seat ;; El cono se saldría de su asiento
strip <= 0.12 * jewel_dia ;; The spring is too thick for this size ;; El resorte es muy grueso para este tamaño
"""
PRESETS = """
plain | hole_jewel | Jewel for a train wheel | Rubí para una rueda del rodaje | pivot_dia=2, jewel_dia=12, jewel_height=4
"""
IFACES = """
pivot_hole | Pivot hole | Orificio del pivote | socket | pivot_dia, play | balance-and-spring
staff_stop | Staff stop | Tope del eje | hinge | shoulder_dia, travel
block_seat | Seat in the plate | Asiento en la platina | boss | jewel_dia, wall, travel | movement-plates
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, every part on the staff's axis, along z. The staff comes from below; its pivot ends at z = 0, on the flat face of the cap jewel. The hole jewel is under z = 0, the cap jewel over it.",
         "milímetros, todas las piezas sobre el eje del volante, a lo largo de z. El eje llega desde abajo; su pivote termina en z = 0, sobre la cara plana del contrapivote. El rubí con orificio está debajo de z = 0 y el contrapivote encima.")
FIT = ("""
All five parts share the staff's axis, so they go together as they come. The hole jewel is pressed into the setting from above, the cap jewel lies on the setting's rim, the setting drops into the block's cone and the spring closes the block: its three ears go down through the gaps in the lip and turn under it.

Follow a blow from the side. The pivot pushes the hole jewel, and with it the setting, which climbs the cone and lifts the spring. After `travel` the staff itself meets the block's opening and the pivot takes no more. Then the spring presses the setting back to the middle, because a cone has only one lowest place. For a blow along the staff the setting lifts straight up until the staff's shoulder meets the block.

A hole jewel alone, without setting or cap, is the bearing of the other wheels.
""", """
Las cinco piezas comparten el eje, así que van juntas tal como salen. El rubí con orificio entra a presión en el chatón por arriba, el contrapivote descansa en el borde del chatón, el chatón cae en el cono del bloque y el resorte cierra: sus tres orejas bajan por los huecos del labio y giran debajo de él.

Sigue un golpe de lado. El pivote empuja el rubí, y con él el chatón, que sube por el cono y levanta el resorte. Después de `travel` el propio eje topa con la abertura del bloque y el pivote ya no recibe más. Entonces el resorte regresa el chatón al centro, porque un cono sólo tiene un lugar más bajo. Con un golpe a lo largo del eje, el chatón se levanta derecho hasta que el hombro del eje topa con el bloque.

Un rubí con orificio solo, sin chatón ni contrapivote, es el cojinete de las demás ruedas.
""")
CODE = '''
J = jewel_dia / 2.0
OIL = 0.25 + play                             # room for oil between the two jewels
FOOT = -OIL - jewel_height                    # lower face of the hole jewel
CAP = J + 0.4 * wall                          # radius of the cap jewel
OUT = J + 1.6 * wall                          # the setting's largest radius
LEDGE = 0.5 * wall
SEAT = FOOT - 0.6 * wall                      # lower end of the setting
BLOCK = OUT + travel + 1.8 * wall             # radius of the block
LIP = cap_height + 0.5                        # underside of the block's lip, over the cap jewel's edge
TOP = LIP + strip + 0.3 + 0.8 * wall


def hole_jewel():
    r = pivot_dia / 2.0 + play / 2.0
    olive = 0.35 * jewel_height
    land = FOOT + 0.45 * jewel_height
    rim = 0.62 * J
    # The hole is an olive, narrowest in the middle; the oil cup is above it, toward the cap jewel.
    return turned([(r + 0.12 * olive, land - olive), (r, land), (r + 0.12 * olive, land + 0.3 * olive), (rim, -OIL), (J, -OIL), (J, FOOT + 0.12 * J), (J - 0.12 * J, FOOT),
                   (r + 0.12 * olive + 0.1 * J, FOOT)])


def cap_jewel():
    """Flat below, domed above; the crown of the dome is a small flat, where the spring presses."""
    edge = 0.3 * cap_height
    rise = cap_height - edge
    ball = (CAP * CAP + rise * rise) / (2.0 * rise)
    crown = 0.16 * CAP
    def height(r):
        return cap_height - ball + math.sqrt(ball * ball - r * r)
    dome = (cq.Workplane("XZ").moveTo(0, 0).lineTo(CAP - 0.3, 0).lineTo(CAP, 0.3 * edge).lineTo(CAP, edge)
            .threePointArc((0.6 * CAP, height(0.6 * CAP)), (crown, height(crown))).lineTo(0, height(crown)).close())
    return dome.revolve(360.0, (0, 0, 0), (0, 1, 0))


def setting():
    lip = J + 0.4 * wall + 0.15
    return turned([(J, FOOT), (J, 0.0), (lip, 0.0), (lip, 0.5 * cap_height * 0.6), (OUT, 0.5 * cap_height * 0.6), (OUT, FOOT + 0.45 * jewel_height),
                   (OUT - 0.55 * wall, SEAT), (J - LEDGE, SEAT), (J - LEDGE, FOOT)])


def slope(z, away=0.0):
    """Radius of the setting's cone at a height, and the seat's when `away` is a gap."""
    a, b = SEAT, FOOT + 0.45 * jewel_height
    return OUT - 0.55 * wall * (b - z) / (b - a) + away


def block():
    low = SEAT - 0.4 * wall
    floor = SEAT - 1.4 * wall
    hole = shoulder_dia / 2.0 + travel
    high = FOOT + 0.45 * jewel_height
    room = OUT + travel + 0.2
    body = turned([(hole, floor), (BLOCK, floor), (BLOCK, TOP), (room - 0.55 * wall, TOP), (room - 0.55 * wall, LIP + strip + 0.3), (room, LIP + strip + 0.3),
                   (room, high), (OUT + 0.05, high), (slope(SEAT, 0.05), SEAT), (max(hole, slope(SEAT) - 0.5 * wall), low), (hole, low)])
    for k in range(3):                        # the gaps the spring's ears go down through
        body = body.cut(sector(room - 2.0 * wall, room + 0.15 * wall, 120.0 * k + 40.0, 120.0 * k + 72.0, TOP, LIP + strip + 0.2))
    return body


def spring():
    room = OUT + travel + 0.2
    ring = room - 0.55 * wall - 0.4
    band = max(0.9, 0.11 * J)
    body = tube(2.0 * ring, 2.0 * (ring - band), strip, LIP)
    for k in range(3):
        ear = sector(ring - 0.5 * band, room - 0.15, 120.0 * k - 11.0, 120.0 * k + 11.0, strip, LIP)
        # Each finger leaves the ring away from an ear and reaches in to the crown of the cap jewel.
        root, tip = polar(ring - 0.5 * band, 120.0 * k + 60.0), polar(0.3 * CAP, 120.0 * k + 25.0)
        body = body.union(ear).union(capsule(root, tip, band, strip, LIP))
    return body
'''
