S = "fusee-and-chain"
from fusee_path import path
STEPS, SHOW, VIEWS = 2, [0.0, 0.5], ["iso", "front", "side"]
ways = [path(3.4), path(1.6)]
PARTS = dict(fusee=(S, "fusee"), barrel=(S, "chain_barrel"))
for k in range(len(ways[0][1])):
    for m in (("chain_pins", "chain_cap") if k % 2 == 0 else ("chain_middle",)): PARTS[f"{m} {k}"] = (S, m)
JOINED = []
def pose(t):
    turned, links = ways[round(t * STEPS)]; out = dict(fusee=loc(rz=turned), barrel=loc())
    for k, (x, y, z, rz, tilt) in enumerate(links):
        where = cq.Location(cq.Vector(x, y, z), cq.Vector(0, 0, 1), rz) * cq.Location(cq.Vector(), cq.Vector(0, 1, 0), -tilt)
        for m in ("chain_pins", "chain_cap", "chain_middle"):
            if f"{m} {k}" in PARTS: out[f"{m} {k}"] = where
    return out
