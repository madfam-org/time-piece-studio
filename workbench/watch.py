"""A key-wound lever watch, about ten times life size, put together from Commons parts only.

`PARTS` names each part: (cartridge, mode, settings). `places(t)` gives each part's chain of moves, applied from the last
to the first; t runs from 0 to 1 over one full swing of the balance. World: millimetres, the main plate's upper face on
z = 0, the bridges toward +z, the dial toward -z. No CAD here: the bench and the plane test both read it.
"""
import math
import law

BEND, BETWEEN, PLATE, BRIDGE = 90, 26, 5, 4
P = dict(lever_bend=BEND, between=BETWEEN, thickness=PLATE, bridge=BRIDGE, pivot_dia=2.2)
m = law.family("movement-plates", P); X = {k: m[k.upper()] for k in ("centre", "barrel", "third", "fourth", "escape", "lever", "balance")}
N = dict(barrel=88, centre_pin=12, centre=90, third_pin=12, third=80, fourth_pin=10, fourth=80, escape_pin=8)
# heights: lower faces of the wheels and pinions
Z = dict(barrel=5.0, centre=2.0, centre_pin=4.6, third=20.2, third_pin=1.2, fourth=23.2, fourth_pin=19.3, escape=4.6, escape_pin=22.2)
HIGH = 14.0                                                           # the drum
ESC = dict(bend=BEND, bore=3)
f = law.family("lever-escapement", ESC); k = f["fork_sizes"](f["FORK"])
BAL = dict(rim_dia=70, staff_length=30.8, screw_dia=2.5)              # 75 mm over its screws
b = law.family("balance-and-spring", BAL)
low = 0.4 * (BAL["staff_length"] - 4.8); FLANGE = max(1.0, 0.04 * (BAL["staff_length"] - 4.8)); BALANCE = low + FLANGE   # its lower face, with the staff's body standing on z = 0
KEY = dict(barrel_teeth=88, module=1, leaves=12, height=HIGH, wall=2, core_dia=14, journal_dia=4.6, square=3.2, ribbon=0.8, air=0.4, journal_low=Z["barrel"] + PLATE, journal_high=BETWEEN + BRIDGE + 0.2 - Z["barrel"] - HIGH)
RAT = dict(square=3.2, thickness=3)
JW = dict(jewel_dia=10, jewel_height=1.9)
MW = dict(arbor_dia=2)
DIAL = 245
w = law.family("motion-work", MW); UNDER = -PLATE - 0.8                # the cannon's lower face
FACE = UNDER - (w["UP"] + w["thickness"] + 0.6) - 2.0                 # the dial's face
CASE = dict(dial_dia=DIAL, above=14, below=56, band=34, bow_dia=90, pendant_dia=22, stem_dia=6, bow_thick=8)
PIPE = w["CANNON"] + 2 * w["play"] + 2 * w["wall"]


def gear(n, l, **o): return {**dict(module=1, wheel_teeth=n, pinion_leaves=l, bore=3, pinion_bore=3, thickness=2, hub_dia=9, rim_width=3, spoke_width=3.5, face=4), **o}


def arbor_(level, **o): return {**dict(between=BETWEEN, collar_at=level, pivot_dia=2, arbor_dia=3, pivot_long=4), **o}


