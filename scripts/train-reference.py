#!/usr/bin/env python3
"""Write the motion that the going train's law is tested against, from one clean checkout of the Commons.

    python3 scripts/train-reference.py <commons checkout> > packages/motion/test/reference/train.json

The checkout must be a clean one at the commit to pin. The Commons' proof turns the real outlines of the train by this
same law and measures that they never overlap, so a law that agrees with the reference is the one the shapes were proved
with. The cases are the numbers that the studio's page shows, the manifests' own sets, and a few that the proof draws at
random. Needs Python only: no CAD library is loaded.
"""
import json
import random
import runpy
import subprocess
import sys
from pathlib import Path

TRAIN = ("barrel_teeth", "barrel_module", "centre_leaves", "module", "third_leaves", "seconds_leaves")
MOTION = ("dial_hours", "module", "cannon_leaves", "minute_leaves")
ARBORS = ("barrel", "centre", "third", "seconds", "cannon", "minute", "hour")
RANDOM, SEED = 6, 1
ROWS = 41
STEP = 0.02718  # hours from one row to the next: no wheel comes back to the same tooth


def main(commons: Path) -> None:
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(commons), *args], check=True, capture_output=True, text=True).stdout.strip()

    if git("status", "--porcelain"):
        raise SystemExit("the checkout has changes: the commit would not say what was read")
    source = "tools/train/verify_train.py"
    proof = runpy.run_path(str(commons / source), run_name="reference")
    train, motion = proof["Cartridge"]("going-train"), proof["Cartridge"]("motion-work")
    sets = [("the studio's", train.default, motion.default, 48.0)]
    for name, values in {"default": {}, **train.presets}.items():
        sets.append((name, {**train.default, **values}, motion.default, None))
    rnd = random.Random(SEED)
    while len(sets) < 2 + len(train.presets) + RANDOM:
        one, other = train.draw(rnd), motion.draw(rnd)
        if not train.refused(one) and not motion.refused(other) and proof["nearest"](one, other) is not None:
            sets.append((f"random {len(sets) - 1 - len(train.presets)}", one, other, None))
    cases = []
    for name, one, other, above in sets:
        above = above or round(proof["nearest"](one, other), 6)
        post = 210.0 if above == 48.0 or len(cases) % 2 else 165.0
        law = proof["Law"](one, other, above, post)
        rows = []
        for i in range(ROWS):
            hours = round((i - 8) * STEP, 9)
            turns = law.turns(hours)
            rows.append([hours, *(round(turns[a], 8) for a in ARBORS), *(round(v, 8) for at in law.contacts(hours) for v in at)])
        cases.append({
            "name": name,
            "parts": {"train": {k: one[k] for k in TRAIN}, "motion": {k: other[k] for k in MOTION}, "above": above, "post": post},
            "at": [[round(v, 8) for v in law.at[a]] for a in ARBORS],
            "motion": rows,
        })
    out = {
        "from": "https://github.com/madfam-org/solid-hyperobjects",
        "commit": git("rev-parse", "HEAD"),
        "source": source,
        "columns": ["hours", *ARBORS, "and x and y of each of the five contacts"],
        "cases": cases,
    }
    print(json.dumps(out).replace('"cases": [', '"cases": [\n').replace(', {"name"', ',\n{"name"').replace("]]}]}", "]]}\n]}"))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]))
