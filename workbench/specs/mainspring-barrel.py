NAME = ("Mainspring and Barrel", "Muelle real y barrilete")
DESC = ("Where a watch keeps its strength: a long steel ribbon coiled inside a drum whose edge is the first wheel of the train. Winding turns the arbor and draws the ribbon tight round it; running down, the ribbon opens against the wall and turns the drum. The ribbon is drawn both ways, wound and run down, with the same length in each, so the turns a barrel gives can be counted.",
        "Donde un reloj guarda su fuerza: una cinta larga de acero enrollada dentro de un tambor cuyo borde es la primera rueda del rodaje. Al dar cuerda gira el árbol y la cinta se aprieta a su alrededor; al soltarse, la cinta se abre contra la pared y hace girar el tambor. La cinta está dibujada de las dos formas, con cuerda y sin ella, con el mismo largo, para que se puedan contar las vueltas que da un barrilete.")
BENEFIT = ("A spring that can be seen wound and unwound explains why a watch runs for a day and a half and why it was always wound at the same hour.",
           "Un resorte que se ve con cuerda y sin ella explica por qué un reloj camina día y medio y por qué se le daba cuerda siempre a la misma hora.")
TAGS = ["mainspring", "barrel", "going-barrel", "winding-arbor", "watch", "clock"]
MODES = """
barrel | Barrel | Barrilete | #c9a24a | The drum, toothed at its edge, with the hook that holds the spring's outer end | El tambor dentado en su borde, con el gancho que sujeta el extremo exterior del muelle
cover | Cover | Tapa | #d8b866 | The lid that snaps into the drum | La tapa que entra a presión en el tambor
core | Arbor | Árbol | #8fa7c4 | The core with its hook, two journals and the winding square | El núcleo con su gancho, dos muñones y el cuadrado de cuerda
spring_wound | Spring, wound | Muelle con cuerda | #5f7698 | The ribbon drawn tight round the arbor | La cinta apretada alrededor del árbol
spring_down | Spring, run down | Muelle sin cuerda | #6f86a8 | The same ribbon, open against the wall | La misma cinta, abierta contra la pared
"""
PARAMS = """
#barrel | Barrel | Barrilete
barrel_teeth | 72# | 48..120/1 | Teeth | Dientes | Round the edge of the drum | Alrededor del tambor
module | 1.2 | 0.6..3/0.1 | Module | Módulo | Size of a tooth | Tamaño del diente
leaves | 12# | 6..16/1 | Leaves of the next pinion | Hojas del piñón siguiente | The teeth are cut for it | Los dientes se cortan para él
face | 3 | 1.5..10/0.5 | Tooth width | Ancho de los dientes | Along the arbor | A lo largo del árbol
height | 14 | 6..40/0.5 | Height | Altura | Of the closed drum | Del tambor cerrado
wall | 2 | 1..6/0.1 | Wall and floor | Pared y fondo | Of the drum, and thickness of the cover | Del tambor, y espesor de la tapa
#spring | Spring | Muelle
ribbon | 0.8 | 0.4..2.5/0.1 | Ribbon thickness | Espesor de la cinta | Of the spring | Del muelle
air | 0.4 | 0.2..1.2/0.1 | Air between turns | Aire entre vueltas | So that the drawn turns do not touch | Para que las vueltas dibujadas no se toquen
#arbor | Arbor | Árbol
core_dia | 14 | 6..40/0.5 | Core | Núcleo | The ribbon winds on it: at least a third of the drum in most watches | La cinta se enrolla en él: al menos un tercio del tambor en casi todos los relojes
journal_dia | 7 | 3..20/0.5 | Journals | Muñones | Where the drum turns on the arbor | Donde el tambor gira sobre el árbol
journal_low | 3 | 1..80/0.5 | Below the drum | Bajo el tambor | How far the lower journal stands out | Cuánto sale el muñón de abajo
journal_high | 3 | 1..80/0.5 | Above the drum | Sobre el tambor | How far the upper journal stands out, before the square | Cuánto sale el muñón de arriba, antes del cuadrado
square | 4.5 | 2..14/0.1 | Winding square | Cuadrado de cuerda | Across its flats | Entre caras
"""
RULES = """
module * (barrel_teeth / 2 - 2.2) - wall - core_dia / 2 >= 12 * (ribbon + air) ;; There is no room for the ribbon: use a larger drum, a thinner core or a thinner ribbon ;; No hay lugar para la cinta: usa un tambor mayor, un núcleo menor o una cinta más delgada
module * (barrel_teeth / 2 - 2.2) - wall - core_dia / 2 <= 45 * (ribbon + air) ;; Too many turns to draw: use a thicker ribbon or a smaller drum ;; Demasiadas vueltas para dibujar: usa una cinta más gruesa o un tambor menor
journal_dia + 3 <= core_dia ;; The core needs a shoulder on each side of the drum ;; El núcleo necesita un hombro a cada lado del tambor
1.42 * square <= journal_dia ;; The square is larger than its journal ;; El cuadrado es mayor que su muñón
height >= 2 * wall + face + 1.5 ;; The drum is too low for its teeth and its spring ;; El tambor es muy bajo para sus dientes y su muelle
"""
PRESETS = """
clock-barrel | barrel | Clock barrel | Barrilete de reloj de mesa | barrel_teeth=84, module=1.5, height=30, wall=2.5, face=5, core_dia=18, journal_dia=10, square=6, ribbon=1.2, journal_low=4, journal_high=4
long-run | spring_down | Long thin ribbon | Cinta larga y delgada | ribbon=0.5, air=0.3, barrel_teeth=78
"""
IFACES = """
barrel_teeth | Barrel teeth | Dientes del barrilete | spline | module, barrel_teeth, leaves
winding_square | Winding square | Cuadrado de cuerda | boss | square
journals | Journals | Muñones | boss | journal_dia
"""
PARTS = "clock_teeth clock_wheels clock_springs"
FRAME = ("millimetres, every part on the arbor's axis and at the height it works at: z = 0 is the outside of the drum's floor, and the cover closes it at `height`. A tooth and both ends of the spring lie on +x.",
         "milímetros, todas las piezas en el eje del árbol y a la altura a la que trabajan: z = 0 es el exterior del fondo del tambor, y la tapa lo cierra en `height`. Sobre +x quedan un diente y los dos extremos del muelle.")