G, A, J = "clock-gears", "clock-arbors", "jewel-bearing"
PARTS = {n: ("movement-plates", n, P) for n in ("main_plate", "train_bridge", "balance_cock", "lever_bridge")}
PARTS.update({
    "barrel": ("mainspring-barrel", "barrel", KEY), "cover": ("mainspring-barrel", "cover", KEY), "core": ("mainspring-barrel", "core", KEY), "spring": ("mainspring-barrel", "spring_wound", KEY),
    "ratchet": (A, "ratchet_wheel", RAT), "click": (A, "click", RAT), "click_spring": (A, "click_spring", RAT), "click_post": (A, "click_post", dict(RAT, pivot_long=3)),
    "centre_wheel": (G, "wheel", gear(90, 12)), "centre_pin": (G, "pinion", gear(88, 12, face=5)),
    "third_wheel": (G, "wheel", gear(80, 10)), "third_pin": (G, "pinion", gear(90, 12)),
    "fourth_wheel": (G, "wheel", gear(80, 8, pinion_bore=2.4)), "fourth_pin": (G, "pinion", gear(80, 10, face=3.7)),
    "escape_pin": (G, "pinion", gear(80, 8, pinion_bore=2.4, face=3.4)),
    "centre_arbor": (A, "long_arbor", arbor_(Z["centre"], through=-(UNDER - w["TOP"] - w["minute_seat"]))),
    "third_arbor": (A, "train_arbor", arbor_(Z["third"])), "fourth_arbor": (A, "train_arbor", arbor_(Z["fourth_pin"])),
    "escape_arbor": (A, "train_arbor", arbor_(Z["escape"], pivot_dia=1.2, arbor_dia=2.4, pivot_long=2.4)),
    "lever_arbor": (A, "train_arbor", arbor_(Z["escape"], between=round(m["LOW"], 1), pivot_dia=1.2, pivot_long=2.2)),
    "escape_wheel": ("lever-escapement", "wheel", dict(ESC, bore=2.4)), "lever": ("lever-escapement", "lever", ESC), "roller": ("lever-escapement", "roller", ESC),
    "staff": ("balance-and-spring", "staff", BAL), "balance": ("balance-and-spring", "balance", BAL), "hairspring": ("balance-and-spring", "hairspring", BAL),
    "cannon": ("motion-work", "cannon_pinion", MW), "minute_wheel": ("motion-work", "minute_wheel", MW), "hour_wheel": ("motion-work", "hour_wheel", MW),
    "minute_post": (A, "minute_post", dict(post_long=5, pivot_long=4)),
    "dial": ("watch-dial", "dial", dict(dial_dia=DIAL, centre_bore=9, feet=0, numerals=3, figure_size=22, mark_length=10, mark_width=3)),
    "hour_hand": ("watch-hands", "hour", dict(hour_length=64, hand_width=10, hour_bore=round(PIPE, 1), hand_shape=6)),
    "minute_hand": ("watch-hands", "minute", dict(minute_length=96, hand_width=10, minute_bore=round(w["CANNON"], 1), minute_flats=round(w["CANNON"] - 0.9 * w["wall"], 2), hand_shape=6)),
})
for q in ("escape", "lever", "balance"): PARTS[q + "_jewel_low"] = PARTS[q + "_jewel_high"] = (J, "hole_jewel", JW)
PARTS["cap_low"] = PARTS["cap_high"] = (J, "cap_jewel", dict(jewel_dia=8.6, cap_height=2))
CASED = {n: ("pocket-watch-case", n, CASE) for n in ("middle", "bow", "crown", "bezel", "glass", "back_cover")}

# what is pressed, screwed or hooked together, or turns in its own hole with no play drawn
JOINED = [("centre_arbor", x) for x in ("centre_wheel", "centre_pin", "cannon")] + [("third_arbor", x) for x in ("third_wheel", "third_pin")] + [("fourth_arbor", x) for x in ("fourth_wheel", "fourth_pin")]
JOINED += [("escape_arbor", x) for x in ("escape_wheel", "escape_pin")] + [("lever_arbor", "lever")] + [("staff", x) for x in ("roller", "balance", "hairspring")]
JOINED += [("minute_post", "main_plate"), ("click_post", "train_bridge"), ("cannon", "minute_hand"), ("hour_wheel", "hour_hand"), ("click", "click_spring")]
JOINED += [("main_plate", q + "_jewel_low") for q in ("escape", "lever", "balance")] + [("train_bridge", "escape_jewel_high"), ("lever_bridge", "lever_jewel_high"), ("balance_cock", "balance_jewel_high"), ("main_plate", "cap_low"), ("balance_cock", "cap_high")]


# ---- angles ----
def way(a, c): return math.degrees(math.atan2(X[c][1] - X[a][1], X[c][0] - X[a][0]))


def mated(a, c, n, l, turned):
    """The pinion's angle, given its wheel's: a leaf stands where the wheel shows a space, on the line between them."""
    phi = way(a, c); shown = ((phi - turned) / (360.0 / n)) % 1.0
    return phi + 180.0 - 360.0 / l * (0.5 - shown)


PH = 48
W = law.poly(f["wheel_points"]()); ST = law.unary_union([law.poly(s) for s in f["stones"]()]); SW = f["swing"] / 2
stops = lambda th: law.affinity.translate(law.affinity.rotate(ST, -th, origin=(0, 0)), 0, f["D"])


def beat(t):
    """Angles of the balance and the lever at a moment of the swing."""
    phi = 70 * math.sin(2 * math.pi * t); a = math.radians(phi)
    if abs(phi) >= f["balance_lift"] / 2: return phi, math.copysign(SW, phi)
    return phi, math.degrees(math.atan2(k["reach"] * math.sin(a), k["centre"] - k["reach"] * math.cos(a)))


