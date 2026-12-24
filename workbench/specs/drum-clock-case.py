NAME = ("Round clock case", "Caja redonda de reloj")
DESC = ("A round case for the clocks everyone knows: on two legs with a pair of bells it is an alarm clock, on a wall it is the kitchen or the school clock, and two back to back on a bracket make the clock over a station platform.",
        "Una caja redonda para los relojes que todo el mundo conoce: con dos patas y un par de campanas es un despertador, en la pared es el reloj de la cocina o de la escuela, y dos espalda con espalda en un soporte son el reloj del andén.")
BENEFIT = ("One body serves the alarm clock, the wall clock and the station clock, so a school can build all three from the same files.",
           "Un solo cuerpo sirve para el despertador, el reloj de pared y el de estación, así que una escuela puede construir los tres con los mismos archivos.")
TAGS = ["clock-case", "alarm-clock", "wall-clock", "station-clock", "bells", "round", "bezel", "clock"]
MODES = """
drum | Drum | Tambor | #4f6d7a | Open in front, with holes behind for the keys | Abierto al frente, con orificios atrás para las llaves
bezel | Bezel | Bisel | #c9ccd1 | Snaps on over the glass | Entra a presión sobre el vidrio
glass | Glass | Vidrio | #bcdcec | Flat, held by the bezel | Plano, sujeto por el bisel
leg | Leg | Pata | #8d97a3 | Two, screwed in below | Dos, atornilladas por abajo
bell | Bell | Campana | #d1a24a | Two, each on its post | Dos, cada una en su poste
bell_post | Bell post | Poste de campana | #7f8c9a | Screwed into the drum | Atornillado en el tambor
carry_handle | Handle | Asa | #a7b0ba | Joins the tops of the two posts | Une las puntas de los dos postes
wall_arm | Wall bracket | Soporte de pared | #5b6672 | Takes two drums back to back | Sostiene dos tambores espalda con espalda
"""
PARAMS = """
#drum | Drum | Tambor
dial_dia | 120 | 50..500/1 | Dial | Carátula | Diameter | Diámetro
front | 14 | 5..60/0.5 | In front of the dial | Frente a la carátula | Room for the hands | Espacio para las manecillas
deep | 46 | 14..200/1 | Behind the dial | Detrás de la carátula | Room for the movement | Espacio para la máquina
wall | 2.4 | 1.2..10/0.1 | Wall | Pared | Thickness | Espesor
glass_thick | 2 | 1..6/0.1 | Glass | Vidrio | Thickness | Espesor
#behind | Behind | Atrás
keys | 4# | 0..6/1 | Key holes | Orificios para llaves | In a ring round the middle | En círculo alrededor del centro
key_dia | 9 | 3..40/0.5 | Hole size | Tamaño del orificio | For keys and knobs | Para llaves y perillas
#outside | Legs and bells | Patas y campanas
leg_long | 26 | 8..120/1 | Legs | Patas | Length | Largo
bell_dia | 52 | 20..200/1 | Bells | Campanas | Diameter | Diámetro
stud_dia | 6 | 3..24/0.5 | Studs | Espárragos | Of legs and bell posts | De patas y postes de campana
play | 0.3 | 0.1..0.8/0.05 | Play | Juego | Between pieces | Entre piezas
"""
RULES = """
wall >= 0.012 * dial_dia ;; The wall is too thin for this drum ;; La pared es muy delgada para este tambor
wall >= 4 * play ;; The wall is too thin for the bezel's snap ;; La pared es muy delgada para el cierre del bisel
front >= glass_thick + 3 ;; The hands would touch the glass ;; Las manecillas tocarían el vidrio
keys * key_dia <= 0.8 * dial_dia ;; The key holes run into one another ;; Los orificios para llaves se tocan
key_dia <= 0.14 * dial_dia ;; The key holes are too large ;; Los orificios para llaves son muy grandes
deep >= 2.4 * stud_dia ;; The drum is too shallow for its legs ;; El tambor tiene muy poco fondo para sus patas
bell_dia <= 0.5 * dial_dia ;; The bells would touch each other ;; Las campanas se tocarían
bell_dia >= 5 * stud_dia ;; The bells are too small for their posts ;; Las campanas son muy chicas para sus postes
leg_long >= 2 * stud_dia ;; The legs are too short ;; Las patas son muy cortas
"""
PRESETS = """
wall | drum | Wall clock | Reloj de pared | dial_dia=200, deep=36, front=18, keys=0, wall=3
station | wall_arm | Station clock | Reloj de estación | dial_dia=220, deep=40, front=20, keys=0, wall=3, stud_dia=9
"""
IFACES = """
dial | Dial | Carátula | pocket | dial_dia, front | watch-dial
movement | Movement | Máquina | pocket | dial_dia, deep | alarm-works, synchronous-clock-motor, impulse-clock
"""
PARTS = "clock_teeth clock_wheels clock_bars clock_cases"
FRAME = ("millimetres, +y up and +z toward the viewer, the middle of the dial at the origin with its back on the plane z = 0",
         "milímetros, +y hacia arriba y +z hacia quien mira, el centro de la carátula en el origen y su revés en el plano z = 0")
