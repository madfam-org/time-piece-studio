NAME = ("Mystery Dial", "Carátula misteriosa")
DESC = ("Hands that seem to float in the air. Each hand is fixed to a sheet of glass, and the glass turns with it. The glass sits in a toothed ring, the ring turns inside a frame, and a pinion hidden in the frame's foot drives it. Two frames, one behind the other, carry an hour and a minute hand.",
        "Manecillas que parecen flotar en el aire. Cada manecilla está fija a una hoja de vidrio, y el vidrio gira con ella. El vidrio va dentro de un aro dentado, el aro gira dentro de un marco y un piñón escondido en el pie del marco lo mueve. Dos marcos, uno tras otro, llevan la manecilla de las horas y la de los minutos.")
BENEFIT = ("A trick a century and a half old that a class can take apart: it teaches how to look for the part that is not seen.",
           "Un truco de hace siglo y medio que un grupo de alumnos puede desarmar: enseña a buscar la pieza que no se ve.")
TAGS = ["mystery-clock", "glass-dial", "ring-gear", "display", "clock"]
MODES = """
mystery_rim | Toothed ring | Aro dentado | #c9a24a | Teeth outside, a seat for the glass inside | Dientes por fuera, un asiento para el vidrio por dentro
mystery_glass | Glass | Vidrio | #cfe3ee | A clear disc with a stud for one hand | Un disco transparente con un perno para una manecilla
mystery_pinion | Hidden pinion | Piñón escondido | #b98f3e | In the foot of the frame | En el pie del marco
mystery_frame | Frame | Marco | #8a6a3a | The ring turns in it; its foot hides the pinion | El aro gira dentro; su pie esconde el piñón
mystery_cover | Cover | Tapa | #a5834d | Closes the frame in front | Cierra el marco por enfrente
"""
PARAMS = """
#ring | Toothed ring | Aro dentado
teeth | 120# | 40..240/1 | Teeth | Dientes | Of the ring | Del aro
module | 1 | 0.4..3/0.05 | Module | Módulo | Size of the teeth | Tamaño de los dientes
pinion_teeth | 12# | 8..24/1 | Pinion | Piñón | Teeth | Dientes
ring_wide | 5 | 2..20/0.5 | Ring width | Ancho del aro | From the root of the teeth inward | De la raíz de los dientes hacia adentro
thickness | 3 | 1.5..8/0.1 | Thickness | Espesor | Of ring and pinion | Del aro y el piñón
#glass | Glass | Vidrio
glass_thick | 1.5 | 0.8..4/0.1 | Glass | Vidrio | Thickness of the clear disc | Espesor del disco transparente
stud_dia | 4 | 1.5..12/0.5 | Hand stud | Perno de la manecilla | On which the hand is pressed | Donde se mete la manecilla
stud_height | 4 | 1..12/0.5 | Stud height | Altura del perno | Over the ring | Sobre el aro
#frame | Frame | Marco
wall | 2.5 | 1.5..8/0.1 | Walls | Paredes | Of frame and cover | Del marco y la tapa
play | 0.4 | 0.15..1/0.05 | Play | Juego | Round the ring | Alrededor del aro
bore | 4 | 1.5..12/0.5 | Pinion arbor | Eje del piñón | Through the foot | A través del pie
screw_dia | 2.5 | 1.5..6/0.5 | Screws | Tornillos | Of the cover | De la tapa
"""
RULES = """
glass_thick <= thickness - 0.8 ;; The glass is too thick for this ring ;; El vidrio es muy grueso para este aro
module * (pinion_teeth - 3) >= bore + 2 ;; The pinion is too small for its arbor ;; El piñón es muy chico para su eje
module * teeth >= 4 * ring_wide + 6 * stud_dia ;; The ring leaves no window ;; El aro no deja ventana
module * teeth >= 3 * module * pinion_teeth + 10 ;; The foot would be as large as the dial ;; El pie sería tan grande como la carátula
ring_wide >= 1.6 * play + 1.4 ;; The ring is too narrow to run in its frame ;; El aro es muy angosto para girar en su marco
module * pinion_teeth + 2 * wall >= 2.6 * screw_dia ;; The screws are too large for the foot ;; Los tornillos son muy grandes para el pie
"""
PRESETS = """
hours | mystery_frame | For a mantel clock | Para una repisa | teeth=160, module=1.2, pinion_teeth=16, thickness=4, glass_thick=2, ring_wide=7, wall=3.5, bore=5, screw_dia=3
"""
IFACES = """
hand_stud | Hand stud | Perno de la manecilla | boss | stud_dia, stud_height | watch-hands
pinion_arbor | Pinion arbor | Eje del piñón | socket | bore | clock-gears
ring_mesh | Ring and pinion | Aro y piñón | spline | teeth, module, pinion_teeth
cover_screws | Cover screws | Tornillos de la tapa | bolt_pattern | screw_dia
"""
PARTS = "clock_teeth clock_wheels"
FRAME = ("millimetres, +z toward the viewer, the dial's middle at the origin and the foot toward -y, every part where it works. The ring lies on z = 0; the frame's back wall is below it and the cover in front of it.",
         "milímetros, +z hacia quien mira, el centro de la carátula en el origen y el pie hacia -y, cada pieza donde trabaja. El aro descansa en z = 0; la pared de atrás del marco queda debajo y la tapa enfrente.")
