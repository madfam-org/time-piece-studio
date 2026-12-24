NAME = ("Desk clock case", "Caja de reloj de buró")
DESC = ("Cases for clocks that show their time in figures. A rounded box with a window, a row of buttons and a snooze bar on top holds a lit display or a flip clock; a low box with a row of round openings holds glowing tubes.",
        "Cajas para relojes que muestran la hora en cifras. Una caja redondeada con ventana, una fila de botones y una barra para dormir un poco más, para una pantalla luminosa o un reloj de láminas; y una caja baja con una fila de aberturas redondas para tubos luminosos.")
BENEFIT = ("Gives any figure display a case from the size of its window, or from the number and size of its tubes.",
           "Da caja a cualquier pantalla de cifras a partir del tamaño de su ventana, o del número y tamaño de sus tubos.")
TAGS = ["digital-clock", "bedside-clock", "flip-clock", "nixie-clock", "alarm-clock", "snooze", "enclosure", "clock"]
MODES = """
shell | Case | Caja | #3f4a56 | Open behind; window, buttons and knob cut in | Abierta atrás; con ventana, botones y perilla
window | Window | Ventana | #bcdcec | Glued in from inside | Pegada por dentro
back_plate | Back | Tapa trasera | #59636e | With vents, a way out for the cable and four screws | Con ventilas, salida para el cable y cuatro tornillos
push_button | Button | Botón | #c9ccd1 | Its flange keeps it in | Su pestaña evita que se salga
snooze_bar | Snooze bar | Barra de siesta | #c4683f | Wide, to be found in the dark | Ancha, para encontrarla a oscuras
set_knob | Knob | Perilla | #a7b0ba | For a flip clock, at the side | Para un reloj de láminas, al costado
tube_box | Tube box | Caja de tubos | #6b3f2a | Low, with one opening for each tube | Baja, con una abertura por tubo
tube_floor | Tube box floor | Piso de la caja | #59636e | Closes it from below | La cierra por abajo
"""
PARAMS = """
#window | Window | Ventana
view_wide | 130 | 30..400/1 | Window | Ventana | Width | Ancho
view_high | 46 | 14..200/1 | Window height | Alto de la ventana | Seen from the front | Vista de frente
pane | 2 | 0.8..5/0.1 | Pane | Cristal | Thickness | Espesor
#case | Case | Caja
border | 16 | 10..60/0.5 | Border | Borde | Round the window | Alrededor de la ventana
front | 8 | 2..60/0.5 | In front | Al frente | From the display to the window | De la pantalla a la ventana
deep | 60 | 20..240/1 | Behind | Atrás | From the display to the back | De la pantalla al fondo
wall | 2.5 | 1.4..8/0.1 | Walls | Paredes | Thickness | Espesor
#controls | Buttons | Botones
buttons | 4# | 1..8/1 | Buttons | Botones | In a row behind the bar | En fila detrás de la barra
press | 2 | 0.5..5/0.1 | Travel | Recorrido | Of buttons and bar | De los botones y la barra
#tubes | Tubes | Tubos
tubes | 4# | 1..8/1 | Tubes | Tubos | In one row | En una fila
tube_dia | 47 | 12..120/0.5 | Tube base | Base del tubo | Diameter | Diámetro
box_high | 34 | 14..120/1 | Box height | Alto de la caja | Room for the circuit | Espacio para el circuito
play | 0.4 | 0.1..1/0.05 | Play | Juego | Between pieces | Entre piezas
"""
RULES = """
border >= 3 * wall + 8 ;; The border is too narrow for the screw posts ;; El borde es muy angosto para los postes de los tornillos
border >= pane + wall + 5 ;; The pane has nothing to be glued to ;; El cristal no tiene de dónde pegarse
deep >= 14 * wall ;; The case is too shallow for its buttons ;; La caja es muy baja de fondo para sus botones
view_wide + 2 * border >= 14 * buttons + 20 ;; The buttons do not fit in a row ;; Los botones no caben en una fila
box_high >= 5 * wall + press ;; The box is too low ;; La caja es muy baja
tube_dia >= 4 * wall ;; The tubes are too thin for these walls ;; Los tubos son muy delgados para estas paredes
play <= 0.3 * wall ;; Too much play for walls this thin ;; Demasiado juego para paredes tan delgadas
"""
PRESETS = """
flip | shell | Flip clock | Reloj de láminas | view_wide=170, view_high=80, front=10, deep=90, border=20, wall=3, buttons=2
"""
IFACES = """
window | Display window | Ventana de la pantalla | screen | view_wide, view_high, front | segment-display, flip-display
tubes | Tube openings | Aberturas para tubos | port | tubes, tube_dia, play | nixie-tube
"""
PARTS = "clock_teeth clock_wheels clock_drives clock_bars clock_cases"
FRAME = ("millimetres, +y up and +z toward the viewer, the display's face in the plane z = 0 behind the middle of the window. The first button from the left is drawn. The tube box has its own origin on its upper face, in the middle of the row",
         "milímetros, +y hacia arriba y +z hacia quien mira, la cara de la pantalla en el plano z = 0 detrás del centro de la ventana. Se dibuja el primer botón desde la izquierda. La caja de tubos tiene su propio origen en su cara de arriba, a la mitad de la fila")
