NAME = ("Calendar Works", "Mecanismo de fecha y día")
DESC = ("The date and the day of the week. A ring with thirty-one points turned inward carries the dates, a star with seven points carries the days, and one wheel that turns once in twenty-four hours moves both at midnight with two fingers. A spring holds each one in its place, and a second wheel, turned by the crown, sets the date quickly.",
        "La fecha y el día de la semana. Un aro con treinta y una puntas hacia adentro lleva las fechas, una estrella de siete puntas lleva los días, y una rueda que da una vuelta en veinticuatro horas mueve los dos a medianoche con dos dedos. Un muelle mantiene cada uno en su lugar, y otra rueda, movida por la corona, cambia rápido la fecha.")
BENEFIT = ("A large day-and-date clock helps people who lose track of the day. The names come in Spanish or English.",
           "Un reloj grande con día y fecha ayuda a quien pierde la cuenta de los días. Los nombres vienen en español o en inglés.")
TAGS = ["date", "day-date", "calendar", "quick-set", "star-wheel", "jumper", "watch", "clock"]
MODES = """
date_ring | Date ring | Aro de fechas | #e9e4d6 | One to thirty-one, moved from inside | Del uno al treinta y uno, movido desde adentro
day_disc | Day disc | Disco de días | #dfe4ea | Seven names on a star of seven points | Siete nombres sobre una estrella de siete puntas
date_wheel | Midnight wheel | Rueda de medianoche | #b98f3e | One turn a day; one finger for the date, one for the day | Una vuelta por día; un dedo para la fecha y otro para el día
date_jumper | Date jumper | Muelle de la fecha | #9aa7b5 | Holds the ring | Sujeta el aro
day_jumper | Day jumper | Muelle del día | #8f9dac | Holds the star | Sujeta la estrella
corrector | Corrector | Corrector | #c0504d | Three fingers that the crown turns, to set the date without turning the hands | Tres dedos que gira la corona, para poner la fecha sin mover las manecillas
"""
PARAMS = """
#ring | Date ring | Aro de fechas
ring_dia | 120 | 60..240/1 | Outside | Diámetro exterior | Of the date ring | Del aro de fechas
band | 13 | 5..30/0.5 | Band | Franja | Width of the ring that carries the figures | Ancho del aro que lleva los números
figure_size | 7 | 3..20/0.5 | Figures | Números | Height of the dates | Altura de las fechas
relief | 0.6 | 0.3..2/0.1 | Relief | Relieve | Of figures and names | De números y nombres
#day | Day disc | Disco de días
day_disc_dia | 56 | 24..140/1 | Diameter | Diámetro | Of the disc with the names | Del disco con los nombres
name_size | 5.5 | 2..16/0.5 | Names | Nombres | Height of the letters | Altura de las letras
language | 0# | 0..1/1 | Language | Idioma | 0 Spanish, 1 English | 0 español, 1 inglés
#works | Works | Mecanismo
thickness | 2 | 1..6/0.1 | Thickness | Espesor | Of every flat part | De cada pieza plana
gap | 0.4 | 0.2..1.5/0.1 | Between levels | Entre niveles | Room between one part and the next | Espacio entre una pieza y la siguiente
bore | 5 | 1.5..14/0.5 | Bores | Orificios | Of disc, wheel and corrector | Del disco, la rueda y el corrector
finger_reach | 13 | 6..40/0.5 | Date finger | Dedo de la fecha | From its axis to its end | De su eje a su punta
blade | 1.2 | 0.6..3/0.1 | Blades | Hojas | Thickness of the springs | Grueso de los muelles
screw_dia | 3 | 1.5..6/0.5 | Screws | Tornillos | Of the springs | De los muelles
"""
RULES = """
band >= 1.3 * figure_size + 2 ;; The dates do not fit on the ring ;; Las fechas no caben en el aro
0.1 * (ring_dia - band) >= 1.15 * figure_size ;; The dates would run into each other ;; Las fechas se encimarían
0.7 * (ring_dia / 2 - band) >= 1.9 * finger_reach ;; The finger is too long for this ring ;; El dedo es muy largo para este aro
finger_reach >= bore + 3 ;; The finger is too short for its hub ;; El dedo es muy corto para su cubo
finger_reach >= 0.17 * (ring_dia / 2 - band) ;; The finger is too short to move the ring a whole step ;; El dedo es muy corto para mover el aro un paso completo
day_disc_dia / 2 <= 0.72 * (ring_dia / 2 - band) ;; The day disc is too large for this ring ;; El disco de días es muy grande para este aro
day_disc_dia / 2 >= bore / 2 + 2.4 * name_size + 3 ;; The names do not fit on the disc ;; Los nombres no caben en el disco
day_disc_dia >= 4 * bore + 6 ;; The day disc is too small for its bore ;; El disco de días es muy chico para su orificio
ring_dia / 2 - band >= day_disc_dia / 2 + 1.3 * finger_reach - 4 ;; The midnight wheel has no room between ring and star ;; La rueda de medianoche no cabe entre el aro y la estrella
0.4 * (ring_dia / 2 - band) >= 3 * screw_dia + 3 ;; The screws are too large for this ring ;; Los tornillos son muy grandes para este aro
"""
PRESETS = """
wall | date_ring | Wall clock | Reloj de pared | ring_dia=220, band=24, figure_size=15, day_disc_dia=104, name_size=11, finger_reach=24, bore=8
"""
IFACES = """
date_points | Date points | Puntas de la fecha | spline | ring_dia, band
day_points | Day points | Puntas de los días | spline | day_disc_dia
day_bore | Centre | Centro | hinge | bore | motion-work
spring_feet | Spring feet | Pies de los muelles | bolt_pattern | screw_dia
"""
PARTS = "clock_wheels clock_jumps clock_marks"
FRAME = ("millimetres, +z toward the viewer, twelve o'clock toward +y, every part where it works: the hands' axis at the origin and the date ring on z = 0, read at three o'clock. The day's star lies under the ring's level and its disc over it; the midnight wheel stands at six o'clock and the corrector at half past eight.",
         "milímetros, +z hacia quien mira, las doce hacia +y, cada pieza donde trabaja: el eje de las manecillas en el origen y el aro de fechas en z = 0, que se lee a las tres. La estrella de los días queda debajo del nivel del aro y su disco encima; la rueda de medianoche está a las seis y el corrector a las ocho y media.")
