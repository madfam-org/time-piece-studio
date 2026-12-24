NAME = ("Clock Gears", "Engranes de reloj")
DESC = ("The wheels and pinions of a clock's train. A clock gears up, eight turns of a pinion for one of its wheel, so its teeth are not the involutes of a gearbox: the wheel's are cut as pointed arches (epicycloids) and the pinion's as straight, round-tipped leaves. The family also holds the older pair, a lantern pinion of round pins between two discs, and the wheel cut to drive it.",
        "Las ruedas y los piñones del rodaje de un reloj. Un reloj multiplica, ocho vueltas de un piñón por una de su rueda, y por eso sus dientes no son las evolventes de una caja de engranes: los de la rueda se cortan como arcos en punta (epicicloides) y los del piñón como hojas rectas de punta redonda. La familia tiene también el par más antiguo, el piñón de linterna, de clavijas redondas entre dos discos, y la rueda que lo mueve.")
BENEFIT = ("A train is where time becomes hours, minutes and seconds. With the right teeth, anyone can cut one and count it out by hand.",
           "En el rodaje el tiempo se vuelve horas, minutos y segundos. Con los dientes correctos, cualquiera puede cortar uno y contarlo a mano.")
TAGS = ["cycloidal-gear", "clock-wheel", "pinion", "lantern-pinion", "going-train", "clock"]
MODES = """
wheel | Wheel | Rueda | #c9a24a | A crossed-out wheel, cut for the leaves of its pinion | Una rueda calada, cortada para las hojas de su piñón
pinion | Pinion | Piñón | #8fa7c4 | A cut pinion with straight leaves | Un piñón tallado, de hojas rectas
lantern_wheel | Lantern wheel | Rueda para linterna | #b98a3a | The same wheel, cut for a lantern pinion | La misma rueda, cortada para un piñón de linterna
lantern_pinion | Lantern pinion | Piñón de linterna | #a9b7c6 | Round pins between two discs | Clavijas redondas entre dos discos
"""
PARAMS = """
#teeth | Teeth | Dientes
module | 1.5 | 0.5..4/0.1 | Module | Módulo | Size of a tooth: pitch diameter over the number of teeth | Tamaño del diente: diámetro primitivo entre el número de dientes
wheel_teeth | 64# | 24..120/1 | Wheel teeth | Dientes de la rueda | Of the wheel | De la rueda
pinion_leaves | 8# | 6..16/1 | Pinion leaves | Hojas del piñón | Of the pinion the wheel drives | Del piñón que mueve la rueda
pin_play | 0.2 | 0.05..0.6/0.05 | Play of the pins | Juego de las clavijas | Between a lantern pin and the teeth beside it | Entre una clavija y los dientes a sus lados
#wheel | Wheel | Rueda
thickness | 3 | 1..10/0.1 | Thickness | Espesor | Of the wheel | De la rueda
rim_width | 4 | 1.5..15/0.5 | Rim width | Ancho del aro | Under the teeth | Debajo de los dientes
spokes | 5# | 3..8/1 | Spokes | Radios | Arms left between the openings | Brazos que quedan entre las aberturas
spoke_width | 4 | 1.5..12/0.5 | Spoke width | Ancho de los radios | Of each arm | De cada brazo
hub_dia | 14 | 5..40/0.5 | Hub diameter | Diámetro del cubo | Solid middle of the wheel | Centro macizo de la rueda
bore | 5 | 1..20/0.1 | Wheel bore | Barreno de la rueda | Hole for its arbor | Orificio para su eje
#pinion | Pinion | Piñón
face | 8 | 2..30/0.5 | Pinion length | Largo del piñón | Of the leaves or pins that meet the wheel | De las hojas o clavijas que tocan la rueda
cap | 2 | 1..6/0.5 | Lantern discs | Discos de la linterna | Thickness of each | Espesor de cada uno
pinion_bore | 3 | 0.8..12/0.1 | Pinion bore | Barreno del piñón | Hole for its arbor | Orificio para su eje
"""
RULES = """
module * wheel_teeth / 2 - 2 * module - rim_width >= hub_dia / 2 + 3 ;; The rim runs into the hub ;; El aro llega al cubo
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
pinion_bore / 2 + 0.6 <= module * (pinion_leaves / 2 - 2.2) ;; The bore breaks into the foot of the leaves: use a smaller bore, more leaves or larger teeth ;; El barreno llega al pie de las hojas: usa un barreno menor, más hojas o dientes mayores
pin_play <= 0.25 * module ;; Too much play for teeth of this size ;; Demasiado juego para dientes de este tamaño
spoke_width <= 0.6 * hub_dia ;; The spokes are wider than the hub can carry ;; Los radios son más anchos de lo que el cubo permite
"""
PRESETS = """
centre-wheel | wheel | Eight to one | Ocho a uno | wheel_teeth=64, pinion_leaves=8
great-wheel | wheel | Great wheel, twelve to one | Rueda mayor, doce a uno | wheel_teeth=96, pinion_leaves=8, module=2, thickness=5, hub_dia=24, rim_width=7, spoke_width=6
small-pinion | pinion | Six leaves | Seis hojas | pinion_leaves=6, module=2.5, pinion_bore=2, face=14
wooden-lantern | lantern_pinion | Lantern for a wooden clock | Linterna para un reloj de madera | module=4, pinion_leaves=8, cap=5, face=20, pinion_bore=8, wheel_teeth=48, hub_dia=30, rim_width=12
"""
IFACES = """
wheel_teeth | Wheel teeth | Dientes de la rueda | spline | module, wheel_teeth, pinion_leaves
pinion_leaves | Pinion leaves | Hojas del piñón | spline | module, pinion_leaves, wheel_teeth
arbor_bore | Arbor bore | Barreno del eje | socket | bore, pinion_bore
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, every part on its own axis with its lower face at z = 0. In the wheel a tooth stands on +x; in the pinion, a leaf; in the lantern wheel, a space; in the lantern pinion, a pin.",
         "milímetros, cada pieza en su propio eje con la cara inferior en z = 0. En la rueda hay un diente sobre +x; en el piñón, una hoja; en la rueda para linterna, un hueco; en el piñón de linterna, una clavija.")
FIT = ("""
A wheel and its pinion stand `module * (wheel_teeth + pinion_leaves) / 2` apart, and one turn of the wheel gives `wheel_teeth / pinion_leaves` turns of the pinion. Both must be cut with the same three numbers: a wheel cut for eight leaves has other teeth than one cut for twelve.

