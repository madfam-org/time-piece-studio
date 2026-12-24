NAME = ("Word Clock", "Reloj de palabras")
DESC = ("A clock with no hands and no figures: it lights the words that say the time, five minutes at a time. A thin face with nine rows of letters lets the light through, a grid of cells keeps each light behind its own letter, and a plate holds the lights. In Spanish or in English.",
        "Un reloj sin manecillas ni números: enciende las palabras que dicen la hora, de cinco en cinco minutos. Una cara delgada con nueve renglones de letras deja pasar la luz, una rejilla de celdas mantiene cada luz detrás de su letra, y una placa sostiene las luces. En español o en inglés.")
BENEFIT = ("It lets a child, or anyone who finds dials hard, read the time as a sentence.",
           "Le permite a un niño, o a quien le cuesta leer la carátula, leer la hora como una frase.")
TAGS = ["word-clock", "letters", "led", "light-grid", "display", "clock"]
MODES = """
letter_face | Face | Cara | #2e3742 | The letters are cut from behind and leave a skin that light passes through | Las letras se cortan por detrás y dejan una capa que la luz atraviesa
light_grid | Light grid | Rejilla de luz | #dfe4ea | One cell for each letter | Una celda para cada letra
lamp_plate | Lamp plate | Placa de luces | #6f8f76 | One hole for each light | Un orificio para cada luz
wall_frame | Frame | Marco | #a86a4a | Holds the three together and hangs on a nail | Sujeta las tres y cuelga de un clavo
"""
PARAMS = """
#letters | Letters | Letras
cell | 14 | 8..30/0.5 | Cell | Celda | From one letter to the next | De una letra a la siguiente
language | 0# | 0..1/1 | Language | Idioma | 0 Spanish, 1 English | 0 español, 1 inglés
margin | 8 | 3..40/1 | Margin | Margen | Round the letters | Alrededor de las letras
#layers | Layers | Capas
face_thick | 2 | 1.2..5/0.1 | Face | Cara | Thickness | Espesor
skin | 0.6 | 0.2..1.2/0.1 | Skin | Capa delgada | What is left over each letter | Lo que queda sobre cada letra
grid_depth | 14 | 6..40/0.5 | Grid | Rejilla | Its depth, to spread the light | Su fondo, para repartir la luz
wall | 1.2 | 0.8..3/0.1 | Walls | Paredes | Of the grid | De la rejilla
plate_thick | 2.4 | 1.2..6/0.1 | Lamp plate | Placa de luces | Thickness | Espesor
#fit | Fit | Ajuste
lamp_dia | 5.1 | 1.8..12/0.1 | Lamps | Luces | Diameter of their holes | Diámetro de sus orificios
rim | 5 | 3..20/0.5 | Frame | Marco | Its width | Su ancho
play | 0.3 | 0.1..0.8/0.05 | Play | Juego | Between the frame and what it holds | Entre el marco y lo que sujeta
"""
RULES = """
face_thick >= skin + 0.6 ;; The skin is as thick as the face ;; La capa delgada es tan gruesa como la cara
cell >= lamp_dia + 2 * wall + 1 ;; The lamps do not fit in the cells ;; Las luces no caben en las celdas
margin >= 2 * wall ;; The margin is too small for the walls ;; El margen es muy chico para las paredes
"""
PRESETS = """
english | letter_face | In English | En inglés | language=1
wall_size | wall_frame | Wall size | Tamaño de pared | cell=22, margin=14, face_thick=3, skin=0.8, grid_depth=20, wall=1.6, plate_thick=3, rim=8
"""
IFACES = """
lamps | Lamps | Luces | grid | cell, lamp_dia | quartz-module
stack | Layers | Capas | pocket | cell, margin, play
nail | Nail | Clavo | socket | rim
"""
PARTS = "clock_wheels clock_marks"
FRAME = ("millimetres, +z toward the reader, x to the right and y up, centred on the face. The parts lie one behind the other as they work: the front of the face is the highest.",
         "milímetros, +z hacia quien lee, x a la derecha e y hacia arriba, centrado en la cara. Las piezas están una detrás de otra como trabajan: el frente de la cara es lo más alto.")
