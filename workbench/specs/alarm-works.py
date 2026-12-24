NAME = ("Alarm Works", "Despertador")
DESC = ("What wakes you. A nose on the hour wheel slides under a disc that you set by hand; when it finds the disc's window the wheel rises, a lever lets the hammer go, and a small escapement with nothing to slow it shakes the hammer to and fro until its spring runs down. With a buzzer disc and its cup for clocks that have no hammer.",
        "Lo que despierta. Una nariz en la rueda de las horas se desliza bajo un disco que se ajusta a mano; cuando encuentra la ventana del disco la rueda sube, una palanca suelta el martillo, y un escape pequeño que nada frena lo sacude de un lado a otro hasta que se acaba la cuerda. Con el disco zumbador y su copa para los relojes que no tienen martillo.")
BENEFIT = ("Shows, in seven parts, how a clock can wait all night for one moment.",
           "Muestra, en siete piezas, cómo un reloj puede esperar toda la noche un solo momento.")
TAGS = ["alarm", "alarm-clock", "hammer", "release", "escapement", "buzzer", "clock"]
MODES = """
set_disc | Setting disc | Disco de ajuste | #d1a24a | Turned by hand; its window marks the hour | Se gira a mano; su ventana marca la hora
hour_ring | Hour ring | Anillo de las horas | #5a7ba6 | Its nose slides under the disc until it finds the window | Su nariz se desliza bajo el disco hasta que halla la ventana
release_lever | Release lever | Palanca de disparo | #6f8f76 | Rocks on its axis and takes its stop out of the hammer's way | Se mece en su eje y quita su tope del camino del martillo
alarm_wheel | Alarm wheel | Rueda del despertador | #e0bd6b | Pointed teeth that push two pins by turns | Dientes en punta que empujan dos pernos por turnos
alarm_hammer | Hammer | Martillo | #c0504d | Two pins, an arm and a head | Dos pernos, un brazo y una cabeza
buzzer_disc | Buzzer disc | Disco zumbador | #c98f5a | A thin plate with a crystal that bends it | Una placa delgada con un cristal que la dobla
buzzer_cup | Buzzer cup | Copa del zumbador | #3f4a56 | The room of air that makes it loud | El hueco de aire que la hace sonar fuerte
"""
PARAMS = """
#size | Size | Tamaño
disc_dia | 40 | 24..120/1 | Setting disc | Disco de ajuste | Its diameter; the other parts follow it | Su diámetro; las otras piezas lo siguen
drop | 1.8 | 0.8..5/0.1 | Nose | Nariz | How far the hour ring rises when the hour comes | Cuánto sube el anillo cuando llega la hora
teeth | 15# | 11..21/2 | Teeth | Dientes | Of the alarm wheel | De la rueda del despertador
hammer_len | 44 | 20..160/1 | Hammer arm | Brazo del martillo | From its post to its head | Del poste a la cabeza
buzzer_dia | 20 | 9..50/0.5 | Buzzer | Zumbador | Diameter of its plate | Diámetro de su placa
#make | Making | Fabricación
thickness | 2 | 1.2..6/0.1 | Thickness | Espesor | Of discs and levers | De discos y palancas
gap | 0.5 | 0.3..2/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
post_dia | 3 | 1.5..8/0.1 | Posts | Postes | What the parts turn on | Donde giran las piezas
play | 0.15 | 0.1..0.4/0.05 | Play | Juego | Of the posts | De los postes
"""
RULES = """
0.12 * disc_dia >= post_dia ;; The posts are too thick for this disc ;; Los postes son muy gruesos para este disco
0.05 * disc_dia >= drop ;; The nose is too tall for this disc ;; La nariz es muy alta para este disco
thickness >= 0.75 * drop ;; The setting disc is too thin for this nose ;; El disco de ajuste es muy delgado para esta nariz
0.08 * disc_dia >= thickness ;; The parts are too thick for this disc ;; Las piezas son muy gruesas para este disco
hammer_len >= 0.75 * disc_dia ;; The arm is too short to reach past the release lever ;; El brazo es muy corto para pasar la palanca de disparo
drop >= 2 * gap ;; The ring rises too little for this space between levels ;; El anillo sube muy poco para este espacio entre niveles
"""
PRESETS = """
travel | set_disc | Travel alarm | Despertador de viaje | disc_dia=26, drop=1, teeth=13, hammer_len=26, thickness=1.4, gap=0.4, post_dia=2, play=0.1
"""
IFACES = """
hours | Hour axis | Eje de las horas | hinge | post_dia | motion-work
posts | Posts | Postes | bolt_pattern | post_dia, disc_dia | movement-plates
alarm_spring | Alarm wheel axis | Eje de la rueda del despertador | hinge | post_dia | mainspring-barrel
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, the hour axis at the origin, every part drawn waiting: the nose against the disc, the stop beside the hammer. The hammer's post and the alarm wheel lie to the left. The buzzer stands on the origin by itself.",
         "milímetros, +z hacia quien mira, el eje de las horas en el origen, cada pieza dibujada en espera: la nariz contra el disco, el tope junto al martillo. El poste del martillo y la rueda del despertador quedan a la izquierda. El zumbador va solo, en el origen.")
FIT = ("""
**Setting.** Turn the disc until its window stands at the hour you want; its tube carries the alarm hand. The hour ring sits on the hour wheel and turns with it, once in twelve hours, clockwise.

