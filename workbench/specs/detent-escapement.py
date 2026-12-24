NAME = ("Chronometer Detent Escapement", "Escape de cronómetro")
DESC = ("The escapement of the marine chronometer, the clock that gave ships their longitude. The wheel is held by a stone on a thin spring, the detent. Once in each full swing a small pallet on the balance pushes the detent aside, the wheel jumps, and one tooth drives the balance directly, with no lever between them and no oil. On the way back the small pallet slips past a light spring and the wheel does not move.",
        "El escape del cronómetro marino, el reloj que dio a los barcos su longitud. La rueda está detenida por una piedra sobre un resorte delgado, el muelle de reposo. Una vez por oscilación completa una paleta pequeña del volante aparta el muelle, la rueda salta y un diente empuja el volante directamente, sin palanca entre los dos y sin aceite. De regreso la paleta pequeña pasa doblando un resorte ligero y la rueda no se mueve.")
BENEFIT = ("Ships found their way with this mechanism for a century and a half. Large enough to hold, its single push and its silent return can be followed step by step.",
           "Con este mecanismo los barcos hallaron su rumbo durante siglo y medio. En un tamaño que cabe en las manos, su único empuje y su regreso callado se siguen paso a paso.")
TAGS = ["detent-escapement", "chronometer-escapement", "marine-chronometer", "spring-detent", "escapement", "watch"]
MODES = """
wheel | Wheel | Rueda | #c9a24a | Pointed teeth, their front faces leaning back | Dientes en punta, con la cara delantera inclinada hacia atrás
staff | Staff and rollers | Eje y platillos | #8fa7c4 | The large roller that takes the push and the small one that lets the wheel go | El platillo grande que recibe el empuje y el pequeño que suelta la rueda
detent | Detent | Muelle de reposo | #5f7698 | Foot, spring, locking stone and horn in one piece | Pie, resorte, piedra de reposo y cuerno en una pieza
passing_spring | Passing spring | Resorte de paso | #d8b866 | The light strip that lets the small pallet back | La tira ligera que deja regresar a la paleta pequeña
"""
PARAMS = """
#wheel | Wheel | Rueda
teeth | 15# | 12..18/1 | Teeth | Dientes | Fifteen in most box chronometers | Quince en casi todos los cronómetros de caja
outer_dia | 100 | 60..180/1 | Diameter | Diámetro | Across the tips of the teeth | Entre las puntas de los dientes
drop | 1.5° | 0.8..3/0.1 | Drop | Caída | Free turn of the wheel before and after the push | Giro libre de la rueda antes y después del empuje
#staff | Rollers | Platillos
roller_dia | 46 | 24..100/1 | Large roller | Platillo grande | It turns between two teeth and takes the push | Gira entre dos dientes y recibe el empuje
small_dia | 20 | 8..50/0.5 | Small roller | Platillo pequeño | Across the tip of its pallet, twice over | Dos veces de su centro a la punta de su paleta
staff_dia | 6 | 2..16/0.1 | Staff | Eje | Through both rollers | A través de los dos platillos
pivot_dia | 1.6 | 0.6..5/0.1 | Pivots | Pivotes | Of the staff | Del eje
#detent | Detent | Muelle de reposo
lock | 1.2 | 0.5..3/0.1 | Lock | Reposo | How deep the stone holds a tooth | Cuánto entra la piedra para detener un diente
bar | 3 | 1.5..8/0.1 | Bar | Barra | Thickness of the stiff part | Grueso de la parte rígida
blade | 0.6 | 0.4..1.5/0.1 | Spring | Resorte | Thickness of the part that bends | Grueso de la parte que se dobla
strip | 0.5 | 0.4..1.2/0.1 | Passing spring | Resorte de paso | Its thickness | Su grueso
#body | Bodies | Cuerpos
rim_width | 5 | 2..14/0.5 | Rim width | Ancho del aro | Of the wheel | De la rueda
hub_dia | 14 | 5..40/0.5 | Hub diameter | Diámetro del cubo | Of the wheel | De la rueda
bore | 3 | 1..12/0.1 | Bore | Barreno | Hole for the wheel's arbor | Orificio para el eje de la rueda
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of the wheel and of the detent | De la rueda y del muelle
"""
RULES = """
roller_dia >= 0.4 * outer_dia ;; The large roller is too small: the push would be too short and steep ;; El platillo grande es muy chico: el empuje sería corto y muy inclinado
roller_dia <= 0.6 * outer_dia ;; The large roller would reach the locking stone ;; El platillo grande llegaría a la piedra de reposo
small_dia >= 0.17 * outer_dia ;; The small roller is too small to push the detent aside ;; El platillo pequeño no alcanza a apartar el muelle
small_dia <= 0.24 * outer_dia ;; The small roller is too large for this wheel ;; El platillo pequeño es muy grande para esta rueda
staff_dia <= 0.45 * small_dia ;; The staff leaves no height for the small pallet ;; El eje no deja altura para la paleta pequeña
pivot_dia <= 0.5 * staff_dia ;; The pivots are too thick for this staff ;; Los pivotes son muy gruesos para este eje
lock >= 0.008 * outer_dia ;; The stone barely holds the tooth ;; La piedra apenas detiene el diente
lock <= 0.014 * outer_dia ;; The stone goes in too deep to be drawn out ;; La piedra entra demasiado para poder salir
bar <= 0.045 * outer_dia ;; The bar is too heavy for this wheel ;; La barra es muy pesada para esta rueda
bar >= 3 * blade ;; The bar must be much stiffer than the spring ;; La barra debe ser mucho más rígida que el resorte
strip <= blade ;; The passing spring must be the weaker one ;; El resorte de paso debe ser el más débil
0.36 * outer_dia - rim_width >= hub_dia / 2 + 3 ;; The rim runs into the hub ;; El aro llega al cubo
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
"""
PRESETS = """
box-chronometer | wheel | Box chronometer, four times | Cronómetro de caja, cuatro veces | outer_dia=60, roller_dia=28, small_dia=12, staff_dia=4, lock=0.7, bar=2, rim_width=3, hub_dia=9, blade=0.5
large-model | detent | Classroom size | Tamaño de aula | outer_dia=160, roller_dia=76, small_dia=32, lock=1.9, bar=5, blade=1, strip=0.8, staff_dia=9
"""
IFACES = """
teeth | Teeth | Dientes | spline | teeth, outer_dia
arbor_bore | Arbor bore | Barreno del eje | socket | bore
pivots | Pivots | Pivotes | boss | pivot_dia
foot | Foot | Pie | bolt_pattern | outer_dia, bar
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, every part where it works while the wheel is at rest: the wheel at the origin on z = 0, turning clockwise seen from +z, the staff on +y and the detent on the right. The staff's own drawing has its axis at the origin and is turned to where the small pallet meets the detent.",
         "milímetros, +z hacia quien mira, cada pieza donde trabaja mientras la rueda está en reposo: la rueda en el origen sobre z = 0, girando en el sentido del reloj vista desde +z, el eje sobre +y y el muelle a la derecha. El eje se dibuja con su propio eje en el origen, girado hasta donde la paleta pequeña encuentra el muelle.")
FIT = ("""
With the wheel at the origin the staff stands on +y at `CENTRE`, worked out in `family.py` so that the large roller just turns between two teeth. The detent and the passing spring come out in place; the passing spring is fastened along the wheel's side of the bar and reaches a little past its end.

