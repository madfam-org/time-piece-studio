S, C = "watch-seals", "watch-case"
DIVE = dict(case_dia=196, below=52, glass=9, seal=3, valve_dia=14, back=7, buttons=1); SET = dict(wall=35)
CROWN, BUTTON, VALVE = ("case_tube", "screw_crown", "crown_seal", "stem_ring"), ("push_button", "button_ring", "button_spring", "snap_clip"), ("valve_sleeve", "valve_plunger", "valve_seal", "valve_spring", "valve_clip")
PARTS = {n: (S, n, dict(wall=38) if n in BUTTON else SET) for n in CROWN + BUTTON + VALVE}; PARTS["case"] = (C, "round_case", DIVE)
JOINED = [("case", "case_tube"), ("case", "valve_sleeve"), ("case", "button_ring"), ("case_tube", "crown_seal"), ("screw_crown", "crown_seal"), ("case_tube", "stem_ring"), ("push_button", "button_ring"),
          ("push_button", "button_spring"), ("case", "button_spring"), ("push_button", "snap_clip"), ("valve_sleeve", "valve_seal"), ("valve_plunger", "valve_seal"), ("valve_sleeve", "valve_spring"), ("valve_spring", "valve_clip"), ("valve_plunger", "valve_clip")]
STEPS, SHOW = 16, [0.0, 0.5, 0.9]
f, c = run(S, "none", SET), run(C, "none", DIVE); Z = -c["stem_down"]
at = lambda wide, turn_, out: loc(rz=turn_) * loc(c["flat_at"](wide) + out, 0, Z, ry=90)
def pose(t):
    u = 4.5 * f["pitch"] * t; s = 0.5 - 0.5 * math.cos(4 * math.pi * t); out = {"case": loc()}
    k = at(c["tube_dia"], 0, 0); out["case_tube"] = out["stem_ring"] = k; out["screw_crown"] = out["crown_seal"] = k * loc(0, 0, u, 360 * u / f["pitch"])
    b = c["button_dia"]; out["button_spring"] = at(b, 28, 0); out.update({n: at(b, 28, -f["travel"] * s) for n in ("push_button", "button_ring", "snap_clip")})
    v = c["valve_dia"]; out.update({n: at(v, 180, 0) for n in ("valve_sleeve", "valve_seal", "valve_spring")}); out.update({n: at(v, 180, f["lift"] * s) for n in ("valve_plunger", "valve_clip")})
    return out
