NAME = ("Cylinder Escapement", "Escape de cilindro")
DESC = ("The escapement that made the thin pocket watch possible: the balance turns on a hollow cylinder with one side cut away, and the wheel's teeth, small wedges raised on stalks, pass through it one at a time. A tooth rests on the outside of the cylinder, pushes one lip aside as it goes in, rests on the inside, and pushes the other lip as it leaves. The cylinder is computed from the wheel, so that a tooth just fits inside it and it just fits between two teeth.",
        "El escape que hizo posible el reloj de bolsillo delgado: el volante gira sobre un cilindro hueco con un lado abierto, y los dientes de la rueda, pequeñas cuñas levantadas sobre patas, pasan por él uno a uno. Un diente descansa en el exterior del cilindro, aparta un labio al entrar, descansa en el interior y empuja el otro labio al salir. El cilindro se calcula a partir de la rueda, para que un diente quepa justo dentro de él y él quepa justo entre dos dientes.")
BENEFIT = ("For a century this was the watch in most pockets, and it is hard to explain in words. In the hand, one turn of the cylinder is enough.",
           "Durante un siglo fue el reloj de casi todos los bolsillos, y es difícil de explicar con palabras. En la mano basta una vuelta del cilindro.")
TAGS = ["cylinder-escapement", "horizontal-escapement", "escapement", "pocket-watch", "watch"]
MODES = """
wheel | Escape wheel | Rueda de escape | #c9a24a | The wheel, with its wedge teeth raised on stalks | La rueda, con sus dientes de cuña levantados sobre patas
cylinder | Cylinder | Cilindro | #8fa7c4 | The hollow staff of the balance, cut away where the teeth pass | El eje hueco del volante, abierto donde pasan los dientes
"""
PARAMS = """
#wheel | Wheel | Rueda
teeth | 15# | 12..18/1 | Teeth | Dientes | Fifteen is the usual number | Quince es el número usual
outer_dia | 90 | 60..180/1 | Diameter | Diámetro | Across the low, leading ends of the teeth | Entre las puntas bajas, las delanteras, de los dientes
tooth_depth | 2.6 | 1.5..6/0.1 | Tooth depth | Grueso del diente | Of the wedge, toward the axis | De la cuña, hacia el eje
rim_width | 4 | 2..10/0.5 | Rim width | Ancho del aro | Of the wheel under the teeth | De la rueda debajo de los dientes
#act | How it acts | Cómo actúa
lift | 26° | 16..36/1 | Lift | Levante | Turn a tooth gives the cylinder at each lip | Giro que un diente da al cilindro en cada labio
shell | 196° | 188..204/1 | Shell | Casco | Arc of the cylinder left where the teeth pass | Arco del cilindro que queda donde pasan los dientes
play | 0.3 | 0.2..0.8/0.05 | Drop | Caída | Free run of a tooth between one rest and the other | Recorrido libre de un diente entre un reposo y el otro
#cylinder | Cylinder | Cilindro
wall | 1.4 | 0.8..3/0.1 | Wall | Pared | Of the cylinder | Del cilindro
tooth_level | 4 | 2..10/0.5 | Tooth thickness | Espesor de los dientes | Height of the wedges along the axis | Altura de las cuñas a lo largo del eje
stalk | 6 | 3..16/0.5 | Stalk height | Altura de las patas | From the wheel up to the teeth | De la rueda a los dientes
pivot_dia | 2 | 0.8..4/0.1 | Pivots | Pivotes | At both ends of the cylinder | En los dos extremos del cilindro
#body | Bodies | Cuerpos
hub_dia | 12 | 5..30/0.5 | Hub diameter | Diámetro del cubo | Of the wheel | De la rueda
bore | 3 | 1..10/0.1 | Bore | Barreno | Hole for the wheel's arbor | Orificio para el eje de la rueda
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of the wheel | De la rueda
"""
RULES = """
3.1416 * outer_dia / teeth >= 4 * wall + 6 ;; The cylinder would be too small to hollow out: use a larger wheel, fewer teeth or a thinner wall ;; El cilindro sería muy pequeño para ahuecarlo: usa una rueda mayor, menos dientes o una pared más delgada
wall >= 0.05 * 3.1416 * outer_dia / teeth ;; The wall is too thin for this cylinder ;; La pared es muy delgada para este cilindro
tooth_depth >= 0.09 * 3.1416 * outer_dia / teeth ;; The teeth are too thin for this wheel ;; Los dientes son muy delgados para esta rueda
tooth_depth <= 0.2 * 3.1416 * outer_dia / teeth ;; The teeth are too thick to turn inside the cylinder ;; Los dientes son muy gruesos para caber en el cilindro
play <= 0.04 * 3.1416 * outer_dia / teeth ;; Too much drop for this cylinder ;; Demasiada caída para este cilindro
lift / 2 >= (shell - 180) / 2 + 3 ;; The lift does not carry the lip past its place of rest: use more lift or a smaller shell ;; El levante no lleva el labio más allá de su reposo: usa más levante o un casco menor
pivot_dia <= 0.4 * 3.1416 * outer_dia / teeth / 2 ;; The pivots are too thick for this cylinder ;; Los pivotes son muy gruesos para este cilindro
stalk >= thickness + 1.5 ;; The stalks are too short: the wheel would touch the cylinder ;; Las patas son muy cortas: la rueda tocaría el cilindro
outer_dia / 2 - 0.36 * 3.1416 * outer_dia / teeth - 1.5 - rim_width >= hub_dia / 2 + 3 ;; The rim runs into the hub ;; El aro llega al cubo
bore + 2.4 <= hub_dia ;; The hub is too thin around the bore ;; El cubo queda muy delgado alrededor del barreno
"""
PRESETS = """
pocket-watch | wheel | Pocket watch, ten times | Reloj de bolsillo, diez veces | teeth=15, outer_dia=100, lift=28
large-cylinder | cylinder | Large cylinder | Cilindro grande | outer_dia=150, tooth_depth=4.5, wall=2.2, stalk=9, tooth_level=6, hub_dia=20
"""
IFACES = """
tooth_wedges | Wedge teeth | Dientes de cuña | spline | teeth, outer_dia, lift
arbor_bore | Arbor bore | Barreno del eje | socket | bore
pivots | Pivots | Pivotes | boss | pivot_dia
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer: the wheel's origin is on its axis on the lower face, with its teeth above; the cylinder's is on its own axis at that same level, its opening toward -y. The wheel turns clockwise seen from +z.",
         "milímetros, +z hacia quien mira: el origen de la rueda está en su eje, en la cara inferior, con los dientes arriba; el del cilindro, en su propio eje, a ese mismo nivel, con la abertura hacia -y. La rueda gira en el sentido del reloj vista desde +z.")
FIT = ("""
With the wheel at the origin, the cylinder stands on +y at `outer_dia / 2 + rise / 2`, where `rise` is how much higher the back of a tooth is than its front: `rise = 2 * r * sin(lift / 2)` and `r` is the middle of the cylinder's wall.

