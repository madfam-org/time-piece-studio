import watch
S = "movement-plates"
PARTS = {**watch.PARTS, **watch.CASED}
COLOURS = {"main_plate": "#d9d2bf", "train_bridge": "#d8c48a", "balance_cock": "#d8c48a", "lever_bridge": "#8fa6c0", "ratchet": "#c0c6ce", "dial": "#f4f1e8", "hour_hand": "#1f2937", "minute_hand": "#1f2937", "balance": "#c9a24a", "hairspring": "#3b5b8c"}
for n in PARTS:
    if "jewel" in n or n.startswith("cap_"): COLOURS[n] = "#b3203a"
STEPS, SHOW, EPS = 16, [0.0], 0.05
BACK, FRONT = ("back_cover", "crown", "bow", "middle"), ("front",)
CASE = tuple(watch.CASED); DIAL = ("dial", "hour_hand", "minute_hand"); BRIDGES = ("train_bridge", "balance_cock", "ratchet", "click", "click_spring", "click_post", "escape_jewel_high", "balance_jewel_high", "cap_high")
TILE = 1200
VIEWS = [("iso", CASE, "movement"), ("front", CASE + BRIDGES, "without bridges"), ("iso", CASE + BRIDGES, "without bridges tilted"), ("back", CASE + DIAL, "under the dial"), ("back", (), "in its case")]
JOINED = watch.JOINED + [("bow", "middle"), ("crown", "middle")]
TOUCH, TOUCH_EVERY = [("escape_wheel", "lever")], 4
def put(chain):
    out = loc()
    for step in chain:
        out = out * (loc(rz=step[1]) if step[0] == "turn" else loc(step[1], step[2], step[3]) if step[0] == "move" else loc(rx=180))
    return out
def pose(t): return {n: put(c) for n, c in watch.places(t).items()}