FIT = ("""
**What goes in.** `segment-display` stands behind the window as it is; `flip-display` needs the deeper case and the knob, whose shaft turns its drums. The circuit board of `quartz-module` lies on the floor or stands behind.

**Buttons.** Drop buttons and bar in from below, through the inside, before the works; their flanges keep them from falling out, and small switches under them push them back up. The bar in front is the snooze: it is wide so that a sleepy hand finds it.

**The back** goes inside the case's edge and is held by four screws into the corner posts.

**The tube box.** Each `nixie-tube` passes its base through an opening and stands on the board beneath. Those tubes work at about 170 volts: keep the floor screwed on, and unplug the clock and wait before opening it.
""", """
**Lo que va adentro.** `segment-display` se para detrás de la ventana tal cual; `flip-display` pide la caja más honda y la perilla, cuyo eje mueve sus tambores. La placa de `quartz-module` va acostada en el piso o parada atrás.

**Botones.** Mete los botones y la barra por dentro, de abajo hacia arriba, antes que la máquina; sus pestañas evitan que se salgan, y unos interruptores pequeños debajo los empujan de vuelta. La barra de adelante es para dormir un poco más: es ancha para que la encuentre una mano adormilada.

**La tapa trasera** entra dentro de la orilla de la caja y la sujetan cuatro tornillos en los postes de las esquinas.

**La caja de tubos.** Cada `nixie-tube` pasa su base por una abertura y se apoya en la placa de abajo. Esos tubos trabajan con unos 170 voltios: deja atornillado el piso, y desconecta el reloj y espera antes de abrirlo.
""")
NOTIME = False
CODE = '''
W, H = view_wide / 2.0 + border, view_high / 2.0 + border       # half the case's outer size
INSIDE = front + pane                         # inner face of the front wall
FACE = INSIDE + wall                          # and its outer face
REAR = -deep
ROUND = 0.5 * border                          # of the corners
POST = 2.0 * wall + 2.0                       # diameter of the screw posts
SCREW = 0.45 * POST
AT = (W - wall - 0.45 * POST, H - wall - 0.45 * POST)
KEY = 8.0                                     # side of a button
ROW = REAR + 0.36 * (INSIDE - REAR)           # the buttons stand here
BAR = REAR + 0.72 * (INSIDE - REAR)           # and the bar here
BAR_WIDE = min(0.6 * view_wide, 2.0 * AT[0] - POST - 8.0)
BAR_DEEP = 0.2 * (INSIDE - REAR)
STEP = min(18.0, (2.0 * AT[0] - POST - 6.0 - KEY) / max(1, buttons - 1))      # from button to button
KNOB = 0.36 * min(H, 0.5 * deep)              # radius of the knob
KNOB_Z = REAR + 0.4 * (INSIDE - REAR)

SPAN = tube_dia + 2.0 * play + 2.0 * wall     # from tube to tube
TW, TD = tubes * SPAN / 2.0 + wall, SPAN / 2.0 + 2.0 * wall     # half the tube box


def upward(body):
    """From z up to y up."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def shell():
    body = rounded(W, H, ROUND, (REAR, FACE)).cut(rounded(W - wall, H - wall, max(0.6, ROUND - wall), (REAR - 1.0, INSIDE)))
    for x in (-AT[0], AT[0]):
        for y in (-AT[1], AT[1]):
            body = body.union(disc(POST, INSIDE - REAR - wall - play + 0.5, REAR + wall + play, x, y)).cut(disc(SCREW, 0.6 * deep, REAR, x, y))
    body = body.cut(slab((-view_wide / 2.0, view_wide / 2.0), (-view_high / 2.0, view_high / 2.0), (INSIDE - 1.0, FACE + 1.0)))
    top = (H - wall - 1.0, H + 1.0)
    for k in range(buttons):
        x = (k - (buttons - 1) / 2.0) * STEP
        body = body.cut(slab((x - KEY / 2.0 - play, x + KEY / 2.0 + play), top, (ROW - KEY / 2.0 - play, ROW + KEY / 2.0 + play)))
    body = body.cut(slab((-BAR_WIDE / 2.0 - play, BAR_WIDE / 2.0 + play), top, (BAR - BAR_DEEP / 2.0 - play, BAR + BAR_DEEP / 2.0 + play)))
    body = body.cut(cq.Workplane("YZ").circle(0.3 * KNOB + play).extrude(3.0 * wall).translate((W - 2.0 * wall, 0, KNOB_Z)))
    for x in (-0.7 * W, 0.7 * W):                       # feet
        body = body.union(slab((x - 0.1 * W, x + 0.1 * W), (-H - wall, -H + 0.5), (REAR + 0.1 * deep, INSIDE - 0.1 * deep)))
    return body


def window():
    a, b = view_wide / 2.0 + 4.0, view_high / 2.0 + 4.0
    return slab((-a, a), (-b, b), (front, INSIDE - 0.05))


def back_plate():
    body = rounded(W - wall - play, H - wall - play, max(0.5, ROUND - wall - play), (REAR, REAR + wall))
    for x in (-AT[0], AT[0]):
        for y in (-AT[1], AT[1]):
            body = drill(body, SCREW + 2.0 * play, x, y)
    n = max(2, int(0.9 * H / (3.0 * wall)))
    for k in range(n):
        y = 0.1 * H + 0.6 * H * k / n
        body = body.cut(slab((-0.45 * W, 0.45 * W), (y - 0.5 * wall, y + 0.5 * wall), (REAR - 1.0, REAR + wall + 1.0)))
    return body.cut(slab((-0.6 * W, -0.6 * W + 6.0), (-H, -H + wall + 7.0), (REAR - 1.0, REAR + wall + 1.0)))


def cap(half_x, half_z, x, z):
    """A key that stands out over the case by its travel and a little more, with a flange below."""
    low = H - wall - 0.1 - 0.6 * wall
    body = slab((x - half_x, x + half_x), (low, H + press + 1.0), (z - half_z, z + half_z)).edges("|Y").fillet(0.24 * min(half_x, half_z))
    f = 1.0 + 2.0 * play
    return body.union(slab((x - half_x - f, x + half_x + f), (low, low + 0.6 * wall), (z - half_z - f, z + half_z + f))).union(slab((x - 1.2, x + 1.2), (low - 1.0, low + 0.2), (z - 1.2, z + 1.2)))


def push_button():
    return cap(KEY / 2.0, KEY / 2.0, -(buttons - 1) / 2.0 * STEP, ROW)


def snooze_bar():
    return cap(BAR_WIDE / 2.0, BAR_DEEP / 2.0, 0.0, BAR)


def set_knob():
    r = 0.3 * KNOB
    body = knurled(2.0 * KNOB, 0.7 * KNOB, 20, 0.06 * KNOB, 0.0).union(disc(2.0 * r, 0.3 + 3.0 * wall, -0.3 - 3.0 * wall)).cut(disc(0.9 * r, 3.0 * wall, -0.31 - 3.0 * wall))
    return body.rotate((0, 0, 0), (0, 1, 0), 90.0).translate((W + 0.3, 0, KNOB_Z))


def tube_posts():
    return [(sx * (TW - wall - 0.45 * POST), sy * (TD - wall - 0.45 * POST)) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]


def tube_box():
    round_ = 0.8 * wall + 1.0
    body = rounded(TW, TD, round_, (-box_high, 0.0)).cut(slab((-TW + wall, TW - wall), (-TD + wall, TD - wall), (-box_high - 1.0, -wall)))
    for x, y in tube_posts():
        body = body.union(disc(POST, box_high - 1.5 * wall - play, -box_high + wall + play, x, y)).cut(disc(SCREW, 0.5 * box_high, -box_high, x, y))
    for k in range(tubes):
        x = (k - (tubes - 1) / 2.0) * SPAN
        body = drill(body, tube_dia + 2.0 * play, x)
        body = body.union(tube(tube_dia + 2.0 * play + 1.6 * wall, tube_dia + 2.0 * play, 0.8 * wall, -0.2).translate((x, 0, 0)))
    return upward(body)


def tube_floor():
    z = -box_high
    body = slab((-TW + wall + play, TW - wall - play), (-TD + wall + play, TD - wall - play), (z, z + wall))
    for x, y in tube_posts():
        body = drill(body, SCREW + 2.0 * play, x, y)
    return upward(body)
'''
