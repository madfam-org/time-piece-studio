S = "candle-clock"
PARTS = {n: (S, n) for n in ("candle", "holder", "hour_weight", "incense_tray", "incense_lid", "hour_peg")}
JOINED = [("candle", "hour_weight")]
STEPS, SHOW, VIEWS = 8, [0.0, 0.7], ["room", "front"]
f = run(S, "none"); G = f["pegs"]()
PARTS.update({f"peg{k}": (S, "hour_peg") for k in range(2, len(G) + 1)})
fall = f["SEAT"] + f["DEEP"] + f["wall"] + int(f["LEFT"] - 0.25) * f["burn"] - 0.5 * f["ball_dia"] - f["wall"] - 0.6
def pose(t):
    out = {n: loc() for n in PARTS}; away = min(1.0, 3 * t); down = max(0.0, 1.5 * t - 0.5) ** 2
    out["hour_weight"] = loc(0, -fall * min(1.0, down), 9 * away)
    far = loc(150, 9, -60) * loc(rx=60)
    for n in PARTS:
        if n.startswith("peg"): x, y = G[int(n[3:]) - 1]; out[n] = far * loc(x - G[0][0], 0, -(y - G[0][1]))
    out["incense_tray"] = out["hour_peg"] = far; out["incense_lid"] = far * loc(0, 90 * min(1, 2 * t), 0)
    return out