**The moment.** A light spring presses the lever, and the lever presses the ring against the disc. When the steep side of the nose clears the edge of the window, the ring jumps up. The far end of the lever goes down with its stop, and the hammer is free. The sloping side of the nose then climbs out by itself during the next hour or two, and the stop comes back.

**The hammer.** It is an escapement without a balance: the wheel pushes one pin out, which brings the other in, and so on, as fast as the parts can move. Give the alarm wheel its own spring, such as `mainspring-barrel`, and set a bell such as the one in `striking-works` beside the head.

**The buzzer.** The disc lies on the cup's step with its crystal inside; two wires leave through the small holes.
""", """
**Ajuste.** Se gira el disco hasta que su ventana queda en la hora deseada; su tubo lleva la manecilla del despertador. El anillo va sobre la rueda de las horas y gira con ella, una vuelta en doce horas, en el sentido del reloj.

**El momento.** Un resorte suave empuja la palanca, y la palanca aprieta el anillo contra el disco. Cuando el lado recto de la nariz libra la orilla de la ventana, el anillo salta hacia arriba. El otro extremo de la palanca baja con su tope, y el martillo queda libre. El lado inclinado de la nariz sale solo durante la siguiente hora o dos, y el tope regresa.

**El martillo.** Es un escape sin volante: la rueda empuja un perno hacia fuera, eso mete el otro, y así sigue, tan rápido como las piezas puedan moverse. La rueda del despertador lleva su propia cuerda, como `mainspring-barrel`; junto a la cabeza se pone una campana como la de `striking-works`.

