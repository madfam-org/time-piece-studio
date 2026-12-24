NAME = ("Chime Works", "Carillón")
DESC = ("How a clock plays a tune. A barrel with teeth in four rows lifts four hammers in the order of the Westminster quarters, and each hammer falls on a rod cut to its note. A wheel with four notches tells the barrel when to stop. Beside it, a music box: a drum with pins that pluck a comb whose teeth are cut to a scale.",
        "Cómo toca un reloj una melodía. Un cilindro con dientes en cuatro hileras levanta cuatro martillos en el orden de los cuartos de Westminster, y cada martillo cae sobre una varilla cortada a su nota. Una rueda con cuatro muescas le dice al cilindro cuándo parar. Aparte, una caja de música: un tambor con pernos que pulsan un peine cuyos dientes están cortados a una escala.")
BENEFIT = ("Lets a class read a melody off a barrel with their fingers, a hundred years before any recording.",
           "Permite leer una melodía con los dedos sobre un cilindro, como se guardaba la música antes de poder grabarla.")
TAGS = ["chime", "westminster", "carillon", "hammer", "rod", "music-box", "comb", "barrel", "clock"]
MODES = """
chime_barrel | Chime barrel | Cilindro del carillón | #d1a24a | Four rows of teeth, five phrases in a turn | Cuatro hileras de dientes, cinco frases por vuelta
chime_hammer | Hammer | Martillo | #c0504d | One for each row; all four are alike | Uno por hilera; los cuatro son iguales
chime_rods | Rods and block | Varillas y bloque | #a7b0ba | Four rods, each as long as its note asks | Cuatro varillas, cada una del largo que pide su nota
quarter_wheel | Quarter wheel | Rueda de los cuartos | #c98f5a | Notches after one, three, six and ten phrases | Muescas después de una, tres, seis y diez frases
music_drum | Music drum | Tambor de música | #e0bd6b | Pins that play a scale up and down | Pernos que tocan una escala de subida y bajada
music_comb | Comb | Peine | #5a7ba6 | One tooth for each note | Un diente por nota
"""
PARAMS = """
#chime | Chime | Carillón
barrel_dia | 44 | 30..120/1 | Barrel | Cilindro | Its diameter; hammers follow it | Su diámetro; los martillos lo siguen
rows | 10 | 6..30/0.5 | Between rows | Entre hileras | From one hammer to the next | De un martillo al siguiente
longest | 180 | 90..600/5 | Longest rod | Varilla más larga | The other three are cut to their notes | Las otras tres se cortan a sus notas
rod_dia | 4 | 2..10/0.5 | Rods | Varillas | Diameter | Diámetro
#music | Music box | Caja de música
notes | 14# | 8..22/1 | Notes | Notas | Teeth of the comb | Dientes del peine
drum_dia | 18 | 10..50/1 | Drum | Tambor | Its diameter | Su diámetro
tooth_wide | 2 | 1..5/0.1 | Comb teeth | Dientes del peine | Width | Ancho
low_tooth | 28 | 16..80/1 | Lowest tooth | Diente más grave | Its length; the others follow the scale | Su largo; los demás siguen la escala
#make | Making | Fabricación
thickness | 3 | 2..10/0.1 | Thickness | Espesor | Of hammers and wheels | De martillos y ruedas
post_dia | 4 | 2..10/0.1 | Posts | Postes | What the parts turn on | Donde giran las piezas
play | 0.2 | 0.1..0.5/0.05 | Play | Juego | Of the posts | De los postes
"""
RULES = """
rows >= 1.8 * thickness + 0.8 ;; The hammers would touch each other ;; Los martillos se tocarían entre sí
rows >= rod_dia + 2 ;; The rods are too thick for this space between rows ;; Las varillas son muy gruesas para este espacio entre hileras
0.2 * barrel_dia >= post_dia ;; The post is too thick for this barrel ;; El poste es muy grueso para este cilindro
longest >= 2.4 * barrel_dia ;; The rods are too short for these hammers ;; Las varillas son muy cortas para estos martillos
0.5 * drum_dia >= post_dia + 1 ;; The post is too thick for this drum ;; El poste es muy grueso para este tambor
low_tooth >= 8 * tooth_wide ;; The comb's teeth are too short for their width ;; Los dientes del peine son muy cortos para su ancho
"""
PRESETS = """
bracket | chime_rods | Mantel clock | Reloj de repisa | barrel_dia=34, rows=8, longest=120, rod_dia=3, thickness=2.4, post_dia=3
"""
IFACES = """
barrel | Barrel axis | Eje del cilindro | hinge | post_dia, play | movement-plates
hammers | Hammer post | Poste de los martillos | hinge | post_dia, rows
drum | Drum axis | Eje del tambor | hinge | post_dia, play
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, the barrel's axis along z at the origin, its first row at z = 0 and the others behind it toward +z. Hammers at rest, their heads a hair away from the rods to the right. The quarter wheel shares the barrel's axis. The music box stands lower, its comb to the right of its drum.",
         "milímetros, el eje del cilindro a lo largo de z en el origen, su primera hilera en z = 0 y las demás hacia +z. Los martillos en reposo, con la cabeza a un pelo de las varillas de la derecha. La rueda de los cuartos comparte el eje del cilindro. La caja de música queda más abajo, con el peine a la derecha del tambor.")
FIT = ("""
**The tune.** The Westminster quarters, first rung in Cambridge at the end of the eighteenth century, use four notes and five phrases of four notes each. One turn of the barrel plays the five phrases; in an hour it turns twice. The first quarter takes one phrase, the half hour two, the third quarter three and the full hour four: ten in all.