def escaping():
    """How far the escape wheel has turned at each of PH moments."""
    out, a = {}, None
    for i in range(-PH, PH):
        th = beat((i % PH) / PH)[1]
        if a is None: a = next(x * 1.3 for x in range(24) if law.affinity.rotate(W, -x * 1.3, origin=(0, 0)).intersection(stops(th)).area < 2e-4)
        a = law.advance(W, stops(th), a); out[i % PH] = a
    return out


ESCAPED = escaping()
AWAY = way("escape", "lever") - 90.0                                  # the drawing has the lever over the wheel
START = {"barrel": m["CLICK_TURN"]}                                   # the arbor's square then suits ratchet wheel and click
TRAIN = (("barrel", "centre"), ("centre", "third"), ("third", "fourth"), ("fourth", "escape"))
for wheel, after in TRAIN:                                            # each pinion meets its wheel; the wheel beside it is pressed on as it comes
    START[after + "_pin"] = mated(wheel, after, N[wheel], N[after + "_pin"], START[wheel]); START[after] = START[after + "_pin"]


def angles(t):
    i = round(t * PH) % PH; phi, th = beat(i / PH); gone = ESCAPED[i] - ESCAPED[0]
    if gone < -1e-6: gone += 360.0 / f["teeth"]
    out = dict(phi=phi, lever=th, escape=AWAY - ESCAPED[0] - gone, escape_pin=START["escape_pin"] - gone); step = -gone
    for wheel, after in reversed(TRAIN):
        step *= -N[after + "_pin"] / N[wheel]; out[wheel] = START[wheel] + step
    return out


def places(t):
    a = angles(t); on = lambda q, z=0.0, turn_=0.0: [("move", *X[q], z), ("turn", turn_)]; out = {n: [] for n in ("main_plate", "train_bridge", "balance_cock", "lever_bridge")}
    for n in ("barrel", "cover", "spring"): out[n] = on("barrel", Z["barrel"], a["barrel"])
    out["core"] = on("barrel", Z["barrel"], START["barrel"]); top = BETWEEN + BRIDGE
    for n in ("ratchet", "click", "click_spring", "click_post"): out[n] = on("barrel", top + 0.2 if n != "click_post" else top, m["CLICK_TURN"])
    for q in ("centre", "third", "fourth"):
        out[q + "_wheel"] = on(q, Z[q], a[q]); out[q + "_pin"] = on(q, Z[q + "_pin"], a[q]); out[q + "_arbor"] = on(q, 0, a[q])
    out["escape_pin"] = on("escape", Z["escape_pin"], a["escape_pin"]); out["escape_arbor"] = on("escape"); out["escape_wheel"] = on("escape", Z["escape"], a["escape"])
    out["lever"] = on("lever", Z["escape"], AWAY - a["lever"]); out["lever_arbor"] = on("lever")
    out["roller"] = on("balance", Z["escape"], AWAY + BEND + a["phi"]); out["staff"] = on("balance", BALANCE, a["phi"]); out["balance"] = on("balance", BALANCE, a["phi"]); out["hairspring"] = on("balance", BALANCE + b["SEAT"] + 0.3, AWAY)
    j = law.family(J, JW)["FOOT"] - 0.1
    for q, up in (("escape", BETWEEN), ("lever", m["LOW"]), ("balance", BETWEEN)):
        out[q + "_jewel_low"] = [("move", *X[q], j), ("over",)]; out[q + "_jewel_high"] = [("move", *X[q], up - j)]
    out["cap_low"] = [("move", *X["balance"], j), ("over",)]; out["cap_high"] = [("move", *X["balance"], BETWEEN - j)]
    # under the dial, where +z is toward the viewer of the dial: turned over about the x axis
    under = lambda z, turn_=0.0, at=(0.0, 0.0): [("move", at[0], at[1], z), ("over",), ("turn", turn_)]
    c, M, H = w["cannon_leaves"], w["MINUTE_TEETH"], w["HOUR_TEETH"]; mp = m["MINUTE"]; line = math.degrees(math.atan2(-mp[1], mp[0]))
    out["cannon"] = under(UNDER, line); out["minute_wheel"] = under(UNDER, line + 180 + 180 / M, mp); lean = (180 / M) % (360 / w["minute_leaves"])
    out["hour_wheel"] = under(UNDER, line + 180 / H - lean * w["minute_leaves"] / H); out["minute_post"] = [("move", *mp, -PLATE)]
    dial = 180.0 - 0.0
    out["dial"] = under(FACE + 2.0, dial); out["hour_hand"] = under(FACE - 3.0, dial - 304.5); out["minute_hand"] = under(UNDER - w["TOP"] - 0.5, line)
    for n in CASED: out[n] = under(FACE, dial)
    return out
