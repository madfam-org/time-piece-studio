NAME = ("Keyless Works", "Mecanismo de remontuar")
DESC = ("What the crown of a watch does. Pushed in, it winds: a pinion on the stem turns the crown wheel over the barrel. Pulled out, a lever and a yoke slide a second pinion along the square of the stem, away from the winding teeth and into a small wheel that turns the hands, and a third lever may stop the balance so that the seconds can be set too. Before it, every watch needed a separate key.",
        "Lo que hace la corona de un reloj de pulso. Metida, da cuerda: un piñón en la tija gira la rueda de corona, sobre el barrilete. Jalada, una palanca y una báscula deslizan otro piñón sobre el cuadrado de la tija, lejos de los dientes de cuerda y hacia una rueda pequeña que mueve las manecillas, y una tercera palanca puede parar el volante para poner también los segundos. Antes, cada reloj necesitaba una llave aparte.")
BENEFIT = ("The one mechanism of a watch that everybody works with their own fingers, laid out so that each click can be followed.",
           "El único mecanismo del reloj que todos mueven con los dedos, abierto para seguir cada clic.")
TAGS = ["keyless-works", "crown", "winding-stem", "sliding-pinion", "hand-setting", "watch"]
MODES = """
crown | Crown | Corona | #c9a24a | The button outside the case | El botón fuera de la caja
stem | Stem | Tija | #a9b0b8 | Square where the sliding pinion rides, with a groove for the setting lever | Cuadrada donde corre el piñón corredizo, con una garganta para el tirete
winding_pinion | Winding pinion | Piñón de cuerda | #8fa7c4 | Turns the crown wheel; slanted teeth on its inner face | Gira la rueda de corona; dientes inclinados en su cara interior
sliding_pinion | Sliding pinion | Piñón corredizo | #6f86a8 | Turns with the stem and slides along it | Gira con la tija y se desliza sobre ella
crown_wheel | Crown wheel | Rueda de corona | #d8b866 | Passes the winding on to the barrel | Pasa la cuerda al barrilete
setting_wheel | Setting wheel | Rueda de puesta en hora | #b98f3e | Passes the setting on to the hands | Pasa la puesta en hora a las manecillas
setting_lever | Setting lever | Tirete | #7d8794 | Its pin follows the stem's groove | Su clavija sigue la garganta de la tija
yoke | Yoke | Báscula | #9aa7b8 | Slides the pinion when the lever pushes it | Desliza el piñón cuando el tirete la empuja
lever_spring | Lever spring | Muelle del tirete | #d8b866 | Two notches: the clicks of the crown | Dos muescas: los clics de la corona
hack_lever | Stop lever | Palanca de parada | #a8402f | The yoke swings it against the rim of the balance | La báscula la mueve contra el aro del volante
"""
PARAMS = """
#stem | Stem | Tija
stem_dia | 7 | 4..18/0.5 | Stem | Tija | Under the winding pinion | Debajo del piñón de cuerda
crown_dia | 34 | 16..80/1 | Crown | Corona | Diameter | Diámetro
stem_reach | 44 | 24..120/1 | To the crown | A la corona | From the winding pinion | Desde el piñón de cuerda
#motion | Motion | Movimiento
pull | 5 | 2..12/0.5 | Pull | Jalón | How far the crown comes out | Cuánto sale la corona
slide | 5 | 3..12/0.5 | Slide | Recorrido | How far the sliding pinion moves | Cuánto se mueve el piñón corredizo
#teeth | Teeth | Dientes
module | 1.4 | 0.8..3/0.1 | Module | Módulo | Pitch diameter over teeth | Diámetro primitivo entre dientes
winding_teeth | 16# | 12..24/1 | Winding pinion | Piñón de cuerda | Teeth that turn the crown wheel | Dientes que giran la rueda de corona
crown_wheel_teeth | 32# | 20..60/1 | Crown wheel | Rueda de corona | Teeth | Dientes
sliding_teeth | 11# | 8..16/1 | Sliding pinion | Piñón corredizo | Teeth on its inner end | Dientes en su extremo interior
setting_wheel_teeth | 18# | 12..40/1 | Setting wheel | Rueda de puesta en hora | Teeth | Dientes
#levers | Levers | Palancas
lever_arm | 16 | 8..40/0.5 | Setting lever | Tirete | From its screw up to its pin | De su tornillo a su clavija
yoke_arm | 46 | 24..110/1 | Yoke | Báscula | From its screw up to its fork | De su tornillo a su horquilla
lever_width | 6 | 3..14/0.5 | Width | Ancho | Of the levers | De las palancas
plate | 2.5 | 1..6/0.1 | Thickness | Espesor | Of the levers and wheels | De las palancas y las ruedas
screw_dia | 3 | 1.5..8/0.1 | Screws | Tornillos | The levers turn on them | En ellos giran las palancas
play | 0.3 | 0.1..0.8/0.05 | Clearance | Holgura | Between moving parts | Entre piezas que se mueven
"""
RULES = """
module * winding_teeth >= stem_dia + 5.6 * module + 2 ;; The winding pinion is too small for this stem ;; El piñón de cuerda es muy chico para esta tija
module * sliding_teeth >= stem_dia + 3 * module + 1 ;; The sliding pinion is too small for this stem ;; El piñón corredizo es muy chico para esta tija
winding_teeth >= sliding_teeth + 4 ;; The crown wheel would rub on the sliding pinion ;; La rueda de corona rozaría con el piñón corredizo
slide >= 2.4 * module ;; The sliding pinion would not clear the winding teeth ;; El piñón corredizo no se separaría de los dientes de cuerda
pull <= 0.42 * lever_arm ;; The setting lever is too short for this pull ;; El tirete es muy corto para este jalón
lever_arm >= stem_dia / 2 + lever_width + 2 ;; The setting lever is too short to pass under the stem ;; El tirete es muy corto para pasar bajo la tija
yoke_arm >= 2.6 * lever_arm ;; The yoke must be well longer than the setting lever ;; La báscula debe ser bastante más larga que el tirete
yoke_arm <= 4 * lever_arm ;; The yoke is too long for this setting lever ;; La báscula es muy larga para este tirete
lever_width >= screw_dia + 2 ;; The levers are too narrow for their screws ;; Las palancas son muy angostas para sus tornillos
lever_width <= 0.5 * lever_arm ;; The levers are too wide ;; Las palancas son muy anchas
stem_reach >= 5 * pull + 12 ;; The stem is too short for this pull ;; La tija es muy corta para este jalón
crown_dia >= 2.6 * stem_dia ;; The crown is too small for this stem ;; La corona es muy chica para esta tija
plate <= 2.2 * module ;; The wheels are too thick for these teeth ;; Las ruedas son muy gruesas para estos dientes
"""
PRESETS = """
pocket | crown | Pocket watch | Reloj de bolsillo | crown_dia=52, stem_reach=70, stem_dia=9, module=1.8
"""
IFACES = """
crown_wheel_teeth | Crown wheel teeth | Dientes de la rueda de corona | spline | module, crown_wheel_teeth, winding_teeth | mainspring-barrel
setting_teeth | Setting wheel teeth | Dientes de la rueda de puesta en hora | spline | module, setting_wheel_teeth, sliding_teeth | motion-work
stem_square | Stem square | Cuadrado de la tija | socket | stem_dia, play
lever_screws | Lever screws | Tornillos de las palancas | hinge | screw_dia, lever_arm, yoke_arm | movement-plates
crown_thread | Crown thread | Rosca de la corona | thread | crown_dia, stem_reach, stem_dia | watch-case
"""
PARTS = "clock_teeth clock_wheels clock_drives"
FRAME = ("millimetres, +z toward the viewer (the back of the watch), every part where it works with the crown pushed in: the stem's axis along x, the crown on +x, the inner face of the winding pinion at x = 0. The levers lie under the stem, toward -z.",
         "milímetros, +z hacia quien mira (el fondo del reloj), cada pieza donde trabaja con la corona metida: el eje de la tija a lo largo de x, la corona en +x, la cara interior del piñón de cuerda en x = 0. Las palancas están debajo de la tija, hacia -z.")