**The barrel turns clockwise.** Each tooth has a slope that presses the hammer's tail down and a steep end that lets it go. The head swings back against its spring and strikes. Put one hammer on the post for each row, `rows` apart, with a stop that holds the head just off the rod.

**The rods** are held at one end. A rod's note falls with the square of its length, so the lengths here follow the square root of the notes. Their exact pitch depends on the metal; file the free end to raise it.

**The quarter wheel** turns once while the barrel turns twice. The `count_lever` of `striking-works` feels for its notches.

**The music box** plays a scale up and down once in a turn. The same rule of lengths cuts the comb.
""", """
**La melodía.** Los cuartos de Westminster, tocados por primera vez en Cambridge a fines del siglo dieciocho, usan cuatro notas y cinco frases de cuatro notas cada una. Una vuelta del cilindro toca las cinco frases; en una hora gira dos veces. El primer cuarto lleva una frase, la media dos, el tercer cuarto tres y la hora completa cuatro: diez en total.

**El cilindro gira en el sentido del reloj.** Cada diente tiene una rampa que baja la cola del martillo y un final recto que la suelta. La cabeza regresa por su resorte y golpea. Se pone un martillo en el poste por cada hilera, a `rows` de distancia, con un tope que detiene la cabeza justo antes de la varilla.

**Las varillas** van sujetas por un extremo. La nota de una varilla baja con el cuadrado de su largo, así que los largos siguen la raíz cuadrada de las notas. El tono exacto depende del metal; para subirlo se lima el extremo libre.

**La rueda de los cuartos** da una vuelta mientras el cilindro da dos. La `count_lever` de `striking-works` busca sus muescas.

**La caja de música** toca una escala de subida y bajada en cada vuelta. La misma regla de los largos corta el peine.
""")
CODE = '''
B = barrel_dia / 2.0
T = thickness
HOLE = post_dia + play
PHRASES = ((0, 1, 2, 3), (2, 0, 1, 3), (2, 1, 0, 2), (0, 2, 1, 3), (3, 1, 0, 2))      # 0 is the highest of the four notes
SEMITONES = (0, 2, 4, 9)                      # how far each lies below the highest
BEATS = 5 * len(PHRASES)                      # four notes and a rest in each phrase
BEAT = 360.0 / BEATS
TALL = 0.17 * B                               # height of the teeth
POST = (1.9 * B, 0.12 * B)                    # of the hammers
TAIL = (1.05 * B + 0.0, 0.12 * B)             # the end of a hammer's tail
HEAD = (POST[0] + 0.45 * B, 2.1 * B)
HEAD_LONG, HEAD_WIDE = 0.5 * B, 0.34 * B
ROD_X = HEAD[0] + HEAD_LONG / 2.0 + 0.03 * B + rod_dia / 2.0
ROOT = 1.35 * B                               # where the rods leave their block
WHEN = 7.0                                    # a tooth lets go this many degrees after it would point at the tail


def struck(row):
    """The beats at which one row plays."""
    return [5 * p + k for p, phrase in enumerate(PHRASES) for k, note in enumerate(phrase) if note == row]


def chime_barrel():
    """Drawn in the rest before the first phrase. It turns clockwise, so later notes lie further round anticlockwise."""
    body = disc(2.0 * B - 0.5 * B, 3.0 * rows + T).union(disc(2.4 * post_dia, 3.0 * rows + T + 0.4 * T, -0.4 * T))
    at = math.degrees(math.asin(TAIL[1] / math.hypot(*TAIL)))
    for row in range(4):
        body = body.union(disc(2.0 * B, T, row * rows))
        for beat in struck(row):
            a = at + (beat + 1.0) * BEAT
            tooth = [polar(0.9 * B, a - 1.0), polar(B, a - 9.0), polar(B + 0.35 * TALL, a - 6.5), polar(B + TALL, a - 1.6), polar(B + TALL, a), polar(0.9 * B, a)]
            body = body.union(flat(tooth, T, row * rows))
    return drill(body, HOLE)


def chime_hammer():
    """The one of the first row, resting."""
    body = capsule(POST, (HEAD[0] - 0.12 * B, HEAD[1]), 0.16 * B, T).union(capsule(POST, (TAIL[0] + 0.16 * B, TAIL[1]), 0.16 * B, T)).union(disc(2.2 * post_dia, T, 0.0, *POST))
    tip = [(TAIL[0], TAIL[1] - 0.02 * B), (TAIL[0], TAIL[1] + 0.03 * B), (TAIL[0] + 0.2 * B, TAIL[1] + 0.08 * B), (TAIL[0] + 0.2 * B, TAIL[1] - 0.08 * B)]
    body = body.union(flat(tip, T))
    big = 1.7 * T
    body = body.union(cq.Workplane("XY").box(HEAD_LONG, HEAD_WIDE, big, centered=(True, True, False)).translate((HEAD[0], HEAD[1], 0.5 * (T - big))))
    return drill(body, HOLE, *POST)


def rod_lengths():
    """A clamped rod's note goes with one over the square of its length."""
    return [longest * 2.0 ** (-(SEMITONES[3] - s) / 24.0) for s in SEMITONES]