One pitch must hold a tooth inside the cylinder and the whole cylinder between two teeth, both measured on the slant. That fixes the cylinder's size, and `family.py` solves for it.

Each swing of the balance passes half a tooth. The tooth goes in under one lip and pushes it; the point lands on the inner wall and rests; the balance comes back; the tooth goes out under the other lip and pushes it; the next tooth lands on the outer wall. While a tooth rests it rubs on the cylinder, which is why this escapement gave way to the lever.
""", """
Con la rueda en el origen, el cilindro está sobre +y a `outer_dia / 2 + rise / 2`, donde `rise` es cuánto más alta es la parte trasera de un diente que la delantera: `rise = 2 * r * sin(lift / 2)`, y `r` es el centro de la pared del cilindro.

En un paso deben caber un diente dentro del cilindro y el cilindro completo entre dos dientes, ambos medidos en diagonal. Eso fija el tamaño del cilindro, y `family.py` lo resuelve.

Cada oscilación del volante deja pasar medio diente. El diente entra bajo un labio y lo empuja; la punta cae en la pared interior y descansa; el volante regresa; el diente sale bajo el otro labio y lo empuja; el diente siguiente cae en la pared exterior. Mientras un diente descansa, roza el cilindro, y por eso este escape cedió su lugar al de áncora.
""")
CODE = '''
R = outer_dia / 2.0
PITCH = 2.0 * math.pi * R / teeth
CLIMB = math.sin(math.radians(lift / 2.0))    # half a tooth's rise, over the radius of the wall


def chord(radius, middle):
    """Width of a circle where a tooth lies across it aslant, its back higher than its point."""
    return 2.0 * math.sqrt(radius * radius - (middle * CLIMB) ** 2)


def outside():
    """Outside radius of the cylinder: a tooth inside it and a wall between two teeth fill the pitch."""
    low, high = wall, PITCH / 2.0
    for _ in range(60):
        out = (low + high) / 2.0
        if chord(out - wall, out - wall / 2.0) + chord(out, out - wall / 2.0) + 2.0 * play > PITCH * (R + (out - wall / 2.0) * CLIMB) / R:
            high = out
        else:
            low = out
    return low


OUT = outside()
IN = OUT - wall
MID = OUT - wall / 2.0
RISE = 2.0 * MID * CLIMB
CENTRE = R + RISE / 2.0                       # wheel axis to cylinder axis
FACE = math.degrees((chord(IN, MID) - play) / CENTRE)    # length of a tooth, as an angle of the wheel
FLOOR = 0.8 * thickness                       # the wheel's arms run this thick under the stalks


def tooth_points():
    """One wedge seen from above: the point leads, the outer edge climbs, the inner edge is hollow."""
    outer = [polar(R + RISE * k / 5.0, FACE * k / 5.0) for k in range(6)]
    back = polar(R + RISE - tooth_depth, FACE * 0.93)
    middle = polar(R + 0.35 * RISE - tooth_depth, 0.52 * FACE)
    return outer + [back, middle, polar(R - 0.18 * tooth_depth, 0.03 * FACE)]


def shell_points(arc, samples=24):
    """What is left of the cylinder's wall, `arc` degrees of it, centred on +y."""
    angles = [90.0 - arc / 2.0 + arc * k / samples for k in range(samples + 1)]
    return [polar(OUT, a) for a in angles] + [polar(IN, a) for a in reversed(angles)]


