#!/usr/bin/env python3
"""Write the motion that the lever law is tested against, from one clean checkout of the Commons.

    python3 scripts/lever-reference.py <commons checkout> > packages/motion/test/reference/lever.json

The checkout must be a clean one at the commit to pin. The Commons' proof moves the real outlines of the wheel, the
lever and the roller through this same motion and measures that they never overlap, so a law that agrees with the
reference is the one the shapes were proved with. Needs Python only: no CAD library is loaded.
"""
import json
import runpy
import subprocess
import sys
from pathlib import Path

KEYS = ("teeth", "outer_dia", "tooth_width", "swing", "lock", "tooth_lift", "drop", "draw", "balance_lift", "fork_length", "pin_dia", "play")
EVERY = 4  # of the proof's 241 steps


def main(commons: Path) -> None:
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(commons), *args], check=True, capture_output=True, text=True).stdout.strip()

    if git("status", "--porcelain"):
        raise SystemExit("the checkout has changes: the commit would not say what was read")
    source = "tools/escapement/verify_lever.py"
    proof = runpy.run_path(str(commons / source), run_name="reference")
    cases = []
    for name, given in proof["CASES"].items():
        parts = {**proof["DEFAULTS"], **given}
        law = proof["Law"](parts)
        motion = list(law.period())
        last = len(motion) - 1
        cases.append({
            "name": name,
            "parts": {k: parts[k] for k in KEYS},
            "lever_arbor": round(law.D, 9),
            "staff": round(law.D + law.S, 9),
            "motion": [
                [round(i / last, 9), *(round(angle, 9) for angle in motion[i][1:4]), len(motion[i][4])]
                for i in range(0, last + 1, EVERY)
            ],
        })
    if not cases:
        raise SystemExit("the proof has no case: nothing was read")
    out = {
        "from": "https://github.com/madfam-org/solid-hyperobjects",
        "commit": git("rev-parse", "HEAD"),
        "source": source,
        "swing": proof["SWING"],
        "columns": ["phase", "balance", "lever", "wheel", "contacts"],
        "cases": cases,
    }
    text = json.dumps(out)
    print(text.replace('"cases": [', '"cases": [\n').replace(', {"name"', ',\n{"name"').replace("]}]}", "]}\n]}"))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]))
