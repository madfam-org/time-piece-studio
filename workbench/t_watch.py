"""The whole watch in layers: which parts would meet, before any solid is built."""
from flat25 import *
import sys, watch
cache = {}
def put(shape, chain):
    for step in reversed(chain):
        if step[0] == "turn": shape = shape.at(0, 0, step[1])
        elif step[0] == "move": shape = shape.at(step[1], step[2], 0, step[3])
        else: shape = shape.rotate((0, 0, 0), (1, 0, 0), 180)
    return shape
def built(names):
    for n in names:
        s, mode, over = watch.PARTS[n]
        key = (s, mode, str(sorted(over.items())))
        if key not in cache:
            if mode == "balance":        # its screws lie on their sides: a plain ring as wide as they reach
                p = parts(s, {**over, "screws": 0}); r = over["rim_dia"] / 2 + 0.9 * over["screw_dia"]; cache[key] = p[mode]().union(L25([(ring_of(r).difference(ring_of(r - 4)), 0, p["rim_height"])]))
            elif mode == "dial": cache[key] = L25([(ring_of(over["dial_dia"] / 2).difference(ring_of(over["centre_bore"] / 2)), 0, 2)])
            elif mode == "cap_jewel": p = parts(s, over); cache[key] = L25([(ring_of(p["CAP"]), 0, over["cap_height"])])
            else: cache[key] = parts(s, over)[mode]()
        yield n, cache[key]
if __name__ == "__main__":
    print({k: tuple(round(q, 1) for q in v) for k, v in watch.X.items()}, "R", round(watch.m["RADIUS"], 1), "LOW", watch.m["LOW"], "balance", watch.BALANCE, "dial face", watch.FACE)
    import json
    from law import rules
    for s, mode, over in {(a, "", json.dumps(c, sort_keys=True)) for a, _, c in list(watch.PARTS.values()) + list(watch.CASED.values())}:
        man, base, ok = rules(s); v = json.loads(over); lim = {p["id"]: p for p in man["parameters"]}
        for q, x in v.items():
            if not lim[q]["min"] <= x <= lim[q]["max"]: print("OUT OF RANGE", s, q, x)
        if not ok(v): print("REFUSED", s, v, [c["message"]["en"] if isinstance(c.get("message"), dict) else c for c in man["constraints"] if not __import__("bench_rules").holds(c["expression"], {**base, **v})] if False else "")
    shapes = {}
    for n, s in built(watch.PARTS): shapes[n] = s
    for t in [float(x) for x in sys.argv[1:]] or [0.0]:
        at = {n: put(shapes[n], c) for n, c in watch.places(t).items() if n in shapes}
        for c in clashes(at, watch.JOINED): print(t, c)