FIT = ("""
All six parts share one frame, so they go together as they come. The two fingers of the midnight wheel point opposite ways, so ring and star change at the same moment.

**How a day passes.** The finger meets a point, pushes it for about an hour and lets go just past the crest of the spring's nose. The spring does the rest at once. Between two midnights nothing touches.

**Months.** The ring always counts to thirty-one, so five times a year somebody has to move it on. The corrector is for that. A `perpetual-calendar` does it alone.

**Not at midnight.** Never use the corrector while the midnight finger is in the ring: two fingers would push the same points. That is why many watches say not to set the date late at night.
""", """
Las seis piezas comparten un marco, así que van juntas tal como salen. Los dos dedos de la rueda de medianoche apuntan a lados opuestos, así que el aro y la estrella cambian al mismo tiempo.

**Cómo pasa un día.** El dedo encuentra una punta, la empuja durante una hora más o menos y la suelta apenas pasada la cresta de la nariz del muelle. El muelle hace el resto de golpe. Entre una medianoche y otra nada se toca.

**Los meses.** El aro siempre cuenta hasta treinta y uno, así que cinco veces al año alguien tiene que adelantarlo. Para eso es el corrector. Un `perpetual-calendar` lo hace solo.

**A medianoche no.** Nunca uses el corrector mientras el dedo de medianoche está en el aro: dos dedos empujarían las mismas puntas. Por eso muchos relojes piden no cambiar la fecha de noche.
""")
CODE = '''
INNER = ring_dia / 2.0 - band                 # where the points of the ring begin
STEP = 2.0 * math.pi * INNER / 31.0
TIP = INNER - 0.5 * STEP
NOSE = nose_for(31, TIP, INNER)
HOLD = nose_place(31, TIP, INNER, NOSE)
MIDNIGHT = finger_axis(31, TIP, finger_reach, 0.7, True)      # from the centre, straight down
STAR = 0.5 * day_disc_dia * 0.72              # the day star's points
STAR_ROOT = 0.62 * STAR
HALF = 0.55 * 2.0 * math.pi / 7.0
DAY_REACH = math.hypot(MIDNIGHT - STAR * math.cos(HALF), STAR * math.sin(HALF))
DAY_NOSE = 0.55 * nose_for(7, STAR, STAR_ROOT)
DAY_HOLD = nose_place(7, STAR, STAR_ROOT, DAY_NOSE)
LOW = -thickness - gap                        # the star's level, under the ring
HIGH = thickness + gap                        # the level of the disc with the names
WIDE = max(0.3 * STEP, 0.8)
NAMES = (("DOM", "LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB"), ("SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"))


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def sideways(texts, radius, size, height, z):
    """Words round a circle, each one level when it comes to three o'clock."""
    out = None
    for k, text in enumerate(texts):
        word = cq.Workplane("XY").text(text, size, height, font=DIAL_FONT, combine=False).translate((radius, 0, z)).rotate((0, 0, 0), (0, 0, 1), 360.0 * k / len(texts))
        out = word if out is None else out.add(word)
    return out


def date_ring():
    """A gap of its points lies at six o'clock and a date at three."""
    hole = flat(star_points(31, TIP, INNER), thickness + 2.0, -1.0).rotate((0, 0, 0), (0, 0, 1), -90.0 + 180.0 / 31.0)
    body = disc(ring_dia, thickness).cut(hole)
    return body.union(sideways([str(k + 1) for k in range(31)], ring_dia / 2.0 - 0.5 * band, figure_size, relief + 0.2, thickness - 0.2))


def day_disc():
    star = flat(star_points(7, STAR, STAR_ROOT), thickness, LOW).rotate((0, 0, 0), (0, 0, 1), -90.0 + 180.0 / 7.0)
    body = star.union(disc(1.5 * STAR_ROOT, HIGH - LOW, LOW)).union(disc(day_disc_dia, thickness, HIGH))
    body = body.union(sideways(NAMES[language], day_disc_dia / 2.0 - 1.35 * name_size - 1.0, name_size, relief + 0.2, HIGH + thickness - 0.2))
    return drill(body, bore)


def date_wheel():
    """Drawn six hours before midnight: both fingers point aside."""
    hub = bore + 0.32 * finger_reach
    body = finger(bore, hub, finger_reach, WIDE, thickness)
    low = finger(bore, hub, DAY_REACH, max(WIDE, 0.1 * STAR), thickness, LOW).rotate((0, 0, 0), (0, 0, 1), 180.0)
    body = body.union(low).union(disc(hub, thickness - LOW, LOW))
    return drill(body, bore).translate((0, -MIDNIGHT, 0))


SIDE = -90.0 + 360.0 / 31.0 * 8.0             # a gap of the ring, half past three


def date_jumper():
    at = spot(HOLD, SIDE)
    back = TIP - 0.7 * NOSE - blade
    return jumper(at, spot(back, SIDE), spot(back - 0.6 * screw_dia, SIDE + 38.0), NOSE, blade, thickness, screw_dia)


DAY_SIDE = -90.0 + 360.0 / 7.0 * 3.0          # a gap of the star


def day_jumper():
    out = STAR + 0.7 * DAY_NOSE + blade
    return jumper(spot(DAY_HOLD, DAY_SIDE), spot(out, DAY_SIDE), spot(out + 0.6 * screw_dia, DAY_SIDE + 62.0), DAY_NOSE, blade, thickness, screw_dia, LOW)


SET_AT = -90.0 - 360.0 / 31.0 * 7.0           # the corrector's place, also at a gap


def corrector():
    """At rest its fingers stand aside and leave the ring free."""
    body = disc(bore + 0.32 * finger_reach, thickness)
    for k in range(3):
        body = body.union(capsule((0, 0), spot(finger_reach - WIDE / 2.0, 60.0 + 120.0 * k), WIDE, thickness))
    return drill(body, bore).rotate((0, 0, 0), (0, 0, 1), SET_AT).translate((*spot(MIDNIGHT, SET_AT), 0))
'''