FIT = ("""
The five parts share one frame, so they go together as they come: the glass into the ring, the ring and the pinion into the frame, the cover over them.

**Two hands need two of everything**, one set behind the other with their arbors in line. The minute ring needs one turn an hour and the hour ring one in twelve, so the two pinions turn at different speeds: motion work inside the clock's base gives them that.

**The glass** may be cut from clear sheet instead of printed. Glue it into its seat, and press or glue the stud in its middle. Clean both faces before closing: every speck shows.

**It runs in its own frame.** The ring's teeth do not touch the wall: they clear it by the play. The narrow lips at the back and in front keep the ring from leaning, and they are all that covers its edge.

The hands family gives the hand. Choose one with a bore that fits the stud.
""", """
Las cinco piezas comparten un marco, así que van juntas tal como salen: el vidrio en el aro, el aro y el piñón en el marco, la tapa encima.

**Dos manecillas necesitan dos de todo**, un juego detrás del otro con sus ejes en línea. El aro de los minutos da una vuelta por hora y el de las horas una en doce, así que los dos piñones giran a distinta velocidad: la minutería, dentro de la base del reloj, se las da.

**El vidrio** se puede cortar de lámina transparente en vez de imprimirlo. Pégalo en su asiento y mete o pega el perno en su centro. Limpia las dos caras antes de cerrar: se nota cada mota.

**Gira en su propio marco.** Los dientes del aro no tocan la pared: la libran por el juego. Los labios angostos de atrás y de enfrente evitan que el aro se ladee, y son lo único que cubre su orilla.

La manecilla sale de la familia de manecillas. Elige una con orificio que ajuste en el perno.
""")
CODE = '''
TIP = module * teeth / 2.0 + wheel_addendum(teeth, module, pinion_teeth)
ROOT = module * teeth / 2.0 - 1.95 * module
INNER = ROOT - ring_wide                               # radius of the window in the ring
SEAT = INNER + min(1.5, 0.4 * ring_wide)               # radius of the glass's seat
ROOM = TIP + play                                      # the frame round the ring
LIP = ROOT - 0.35 * ring_wide                          # what the frame covers of the ring, front and back
AWAY = module * (teeth + pinion_teeth) / 2.0           # down to the pinion's axis
SMALL = module * pinion_teeth / 2.0 + 1.2 * module + play     # room for the pinion
DEEP = thickness + 2.0 * play                          # from the frame's back wall to the cover
FOOT = SMALL + wall


def screws():
    spots = [(ROOM + wall + 0.9 * screw_dia, a) for a in (0.0, 90.0, 180.0)]
    out = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for r, a in spots]
    side = FOOT + 0.9 * screw_dia
    return out + [(-side, -AWAY), (side, -AWAY)]


def shell(height, z):
    """The frame's outline: the ring's circle, the foot, an ear for every screw."""
    body = disc(2.0 * (ROOM + wall), height, z).union(capsule((0, 0), (0, -AWAY), 2.0 * FOOT, height, z))
    for x, y in screws():
        far = math.hypot(x, y)
        inner = (0.0, -AWAY) if y < -0.1 * ROOM else (x * (1.0 - 3.0 * screw_dia / far), y * (1.0 - 3.0 * screw_dia / far))
        body = body.union(capsule(inner, (x, y), 2.6 * screw_dia, height, z))
    return body


def mystery_rim():
    body = flat(turn(clock_wheel_outline(teeth, module, pinion_teeth), -90.0 + 180.0 / teeth), thickness).cut(disc(2.0 * INNER, thickness + 2.0, -1.0))
    return body.cut(disc(2.0 * SEAT, glass_thick + 1.0, thickness - glass_thick))


def mystery_glass():
    body = disc(2.0 * SEAT - 0.3, glass_thick, thickness - glass_thick)
    return body.union(disc(stud_dia, stud_height + 0.2, thickness - 0.2))


def mystery_pinion():
    """A leaf points at the ring."""
    body = flat(turn(clock_pinion_outline(pinion_teeth, module, teeth), 90.0), thickness)
    return drill(body, bore).translate((0, -AWAY, 0))


def mystery_frame():
    body = shell(DEEP + wall, -play - wall)
    body = body.cut(disc(2.0 * ROOM, DEEP + 1.0, -play)).cut(disc(2.0 * SMALL, DEEP + 1.0, -play, 0.0, -AWAY))
    body = body.cut(disc(2.0 * LIP, wall + 2.0, -play - wall - 1.0))
    for spot in screws():
        body = drill(body, 0.85 * screw_dia, *spot)
    return drill(body, bore + play, 0.0, -AWAY)


def mystery_cover():
    z = thickness + play + 0.05
    body = shell(wall, z).cut(disc(2.0 * LIP, wall + 2.0, z - 1.0))
    for spot in screws():
        body = drill(body, screw_dia, *spot)
    return drill(body, bore + play, 0.0, -AWAY)
'''
NOTIME = False
