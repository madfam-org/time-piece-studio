NAME = ("Watch and Clock Hands", "Manecillas")
DESC = ("Hour, minute and seconds hands in six shapes with common names: baton, dauphine, leaf, pomme, sword and spade. Each has the hub that fits its own arbor: a round pipe for the hours, a seat with two flats for the minutes, a thin tube with a counterweight for the seconds.",
        "Manecillas de horas, minutos y segundos en seis formas con nombre común: bastón, dauphine, hoja, manzana, espada y pala. Cada una tiene el cubo que le toca: un tubo redondo para las horas, un asiento con dos caras planas para los minutos y un tubo delgado con contrapeso para los segundos.")
BENEFIT = ("Hands are the first part of a clock most people make for themselves, and the easiest way to give an old one its face back.",
           "Las manecillas son la primera pieza de un reloj que casi todos hacen por su cuenta, y la forma más fácil de devolverle la cara a uno viejo.")
TAGS = ["clock-hands", "watch-hands", "hour-hand", "minute-hand", "seconds-hand", "dial"]
MODES = """
hour | Hour hand | Manecilla de horas | #2f3f66 | Short and wide, on the hour pipe | Corta y ancha, sobre el tubo de las horas
minute | Minute hand | Minutero | #2f3f66 | Long, on the cannon pinion | Largo, sobre el piñón de cañón
seconds | Seconds hand | Segundero | #a8402f | Thin, with its counterweight | Delgado, con su contrapeso
"""
PARAMS = """
#shape | Shape | Forma
hand_shape | 2# | 1..6/1 | Shape | Forma | 1 baton, 2 dauphine, 3 leaf, 4 pomme, 5 sword, 6 spade | 1 bastón, 2 dauphine, 3 hoja, 4 manzana, 5 espada, 6 pala
hour_length | 36 | 10..150/1 | Hour hand | Manecilla de horas | From the centre to the tip | Del centro a la punta
minute_length | 52 | 14..220/1 | Minute hand | Minutero | From the centre to the tip | Del centro a la punta
seconds_length | 54 | 8..220/1 | Seconds hand | Segundero | From the centre to the tip | Del centro a la punta
hand_width | 6 | 1.5..24/0.5 | Width | Ancho | Of the hour hand at its widest; the others are narrower | De la manecilla de horas en su parte más ancha; las otras son más angostas
thickness | 1.2 | 0.4..4/0.1 | Thickness | Espesor | Of the blade | De la hoja
window | 0# | 0..1/1 | Window | Ventana | 1 opens the blade, for luminous paint or for lightness; not in the pomme and spade | 1 abre la hoja, para pintura luminosa o para aligerarla; no en manzana ni pala
#hubs | Hubs | Cubos
hour_bore | 9.2 | 1..24/0.1 | Hour bore | Barreno de horas | Outside of the hour pipe | Exterior del tubo de las horas
minute_bore | 6.4 | 0.8..20/0.1 | Minute bore | Barreno del minutero | Outside of the cannon pinion | Exterior del piñón de cañón
minute_flats | 5.4 | 0.6..20/0.1 | Flats | Caras planas | Width between the two flats; the same as the bore for a round hole | Distancia entre las dos caras; igual al barreno si el orificio es redondo
seconds_bore | 1.6 | 0.4..8/0.1 | Seconds bore | Barreno del segundero | Pivot of the fourth wheel | Pivote de la rueda de segundos
"""
RULES = """
hour_length >= hour_bore + 6 ;; The hour hand is too short for its hub ;; La manecilla de horas es muy corta para su cubo
minute_length >= minute_bore + 8 ;; The minute hand is too short for its hub ;; El minutero es muy corto para su cubo
seconds_length >= 4 * seconds_bore + 4 ;; The seconds hand is too short for its hub ;; El segundero es muy corto para su cubo
hour_length >= 2.2 * hand_width ;; The blade is too wide for its length ;; La hoja es muy ancha para su largo
minute_length >= 2.2 * hand_width ;; The blade is too wide for its length ;; La hoja es muy ancha para su largo
minute_flats <= minute_bore ;; The flats cannot be wider than the bore ;; Las caras planas no pueden ser más anchas que el barreno
minute_flats >= 0.6 * minute_bore ;; The flats leave too small a hole ;; Las caras planas dejan un orificio muy pequeño
window == 0 || hand_width >= 5 ;; The blade is too narrow to open ;; La hoja es muy angosta para abrirla
"""
PRESETS = """
baton | hour | Baton | Bastón | hand_shape=1, hand_width=5
leaf | hour | Leaf | Hoja | hand_shape=3
pomme | minute | Pomme | Manzana | hand_shape=4, hand_width=8
sword | minute | Open sword | Espada abierta | hand_shape=5, window=1, hand_width=8
spade | hour | Spade | Pala | hand_shape=6, hand_width=10
"""
IFACES = """
hour_hub | Hour hub | Cubo de horas | socket | hour_bore
minute_hub | Minute hub | Cubo del minutero | socket | minute_bore, minute_flats
seconds_hub | Seconds hub | Cubo del segundero | socket | seconds_bore
"""
PARTS = "clock_wheels"
FRAME = ("millimetres, every hand on the dial's centre with its lower face at z = 0, pointing to +y, which is twelve o'clock.",
         "milímetros, cada manecilla en el centro de la carátula con la cara inferior en z = 0, apuntando a +y, que son las doce.")