The staff turns anticlockwise to release. The small pallet lifts the passing spring against the bar and the bar with it; the stone leaves the tooth; the wheel jumps and its next tooth meets the face in the notch of the large roller, and drives it until the roller carries the notch away. By then the detent has sprung back and the stone catches the following tooth.

Turning back, the small pallet pushes the passing spring away from the bar, and nothing else moves. The balance is pushed once for every two beats and runs free the rest of the time, which is why this escapement keeps such an even rate, and why a sharp jolt can stop it.
""", """
Con la rueda en el origen, el eje del volante está sobre +y a `CENTRE`, que calcula `family.py` para que el platillo grande gire justo entre dos dientes. El muelle y el resorte de paso salen en su lugar; el resorte de paso va sujeto a la barra, del lado de la rueda, y sobresale un poco de su extremo.

El eje gira en sentido contrario al reloj para soltar. La paleta pequeña levanta el resorte de paso contra la barra, y con él la barra; la piedra deja el diente; la rueda salta y el diente siguiente encuentra la cara de la muesca del platillo grande y lo empuja hasta que el platillo se lleva la muesca. Para entonces el muelle ya regresó y la piedra detiene el diente que sigue.

De regreso, la paleta pequeña aparta de la barra el resorte de paso, y nada más se mueve. El volante recibe un empuje cada dos golpes y el resto del tiempo va libre: por eso este escape lleva una marcha tan pareja, y por eso un golpe seco puede detenerlo.
""")
CODE = '''
R, F, S = outer_dia / 2.0, roller_dia / 2.0, small_dia / 2.0
PUSH = 180.0 / teeth - drop                   # half the turn in which a tooth pushes
CENTRE = R * math.cos(math.radians(PUSH)) + math.sqrt(F * F - (R * math.sin(math.radians(PUSH))) ** 2)
MEET = math.degrees(math.asin(R * math.sin(math.radians(PUSH)) / F))
REACH = R + F - CENTRE                        # how deep a tooth goes into the large roller
AT = 540.0 / teeth                            # the resting tooth: a pitch and a half past the staff
ALONG = CENTRE * math.sin(math.radians(AT))   # from the resting tooth back to the foot of the staff's perpendicular
ASIDE = CENTRE * math.cos(math.radians(AT)) - R    # the staff's axis, outside the line of the detent
SPAN = 1.05 * R                               # from the stone to where the detent bends
START, SLIP = 8.0, 15.0                       # the small pallet lifts the detent over these degrees, either side of square
LINE = max(ASIDE - S * math.sin(math.radians(START)), strip + 0.4)    # the bar's lower face, over the tips
END = ALONG - S - 0.5                         # the horn's end
OVER = S * (1.0 - math.cos(math.radians(SLIP))) + 0.5                 # the passing spring reaches this far past it
LEVEL = thickness + 0.8                       # height at which the detent and the small roller work


def tooth_points():
    """A tooth with its leading tip on +x, for a wheel that turns clockwise."""
    deep, root = 0.14 * outer_dia, R - 0.14 * outer_dia
    lean, wide = 0.42 * deep, 0.055 * outer_dia
    return [(R, 0.0), (R - 0.01 * R, 0.016 * R), (root + 0.35 * deep, lean + 0.3 * wide), (root - 1.0, lean + wide), (root - 1.0, 0.95 * lean)]


def stone_points():
    """The locking stone in the detent's own lines: x toward the foot, y away from the wheel."""
    pull = math.tan(math.radians(6.0))        # leans so that the tooth draws the stone in
    return [(-lock * pull, -lock), (0.045 * R, -lock), (0.06 * R, LINE + 0.5 * bar), (0.0, LINE + 0.5 * bar), (0.0, 0.0)]


