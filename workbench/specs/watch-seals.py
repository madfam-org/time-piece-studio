NAME = ("Crown, buttons and valve", "Corona, pulsadores y válvula")
DESC = ("Everything that passes through the wall of a watch case without letting water in: a crown that screws down on its tube, a button that springs back, and the one-way valve that lets helium out after a dive in a pressure chamber. Each with its gaskets, springs and clips.",
        "Todo lo que atraviesa la pared de una caja de reloj sin dejar entrar el agua: una corona que se enrosca en su tubo, un pulsador que regresa solo y la válvula de un solo sentido que deja salir el helio después de un buceo en cámara de presión. Cada uno con sus juntas, resortes y seguros.")
BENEFIT = ("Lets anyone see why a dive watch has a valve, and why it opens one way only.",
           "Permite ver por qué un reloj de buceo tiene una válvula, y por qué se abre en un solo sentido.")
TAGS = ["crown", "screw-down", "pusher", "helium-valve", "gasket", "water-resistance", "dive-watch", "watch"]
MODES = """
case_tube | Crown tube | Tubo de la corona | #c9ccd1 | Pressed into the case, threaded outside | Va a presión en la caja, con rosca por fuera
screw_crown | Screw crown | Corona roscada | #d1a24a | Turned down, it shuts the tube | Al enroscarse cierra el tubo
crown_seal | Crown gasket | Junta de la corona | #c0504d | Between the crown and the end of its tube | Entre la corona y el extremo de su tubo
stem_ring | Stem ring | Aro de la tija | #b5443f | Seals the stem even with the crown pulled out | Sella la tija aun con la corona afuera
push_button | Button | Pulsador | #a7b0ba | Its cap hides the spring | Su tapa esconde el resorte
button_ring | Button ring | Aro del pulsador | #9c3f3c | Slides in the hole with the button | Se desliza en el orificio con el pulsador
button_spring | Button spring | Resorte del pulsador | #7f8c9a | Pushes it out again | Lo regresa hacia afuera
snap_clip | Button clip | Seguro del pulsador | #5b6672 | Keeps it from coming out | Impide que se salga
valve_sleeve | Valve sleeve | Casquillo de la válvula | #b4bac2 | Pressed into the case | Va a presión en la caja
valve_plunger | Valve plunger | Émbolo de la válvula | #e0bd6b | Water pushes it shut, gas from inside pushes it open | El agua lo cierra, el gas de adentro lo abre
valve_seal | Valve gasket | Junta de la válvula | #c96a5a | Under the plunger's head | Bajo la cabeza del émbolo
valve_spring | Valve spring | Resorte de la válvula | #6f7b88 | Sets the pressure at which it opens | Fija la presión a la que se abre
valve_clip | Valve clip | Seguro de la válvula | #4a5563 | Holds the spring on the plunger | Detiene el resorte en el émbolo
"""
PARAMS = """
#case | In the case | En la caja
wall | 16 | 8..70/0.5 | Wall | Pared | Of the case, from the flat to the inside | De la caja, del plano al interior
#crown | Crown | Corona
stem_dia | 7 | 2..16/0.5 | Stem | Tija | Its diameter | Su diámetro
tube_dia | 14 | 5..36/0.5 | Tube | Tubo | Hole in the case | Orificio en la caja
crown_dia | 32 | 12..80/1 | Crown | Corona | Diameter | Diámetro
crown_long | 20 | 9..60/0.5 | Crown length | Largo de la corona | Outward | Hacia afuera
pitch | 3 | 1.5..8/0.5 | Thread | Rosca | Advance in one turn | Avance en una vuelta
#button | Button | Pulsador
button_dia | 8 | 4..24/0.5 | Shaft | Vástago | Hole in the case | Orificio en la caja
travel | 5 | 2..16/0.5 | Travel | Recorrido | How far it goes in | Cuánto entra
#valve | Valve | Válvula
valve_dia | 14 | 9..36/0.5 | Valve | Válvula | Hole in the case | Orificio en la caja
lift | 2.5 | 1..8/0.5 | Lift | Apertura | How far it opens | Cuánto abre
#fit | Sealing | Sellado
seal | 1.6 | 0.8..4/0.1 | Gaskets | Juntas | Thickness | Espesor
play | 0.25 | 0.1..0.5/0.05 | Play | Juego | Between parts that slide or turn | Entre piezas que deslizan o giran
"""
RULES = """
tube_dia >= stem_dia + 1.6 * seal + 2 * play + 2.4 ;; The tube is too thin round the stem and its ring ;; El tubo es muy delgado alrededor de la tija y su aro
crown_dia >= tube_dia + 0.7 * pitch + 2 * play + 5 ;; The crown is too narrow for its thread ;; La corona es muy angosta para su rosca
crown_long >= 3.2 * pitch + seal + 6 ;; The crown is too short for its thread ;; La corona es muy corta para su rosca
pitch >= 4 * play ;; Too much play for this thread ;; Demasiado juego para esta rosca
3.2 * pitch >= 2 * seal + 2 ;; The tube is too short for its ring ;; El tubo es muy corto para su aro
0.6 * wall >= travel + 2 ;; The button's ring would leave the wall: shorten the travel ;; El aro del pulsador saldría de la pared: acorta el recorrido
button_dia >= 1.6 * seal + 2 * play + 2 ;; The button is too thin for its ring ;; El pulsador es muy delgado para su aro
wall >= 2 * lift + 0.5 * valve_dia + 4 ;; The wall is too thin for the valve's spring ;; La pared es muy delgada para el resorte de la válvula
valve_dia >= 4 * play + 8 ;; The valve is too small to build ;; La válvula es muy chica para fabricarla
valve_dia >= 5 * seal ;; The valve's gasket is too thick ;; La junta de la válvula es muy gruesa
"""
PRESETS = """
deep | valve_sleeve | Thick wall | Pared gruesa | wall=36, travel=8, lift=4
"""
IFACES = """
case | Holes in the case | Orificios de la caja | pocket | tube_dia, button_dia, valve_dia, wall | watch-case
stem | Stem | Tija | hinge | stem_dia | keyless-works
"""
PARTS = "clock_wheels clock_drives clock_bars clock_cases"
FRAME = ("millimetres; each of the three groups stands on its own axis along z, +z away from the watch, with the flat of the case in the plane z = 0 and the inside of the wall at z = -wall. The crown is drawn screwed down, the button out, the valve shut.",
         "milímetros; cada uno de los tres grupos está en su propio eje a lo largo de z, +z alejándose del reloj, con el plano de la caja en z = 0 y el interior de la pared en z = -wall. La corona está enroscada, el pulsador afuera y la válvula cerrada.")
