S, C = "watch-strap", "watch-case"
PARTS = {n: (S, n) for n in ("strap_long", "strap_short", "strap_loop", "tang_buckle", "buckle_tongue", "buckle_bar")}
PARTS.update({f"link{k}": (S, "bracelet_link") for k in range(5)}); PARTS.update({f"pin{k}": (S, "link_pin") for k in range(5)})
PARTS.update(case=(C, "round_case"), bar=(C, "spring_bar"), bar2=(C, "spring_bar"))
JOINED = [("tang_buckle", "buckle_bar")]
STEPS, SHOW = 12, [0.0, 0.3, 0.8]
f, c = run(S, "none"), run(C, "none"); Y, Z = c["round_bar"](), c["BAR_Z"]
def pose(t):
    s = math.sin(2 * math.pi * t); drop = -55 - 25 * s
    short, long = loc(0, Y, Z, rx=drop), loc(0, 0, 0, 180) * loc(0, Y, Z, rx=drop); end = short * loc(0, f["short_half"], 0)
    out = {"case": loc(), "bar": loc(), "bar2": loc(rz=180), "strap_short": short, "strap_long": long, "strap_loop": short * loc(0, 0.6 * f["short_half"] + 16, -f["thickness"] / 2 - 0.4)}
    out["tang_buckle"] = out["buckle_bar"] = end * loc(rx=40 * s); out["buckle_tongue"] = end * loc(rx=40 * s + 6 + 6 * s)
    at = loc(320, 0, 0)
    for k in range(5):
        out[f"link{k}"] = at; out[f"pin{k}"] = at * loc(0, f["link_long"], 0); at = at * loc(0, f["link_long"], 0) * loc(rx=-28 * s)
    return out