def bar_points():
    return [(-END, LINE), (SPAN - 0.12 * R, LINE), (SPAN - 0.12 * R, LINE + bar), (-0.4 * END, LINE + bar), (-END, LINE + 0.55 * bar)]


def strip_points():
    """The passing spring, along the lower face of the bar and a little past its end."""
    return [(-END - OVER, LINE - strip), (0.3 * R, LINE - strip), (0.3 * R, LINE), (-END - OVER, LINE)]


def notch_points():
    """Cut from the large roller: the pushing face ends it on the side the staff turns to."""
    face, back = -90.0 - MEET, -90.0 - MEET - 46.0
    floor = F - 1.9 * REACH - 0.8
    out = 1.3 * F
    return [polar(floor, face), polar(out, face), polar(out, face - 16.0), polar(out, back), polar(floor, back + 14.0)]


def pallet_points():
    """The small pallet at the moment its face is square to the detent."""
    face = AT * -1.0                          # toward the horn: the detent's line runs `AT` below +x
    return [polar(0.3 * S, face - 40.0), polar(S, face - 9.0), polar(S, face), polar(0.3 * S, face)]


def wheel():
    root = 0.36 * outer_dia
    body = cut_all(disc(2.0 * root, thickness), crossings(hub_dia / 2.0, root - rim_width, 4, 0.5 * hub_dia, thickness))
    one = flat(tooth_points(), thickness)
    for k in range(teeth):
        body = body.union(one.rotate((0, 0, 0), (0, 0, 1), 90.0 - 180.0 / teeth + 360.0 * k / teeth))
    return drill(body, bore)


def staff():
    tip, ends = 1.5 * pivot_dia, 3.0 * thickness
    low, high = -0.4, thickness + 0.4         # the large roller, level with the wheel
    body = arbor([(pivot_dia, tip), (staff_dia, ends + LEVEL + thickness + ends), (pivot_dia, tip)], -ends - tip)
    large = disc(2.0 * F, high - low, low).cut(flat(notch_points(), thickness + 4.0, -2.0))
    small = flat(pallet_points(), thickness, LEVEL).union(disc(0.7 * S * 2.0, thickness, LEVEL))
    return body.union(large).union(small)


def placed(body):
    """From the detent's own lines to its place beside the wheel."""
    a = math.radians(AT)
    return body.rotate((0, 0, 0), (0, 0, 1), -AT).translate((R * math.sin(a), R * math.cos(a), 0))


def detent():
    body = flat(bar_points(), thickness, LEVEL)
    body = body.union(flat(stone_points(), LEVEL + 0.5 * thickness + 0.4, -0.4))
    middle, thin = LINE + 0.5 * bar, blade / 2.0
    foot = SPAN + 0.12 * R
    body = body.union(flat([(SPAN - 0.14 * R, middle - thin), (foot + 1.0, middle - thin), (foot + 1.0, middle + thin), (SPAN - 0.14 * R, middle + thin)], thickness, LEVEL))
    wide = 0.13 * R
    block = flat([(foot, middle - wide), (foot + 0.4 * R, middle - wide), (foot + 0.4 * R, middle + wide), (foot, middle + wide)], LEVEL + thickness, 0.0)
    return placed(drill(body.union(block), 0.11 * R, foot + 0.2 * R, middle))


def passing_spring():
    body = flat(strip_points(), 0.8 * thickness, LEVEL + 0.1 * thickness)
    # A pad where it is fastened, bent round the end of the bar's lower face.
    return placed(body.union(flat([(0.16 * R, LINE - 2.5 * strip), (0.3 * R, LINE - 2.5 * strip), (0.3 * R, LINE), (0.16 * R, LINE)], 0.8 * thickness, LEVEL + 0.1 * thickness)))
'''
