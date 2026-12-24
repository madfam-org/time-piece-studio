NAME = ("Caesium Beam Tube", "Tubo de haz de cesio")
DESC = ("An open model of what counts the seconds in an atomic clock. An oven lets out a thin beam of caesium atoms; a magnet keeps only those in one state; a microwave guide shaped like a U meets the beam twice; a second magnet sorts the atoms again, and a hot wire counts the ones that changed. When the microwaves beat 9,192,631,770 times a second the count is at its highest, and that is what a second is.",
        "Un modelo abierto de lo que cuenta los segundos en un reloj atómico. Un horno suelta un haz delgado de átomos de cesio; un imán deja sólo los que están en un estado; una guía de microondas en forma de U encuentra el haz dos veces; un segundo imán vuelve a separar los átomos, y un alambre caliente cuenta los que cambiaron. Cuando las microondas laten 9,192,631,770 veces por segundo la cuenta es la más alta, y eso es lo que dura un segundo.")
BENEFIT = ("The one clock with no moving part to look at becomes five pieces that can be held and put in order.",
           "El único reloj sin una pieza móvil que mirar se vuelve cinco piezas que se pueden tomar en la mano y poner en orden.")
TAGS = ["atomic-clock", "caesium", "ramsey", "microwave", "teaching-model", "second"]
MODES = """
tube_shell | Tube | Tubo | #aab4bd | Half of the empty tube, open toward the viewer | La mitad del tubo vacío, abierta hacia quien mira
caesium_oven | Oven | Horno | #b0563c | It warms the caesium and lets out the beam | Calienta el cesio y suelta el haz
state_magnet | Sorting magnet | Imán separador | #7a5c9e | Two are used, one on each side of the guide | Se usan dos, uno a cada lado de la guía
wave_guide | Microwave guide | Guía de microondas | #c9a24a | The beam goes through both of its legs | El haz atraviesa sus dos brazos
beam_detector | Detector | Detector | #5f7698 | The hot wire and the cup behind it | El alambre caliente y la copa detrás de él
"""
PARAMS = """
#beam | Beam | Haz
beam_dia | 3 | 1..12/0.1 | Beam | Haz | The holes it goes through | Los orificios por los que pasa
drift | 90 | 40..400/1 | Between the two meetings | Entre los dos encuentros | The longer it is, the finer the clock | Mientras más largo, más fino el reloj
#parts | Parts | Piezas
magnet_long | 28 | 12..120/1 | Magnet length | Largo del imán | Along the beam | A lo largo del haz
magnet_gap | 4 | 2..14/0.1 | Magnet gap | Entrehierro | Between the round pole and the hollow one | Entre el polo redondo y el hueco
guide_wide | 10 | 5..40/0.5 | Guide | Guía | Inside of the microwave guide | Interior de la guía de microondas
#tube | Tube | Tubo
tube_dia | 60 | 36..240/1 | Tube | Tubo | Inside diameter | Diámetro interior
wall | 2.5 | 1.2..8/0.1 | Wall | Pared | Of tube and guide | Del tubo y de la guía
play | 0.3 | 0.1..1/0.1 | Play | Juego | Between a part and its bed | Entre una pieza y su cama
"""
RULES = """
magnet_gap >= beam_dia + 0.6 ;; The beam does not fit between the poles ;; El haz no cabe entre los polos
guide_wide >= 1.6 * beam_dia ;; The guide is too narrow for the beam ;; La guía es muy angosta para el haz
drift >= 2 * guide_wide + 4 * wall + 10 ;; The two legs of the guide touch ;; Los dos brazos de la guía se tocan
tube_dia >= 3.4 * guide_wide + 6.8 * wall + 3 ;; The guide does not fit in the tube ;; La guía no cabe en el tubo
tube_dia >= 9 * magnet_gap ;; The magnet does not fit in the tube ;; El imán no cabe en el tubo
"""
PRESETS = """
long-tube | tube_shell | Laboratory standard | Patrón de laboratorio | drift=260, magnet_long=50, tube_dia=80
"""
IFACES = """
beam_axis | Beam axis | Eje del haz | bolt_pattern | beam_dia
tube_bed | Bed of the tube | Cama del tubo | surface | tube_dia, play
"""
PARTS = "clock_wheels"
FRAME = ("millimetres. The beam runs along +x through the origin, which is the middle of the guide, and the tube is open toward +z. Oven, guide and detector are drawn where they work; the magnet is drawn in the place of the first one, before the guide.",
         "milímetros. El haz corre a lo largo de +x y pasa por el origen, que es el centro de la guía, y el tubo está abierto hacia +z. El horno, la guía y el detector están dibujados donde trabajan; el imán, en el lugar del primero, antes de la guía.")