FIT = ("""
The hours go on first, then the minutes, then the seconds, each on its own arbor and each clear of the one below. The bores given are the ones of the `motion-work` family at its defaults: 9.2 mm for the hour pipe, 6.4 mm with flats 5.4 mm apart for the minute seat.

Set them all at twelve before pressing them home. The hour hand must point exactly at its figure when the minute hand stands at twelve; if it does not, only the hour hand needs moving, since it is held by friction.

To be read at a glance, the minute hand should reach the minute marks and the hour hand should stop short of the figures. Two hands that differ only in length are easy to confuse: that is what the shapes are for.
""", """
Primero va la de horas, después la de minutos y al final la de segundos, cada una en su eje y separada de la de abajo. Los barrenos son los de la familia `motion-work` en sus valores iniciales: 9.2 mm para el tubo de las horas y 6.4 mm, con caras a 5.4 mm, para el asiento del minutero.

Ponlas todas a las doce antes de apretarlas. La de horas debe apuntar justo a su número cuando el minutero está en las doce; si no, sólo hay que mover la de horas, que va a fricción.

Para leerse de un vistazo, el minutero debe llegar a las marcas de los minutos y la de horas quedarse antes de los números. Dos manecillas que sólo difieren en el largo se confunden: para eso son las formas.
""")
CODE = '''
def outline(length, width):
    """Half the blade, as (distance from the centre, half width) pairs from the hub to the tip."""
    h = width / 2.0
    if hand_shape == 1:
        return [(0.0, h), (length - 0.35 * h, h), (length, 0.65 * h)]
    if hand_shape == 2:
        return [(0.0, 0.5 * h), (0.2 * length, h), (length, 0.0)]
    if hand_shape == 3:
        return [(0.0, 0.35 * h)] + [(length * k / 12.0, max(0.35 * h * (1.0 - k / 12.0), h * math.sin(math.pi * k / 12.0) ** 0.9)) for k in range(1, 12)] + [(length, 0.0)]
    if hand_shape == 4:
        return [(0.0, 0.42 * h), (0.74 * length, 0.3 * h), (0.92 * length, 0.22 * h), (length, 0.0)]
    if hand_shape == 5:
        return [(0.0, 0.45 * h), (0.78 * length, h), (length, 0.0)]
    neck, head = 0.62 * length, 0.9 * h
    return [(0.0, 0.3 * h), (neck, 0.24 * h), (neck + 0.04 * length, 0.5 * head), (neck + 0.08 * length, head), (neck + 0.14 * length, 1.1 * head),
            (neck + 0.2 * length, 0.75 * head), (neck + 0.25 * length, 0.3 * head), (length, 0.0)]


def blade(length, width):
    """The flat hand itself, pointing to +y."""
    half = outline(length, width)
    points = [(w, y) for y, w in half if w > 0.0] + ([(0.0, half[-1][0])] if half[-1][1] == 0.0 else []) + [(-w, y) for y, w in reversed(half) if w > 0.0]
    body = flat(points, thickness)
    if hand_shape == 4:
        eye, ring = 0.74 * length, width
        body = body.union(disc(ring, thickness, 0.0, 0.0, eye)).cut(disc(0.55 * ring, thickness + 2.0, -1.0, 0.12 * ring, eye))
    elif window and hand_shape != 6:
        wall = max(0.8, 0.16 * width)
        low, high = 0.34 * length, 0.86 * length
        at = [low + (high - low) * k / 6.0 for k in range(7)]
        inside = [(y, reach(half, y) - wall) for y in at]
        inside = [(y, w) for y, w in inside if w > 0.35]
        if len(inside) > 2:
            body = body.cut(flat([(w, y) for y, w in inside] + [(-w, y) for y, w in reversed(inside)], thickness + 2.0, -1.0))
    return body


def reach(half, at):
    """Half width of the blade at a distance from the centre."""
    for (y0, w0), (y1, w1) in zip(half, half[1:]):
        if y0 <= at <= y1:
            return w0 + (w1 - w0) * (at - y0) / (y1 - y0)
    return 0.0


def hub(bore_, wall):
    return disc(bore_ + 2.0 * wall, 1.8 * thickness)


def hour():
    return drill(blade(hour_length, hand_width).union(hub(hour_bore, max(1.2, 0.18 * hour_bore))), hour_bore)


def minute():
    body = blade(minute_length, 0.8 * hand_width).union(hub(minute_bore, max(1.2, 0.2 * minute_bore)))
    hole = disc(minute_bore, 8.0 * thickness, -thickness)
    if minute_flats < minute_bore:
        hole = hole.intersect(cq.Workplane("XY").box(minute_flats, 3.0 * minute_bore, 40.0 * thickness))
    return body.cut(hole)


def seconds():
    width = max(0.8, 0.16 * hand_width)
    tail = 0.28 * seconds_length
    body = flat([(-width / 2.0, -tail), (width / 2.0, -tail), (0.6 * width / 2.0, seconds_length), (-0.6 * width / 2.0, seconds_length)], thickness)
    body = body.union(disc(3.2 * width, thickness, 0.0, 0.0, -tail)).union(hub(seconds_bore, max(1.0, 0.4 * seconds_bore)))
    return drill(body, seconds_bore)
'''
NOTIME = False