FIT = ("""
**The front.** The dial drops on to its ledge, the glass on the drum's edge, and the bezel snaps over both: its small lip passes the ridge outside the drum.

**An alarm clock.** Screw the legs in below and the posts above, hang the bells on the posts and put the handle on top. The hammer of `alarm-works` comes out between the bells through the slot at twelve.

**A wall clock** needs none of these: hang it by the keyhole behind.

**A station clock.** Bolt two drums on the two rings of the bracket, back to back. Both are secondary clocks of an `impulse-clock`.
""", """
**El frente.** La carátula cae en su cornisa, el vidrio en el borde del tambor, y el bisel entra a presión sobre los dos: su labio pasa el filete que rodea el tambor.

**Un despertador.** Atornilla las patas abajo y los postes arriba, cuelga las campanas en los postes y pon el asa encima. El martillo de `alarm-works` sale entre las campanas por la ranura de las doce.

**Un reloj de pared** no necesita nada de eso: se cuelga del ojal de atrás.

**Un reloj de estación.** Atornilla dos tambores a los dos aros del soporte, espalda con espalda. Los dos son relojes secundarios de un `impulse-clock`.
""")
NOTIME = False
CODE = '''
IN = dial_dia / 2.0 + play                    # inside the drum, round the dial
LEDGE = 0.95 * dial_dia / 2.0                 # the dial rests on a ring of this bore
OUT = IN + wall                               # outside of the drum
RIM = front                                   # its front edge, where the glass lies
BACK = -deep
SNAP = 0.35 * wall
SCREW = 0.8 * stud_dia                        # of legs and posts, inside the drum
SLOPE = 32.0                                  # legs and bells stand this far from the upright
SEAT = -0.5 * deep                            # their plane


def toward(body, degrees):
    """From an axis along z, standing on z = 0, to one pointing outward from the drum's edge at `degrees` from +y, clockwise."""
    return body.translate((0, 0, OUT)).rotate((0, 0, 0), (1, 0, 0), -90.0).rotate((0, 0, 0), (0, 0, 1), -degrees).translate((0, 0, SEAT))


def drum():
    body = turned([(0.0, BACK - wall), (OUT - 0.6 * wall, BACK - wall), (OUT, BACK - 0.4 * wall), (OUT, RIM - 3.4 * SNAP), (OUT + SNAP, RIM - 2.4 * SNAP), (OUT + SNAP, RIM - 2.0 * SNAP), (OUT, RIM - SNAP), (OUT, RIM), (IN, RIM), (IN, 0.0),
                   (LEDGE, 0.0), (LEDGE, -wall), (IN, -2.0 * wall), (IN, BACK), (0.0, BACK)])
    for k in range(keys):
        body = drill(body, key_dia, *polar(0.24 * dial_dia, 45.0 + 360.0 * k / keys))
    hang = capsule((0.0, 0.37 * dial_dia), (0.0, 0.43 * dial_dia), 0.03 * dial_dia, wall + 2.0, BACK - wall - 1.0).union(disc(0.06 * dial_dia, wall + 2.0, BACK - wall - 1.0, 0.0, 0.37 * dial_dia))
    body = body.cut(hang)
    for at in (-SLOPE, SLOPE, 180.0 - SLOPE, 180.0 + SLOPE):
        body = body.cut(toward(disc(SCREW + play, 4.0 * wall, -3.0 * wall), at))
    slot = capsule((-0.12 * dial_dia, 0.0), (0.12 * dial_dia, 0.0), 0.1 * dial_dia if 0.1 * dial_dia < 0.4 * deep else 0.4 * deep, 4.0 * wall, -3.0 * wall)
    return body.cut(toward(slot, 0.0))


def glass():
    return disc(2.0 * OUT - 0.2, glass_thick, RIM)


def bezel():
    """Its lip goes over the ridge; the glass is held between its front and the drum's edge."""
    top, a = RIM + glass_thick + 0.1, OUT + play
    skin = max(1.2, 0.7 * wall)
    low = RIM - 4.4 * SNAP
    return turned([(a + 0.4 * SNAP, low), (a + SNAP + skin, low), (a + SNAP + skin, top), (a + skin - 0.6 * wall, top + skin), (IN - 0.4 * wall, top + 0.6 * skin), (IN - 0.4 * wall, top), (a, top), (a, RIM - 0.9 * SNAP),
                   (a + SNAP, RIM - 1.9 * SNAP), (a + SNAP, RIM - 2.6 * SNAP), (a + 0.4 * SNAP, RIM - 3.6 * SNAP)])


def leg():
    """Drawn below on the right, tapering to a round foot."""
    s, n = stud_dia, leg_long
    shape = [(0.0, -2.4 * wall), (SCREW / 2.0, -2.4 * wall), (SCREW / 2.0, 0.3), (0.9 * s, 0.3), (0.9 * s, 0.3 + 0.12 * n), (0.45 * s, 0.45 * n), (0.4 * s, 0.8 * n), (0.7 * s, 0.88 * n), (0.7 * s, 0.96 * n), (0.5 * s, n), (0.0, n)]
    return toward(turned(shape), 180.0 - SLOPE)


UNDER = 0.36 * bell_dia                       # how far the bell's edge hangs below its crown
CROWN = UNDER + 0.05 * dial_dia + 2.0         # the bell's crown stands this far from the drum


def bell_post():
    """Drawn above on the right, under its bell."""
    s = stud_dia
    shape = [(0.0, -2.4 * wall), (SCREW / 2.0, -2.4 * wall), (SCREW / 2.0, 0.3), (0.8 * s, 0.3), (0.8 * s, 0.3 + 0.4 * s), (0.5 * s, 0.3 + 0.6 * s), (0.5 * s, CROWN - 0.1), (0.3 * s, CROWN - 0.1), (0.3 * s, CROWN + 2.2 * s), (0.0, CROWN + 2.2 * s)]
    return toward(turned(shape), SLOPE)


def bell():
    r, thick = bell_dia / 2.0, max(1.2, 0.03 * bell_dia)
    arc = [(r * math.sin(math.radians(a)), UNDER * math.cos(math.radians(a))) for a in range(0, 91, 9)]
    deep_ = [((r - thick) * math.sin(math.radians(a)), (UNDER - thick) * math.cos(math.radians(a))) for a in range(0, 91, 9)]
    hole = 0.3 * stud_dia + play
    shape = [(hole, UNDER)] + [p for p in arc if p[0] > hole + 0.5] + [p for p in reversed(deep_) if p[0] > hole + 0.5] + [(hole, UNDER - thick)]
    return toward(turned(shape).translate((0, 0, CROWN - UNDER + thick)), SLOPE)


def carry_handle():
    """A bow between the two posts, with an eye at each end over the bell."""
    reach = OUT + CROWN + thick_of_bell() + 0.2
    a = math.radians(SLOPE)
    end = (reach * math.sin(a), reach * math.cos(a))
    way = [end, (0.88 * end[0], end[1] + 0.2 * bell_dia), (0.55 * end[0], end[1] + 0.34 * bell_dia)]
    way = way + [(-x, y) for x, y in reversed(way)]
    bar, high = 0.9 * stud_dia, stud_dia
    body = None
    for p, q in zip(way[1:], way[2:-1]):
        piece = capsule(p, q, bar, high, SEAT - high / 2.0)
        body = piece if body is None else body.union(piece)
    for s in (-1.0, 1.0):
        eye = disc(1.8 * stud_dia, stud_dia).cut(disc(0.6 * stud_dia + 2.0 * play, 4.0 * stud_dia, -stud_dia)).translate((0, 0, reach - OUT))
        post = capsule((s * 0.88 * end[0], end[1] + 0.2 * bell_dia), (s * (end[0] + 0.9 * stud_dia * math.cos(a) + 0.35 * stud_dia * math.sin(a)), end[1] - 0.9 * stud_dia * math.sin(a) + 0.35 * stud_dia * math.cos(a)), 0.6 * bar, high, SEAT - high / 2.0)
        keep = disc(0.6 * stud_dia + 2.0 * play, 4.0 * stud_dia, reach - OUT - stud_dia)
        body = body.union(post.cut(toward(keep, s * SLOPE))).union(toward(eye, s * SLOPE))
    return body


def thick_of_bell():
    return max(1.2, 0.03 * bell_dia)


def wall_arm():
    """Two rings side by side behind the drums, joined by a block, and an arm to the wall on the left."""
    r, ring = 0.45 * dial_dia, max(4.0, 0.05 * dial_dia)
    gap_, thick = 0.12 * dial_dia, max(3.0, wall)
    z = BACK - wall - 0.1
    body = tube(2.0 * r, 2.0 * r - 2.0 * ring, thick, z - thick).union(tube(2.0 * r, 2.0 * r - 2.0 * ring, thick, z - 2.0 * thick - gap_))
    long = OUT + 0.4 * dial_dia
    mid = z - thick - gap_ / 2.0
    beam = slab((-long, -r + ring), (-0.08 * dial_dia, 0.08 * dial_dia), (mid - gap_ / 2.0 - thick, mid + gap_ / 2.0 + thick))
    hollow = slab((-long + 2.0 * thick, -r - 1.0), (-0.08 * dial_dia + thick, 0.08 * dial_dia - thick), (mid - gap_, mid + gap_))
    plate = slab((-long - thick, -long + 0.5), (-0.2 * dial_dia, 0.2 * dial_dia), (mid - 0.14 * dial_dia, mid + 0.14 * dial_dia))
    for y in (-0.14 * dial_dia, 0.14 * dial_dia):
        plate = plate.cut(cq.Workplane("YZ").circle(0.5 * stud_dia).extrude(thick + 2.0).translate((-long - thick - 1.0, y, mid)))
    return body.union(beam.cut(hollow)).union(plate)
'''