def wheel():
    edge = CENTRE - OUT - 0.8
    body = disc(2.0 * edge, thickness)
    body = cut_all(body, crossings(hub_dia / 2.0 + 1.0, edge - rim_width, 3, rim_width, thickness))
    leg = max(1.4, 0.75 * tooth_depth)
    at = polar(R + 0.52 * RISE - 0.62 * tooth_depth, 0.55 * FACE)
    foot = polar(edge - 0.5 * rim_width, 0.55 * FACE)
    tooth = flat(tooth_points(), tooth_level, stalk)
    tooth = tooth.union(disc(leg, stalk + 0.6 * tooth_level, 0.0, *at)).union(capsule(foot, at, leg, FLOOR))
    for k in range(teeth):
        body = body.union(tooth.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth))
    return drill(body, bore)


def cylinder():
    gap = 0.8
    low, top = -gap, stalk + tooth_level + gap
    end = max(2.0, 1.5 * wall)
    # Seen from outside: a full plug, the deep notch where the wheel's arms pass, the shell, a full plug.
    body = arbor([(pivot_dia, 1.5 * pivot_dia), (2.0 * OUT, end), (2.0 * OUT, top - low), (2.0 * OUT, end), (1.5 * pivot_dia, 2.0 * end), (pivot_dia, 1.5 * pivot_dia)],
                 low - end - 1.5 * pivot_dia)
    body = body.cut(disc(2.0 * IN, top - low, low))
    middle = stalk - gap
    body = body.cut(slot(360.0 - shell, top - middle, middle)).cut(slot(250.0, middle - low + 0.01, low))
    return body


def slot(open_, height, z):
    """The wedge to cut from the wall so that `open_` degrees round -y stand open."""
    half = open_ / 2.0
    far = 3.0 * OUT
    points = [(0.0, 0.0)] + [polar(far, -90.0 - half + open_ * k / 8.0) for k in range(9)]
    return flat(points, height, z)
'''
UNDER = []
