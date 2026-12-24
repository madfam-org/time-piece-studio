NAME = ("Moon Phase", "Fases de la luna")
DESC = ("A disc with two moons turns behind a plate with two humps. One moon comes out from behind the left hump, stands full in the middle, and goes behind the right one; then the other begins. The disc has fifty-nine points, twice twenty-nine and a half days, and a finger moves it one point a day.",
        "Un disco con dos lunas gira detrás de una placa con dos lomos. Una luna sale de atrás del lomo izquierdo, queda llena en medio y se esconde tras el derecho; entonces empieza la otra. El disco tiene cincuenta y nueve puntas, el doble de veintinueve días y medio, y un dedo lo mueve una punta por día.")
BENEFIT = ("Raised moons and stars can be read by touch, so the phase of the moon is there for people who cannot see it.",
           "Las lunas y estrellas en relieve se leen con los dedos: la fase de la luna también es para quien no puede verla.")
TAGS = ["moon-phase", "calendar", "star-wheel", "jumper", "astronomy", "clock", "watch"]
MODES = """
moon_disc | Moon disc | Disco lunar | #27406b | Fifty-nine points, two moons and some stars | Cincuenta y nueve puntas, dos lunas y algunas estrellas
moon_cover | Cover | Tapa | #d9c79a | Its window has two humps that hide the moon | Su ventana tiene dos lomos que ocultan la luna
moon_jumper | Jumper | Muelle de posición | #9aa7b5 | Holds the disc still between two days | Mantiene quieto el disco entre un día y otro
moon_driver | Day finger | Dedo del día | #b98f3e | Turns once a day and moves the disc one point | Da una vuelta por día y mueve el disco una punta
"""
PARAMS = """
#moon | Moon | Luna
moon_teeth | 59# | 59..135/76 | Points | Puntas | 59 is one day off in under three years; 135 with a 16-leaf train is one off in 122 | 59 se atrasa un día en menos de tres años; 135, con un tren de 16, uno en 122
disc_dia | 90 | 50..200/1 | Disc | Disco | Over its points | Sobre sus puntas
moon_dia | 26 | 10..70/0.5 | Moon | Luna | Diameter | Diámetro
stars | 9# | 0..20/1 | Stars | Estrellas | Between the moons | Entre las lunas
relief | 0.8 | 0.3..2/0.1 | Relief | Relieve | Of moons and stars | De lunas y estrellas
#plate | Plates | Placas
thickness | 2 | 1..6/0.1 | Thickness | Espesor | Of disc, jumper and cover | Del disco, el muelle y la tapa
bore | 5 | 1.5..14/0.5 | Bore | Orificio | Of disc and finger | Del disco y del dedo
#finger | Finger and jumper | Dedo y muelle
finger_reach | 20 | 8..60/0.5 | Finger | Dedo | From its axis to its end | De su eje a su punta
blade | 1.2 | 0.6..3/0.1 | Blade | Hoja | Thickness of the jumper's spring | Grueso del resorte del muelle
screw_dia | 3 | 1.5..6/0.5 | Screws | Tornillos | Of jumper and cover | Del muelle y de la tapa
"""
RULES = """
0.445 * disc_dia >= 1.25 * moon_dia + 1 ;; The moons are too large for this disc ;; Las lunas son muy grandes para este disco
moon_dia >= 0.18 * disc_dia ;; The moons are too small for the window ;; Las lunas son muy chicas para la ventana
finger_reach <= 0.4 * disc_dia ;; The finger is too long for this disc ;; El dedo es muy largo para este disco
finger_reach >= 0.9 * bore + 4 ;; The finger is too short for its hub ;; El dedo es muy corto para su cubo
0.445 * disc_dia >= moon_dia + bore / 2 + 3 ;; The bore would reach the moons ;; El orificio llegaría a las lunas
finger_reach >= 0.14 * disc_dia ;; The finger is too short to move the disc a whole point ;; El dedo es muy corto para mover el disco una punta completa
"""
PRESETS = """
long | moon_disc | 135 points | 135 puntas | moon_teeth=135, disc_dia=160, moon_dia=46, finger_reach=32
"""
IFACES = """
moon_star | Points | Puntas | spline | moon_teeth, disc_dia
moon_bore | Arbor | Eje | hinge | bore
cover_screws | Cover screws | Tornillos de la tapa | bolt_pattern | disc_dia, screw_dia
"""
PARTS = "clock_wheels clock_jumps"
FRAME = ("millimetres, +z toward the viewer, twelve o'clock toward +y, every part where it works: the disc's axis at the origin, the disc on z = 0, the finger to the right of it and the jumper below.",
         "milímetros, +z hacia quien mira, las doce hacia +y, cada pieza donde trabaja: el eje del disco en el origen, el disco en z = 0, el dedo a su derecha y el muelle abajo.")