FIT = ("""
All five parts share one frame, so they go together as they come. The arbor stands in the floor; each end of the ribbon has an eye, the inner one for the core's hook and the outer one for the hook in the drum's wall; the cover closes the drum and carries the other journal.

Wound and run down, the ribbon takes up the same area, half the room between core and wall. That is an old rule, and it is the one that gives the most turns. `family.py` works out how many turns that makes round the core and how many against the wall: the difference is what the barrel can give.

The drum turns with the train while the arbor stands still, held by its ratchet. Winding turns the arbor clockwise, seen from its square, and leaves the drum alone, so the watch goes on while it is wound. The drum follows in the same direction.
""", """
Las cinco piezas comparten un solo marco, así que van juntas tal como salen. El árbol se apoya en el fondo; cada extremo de la cinta tiene un ojo, el interior para el gancho del núcleo y el exterior para el de la pared del tambor; la tapa cierra el tambor y lleva el otro muñón.

Con cuerda y sin ella, la cinta ocupa la misma área, la mitad del espacio entre el núcleo y la pared. Es una regla antigua, y es la que da más vueltas. `family.py` calcula cuántas vueltas caben alrededor del núcleo y cuántas contra la pared: la diferencia es lo que puede dar el barrilete.

El tambor gira con el rodaje mientras el árbol está quieto, detenido por su trinquete. Al dar cuerda gira el árbol, en el sentido del reloj visto desde el cuadrado, y el tambor no, y por eso el reloj sigue andando mientras se le da cuerda. El tambor lo sigue en el mismo sentido.
""")
CODE = '''
DRUM = module * (barrel_teeth / 2.0 - 2.2)    # outside of the drum, radius
ROOM = DRUM - wall                            # inside of its wall
CORE = core_dia / 2.0
STEP = ribbon + air
MIDDLE = math.sqrt((ROOM ** 2 + CORE ** 2) / 2.0)    # the ribbon fills half the room
INSIDE = height - 2.0 * wall                  # between floor and cover
NEAR = CORE + 0.35 + ribbon / 2.0             # the ribbon's two ends
FAR = ROOM - 0.25 - ribbon / 2.0
PEG, TALL = 1.6, 0.4 * INSIDE                 # width and height of the hooks
EYE = 0.4                                     # the hooks begin this far from the ribbon's ends


def hook_at(inner, outer, first):
    """A peg through the ribbon's eye. A wound ribbon pulls on its two ends, so each hook stands inside the ribbon, not behind it."""
    return cq.Workplane("XY").box(outer - inner, PEG, TALL, centered=(False, False, True)).translate((inner, first, height / 2.0))


def even(count):
    return max(2, 2 * int(round(count / 2.0)))


WOUND = even(2.0 * (MIDDLE - CORE) / STEP)    # half turns round the core, wound
DOWN = even(2.0 * (ROOM - MIDDLE) / STEP)     # half turns against the wall, run down


def ribbon_of(distances):
    """The spiral, a little ribbon beyond each hook, and the two eyes."""
    high, half = INSIDE - 0.8, ribbon / 2.0
    more = math.degrees(2.2 / NEAR), math.degrees(2.2 / FAR)
    body = coil(distances, ribbon, high, wall + 0.4)
    body = body.union(sector(NEAR - half, NEAR + half, -more[0], 0.01, high, wall + 0.4)).union(sector(FAR - half, FAR + half, -0.01, more[1], high, wall + 0.4))
    for x, y in ((NEAR, EYE - 0.2), (FAR, -EYE - PEG - 0.2)):
        body = body.cut(cq.Workplane("XY").box(2.0 * ribbon + 1.0, PEG + 0.4, TALL + 0.4, centered=(True, False, True)).translate((x, y, height / 2.0)))
    return body


def spring_wound():
    turns = [NEAR + STEP / 2.0 * i for i in range(WOUND + 1)]
    return ribbon_of(turns + [(turns[-1] + FAR) / 2.0, FAR])


def spring_down():
    turns = [FAR - STEP / 2.0 * i for i in range(DOWN + 1)][::-1]
    return ribbon_of([NEAR, (NEAR + turns[0]) / 2.0] + turns)


def barrel():
    body = flat(clock_wheel_outline(barrel_teeth, module, leaves), face).union(disc(2.0 * DRUM, height - face / 2.0, face / 2.0))
    body = body.cut(disc(2.0 * ROOM, height, wall)).cut(disc(2.0 * ROOM + wall, height, height - wall))
    return drill(body.union(hook_at(FAR - 0.4 * ribbon, ROOM + 0.5 * wall, -EYE - PEG)), journal_dia + 0.3)


def cover():
    body = disc(2.0 * ROOM + wall - 0.1, wall, height - wall)
    notch = cq.Workplane("XY").box(wall, 0.35 * ROOM, 3.0 * wall).translate((-ROOM - 0.25 * wall, 0, height))
    return drill(body.cut(notch), journal_dia + 0.3)


def core():
    body = arbor([(journal_dia, wall + journal_low + 0.2), (core_dia, INSIDE - 0.4), (journal_dia, wall + journal_high + 0.2)], -journal_low)
    body = body.union(hook_at(0.25 * journal_dia, NEAR + 0.4 * ribbon, EYE).intersect(disc(2.0 * (NEAR + 0.4 * ribbon), height)))
    return body.union(cq.Workplane("XY").rect(square, square).extrude(2.0 * square + 0.5).translate((0, 0, height + journal_high - 0.5)))
'''
NOTIME = False