def chime_rods():
    wide = 3.0 * rows + 2.0 * rod_dia + 4.0
    left = ROD_X - rod_dia / 2.0 - 1.5
    low = ROOT - 0.6 * B
    body = cq.Workplane("XY").box(0.9 * B, 0.6 * B, wide, centered=(False, False, True)).translate((left, low, 1.5 * rows + T / 2.0))
    for row, long in enumerate(rod_lengths()):
        body = body.union(cq.Workplane("XZ").circle(rod_dia / 2.0).extrude(-(long + 0.4 * B)).translate((ROD_X, ROOT - 0.4 * B, row * rows + T / 2.0)))
    for z in (0.25, 0.75):
        body = body.cut(cq.Workplane("YZ").circle(HOLE / 2.0).extrude(2.0 * B).translate((left - 1.0, low + 0.3 * B, 1.5 * rows + T / 2.0 + (z - 0.5) * (2.0 * rows))))
    return body


def quarter_wheel():
    """Behind the barrel. It turns half as fast, so a phrase takes 36 degrees."""
    z = -1.6 * T - 1.0
    body = disc(2.0 * B, T, z).cut(crossings(0.3 * B, 0.72 * B, 4, 0.16 * B, T + 2.0, z - 1.0))
    for done in (0, 1, 3, 6):
        a = 90.0 + 36.0 * done
        body = body.cut(sector(0.86 * B, B + 1.0, a - 5.0, a + 5.0, T + 2.0, z - 1.0))
    return drill(body, HOLE)


D = drum_dia / 2.0
PIN = max(0.6, 0.11 * D)                      # how far the pins stand out
STEP = 1.45 * tooth_wide                      # from one tooth to the next
DRUM = (0.0, -2.2 * B - D)
SCALE = (0, 2, 4, 5, 7, 9, 11)


def music_drum():
    """One pin for each note going up and one coming down."""
    body = tube(2.0 * D, 2.0 * D - 2.0 * max(1.0, 0.12 * D), notes * STEP + 2.0, -1.0).union(tube(1.9 * D, HOLE, 2.0, -1.0)).union(tube(1.9 * D, HOLE, 2.0, notes * STEP - 1.0))
    order = list(range(notes)) + list(range(notes - 1, -1, -1))
    for k, note in enumerate(order):
        a = 20.0 + (k + (0.5 if k >= notes else 0.0)) * 340.0 / (2.0 * notes)
        z = (note + 0.5) * STEP
        pin = cq.Workplane("YZ").circle(0.16 * tooth_wide + 0.1).extrude(PIN + 0.1 * D).translate((0.9 * D, 0, z))
        body = body.union(pin.rotate((0, 0, 0), (0, 0, 1), a))
    return body.translate((DRUM[0], DRUM[1], 0))


def music_comb():
    """The longest tooth has the lowest note. Its points stand in the pins' way by a third of a pin."""
    thin, base = max(0.5, 0.03 * low_tooth), 0.3 * low_tooth
    tip = 1.0 * D + 0.6 * PIN
    out = cq.Workplane("XY").box(base, 2.5 * thin, notes * STEP, centered=(False, True, False)).translate((tip + low_tooth, 0, 0))
    for note in range(notes):
        pitch = SCALE[note % 7] + 12 * (note // 7)
        long = low_tooth * 2.0 ** (-pitch / 24.0)
        root = tip + long
        z = note * STEP + 0.5 * (STEP - tooth_wide)
        out = out.union(cq.Workplane("XY").box(long + 0.5, thin, tooth_wide, centered=(False, True, False)).translate((tip, 0, z)))
        out = out.union(cq.Workplane("XY").box(tip + low_tooth + 0.5 - root, 2.5 * thin, STEP, centered=(False, True, False)).translate((root, 0, note * STEP)))
    for z in (0.2, 0.8):
        out = out.cut(cq.Workplane("XZ").circle(HOLE / 4.0).extrude(8.0 * thin).translate((tip + low_tooth + 0.6 * base, 4.0 * thin, z * notes * STEP)))
    return out.translate((DRUM[0], DRUM[1], 0))
'''