FIT = ("""
All ten parts share one frame, so they go together as they come.

**Winding.** The stem turns the sliding pinion by its square. The slanted teeth between the two pinions pass the turn on to the winding pinion, which is loose on the stem, and that turns the crown wheel over the barrel. Turned backward the slants ride over each other and click; nothing is unwound.

**Setting.** Pull the crown by `pull`. The groove takes the setting lever's pin with it, the lever turns on its screw, and its nose pushes the yoke. The yoke slides the pinion by `slide` along the square, out of the slanted teeth and into the setting wheel. The nose is computed so that it gives exactly that slide.

**The clicks.** The setting lever's second pin jumps from one notch of the spring to the other.

**Stopping the seconds.** The yoke's back edge pushes the stop lever, whose thin tip swings to the balance rim. Put its screw where your balance needs it.

The yoke needs a spring of its own to bring the pinion back: a strip pressing on its left side.
""", """
Las diez piezas comparten un marco, así que van juntas tal como salen.

**Dar cuerda.** La tija gira el piñón corredizo por su cuadrado. Los dientes inclinados entre los dos piñones pasan el giro al piñón de cuerda, que va suelto en la tija, y éste gira la rueda de corona sobre el barrilete. Hacia atrás, las rampas se montan una en otra y suenan; no se suelta nada de cuerda.

**Poner en hora.** Jala la corona `pull`. La garganta se lleva la clavija del tirete, el tirete gira en su tornillo y su nariz empuja la báscula. La báscula desliza el piñón `slide` sobre el cuadrado, fuera de los dientes inclinados y hacia la rueda de puesta en hora. La nariz está calculada para dar exactamente ese recorrido.

**Los clics.** La segunda clavija del tirete salta de una muesca del muelle a la otra.

**Parar los segundos.** El borde de atrás de la báscula empuja la palanca de parada, cuya punta delgada llega al aro del volante. Pon su tornillo donde lo necesite tu volante.

La báscula necesita su propio resorte para regresar el piñón: una tira que la apriete por la izquierda.
""")
CODE = '''
SQUARE = 0.68 * stem_dia                      # side of the stem's square
STEP = module * 1.1                           # height of the slanted teeth
SLANTS = 12
WIND_R, SLIDE_R = module * winding_teeth / 2.0, module * sliding_teeth / 2.0
WIND_LONG = 6.0 * module
END = 1.7 * module                            # the sliding pinion's inner teeth
WAIST = max(SQUARE * 0.7072 + 0.9, 0.56 * SLIDE_R)   # radius of its groove
GROOVE = 0.55 * lever_width + 2.0 * play
BODY = GROOVE + 5.0 * module
RIGHT = -STEP - play                          # the sliding pinion's right face
LEFT = RIGHT - BODY
YOKE_X = RIGHT - 2.5 * module - GROOVE / 2.0
SLOT = stem_dia * 0.55                        # width of the stem's groove
SLOT_X = WIND_LONG + pull + SLOT / 2.0 + 2.0
SLOT_R = 0.3 * stem_dia
TIP = LEFT - END - slide - 4.0
FLOOR = -SLIDE_R - 0.75 * module - 2.0 * plate - 1.4      # lower face of the levers
CROWN_LONG = 0.45 * crown_dia


def along_x(solid, x=0.0):
    """Turn a part drawn round z so that its axis lies along x and its +z face looks toward +x."""
    return solid.rotate((0, 0, 0), (0, 1, 0), 90).translate((x, 0, 0))


def crown():
    x = stem_reach
    body = knurled(crown_dia, CROWN_LONG, 30, 0.035 * crown_dia)
    rim = 0.1 * crown_dia
    body = body.cut(disc(crown_dia - 2.0 * rim, 0.4 * CROWN_LONG, -0.01)).union(disc(1.9 * stem_dia, 0.5 * CROWN_LONG, 0.02))
    return along_x(body.cut(disc(0.8 * stem_dia, 0.75 * CROWN_LONG, -1.0)), x)


def stem():
    square_from = TIP + 0.8 * stem_dia
    body = arbor([(0.5 * stem_dia, 0.8 * stem_dia), (0.45 * stem_dia, -square_from), (stem_dia, SLOT_X - SLOT / 2.0), (2.0 * SLOT_R, SLOT), (stem_dia, 1.2 * stem_dia + 2.0),
                  (0.8 * stem_dia - 0.2, stem_reach + 0.6 * CROWN_LONG - SLOT_X - SLOT / 2.0 - 1.2 * stem_dia - 2.0)], TIP)
    prism = cq.Workplane("XY").rect(SQUARE, SQUARE).extrude(0.4 - square_from).translate((0, 0, square_from))
    return along_x(body.union(prism))


def winding_pinion():
    body = flat(clock_pinion_outline(winding_teeth, module, crown_wheel_teeth), WIND_LONG)
    outer = min(SLIDE_R, 0.92 * pinion_root(winding_teeth, module, crown_wheel_teeth))
    teeth = face_saw(SLANTS, stem_dia / 2.0 + play / 2.0, outer, STEP * outer / SLIDE_R, 0.0, 0.0, 1, 0.4)
    # Drawn with the slanted teeth up, then turned over so that they look toward the sliding pinion.
    body = body.translate((0, 0, -WIND_LONG)).union(teeth)
    return along_x(drill(body, stem_dia + play).rotate((0, 0, 0), (1, 0, 0), 180))


def sliding_pinion():
    body = turned([(0.0, 0.0), (0.92 * SLIDE_R, 0.0), (SLIDE_R, 0.08 * SLIDE_R), (SLIDE_R, 2.5 * module), (WAIST, 2.5 * module), (WAIST, 2.5 * module + GROOVE), (SLIDE_R, 2.5 * module + GROOVE), (SLIDE_R, BODY), (0.0, BODY)])
    body = body.union(face_saw(SLANTS, 0.45 * SLIDE_R, SLIDE_R, STEP, BODY, 0.1 * module, 1, 0.4))
    inner = crown_teeth(sliding_teeth, 0.62 * SLIDE_R, SLIDE_R + 0.7 * module, END, module, 0.0, 0.4)
    collar = disc(2.0 * SLIDE_R + 1.4 * module, 1.2 * module, 0.0)
    body = body.union(collar).union(inner.rotate((0, 0, 0), (1, 0, 0), 180))
    side = SQUARE + play
    body = body.cut(cq.Workplane("XY").rect(side, side).extrude(4.0 * BODY).translate((0, 0, -2.0 * BODY)))
    return along_x(body, LEFT)


def blunt_outline(count):
    """A wheel that meets a pinion at a right angle: straight, slim teeth, as crown wheels have."""
    pitch, out = module * count / 2.0, []
    for k in range(count):
        for along, beyond in ((-0.6, -1.3), (-0.6, 0.0), (-0.2, 0.85), (0.2, 0.85), (0.6, 0.0), (0.6, -1.3)):
            out += turn([(pitch + beyond * module, along * module)], 360.0 * k / count)
    return out


CROWN_X = 1.2 * module - module * crown_wheel_teeth / 2.0           # the wheel's rim ends where the winding pinion begins
SETTING_X = LEFT - END - slide + 1.2 * module - module * setting_wheel_teeth / 2.0    # room for the teeth when they are in


def plate_wheel(count, x, z, first):
    body = drill(flat(blunt_outline(count), plate), 0.24 * module * count)
    return body.rotate((0, 0, 0), (0, 0, 1), first).translate((x, 0, z))


def crown_wheel():
    """Over the winding pinion, its axis toward the middle of the watch."""
    return plate_wheel(crown_wheel_teeth, CROWN_X, WIND_R - 0.1 * plate, 180.0 / crown_wheel_teeth if winding_teeth % 2 == 0 else 0.0)


def setting_wheel():
    """Under the inner end of the sliding pinion, out of its reach until the crown is pulled."""
    return plate_wheel(setting_wheel_teeth, SETTING_X, -SLIDE_R - 0.1 * module - plate / 2.0, 180.0 / setting_wheel_teeth)


# The levers, in the plane under the stem.
SWING = math.degrees(math.asin(pull / 2.0 / lever_arm)) * 2.0       # the setting lever's turn
LEVER_AT = (SLOT_X + pull / 2.0, -lever_arm * math.cos(math.radians(SWING / 2.0)))
LEAN = math.degrees(math.asin(slide / yoke_arm))                    # the yoke's turn
YOKE_AT = (YOKE_X, -yoke_arm)
NOSE = 0.32 * lever_width


def rolled(point, centre, degrees):
    x, y = turn([(point[0] - centre[0], point[1] - centre[1])], degrees)[0]
    return (x + centre[0], y + centre[1])


def off_line(point, start, end):
    """Distance from a point to a line, positive on its right as one looks from start to end."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    return ((point[0] - start[0]) * dy - (point[1] - start[1]) * dx) / math.hypot(dx, dy)


def nose_place():
    """The nose, with the crown in, so that with the crown out it holds the yoke at its full slide.

    It works as high as it can: the first depth that leaves it clear of the yoke with the crown in."""
    out_top, spot = rolled((YOKE_X, 0.0), YOKE_AT, LEAN), None
    for i in range(40):
        y = LEVER_AT[1] - (0.5 + 0.05 * i) * lever_arm
        low, high = YOKE_X - 2.0 * lever_width, LEVER_AT[0]
        for _ in range(40):
            x = (low + high) / 2.0
            if off_line(rolled((x, y), LEVER_AT, -SWING), YOKE_AT, out_top) < NOSE + lever_width / 2.0:
                low = x
            else:
                high = x
        spot = (x, y)
        if x - YOKE_X >= NOSE + lever_width / 2.0 + 0.5 * play or y < YOKE_AT[1] + 1.6 * lever_width:
            break
    return spot


NOSE_AT = nose_place()
CLICK = (LEVER_AT[0] + 0.75 * lever_arm, LEVER_AT[1] - 0.25 * lever_arm)    # the setting lever's second pin
PEG = 0.42 * lever_width


def setting_lever():
    pin = (SLOT_X, 0.0)
    corner = (LEVER_AT[0], NOSE_AT[1])
    body = capsule(LEVER_AT, pin, lever_width, plate, FLOOR).union(capsule(LEVER_AT, corner, lever_width, plate, FLOOR))
    body = body.union(capsule(corner, NOSE_AT, 2.0 * NOSE, plate, FLOOR)).union(capsule(LEVER_AT, CLICK, 0.8 * lever_width, plate, FLOOR))
    body = body.union(disc(1.2 * lever_width + 0.6, plate, FLOOR, *LEVER_AT))
    body = body.union(disc(SLOT - 2.0 * play, -SLOT_R - play - FLOOR, FLOOR, *pin))
    body = body.union(disc(PEG, plate + 0.6 * plate, FLOOR - 0.6 * plate, *CLICK))
    return drill(body, screw_dia, *LEVER_AT)


def yoke():
    top = (YOKE_X, 0.0)
    body = capsule(YOKE_AT, top, lever_width, plate, FLOOR).union(disc(1.3 * lever_width + 0.6, plate, FLOOR, *YOKE_AT))
    finger = cq.Workplane("XY").box(GROOVE - 2.0 * play, 0.9 * lever_width, -WAIST - play - FLOOR, centered=(True, True, False)).translate((top[0], top[1], FLOOR))
    return drill(body.union(finger), screw_dia, *YOKE_AT)


def lever_spring():
    """A strip whose end has two notches where the setting lever's pin rests."""
    low = FLOOR - 0.6 * plate - 0.01
    first, second = CLICK, rolled(CLICK, LEVER_AT, -SWING)
    screw_ = (first[0] - 0.2 * lever_arm, first[1] - 1.9 * lever_arm)
    ux, uy = first[0] - LEVER_AT[0], first[1] - LEVER_AT[1]
    far = math.hypot(ux, uy)
    ux, uy = ux / far, uy / far
    pad = (0.5 * lever_width + 0.5 * PEG)
    head = [(p[0] + pad * ux, p[1] + pad * uy) for p in (rolled(CLICK, LEVER_AT, 6.0), first, second)]
    body = capsule(head[0], head[1], lever_width, 0.6 * plate, low).union(capsule(head[1], head[2], lever_width, 0.6 * plate, low))
    side = (max(head[0][0], first[0]) + 0.7 * lever_width, first[1] - 0.8 * lever_arm)
    body = body.union(capsule(head[2], side, 0.3 * lever_width, 0.6 * plate, low)).union(capsule(side, screw_, 0.3 * lever_width, 0.6 * plate, low))
    body = body.union(disc(1.3 * lever_width, 0.6 * plate, low, *screw_))
    for p in (first, second):
        body = body.cut(disc(PEG + 2.0 * play, plate, low - 0.2 * plate, *p))
    return drill(body, screw_dia, *screw_)


STOP_AT = (YOKE_X - lever_width - 0.35 * yoke_arm, -0.72 * yoke_arm)


def stop_nose():
    """Where the stop lever leans on the yoke with the crown in."""
    y = -0.42 * yoke_arm
    return (YOKE_X - lever_width / 2.0 - NOSE - 0.02, y)


def hack_lever():
    nose = stop_nose()
    tip = (STOP_AT[0] - 0.8 * yoke_arm, STOP_AT[1] + 0.25 * yoke_arm)
    body = capsule(STOP_AT, nose, 2.0 * NOSE, plate, FLOOR).union(capsule(STOP_AT, tip, 0.3 * lever_width, plate, FLOOR))
    body = body.union(disc(1.3 * lever_width, plate, FLOOR, *STOP_AT)).union(disc(0.6 * lever_width, plate, FLOOR, *tip))
    return drill(body, screw_dia, *STOP_AT)
'''
UNDER = ["setting_lever", "yoke", "lever_spring", "hack_lever"]