**El zumbador.** El disco descansa en el escalón de la copa con su cristal hacia adentro; dos cables salen por los orificios pequeños.
""")
CODE = '''
R = disc_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
HOLE = post_dia + play
NEAR, FAR = 0.58 * R, 0.8 * R                 # the nose's track
WIDE = 16.0                                   # degrees the nose covers, slope and all
FLAT = 4.0                                    # degrees of its top
RISE = drop - 0.5 * G                         # the ring stops a little short of the disc
PAD = 0.6 * T                                 # the lever's rounded end, and how high it stands
UNDER = -0.7 * R                              # where the lever presses the ring
ROCK = (-1.6 * R, -1.6 * PAD - T / 2.0)       # the lever's axis: x and z
HX = 3.0 * R                                  # the hammer's arm stands this far to the left
HAMMER = (-HX, -1.35 * R)
W = 0.8 * R                                   # radius of the alarm wheel
PITCH = 360.0 / teeth
SPAN = PITCH * (round(60.0 / PITCH - 0.5) + 0.5)     # between the two pins, seen from the wheel
DEEP = 0.2 * W                                # height of its teeth
PEG = 0.045 * W
SIDE = math.atan2(math.pi * W / teeth, DEEP)  # how a tooth's side leans from the radius
OUT = W - 0.42 * DEEP + PEG / math.sin(SIDE)  # the pins' circle, with the hammer upright
FARTHER = OUT / math.cos(math.radians(SPAN / 2.0))
WHEEL = (HAMMER[0], HAMMER[1] - FARTHER)
ARM = 0.11 * R
STOP = 0.07 * R                               # radius of the stop
STOP_AT = -HX + ARM / 2.0 + STOP + 0.02 * R


def set_disc():
    """The window begins at the top and lies on its anticlockwise side."""
    body = disc(2.0 * R, T, T + drop).union(disc(2.0 * post_dia + 2.0, 3.0 * T, T + drop))
    return drill(body.cut(sector(NEAR - 0.03 * R, FAR + 0.03 * R, 90.0, 90.0 + WIDE + 2.0, T + 2.0, T + drop - 1.0)), HOLE + 0.4)


def hour_ring():
    """Its nose has a steep side and a slope; the wheel turns clockwise, so the slope goes ahead."""
    body = disc(1.9 * R, T)
    top = drop * 1.0
    nose = None
    for k in range(5):
        step = sector(NEAR, FAR, 90.0 - k * (WIDE - FLAT) / 5.0, 90.0 + FLAT, T + top * (1.0 - k / 5.0), 0.0)
        nose = step if nose is None else nose.union(step)
    return drill(body.union(nose.rotate((0, 0, 0), (0, 0, 1), 60.0)), HOLE)


def release_lever():
    """One end rounded under the ring, the axis in the middle, the stop at the other end."""
    x, z = ROCK
    wide = 0.3 * R
    low = z - T / 2.0
    bar = cq.Workplane("XY").box(UNDER - STOP_AT + STOP, wide, T, centered=(False, True, False)).translate((STOP_AT - STOP, 0, low))
    across = lambda radius, long, x0, z0: cq.Workplane("XZ").circle(radius).extrude(long).translate((x0, long / 2.0, z0))
    body = bar.union(across(PAD, wide, UNDER, -PAD)).union(cq.Workplane("XY").box(PAD, wide, 1.6 * PAD, centered=(True, True, False)).translate((UNDER, 0, low + 0.5 * T)))
    hub = max(T / 2.0 + 0.2, HOLE / 2.0 + max(0.8, 0.3 * post_dia))
    body = body.union(across(hub, 1.5 * wide, x, z)).union(cq.Workplane("XY").circle(STOP).extrude(0.55 * RISE - low).translate((STOP_AT, 0, low)))
    return body.cut(across(HOLE / 2.0, 2.0 * wide, x, z))


def alarm_wheel():
    half = 0.5 * PITCH
    outline = repeat([polar(W, -0.03 * half), polar(W, 0.03 * half), polar(W - DEEP, 0.93 * half), polar(W - DEEP, 1.07 * half)], teeth)
    body = flat(outline, T).cut(crossings(0.26 * W, 0.62 * W, 4, 0.14 * W, T + 2.0, -1.0))
    return drill(body, HOLE).rotate((0, 0, 0), (0, 0, 1), 90.0 + SPAN / 2.0 + 0.25 * PITCH).translate((WHEEL[0], WHEEL[1], -LEVEL))


def alarm_hammer():
    x, y = HAMMER
    head = (x, y + hammer_len)
    body = capsule((x, y), head, ARM, T).union(disc(2.4 * ARM if 2.4 * ARM > 2.0 * HOLE else 2.0 * HOLE, T, 0.0, x, y))
    for s in (-1.0, 1.0):
        px, py = polar(OUT, 90.0 + s * SPAN / 2.0)
        px, py = WHEEL[0] + px, WHEEL[1] + py
        body = body.union(capsule((x, y), (px, py), ARM, T)).union(disc(2.0 * PEG, LEVEL + T, -LEVEL, px, py))
    body = body.union(cq.Workplane("XY").box(0.42 * R, 0.24 * R, 1.6 * T, centered=(True, True, False)).translate((head[0], head[1], 0)))
    return drill(body, HOLE, x, y)


SHEET = max(0.3, 0.012 * buzzer_dia)


def buzzer_disc():
    return disc(buzzer_dia, SHEET, 0.22 * buzzer_dia).union(disc(0.68 * buzzer_dia, 0.8 * SHEET + 0.1, 0.22 * buzzer_dia - 0.8 * SHEET))


def buzzer_cup():
    b, tall = buzzer_dia / 2.0, 0.22 * buzzer_dia
    wall = max(0.8, 0.05 * buzzer_dia)
    body = turned([(0.0, -wall), (b + play + wall, -wall), (b + play + wall, tall + 2.0 * SHEET), (b + play, tall + 2.0 * SHEET), (b + play, tall), (b - wall, tall), (b - wall, 0.0), (0.0, 0.0)])
    body = body.cut(disc(0.16 * buzzer_dia, wall + 2.0, -wall - 1.0))
    for s in (-1.0, 1.0):
        body = body.cut(disc(max(0.8, 0.06 * buzzer_dia), wall + 2.0, -wall - 1.0, s * 0.3 * buzzer_dia, 0.0))
    return body
'''
