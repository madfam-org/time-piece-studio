NAME = ("Weight Drive", "Fuerza de pesa")
DESC = ("The oldest and steadiest power a clock can have: a weight on a cord, wound on a drum, that pulls just as hard on the last day as on the first. The family holds the grooved drum that takes the cord, the weight with its hook, and the pulley and its stirrup, which let the weight fall half as far for the same running time.",
        "La fuerza más antigua y más constante que puede tener un reloj: una pesa colgada de una cuerda, enrollada en un tambor, que jala igual el último día que el primero. La familia tiene el tambor con surco que recibe la cuerda, la pesa con su gancho, y la polea con su estribo, que dejan que la pesa baje la mitad para el mismo tiempo de marcha.")
BENEFIT = ("A falling weight is power anyone can see, lift and measure with a ruler.",
           "Una pesa que baja es fuerza que cualquiera puede ver, levantar y medir con una regla.")
TAGS = ["weight-drive", "winding-drum", "clock-weight", "pulley", "clock"]
MODES = """
drum | Drum | Tambor | #c9a24a | Grooved for the cord, with a flange at each end and a hole for the knot | Con surco para la cuerda, una brida en cada extremo y un orificio para el nudo
weight | Weight | Pesa | #b98a3a | A cased weight with an eye on top | Una pesa con camisa y un ojo arriba
pulley | Pulley | Polea | #d8b866 | The wheel the cord runs under | La rueda por la que pasa la cuerda
stirrup | Stirrup | Estribo | #8fa7c4 | The fork that holds the pulley, with the hook for the weight | La horquilla que sostiene la polea, con el gancho para la pesa
"""
PARAMS = """
#cord | Cord | Cuerda
cord_dia | 2.5 | 1..8/0.1 | Cord | Cuerda | Its thickness | Su grueso
turns | 10# | 3..18/1 | Turns on the drum | Vueltas en el tambor | One turn of the great wheel each | Una por cada vuelta de la rueda mayor
#drum | Drum | Tambor
drum_dia | 40 | 15..120/1 | Drum diameter | Diámetro del tambor | At the middle of the cord | Al centro de la cuerda
arbor_dia | 8 | 2..25/0.1 | Arbor | Eje | Hole through the drum | Orificio a través del tambor
flange | 2.5 | 1..10/0.5 | Flanges | Bridas | Thickness of each | Espesor de cada una
#weight | Weight | Pesa
weight_dia | 45 | 20..120/1 | Weight diameter | Diámetro de la pesa | Of its case | De su camisa
weight_height | 110 | 30..300/5 | Weight height | Altura de la pesa | Of its case, without the eye | De su camisa, sin el ojo
#pulley | Pulley | Polea
pulley_dia | 40 | 16..100/1 | Pulley diameter | Diámetro de la polea | At the bottom of its groove | En el fondo de su surco
pin_dia | 4 | 2..12/0.1 | Pulley pin | Pasador de la polea | It turns on this | Gira sobre él
strap | 2.5 | 1.5..8/0.1 | Strap | Fleje | Thickness of the stirrup and of the hook | Espesor del estribo y del gancho
play | 0.3 | 0.2..1/0.1 | Play | Juego | Between moving parts | Entre piezas que se mueven
"""
RULES = """
drum_dia - cord_dia >= arbor_dia + 5 ;; The drum is too thin around its arbor ;; El tambor queda muy delgado alrededor de su eje
drum_dia >= 6 * cord_dia ;; The cord is too stiff for so small a drum ;; La cuerda es muy rígida para un tambor tan pequeño
pulley_dia >= 6 * cord_dia ;; The cord is too stiff for so small a pulley ;; La cuerda es muy rígida para una polea tan pequeña
pulley_dia / 2 >= 1.5 * pin_dia + 4 ;; The pulley is too small for its pin ;; La polea es muy pequeña para su pasador
weight_dia >= 5 * strap + 6 ;; The eye is too large for this weight ;; El ojo es muy grande para esta pesa
"""
PRESETS = """
long-case | weight | Long-case clock | Reloj de caja alta | weight_dia=60, weight_height=200, strap=4
short-drum | drum | Thick cord, few turns | Cuerda gruesa, pocas vueltas | cord_dia=5, turns=6, drum_dia=60, pulley_dia=60
"""
IFACES = """
cord_groove | Cord groove | Surco de la cuerda | thread | cord_dia, drum_dia, turns
arbor_bore | Arbor bore | Barreno del eje | socket | arbor_dia
weight_eye | Eye of the weight | Ojo de la pesa | custom | strap
pulley_pin | Pulley pin | Pasador de la polea | socket | pin_dia, play
"""
PARTS = "clock_wheels"
FRAME = ("millimetres. The drum and the pulley stand on their axis, lower face at z = 0. The stirrup shares the pulley's frame, its hook toward -y. The weight hangs below the origin, which is the middle of its eye.",
         "milímetros. El tambor y la polea están sobre su eje, con la cara inferior en z = 0. El estribo comparte el marco de la polea, con el gancho hacia -y. La pesa cuelga debajo del origen, que es el centro de su ojo.")