FIT = ("""
The four parts share one frame, so they go together as they come. The finger's axis lies on +x, at a distance the part computes so that the finger carries a point past the jumper's crest; the jumper makes the rest of the step.

**What it shows.** A moon goes round from a new moon to the next in 29.53 days. The disc shows one in half a turn, 29.5 days, so it falls behind by a day in about two years and seven months. With 135 points and a finger that comes a little more often, the error is a day in 122 years: that train is not drawn here.

**Which way.** The disc turns clockwise, and the moon is born on the left, as it is seen from Mexico and the rest of the northern half of the world. South of the tropics it is born on the right: there the disc has to turn the other way.

**Reading it.** The crescents are right. Between half and full the dark edge should bulge outward, and the hump still bites inward. Watchmakers have accepted that small untruth for centuries.
""", """
Las cuatro piezas comparten un marco, así que van juntas tal como salen. El eje del dedo está en +x, a una distancia que la pieza calcula para que el dedo lleve una punta más allá de la cresta del muelle; el muelle hace el resto del paso.

**Qué muestra.** La luna va de una luna nueva a la siguiente en 29.53 días. El disco muestra una en media vuelta, 29.5 días, así que se atrasa un día en unos dos años y siete meses. Con 135 puntas y un dedo que pasa un poco más seguido, el error es de un día en 122 años: ese tren no está dibujado aquí.

**Hacia dónde.** El disco gira en el sentido de las manecillas y la luna nace a la izquierda, como se ve desde México y el resto de la mitad norte del mundo. Al sur de los trópicos nace a la derecha: allá el disco tiene que girar al revés.

**Cómo leerlo.** Los cuernos salen bien. Entre media luna y luna llena el borde oscuro debería curvarse hacia afuera, y el lomo sigue mordiendo hacia adentro. Los relojeros aceptan esa pequeña mentira desde hace siglos.
""")
CODE = '''
TIP = disc_dia / 2.0
STEP = 2.0 * math.pi * TIP / moon_teeth
ROOT = TIP - 0.5 * STEP
NOSE = nose_for(moon_teeth, TIP, ROOT)
HOLD = nose_place(moon_teeth, TIP, ROOT, NOSE)
FINGER_X = finger_axis(moon_teeth, TIP, finger_reach, 0.7)
PATH = 0.89 * TIP - moon_dia / 2.0 - 0.4      # the circle the moons run on
PHASE = 180.0 / moon_teeth                    # a gap toward the finger
MOON_AT = 90.0
LEVEL = thickness + relief + 0.5              # lower face of the cover


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def moon_disc():
    """Drawn with one moon full, and with a gap of the points toward the finger."""
    body = flat(star_points(moon_teeth, TIP, ROOT), thickness).rotate((0, 0, 0), (0, 0, 1), PHASE)
    high = relief + 0.2
    for side in (0.0, 180.0):
        body = body.union(disc(moon_dia, high, thickness - 0.2, *spot(PATH, MOON_AT + side)))
    far = 180.0 / math.pi * (0.5 * moon_dia + 0.06 * disc_dia) / PATH          # where the stars may begin
    for k in range(stars):
        half, place = k % 2, (k // 2 + 0.5) / max(1, (stars + 1) // 2)
        turn_ = MOON_AT + 180.0 * half + far + (180.0 - 2.0 * far) * place
        lift = (0.0, 0.7, -0.6)[(k // 2 + half) % 3] * 0.3 * moon_dia
        size = 0.028 * disc_dia * (1.0 + 0.35 * ((k * 5) % 3))
        shape = [((size if i % 2 == 0 else 0.42 * size) * math.cos(math.pi * i / 5.0 + 0.3), (size if i % 2 == 0 else 0.42 * size) * math.sin(math.pi * i / 5.0 + 0.3)) for i in range(10)]
        body = body.union(flat(shape, high, thickness - 0.2).translate((*spot(PATH + lift, turn_), 0)))
    return drill(body, bore)


def moon_cover():
    inner, outer = PATH - moon_dia / 2.0 - 0.6, PATH + moon_dia / 2.0 + 0.6
    plate = disc(disc_dia + 6.0 * screw_dia, thickness, LEVEL)
    window = sector(inner, outer, 0.0, 180.0, thickness + 2.0, LEVEL - 1.0)
    for side in (-1.0, 1.0):
        window = window.cut(disc(moon_dia + 1.4, thickness + 4.0, LEVEL - 2.0, side * PATH, 0.0))
    plate = plate.cut(window)
    edge = disc_dia / 2.0 + 1.6 * screw_dia
    for degrees in (45.0, 135.0, 225.0, 315.0):
        plate = drill(plate, screw_dia, *spot(edge, degrees))
    return plate


DOWN = -90.0 if moon_teeth % 4 == 0 else 360.0 / moon_teeth * round(-90.0 * moon_teeth / 360.0)       # the gap nearest to straight down


def moon_jumper():
    at = spot(HOLD, DOWN)
    knee = spot(TIP + 0.7 * NOSE + blade, DOWN)
    foot = spot(TIP + 0.7 * NOSE + blade + 0.12 * disc_dia, DOWN - 0.42 * 180.0 / math.pi)
    return jumper(at, knee, foot, NOSE, blade, thickness, screw_dia)


def moon_driver():
    """Pointing away from the disc."""
    wide = 0.3 * STEP
    body = finger(bore, bore + 0.3 * finger_reach, finger_reach, max(wide, 0.8), thickness)
    return body.translate((FINGER_X, 0, 0))
'''
