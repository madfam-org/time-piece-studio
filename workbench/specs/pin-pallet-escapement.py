NAME = ("Pin-Pallet Escapement", "Escape de áncora de clavijas")
DESC = ("The lever escapement of cheap alarm clocks and pocket watches: in place of shaped jewels the lever carries two plain round pins, and all the push comes from the slope of the wheel's teeth. It needs no jeweller, which is why it could be made by the million. The teeth are computed from the pins, the lift, the lock and the drop. It works with the double roller of the lever escapement of this commons, made for the same fork.",
        "El escape de áncora de los despertadores y relojes de bolsillo baratos: en lugar de piedras talladas, el áncora lleva dos clavijas redondas, y todo el impulso viene de la pendiente de los dientes de la rueda. No necesita joyero, y por eso pudo fabricarse por millones. Los dientes se calculan a partir de las clavijas, el levante, el reposo y la caída. Trabaja con el platillo doble del escape de áncora suiza de estos comunes, hecho para la misma horquilla.")
BENEFIT = ("For decades this was the clock most people could afford. It is also the easiest lever escapement to make by hand: two pins and one wheel.",
           "Durante décadas fue el reloj que la mayoría podía pagar. También es el escape de áncora más fácil de hacer a mano: dos clavijas y una rueda.")
TAGS = ["pin-pallet", "pin-lever", "escapement", "alarm-clock", "clock"]
MODES = """
wheel | Escape wheel | Rueda de escape | #c9a24a | The wheel; the slopes of its teeth give all the push | La rueda; las pendientes de sus dientes dan todo el impulso
lever | Pin lever | Áncora de clavijas | #b9bec6 | The lever: two pins, the fork and the guard finger | El áncora: dos clavijas, la horquilla y el dardo
"""
PARAMS = """
#wheel | Wheel | Rueda
teeth | 15# | 12..18/1 | Teeth | Dientes | Fifteen is the usual number | Quince es el número usual
outer_dia | 80 | 50..160/1 | Diameter | Diámetro | Across the front corners of the teeth | Entre las esquinas delanteras de los dientes
tooth_height | 11 | 6..24/0.5 | Tooth height | Altura del diente | From the rim to the front corner | Del aro a la esquina delantera
rim_width | 4 | 2..10/0.5 | Rim width | Ancho del aro | Thickness of the ring the teeth stand on | Espesor del anillo que lleva los dientes
#act | How it acts | Cómo actúa
pallet_pin | 2.6 | 1.5..6/0.1 | Pallet pins | Clavijas | Diameter of the two pins that stop the wheel | Diámetro de las dos clavijas que detienen la rueda
swing | 12° | 9..15/0.5 | Lever swing | Giro del áncora | Whole angle the lever turns from one rest to the other | Ángulo completo que gira el áncora de un reposo al otro
lock | 2.5° | 1.5..4/0.25 | Lock | Reposo | Part of that swing in which the wheel is still held | Parte de ese giro en que la rueda sigue detenida
drop | 2.5° | 1.75..4.5/0.25 | Drop | Caída | Free turn of the wheel between one pin and the other | Giro libre de la rueda entre una clavija y la otra
draw | 15° | 10..22/1 | Draw | Tiro | Lean of the front of the teeth, which pulls the pins toward the wheel | Inclinación del frente de los dientes, que jala las clavijas hacia la rueda
balance_lift | 60° | 42..70/1 | Balance lift | Levante del volante | Angle of the balance while its pin is in the fork | Ángulo del volante mientras su elipse está en la horquilla
#lever | Lever | Áncora
fork_length | 56 | 36..120/1 | Fork length | Largo de la horquilla | From the lever's arbor to the impulse pin as it enters | Del eje del áncora a la elipse cuando entra
arm_width | 6 | 3..14/0.5 | Arm width | Ancho de los brazos | Of the two arms that carry the pins | De los dos brazos que llevan las clavijas
impulse_pin | 4 | 2..8/0.2 | Impulse pin | Elipse | Diameter of the pin on the balance that the fork takes | Diámetro de la elipse del volante que recibe la horquilla
play | 0.4 | 0.2..0.8/0.05 | Clearance | Holgura | Between parts that must pass without touching | Entre piezas que deben pasar sin tocarse
#body | Bodies | Cuerpos
hub_dia | 9 | 4..24/0.5 | Hub diameter | Diámetro del cubo | Of the wheel and of the lever | De la rueda y del áncora
bore | 3 | 1..10/0.1 | Bore | Barreno | Hole for each arbor | Orificio para cada eje
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of the wheel and of the lever | De la rueda y del áncora
"""
RULES = """
pallet_pin >= 0.025 * outer_dia && pallet_pin <= 0.045 * outer_dia ;; The pins do not suit this wheel: keep them between 2.5 % and 4.5 % of its diameter ;; Las clavijas no corresponden a esta rueda: mantenlas entre 2.5 % y 4.5 % de su diámetro
180 / teeth - drop - 57.3 * pallet_pin / outer_dia >= 4 ;; The teeth would be too narrow: use thinner pins or less drop ;; Los dientes quedarían muy angostos: usa clavijas más delgadas o menos caída
drop >= 0.2 + 0.15 * lock + 57.3 * pallet_pin / outer_dia ;; Too little drop for these pins: a pin would come down on the tooth that has just left ;; Muy poca caída para estas clavijas: una clavija bajaría sobre el diente que acaba de salir
lock <= 0.3 * swing ;; The lock leaves too little of the swing for the push ;; El reposo deja muy poco giro para el impulso
tooth_height >= 0.11 * outer_dia ;; The teeth are too short for the pins to come down between them ;; Los dientes son muy cortos para que las clavijas bajen entre ellos
tooth_height <= 0.18 * outer_dia ;; The teeth are too long: they would run into each other at the rim ;; Los dientes son muy largos: se encontrarían en el aro
outer_dia / 2 - tooth_height - rim_width >= hub_dia / 2 + 4 ;; The rim runs into the hub ;; El aro llega al cubo
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
arm_width >= pallet_pin + 1.6 ;; The arms are too narrow to hold the pins ;; Los brazos son muy angostos para llevar las clavijas
arm_width >= 0.04 * outer_dia ;; The arms are too thin for this wheel ;; Los brazos son muy delgados para esta rueda
fork_length >= 0.6 * outer_dia ;; The fork is too short for this wheel ;; La horquilla es muy corta para esta rueda
impulse_pin >= 0.055 * fork_length && impulse_pin <= 0.085 * fork_length ;; The impulse pin does not suit this fork: keep it between 5.5 % and 8.5 % of the fork's length ;; La elipse no corresponde a esta horquilla: mantenla entre 5.5 % y 8.5 % de su largo
play <= 0.12 * impulse_pin ;; Too much clearance for this pin ;; Demasiada holgura para esta elipse
swing * 5.6 >= balance_lift ;; The lever turns too little for so much lift at the balance ;; El áncora gira muy poco para tanto levante del volante
swing * 4 <= balance_lift ;; The lever turns too much for so little lift at the balance ;; El áncora gira demasiado para tan poco levante del volante
"""
PRESETS = """
alarm-clock | wheel | Alarm clock, four times | Despertador, cuatro veces | outer_dia=64, tooth_height=9, pallet_pin=2.2, hub_dia=7, bore=2.5, fork_length=44, impulse_pin=3.2, play=0.35, drop=2.75
large | lever | Large teaching size | Tamaño grande para enseñar | outer_dia=120, tooth_height=16, pallet_pin=4, hub_dia=13, bore=5, fork_length=84, impulse_pin=6, arm_width=9
"""
IFACES = """
tooth_corners | Front corners | Esquinas delanteras | spline | teeth, outer_dia
pallet_pins | Pallet pins | Clavijas | boss | pallet_pin, teeth, outer_dia
fork_slot | Fork | Horquilla | pocket | impulse_pin, fork_length, balance_lift | lever-escapement
arbor_bore | Arbor bore | Barreno del eje | socket | bore
"""
PARTS = "clock_teeth clock_levers"
FRAME = ("millimetres, +z toward the viewer: the wheel's origin is on its axis on the lower face; the lever's is on its arbor on the lower face, with the fork toward +y and the two pins hanging below. The wheel turns clockwise seen from +z.",
         "milímetros, +z hacia quien mira: el origen de la rueda está en su eje, en la cara inferior; el del áncora, en su eje, en la cara inferior, con la horquilla hacia +y y las dos clavijas colgando debajo. La rueda gira en el sentido del reloj vista desde +z.")