FIT = ("""
The cord starts at the hole in the drum's lower flange, fills the groove, goes down to the pulley, under it, and back up to a fixed point. The weight's eye hangs on the stirrup's hook.

A drum of `turns` turns lets out `3.1416 * drum_dia * turns` of cord; through the pulley the weight falls half of that. With ten turns of a 40 mm drum the weight falls about 63 cm, and if the great wheel turns once in twelve hours that is five days.

The drum turns on the great wheel's arbor with a `ratchet-pawl` between them, so that it can be wound back without the train.
""", """
La cuerda empieza en el orificio de la brida inferior del tambor, llena el surco, baja a la polea, pasa por debajo y vuelve a subir a un punto fijo. El ojo de la pesa cuelga del gancho del estribo.

Un tambor de `turns` vueltas suelta `3.1416 * drum_dia * turns` de cuerda; con la polea, la pesa baja la mitad de eso. Con diez vueltas de un tambor de 40 mm la pesa baja unos 63 cm, y si la rueda mayor da una vuelta cada doce horas, son cinco días.

El tambor gira sobre el eje de la rueda mayor con un `ratchet-pawl` entre los dos, para poder regresarlo sin mover el rodaje.
""")
CODE = '''
PITCH = 1.15 * cord_dia                       # from one turn of the cord to the next
LONG = (turns + 1.0) * PITCH                  # grooved length
CHEEK = pulley_dia / 2.0 + 1.3 * cord_dia     # outside of the pulley, radius
WIDE = 1.8 * cord_dia + 2.0                   # width of the pulley


def drum():
    body = arbor([(drum_dia + 2.4 * cord_dia, flange), (drum_dia - 0.1 * cord_dia, LONG), (drum_dia + 2.4 * cord_dia, flange)])
    path = cq.Workplane(obj=cq.Wire.makeHelix(PITCH, turns * PITCH, drum_dia / 2.0))
    groove = cq.Workplane("XZ").center(drum_dia / 2.0, 0).circle(cord_dia / 2.0).sweep(path, isFrenet=True)
    body = body.cut(groove.translate((0, 0, flange + 0.5 * PITCH)))
    # The knot sits outside the lower flange, and the cord comes up through this hole into the groove.
    return drill(body.cut(disc(1.1 * cord_dia, flange + 1.0, -0.5, drum_dia / 2.0, 0.0)), arbor_dia)


def eye(z):
    """A ring of strap standing upright, its middle at height z."""
    return (cq.Workplane("XZ").circle(2.2 * strap).circle(1.2 * strap).extrude(strap).translate((0, strap / 2.0, z)))


def weight():
    r, neck = weight_dia / 2.0, 1.3 * strap
    top = -1.8 * strap
    outline = [(0.0, top), (neck, top), (neck, top - strap), (0.8 * r, top - strap - 0.12 * r), (r, top - strap - 0.4 * r)]
    low = top - strap - weight_height
    body = turned(outline + [(r, low + 0.4 * r), (0.8 * r, low + 0.12 * r), (0.3 * r, low), (0.0, low)])
    for z in (outline[-1][1] - 1.0, low + 0.4 * r + 1.0):
        body = body.union(tube(weight_dia + 1.6, weight_dia - 1.0, 1.6, z - 0.8))
    return body.union(eye(0.0))


def pulley():
    base, w = pulley_dia / 2.0, WIDE / 2.0
    body = turned([(0.0, 0.0), (CHEEK, 0.0), (base, w - 0.25 * cord_dia), (base, w + 0.25 * cord_dia), (CHEEK, WIDE), (0.0, WIDE)])
    hub, edge = pin_dia + 1.5, base - 2.5
    if edge - hub >= 5.0:
        body = cut_all(body, crossings(hub, edge, 4, 0.8 * hub, WIDE))
    return drill(body, pin_dia + play)


def stirrup():
    side = 3.0 * pin_dia
    gap, drop = WIDE + 2.0 * play, CHEEK + 2.0 * cord_dia
    outside = gap + 2.0 * strap
    # A U of strap, seen from the side, then the pin across it and the hook under it.
    fork = (cq.Workplane("YZ").polyline([(0, -strap), (0, 0), (-drop, 0), (-drop, gap), (0, gap), (0, gap + strap), (-drop - strap, gap + strap), (-drop - strap, -strap)])
            .close().extrude(side).translate((-side / 2.0, 0, -play)))
    ears = disc(side, outside, -strap - play).cut(disc(side + 1.0, gap, -play))
    body = fork.union(ears).union(disc(pin_dia, outside, -strap - play))
    r = 2.0 * strap
    y, z = -drop - 1.2 * strap - r, WIDE / 2.0
    hook = tube(2.0 * r + strap, 2.0 * r - strap, strap, z - strap / 2.0).cut(flat([(0, 0), (4.0 * r, 0), (4.0 * r, 1.6 * r), (0.8 * r, 1.2 * r)], 2.0 * strap, z - strap))
    return body.union(hook.translate((0, y, 0)))
'''
NOTIME = False