With the wheel at the origin and the pinion on +x, a tooth of the wheel lies on the line between them, so the pinion must show it a space: turn it by half a leaf. The lantern wheel shows a space there, and the lantern pinion a pin.

A clock that ticks once a second with a wheel of thirty teeth turns that wheel once a minute. From the centre arbor, one turn an hour, that takes sixty to one: 64 on 8 and then 60 on 8.
""", """
Una rueda y su piñón van separados `module * (wheel_teeth + pinion_leaves) / 2`, y una vuelta de la rueda da `wheel_teeth / pinion_leaves` vueltas del piñón. Los dos deben cortarse con los mismos tres números: una rueda para ocho hojas tiene otros dientes que una para doce.

Con la rueda en el origen y el piñón sobre +x, un diente de la rueda queda en la línea entre ambos, así que el piñón debe presentarle un hueco: gíralo media hoja. La rueda para linterna presenta ahí un hueco, y el piñón de linterna una clavija.

Un reloj que da un tictac por segundo con una rueda de treinta dientes da una vuelta de esa rueda por minuto. Desde el eje central, una vuelta por hora, hacen falta sesenta a uno: 64 con 8 y después 60 con 8.
""")
CODE = '''
PIN = 1.05 * module                           # a lantern pin is a third of the pitch thick


def crossed(outline):
    """A wheel sawn from its outline: teeth, rim, spokes and hub."""
    body = flat(outline, thickness)
    edge = module * wheel_teeth / 2.0 - 2.0 * module - rim_width
    body = cut_all(body, crossings(hub_dia / 2.0, edge, spokes, spoke_width, thickness))
    return drill(body, bore)


def wheel():
    return crossed(clock_wheel_outline(wheel_teeth, module, pinion_leaves))


def lantern_wheel():
    return crossed(lantern_wheel_outline(wheel_teeth, module, pinion_leaves, PIN, pin_play))


def pinion():
    return drill(flat(clock_pinion_outline(pinion_leaves, module, wheel_teeth), face), pinion_bore)


def lantern_pinion():
    pitch = module * pinion_leaves / 2.0
    size = 2.0 * pitch + PIN + 1.2 * module
    body = disc(size, cap).union(disc(size, cap, cap + face))
    for k in range(pinion_leaves):
        body = body.union(disc(PIN, face + cap, cap / 2.0, *polar(pitch, 360.0 * k / pinion_leaves)))
    return drill(body, pinion_bore)
'''
