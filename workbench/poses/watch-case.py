S = "watch-case"; FAR = 300.0
A, B = ("round_case", "screw_back", "back_seal", "round_glass", "glass_seal", "spring_bar"), ("square_case", "square_back", "square_seal", "square_glass")
PARTS = {n: (S, n) for n in A + B}; PARTS["dial"] = ("watch-dial", "dial")
JOINED = [("round_case", "back_seal"), ("screw_back", "back_seal"), ("round_case", "glass_seal"), ("round_glass", "glass_seal"), ("square_case", "square_seal"), ("square_back", "square_seal"), ("square_case", "square_glass")]
STEPS, SHOW, VIEWS = 14, [0.0, 0.95], ["iso", "front", "back"]
f = run(S, "none")
def pose(t):
    down = 3.2 * f["pitch"] * t; out = {n: loc() for n in A + ("dial",)}; out.update({n: loc(FAR) for n in B})
    out["screw_back"] = out["back_seal"] = loc(0, 0, -down, -360.0 * down / f["pitch"])
    out["square_back"] = out["square_seal"] = loc(FAR, 0, -down); out["round_glass"] = loc(0, 0, down); out["square_glass"] = loc(FAR, 0, down)
    return out
