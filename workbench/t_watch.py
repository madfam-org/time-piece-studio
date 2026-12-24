"""A complete lever watch from Commons parts, in layers: where each wheel goes so that nothing meets."""
from flat25 import *
import sys, itertools
T = dict(module=1, barrel_teeth=88, centre_leaves=12, centre_teeth=90, third_leaves=12, third_teeth=80, fourth_leaves=10, fourth_teeth=80, escape_leaves=8)
PLATE = {**T, "lever_distance": 46.2, "balance_distance": 65.8, "balance_dia": 76, "between": 26, "pivot_dia": 2.2, "thickness": 5, "bridge": 4, "jewel_dia": 10, "screw_dia": 3.5}
p = parts("movement-plates", PLATE); X = p["SPOTS"]; B, TH, BR = 26, 5, 4
print({k: tuple(round(q, 1) for q in v) for k, v in X.items()}, 'R', round(p["RADIUS"], 1), 'LOW', p["LOW"])
gear = lambda n, l, **k: {**dict(module=1, wheel_teeth=n, pinion_leaves=l, bore=3, pinion_bore=3, thickness=2, hub_dia=9, rim_width=3, spoke_width=3.5, face=4), **k}
def at(name, part, z=0, a=0): return part.at(*X[name], a, z)
def arb(level, between=B, long=False, **k):
    f = parts("clock-arbors", dict(between=between, collar_at=level, pivot_dia=2, arbor_dia=3, pivot_long=4, **k)); return f["long_arbor" if long else "train_arbor"]()
LV = dict(centre=2.0, barrel=5.0, centre_pin=4.2, third=20.2, third_pin=1.2, fourth=10.4, fourth_pin=19.4, escape=5.0, escape_pin=9.6)
def build(L, H=14):
    out = {n: p[n]() for n in ("main_plate", "train_bridge", "balance_cock", "lever_bridge")}
    b = parts("mainspring-barrel", dict(barrel_teeth=88, module=1, leaves=12, height=H, wall=2, journal_dia=4.5, square=3)) 
    out["barrel"] = at("barrel", L25([(ring_of(45.4), 0, 3), (ring_of(b["DRUM"]), 0, H)]), L["barrel"])
    out["core"] = at("barrel", L25([(ring_of(2.25), -L["barrel"] - 4, L["barrel"] * 0 + B + BR - L["barrel"] + 0.2)]), L["barrel"])
    def wheel(n, l, name, z, a=0, **k): out[name] = at(name.split("_")[0], parts("clock-gears", gear(n, l, **k))["wheel"](), z, a)
    def pinion(l, n, name, z, face=4, bore=3): out[name] = at(name.split("_")[0], parts("clock-gears", gear(n, l, face=face, pinion_bore=bore))["pinion"](), z)
    wheel(90, 12, "centre_wheel", L["centre"]); pinion(12, 88, "centre_pin", L["centre_pin"], 5)
    wheel(80, 10, "third_wheel", L["third"]); pinion(12, 90, "third_pin", L["third_pin"], 4)
    wheel(80, 8, "fourth_wheel", L["fourth"]); pinion(10, 80, "fourth_pin", L["fourth_pin"], 4.5)
    pinion(8, 80, "escape_pin", L["escape_pin"], 4, 2.4)
    out["centre_arbor"] = at("centre", arb(L["centre"], long=True, through=23)); out["third_arbor"] = at("third", arb(L["third"])); out["fourth_arbor"] = at("fourth", arb(L["fourth"]))
    e = parts("clock-arbors", dict(between=B, collar_at=L["escape"], pivot_dia=1.8, arbor_dia=2.4, pivot_long=4)); out["escape_arbor"] = at("escape", e["train_arbor"]())
    f = parts("lever-escapement", {}); g = parts("lever-escapement", dict(bore=2.4))
    # the drawing has the wheel at the origin, the lever toward +y and the balance beyond it: turn it into the plates' own angles
    a1 = math.degrees(math.atan2(X["lever"][1] - X["escape"][1], X["lever"][0] - X["escape"][0])) - 90; a2 = math.degrees(math.atan2(X["balance"][1] - X["lever"][1], X["balance"][0] - X["lever"][0])) - 90
    out["escape_wheel"] = at("escape", g["wheel"](), L["escape"], a1); out["lever"] = at("lever", f["lever"](), L["escape"], a2); out["roller"] = at("balance", f["roller"](), L["escape"], a2)
    print('lever bends by', round((a2 - a1 + 180) % 360 - 180, 1))
    la = parts("clock-arbors", dict(between=p["LOW"], collar_at=L["escape"], pivot_dia=1.8, arbor_dia=3, pivot_long=2.6, play=.2)); out["lever_arbor"] = at("lever", la["train_arbor"]())
    s = parts("balance-and-spring", dict(staff_length=35)); body = 35 - 4.8; z0 = -5 + 2.4 + 0.4 * body + max(1.0, 0.04 * body); out["staff"] = at("balance", s["staff"](), z0)
    out["balance"] = at("balance", L25([(ring_of(38).difference(ring_of(31)), 0, 4), (ring_of(6).difference(ring_of(2.5)), 0, 2)]), z0); out["spring"] = at("balance", s["hairspring"](), z0 + 2.3)
    return out, z0
if __name__ == "__main__":
    out, z0 = build(LV); print('balance at', z0)
    J = [("centre_arbor", "centre_wheel"), ("centre_arbor", "centre_pin"), ("third_arbor", "third_wheel"), ("third_arbor", "third_pin"), ("fourth_arbor", "fourth_wheel"), ("fourth_arbor", "fourth_pin"), ("escape_arbor", "escape_wheel"), ("escape_arbor", "escape_pin"),
         ("barrel", "core"), ("staff", "balance"), ("staff", "spring"), ("staff", "roller"), ("lever", "lever_arbor"), ("barrel", "centre_pin"), ("centre_wheel", "third_pin"), ("third_wheel", "fourth_pin"), ("fourth_wheel", "escape_pin"), ("escape_wheel", "lever"), ("lever", "roller")]
    for c in clashes(out, J): print(c)