FIT = ("""
With the wheel at the origin, the lever's arbor stands on +y at `D = (outer_dia / 2) / cos(half)`, where `half = 2.5 * 180 / teeth` degrees. The lever lies above the wheel, `thickness + play` higher, so its arms never meet the teeth: only the pins reach down between them.

The roller is the `roller` mode of `lever-escapement`, with the same `fork_length`, `swing`, `balance_lift` and `play`, and with its `pin_dia` equal to `impulse_pin`. Its staff stands at `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`.
""", """
Con la rueda en el origen, el eje del áncora está sobre +y a `D = (outer_dia / 2) / cos(half)`, donde `half = 2.5 * 180 / teeth` grados. El áncora va por encima de la rueda, `thickness + play` más arriba, así que sus brazos nunca encuentran los dientes: sólo las clavijas bajan entre ellos.

El platillo es el modo `roller` de `lever-escapement`, con los mismos `fork_length`, `swing`, `balance_lift` y `play`, y con su `pin_dia` igual a `impulse_pin`. Su eje está a `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`.
""")
CODE = '''
HALF = 2.5 * 180.0 / teeth                    # half the angle the pins embrace, in tooth angles
R = outer_dia / 2.0
D = R / math.cos(math.radians(HALF))          # wheel axis to lever arbor
PIN = pallet_pin / 2.0
FACE = 180.0 / teeth - drop - math.degrees(PIN / R)    # end of a tooth, as an angle of the wheel
FORK = {"length": fork_length, "swing": swing, "lift": balance_lift, "pin": impulse_pin, "play": play,
        "thickness": thickness, "width": 0.24 * fork_length, "guard": 0.6 * thickness}


def pins():
    """The two pins' centres on the lever: each clears a front corner when the lock ends."""
    out = []
    for side in (1.0, -1.0):
        x, y = polar(R + 0.7 * PIN, 90.0 + side * HALF)
        out.append(turn([(x, y - D)], side * (lock - swing / 2.0))[0])
    return out


def heel():
    """Radius of the high end of a tooth: it passes just under a pin that is fully lifted."""
    x, y = turn([pins()[0]], -swing / 2.0)[0]
    return math.hypot(x, y + D) - PIN


def wheel_points():
    """One tooth: a front that leans by the draw, and a long slope that lifts the pin."""
    root, high = R - tooth_height, heel()
    foot = math.degrees(math.atan2(math.tan(math.radians(draw)) * tooth_height, root))
    base = foot + math.degrees(0.42 * tooth_height / root)
    neck = polar(high - 0.3 * tooth_height, FACE)
    tooth = [polar(root, foot), (R, 0.0), polar(high, FACE), neck, polar(root, max(base, FACE))]
    gap = 360.0 / teeth + foot - max(base, FACE)
    return repeat(tooth + [polar(root, max(base, FACE) + gap * k / 3.0) for k in (1, 2)], teeth)


def wheel():
    body = flat(wheel_points(), thickness)
    body = cut_all(body, crossings(hub_dia / 2.0 + 1.0, R - tooth_height - rim_width, 4, 0.9 * rim_width, thickness))
    return drill(body, bore)


def lever():
    body = disc(hub_dia, thickness).union(lever_fork(FORK, 0.0))
    for x, y in pins():
        body = body.union(capsule((0.0, 0.0), (x, y), arm_width, thickness))
        body = body.union(disc(pallet_pin, 1.5 * thickness + play, -thickness - play, x, y))
    return drill(body, bore)
'''