FIT = ("""
**The order.** Every part has a foot with the curve of the tube and lies in its bed: oven, magnet, guide, magnet, detector. The second magnet is the first one moved along the beam. `family.py` gives the places.

**What to look for.** The magnet's poles are a ridge and a hollow, so the field is stronger on one side and bends the atoms. The guide is one U: the same wave meets the beam at both legs, and the atoms compare the two meetings. The longer the way between them, the more exactly they must agree.

**What it is not.** A model at no fixed scale. It holds no vacuum, no caesium and no field, and tells no time. The number of beats is the definition of the second.
""", """
**El orden.** Cada pieza tiene un pie con la curva del tubo y descansa en su cama: horno, imán, guía, imán, detector. El segundo imán es el primero recorrido a lo largo del haz. `family.py` da los lugares.

**Qué mirar.** Los polos del imán son una cresta y un hueco, así que el campo es más fuerte de un lado y desvía los átomos. La guía es una sola U: la misma onda encuentra el haz en los dos brazos, y los átomos comparan los dos encuentros. Mientras más largo el camino entre ellos, con más exactitud deben coincidir.

**Lo que no es.** Un modelo sin escala fija. No guarda vacío, ni cesio, ni campo, y no da la hora. El número de latidos es la definición del segundo.
""")
CODE = '''
BED = tube_dia / 2.0 - play                            # the feet, radius
LEG = guide_wide + 2.0 * wall                          # outside of the guide, across
OVEN = 0.36 * tube_dia                                 # side of the oven
REST = 4.0 + 0.04 * tube_dia                           # from one part to the next
MAGNET = drift / 2.0 + LEG / 2.0 + REST + magnet_long / 2.0      # middle of each magnet
OVEN_AT = MAGNET + magnet_long / 2.0 + REST + OVEN / 2.0
SEEN_AT = MAGNET + magnet_long / 2.0 + REST            # front of the detector
END = OVEN_AT + OVEN / 2.0 + REST                      # inside of each end of the tube


def brick(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=(False, False, False)).translate((x0, y0, z0))


def lying(diameter, x0, x1):
    """A cylinder along the beam."""
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(x1 - x0).translate((x0, 0, 0))


def bed(x0, x1, half, top):
    """A foot with the curve of the tube, `half` wide to each side, up to `top`."""
    return brick(x0, x1, -half, half, -BED - 1.0, top).intersect(lying(2.0 * BED, x0, x1))


def tube_shell():
    r = tube_dia / 2.0
    body = lying(2.0 * r + 2.0 * wall, -END - wall, END + wall).cut(lying(2.0 * r, -END, END))
    body = body.cut(brick(-END - wall - 1.0, END + wall + 1.0, -r - wall - 1.0, r + wall + 1.0, 0.12 * tube_dia, r + wall + 1.0))
    for x in (-0.8 * END, 0.8 * END):                  # feet
        foot = brick(x - 4.0, x + 4.0, -0.7 * r, 0.7 * r, -r - wall - 4.0, -0.6 * r)
        body = body.union(foot.cut(lying(2.0 * r + 1.0, x - 5.0, x + 5.0)))
    return body


def caesium_oven():
    h = OVEN / 2.0
    x0, x1 = -OVEN_AT - h, -OVEN_AT + h
    body = brick(x0, x1, -h, h, -h, h).union(bed(x0, x1, 0.8 * h, -h + 0.5))
    for k in range(3):                                 # grooves for the heater
        x = x0 + OVEN * (k + 1.0) / 4.0
        ring = brick(x - 0.04 * OVEN, x + 0.04 * OVEN, -h - 1.0, h + 1.0, -h + 0.05 * OVEN, h + 1.0)
        body = body.cut(ring.cut(brick(x0, x1, -0.9 * h, 0.9 * h, -h, 0.9 * h)))
    body = body.cut(disc(0.9 * h, 1.5 * h, -0.4 * h, -OVEN_AT, 0.0))        # the well for the caesium
    snout = lying(3.0 * beam_dia, x1 - 0.5, x1 + 0.5 * REST).union(body)
    return snout.cut(lying(beam_dia, -OVEN_AT, x1 + REST))


def state_magnet():
    """A slot of one width bends round a ridge: that is the whole secret of the magnet."""
    ridge = 1.3 * magnet_gap                           # radius of the middle line of the bend
    near, far = ridge - magnet_gap / 2.0, ridge + magnet_gap / 2.0
    tall, half = 0.3 * tube_dia, 0.3 * tube_dia

    def bend(radius, y):
        a = math.acos((y + ridge) / radius)
        return [(radius * math.cos(a - 2.0 * a * k / 12.0) - ridge, radius * math.sin(a - 2.0 * a * k / 12.0)) for k in range(13)]

    left, right = -ridge / 2.0 - magnet_gap / 2.0, -ridge / 2.0 + magnet_gap / 2.0
    low = -0.62 * tall - 0.5 * magnet_gap
    slot = [(left, tall + 1.0)] + bend(near, left) + [(left, low), (right, low)] + bend(far, right)[::-1] + [(right, tall + 1.0)]
    x0, x1 = -MAGNET - magnet_long / 2.0, -MAGNET + magnet_long / 2.0
    body = brick(x0, x1, -half, half, -tall, tall).intersect(lying(2.0 * BED, x0, x1)).union(bed(x0, x1, 0.8 * half, 0.5 - tall))
    return body.cut(cq.Workplane("YZ").polyline(slot).close().extrude(magnet_long + 2.0).translate((x0 - 1.0, 0, 0)))


def wave_guide():
    """The front is open, so that the way of the wave can be seen."""
    x, h, g = drift / 2.0, LEG / 2.0, guide_wide / 2.0
    top, low = 0.8 * h + 1.0, -LEG - 0.3 * h           # the legs' upper ends, and the middle of the cross piece
    half = 0.5 * h + 0.5

    def u_shape(more, z0, z1):
        legs = brick(-x - more, -x + more, low - more, top - (h - more), z0, z1).union(brick(x - more, x + more, low - more, top - (h - more), z0, z1))
        return legs.union(brick(-x - more, x + more, low - more, low + more, z0, z1))

    body = u_shape(h, -half, half).cut(u_shape(g, -half + wall, half + 1.0))
    for s in (-1.0, 1.0):
        body = body.union(bed(s * x - h, s * x + h, 0.5 * h + 1.0, -half + 0.5))
        body = body.cut(lying(beam_dia, s * x - h - 1.0, s * x + h + 1.0))
    return body


def beam_detector():
    x, h = SEEN_AT, OVEN / 2.0
    thick = max(1.5, 0.08 * OVEN)
    body = bed(x, x + OVEN, 0.7 * h, -h + 0.5).union(brick(x, x + OVEN, -h, h, -h, -h + thick + 0.5))
    for s in (-1.0, 1.0):                              # two posts and the wire between them, across the beam
        y = s * (h - thick)
        body = body.union(brick(x + thick, x + 2.0 * thick, y - thick / 2.0, y + thick / 2.0, -h, 0.5 * beam_dia))
    body = body.union(brick(x + 1.3 * thick, x + 1.7 * thick, -h + thick, h - thick, -0.35 * beam_dia, 0.35 * beam_dia))
    cup = tube(1.7 * h, 1.7 * h - 2.0 * thick, h + 1.5 * beam_dia, -h).cut(brick(-2.0 * h, 0.0, -h, h, -h - 1.0, h + 9.0 + 2.0 * beam_dia))
    return body.union(cup.translate((x + 0.9 * h, 0, 0)))
'''
NOTIME = True