FIT = ("""
Print the face dark and front down, so that its skin is one or two layers thick. Lay face, grid and lamp plate in the frame from behind.

**How it says the time.** The words follow the order of the sentence. In Spanish: *ES LA* or *SON LAS*, the hour, *Y* or *MENOS*, and the minutes. In English: *IT IS*, the minutes, *PAST* or *TO*, and the hour. After the half hour it counts back from the hour to come.

**What it needs.** One small light for each letter and any controller that keeps time. A `quartz-module` shows what keeps the time.

**The letters.** Counters, as in O or A, stay in place because the skin holds them. The arrangement of the words is this project's own.
""", """
Imprime la cara en color oscuro y con el frente hacia abajo, para que la capa delgada sea de una o dos pasadas. Pon la cara, la rejilla y la placa de luces en el marco por detrás.

**Cómo dice la hora.** Las palabras siguen el orden de la frase. En español: *ES LA* o *SON LAS*, la hora, *Y* o *MENOS*, y los minutos. En inglés: *IT IS*, los minutos, *PAST* o *TO*, y la hora. Después de la media cuenta hacia atrás desde la hora que viene.

**Qué necesita.** Una luz pequeña por letra y cualquier controlador que lleve la hora. Un `quartz-module` muestra qué la lleva.

**Las letras.** Los centros, como en la O o la A, se quedan en su lugar porque la capa delgada los sostiene. El acomodo de las palabras es propio de este proyecto.
""")
CODE = '''
SPANISH = ("ESONDLASKUNAR", "DOSTRESCUATRO", "CINCOSEISOCHO", "SIETEFNUEVELM", "DIEZONCEPDOCE", "YBMENOSVEINTE", "GVEINTICINCOH", "CINCORDIEZNLV", "CUARTOJMEDIAS")
ENGLISH = ("ITRISHALFXTEN", "QUARTERTWENTY", "FIVEMINUTESKB", "PASTLTOONETWO", "THREEFOURFIVE", "SIXSEVENEIGHT", "NINETENELEVEN", "TWELVEROCLOCK", "NOONZMIDNIGHT")
ROWS = ENGLISH if language else SPANISH
ACROSS, DOWN = 13, 9
WIDE, HIGH = ACROSS * cell + 2.0 * margin, DOWN * cell + 2.0 * margin
BACK = -grid_depth                            # the grid lies behind z = 0, the face in front of it


def middles():
    """The middle of every cell, row by row from the top left."""
    return [((k - (ACROSS - 1) / 2.0) * cell, ((DOWN - 1) / 2.0 - r) * cell) for r in range(DOWN) for k in range(ACROSS)]


def block(wide, high, deep, z):
    return cq.Workplane("XY").box(wide, high, deep, centered=(True, True, False)).translate((0, 0, z))


def letter_face():
    tools = None
    for (x, y), letter in zip(middles(), "".join(ROWS)):
        shape = cq.Workplane("XY").text(letter, 0.85 * cell, face_thick - skin + 1.0, font=DIAL_FONT, kind="bold", combine=False).translate((x, y, -1.0))
        tools = shape if tools is None else tools.add(shape)
    return block(WIDE, HIGH, face_thick, 0.0).cut(tools)


def light_grid():
    holes = cq.Workplane("XY").pushPoints(middles()).rect(cell - wall, cell - wall).extrude(grid_depth + 2.0).translate((0, 0, BACK - 1.0))
    return block(WIDE, HIGH, grid_depth, BACK).cut(holes)


def lamp_plate():
    holes = cq.Workplane("XY").pushPoints(middles()).circle(lamp_dia / 2.0).extrude(plate_thick + 2.0).translate((0, 0, BACK - plate_thick - 1.0))
    return block(WIDE, HIGH, plate_thick, BACK - plate_thick).cut(holes)


def wall_frame():
    """Open behind; a lip in front keeps the face in."""
    low, high = BACK - plate_thick - 2.0, face_thick + play + 1.6
    lip = min(0.5 * margin, 3.0)
    body = block(WIDE + 2.0 * (play + rim), HIGH + 2.0 * (play + rim), high - low, low)
    body = body.cut(block(WIDE + 2.0 * play, HIGH + 2.0 * play, face_thick + play - low + 1.0, low - 1.0)).cut(block(WIDE - 2.0 * lip, HIGH - 2.0 * lip, high - low + 2.0, low - 1.0))
    nail = cq.Workplane("XY").box(0.4 * WIDE, 0.55 * rim + 1.0, 3.0, centered=(True, False, False)).translate((0, HIGH / 2.0 + play - 1.0, low + 2.0))
    return body.cut(nail)
'''