FIT = ("""
**Crown.** Press the tube into the case with a drop of adhesive. Lay the ring in the groove inside the tube, push the stem of `keyless-works` through, and screw the stem's end into the crown. Turned clockwise the crown squeezes its gasket on the end of the tube.

**Button.** Slip the spring over the shaft, lay the ring in its groove, push the shaft through the wall and snap the clip on from inside. The lever it presses belongs to `chronograph-works` or to a contact.

**Helium valve.** Divers who live for days in a chamber breathe helium, whose atoms are small enough to creep past the gaskets. Coming up, the gas inside must get out before it lifts the glass. The plunger's head is outside: water pushes it shut, gas from inside pushes it open against the spring. Two flats along the stem let the gas by.

**Assembling the valve.** Press the sleeve in, set the gasket on it, put the plunger through from outside, slide the spring on from inside and close with the clip. A stiffer spring opens later.

**This is a model** at about ten times life size and is not for diving.
""", """
**Corona.** Mete el tubo a presión en la caja con una gota de adhesivo. Pon el aro en la ranura dentro del tubo, pasa la tija de `keyless-works` y enrosca su extremo en la corona. Al girarla como las manecillas, la corona aprieta su junta contra el extremo del tubo.

**Pulsador.** Pon el resorte en el vástago y el aro en su ranura, mete el vástago por la pared y coloca el seguro desde adentro. La palanca que empuja es de `chronograph-works` o de un contacto.

**Válvula de helio.** Los buzos que viven días en una cámara respiran helio, cuyos átomos son tan pequeños que se cuelan por las juntas. Al subir, el gas de adentro tiene que salir antes de botar el cristal. La cabeza del émbolo está afuera: el agua la cierra, y el gas de adentro la abre venciendo al resorte. Dos caras planas a lo largo del vástago dejan pasar el gas.

**Para armar la válvula.** Mete el casquillo a presión, pon la junta encima, pasa el émbolo desde afuera, desliza el resorte desde adentro y ciérralo con el seguro. Un resorte más duro abre más tarde.

**Es un modelo** de unas diez veces el tamaño real y no sirve para bucear.
""")
NOTIME = "water"
CODE = '''
DEPTH = 0.35 * pitch                          # of the thread
STEM = stem_dia / 2.0
MALE = tube_dia / 2.0                         # the tube's wall, inside the case and out
FEMALE = MALE + DEPTH + play                  # the crown's
STEP = 2.0                                    # height of the tube's collar
TALL = STEP + 3.2 * pitch                     # end of the tube
CEILING = TALL + seal                         # inner face of the crown's cap
RING = 0.8 * seal                             # width of the rings that slide, across the shaft


def case_tube():
    middle, bore = 0.5 * TALL, STEM + play
    body = turned([(bore, -wall), (MALE, -wall), (MALE, 0.0), (FEMALE + 0.6, 0.0), (FEMALE + 0.6, STEP), (MALE, STEP), (MALE, TALL), (bore, TALL),
                   (bore, middle + 0.55 * seal), (STEM + RING, middle + 0.55 * seal), (STEM + RING, middle - 0.55 * seal), (bore, middle - 0.55 * seal)])
    return body.union(screw_ridge(MALE, DEPTH, pitch, STEP + 0.9 * pitch, 1.6, play))


def stem_ring():
    return tube(2.0 * (STEM + RING), stem_dia, seal, 0.5 * TALL - 0.5 * seal)


def screw_crown():
    low = STEP + 0.3
    body = knurled(crown_dia, crown_long, 28, 0.03 * crown_dia, low).cut(disc(2.0 * FEMALE, CEILING - low + 1.0, low - 1.0))
    body = body.cut(disc(0.8 * stem_dia, 0.6 * (low + crown_long - CEILING) + 1.0, CEILING - 1.0))
    return body.union(screw_ridge(FEMALE, DEPTH, pitch, STEP + 1.4 * pitch, 0.8, play, False))


def crown_seal():
    return tube(2.0 * MALE - 0.2, 2.0 * STEM + 2.0 * play, seal, TALL)


SHAFT = button_dia / 2.0 - play
WIRE = max(0.8, 0.14 * button_dia)
COILS = 4
COIL = SHAFT + play + 0.4 + WIRE / 2.0        # the spring's radius, to the middle of the wire
SOLID = (COILS + 1.5) * WIRE                  # its height pressed flat
CAP = travel + SOLID                          # inner face of the cap, with the button out
CLIP = max(1.0, 0.1 * button_dia)             # thickness of the clips


def push_button():
    skirt = COIL + WIRE / 2.0 + 0.4
    top, thick = CAP + 2.4, max(1.4, 0.12 * button_dia)
    end = -wall - 0.3 - CLIP - 1.6
    ring, neck = -0.4 * wall, SHAFT - RING + play
    return turned([(0.0, end), (SHAFT, end), (SHAFT, -wall - 0.3 - CLIP), (0.72 * SHAFT, -wall - 0.3 - CLIP), (0.72 * SHAFT, -wall - 0.2), (SHAFT, -wall - 0.2),
                   (SHAFT, ring), (neck, ring), (neck, ring + 1.1 * seal), (SHAFT, ring + 1.1 * seal), (SHAFT, CAP), (skirt, CAP), (skirt, travel + 0.4),
                   (skirt + thick, travel + 0.4), (skirt + thick, top - 0.6), (skirt + thick - 0.6, top), (0.0, top)])


def button_ring():
    return tube(button_dia, button_dia - 2.0 * RING, seal, -0.4 * wall + 0.05 * seal)


def button_spring():
    return wire_coil(COIL, WIRE, (CAP - WIRE) / COILS, COILS)


def clip(inner, outer, z):
    """An open ring that snaps on from the side."""
    return sector(inner, outer, 35.0, 325.0, CLIP, z)


def snap_clip():
    return clip(0.72 * SHAFT + 0.1, button_dia / 2.0 + 1.6, -wall - 0.25 - CLIP)


VR = valve_dia / 2.0
ROD = 0.17 * valve_dia                        # radius of the plunger's stem
GUIDE = ROD + play
CAVE = VR - 1.4                               # radius of the room for the spring
LEDGE = -0.25 * wall                          # the spring pushes against this
CATCH = -wall + 1.4                           # the clip's lower face
THIN = max(0.8, 0.07 * valve_dia)             # its wire
LONG = LEDGE - (CATCH + CLIP)                 # the spring's length with the valve shut
WINDS = max(2.0, float(int((LONG - lift) / THIN - 1.5)) if LONG - lift < 6.0 * THIN else 4.0)
HEAD = STEP + 0.6 * seal                      # underside of the plunger's head


def valve_sleeve():
    out = VR + 1.8
    return turned([(GUIDE, LEDGE), (CAVE, LEDGE), (CAVE, -wall), (VR, -wall), (VR, 0.0), (out, 0.0), (out, STEP), (VR, STEP), (VR, STEP - 0.4 * seal),
                   (VR - seal, STEP - 0.4 * seal), (VR - seal, STEP), (GUIDE, STEP)])


def valve_plunger():
    end = CATCH - 1.0
    body = turned([(0.0, end), (ROD, end), (ROD, CATCH - 0.05), (0.7 * ROD, CATCH - 0.05), (0.7 * ROD, CATCH + CLIP + 0.05), (ROD, CATCH + CLIP + 0.05), (ROD, HEAD), (VR + 1.0, HEAD), (VR + 1.0, HEAD + 1.4),
                   (VR - 0.6, HEAD + 3.0), (0.0, HEAD + 3.0)])
    for s in (-1.0, 1.0):                              # the gas goes by along these
        x = (0.8 * ROD, 2.0 * ROD) if s > 0 else (-2.0 * ROD, -0.8 * ROD)
        body = body.cut(slab(x, (-2.0 * ROD, 2.0 * ROD), (CATCH + CLIP + 1.0, HEAD - 0.01)))
    return body


def valve_seal():
    return tube(2.0 * VR - 0.1, 2.0 * (VR - seal) + 0.1, seal, STEP - 0.4 * seal)


def valve_spring():
    return wire_coil((ROD + CAVE) / 2.0, THIN, (LONG - THIN) / WINDS, WINDS, CATCH + CLIP)


def valve_clip():
    return clip(0.7 * ROD + 0.1, CAVE - 0.5, CATCH)
'''
