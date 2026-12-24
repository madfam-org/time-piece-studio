#!/usr/bin/env python3
"""gen.py [slug ...]: turn specs/<slug>.py into parts/<slug>/ (manifest, family.py, main.py, README, LICENSE).

A spec is a Python file of plain text blocks, so that both languages of every sentence stand side by side.
"""
import ast, importlib.util, json, re, shutil, sys, textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "parts"
COMMONS = HERE.parent / "clones/solid-hyperobjects"
spec_ = importlib.util.spec_from_file_location("inline_parts", COMMONS / "tools/inline_parts.py")
inline = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(inline)
TAIL = {"en": "\n\nOfficial Visualizer and Configurator: Yantra4D", "es": "\n\nVisualizador y configurador oficial: Yantra4D"}
NONE = {"en": " No unit has been built from it and nothing is claimed about how well it keeps time.",
        "es": " No se ha construido ninguna unidad con él y no se afirma nada sobre su exactitud."}
OPS = re.compile(r"[A-Za-z_]\w*")


def rows(text, n=None):
    for line in text.strip().split("\n"):
        line = line.strip()
        if line and not line.startswith("//"):
            yield [c.strip() for c in line.split("|")]


def two(a, b):
    return {"en": a, "es": b}


def num(s):
    return int(s) if re.fullmatch(r"-?\d+", s) else float(s)


def params(text):
    groups, out = [], []
    for r in rows(text):
        if r[0].startswith("#"):
            groups.append({"id": r[0][1:].strip(), "label": two(r[1], r[2])}); continue
        name, default, span, en, es, ten, tes = r[:7]
        unit = "mm"
        if default.endswith("°"): unit, default = "deg", default[:-1]
        elif default.endswith("#"): unit, default = None, default[:-1]
        lo, rest = span.split(".."); hi, step = rest.split("/")
        p = {"id": name, "type": "slider", "default": num(default), "min": num(lo), "max": num(hi), "step": num(step),
             "group": groups[-1]["id"], "label": two(en, es), "tooltip": two(ten, tes)}
        if unit: p["unit"] = unit
        out.append(p)
    return groups, out


def uses(code, modes, names):
    """Which parameters each mode reads, through every function and every derived value."""
    tree = ast.parse(code); reads = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            reads[node.name] = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                for n in ast.walk(t):
                    if isinstance(n, ast.Name): reads.setdefault(n.id, set()).update(
                        x.id for x in ast.walk(node.value) if isinstance(x, ast.Name))
        elif isinstance(node, (ast.If, ast.For)):
            inner = {x.id for x in ast.walk(node) if isinstance(x, ast.Name)}
            for x in ast.walk(node):
                if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store): reads.setdefault(x.id, set()).update(inner)
    out = {}
    for m in modes:
        seen, todo = set(), [m]
        while todo:
            k = todo.pop()
            if k in seen: continue
            seen.add(k); todo += list(reads.get(k, ()))
        out[m] = {n for n in names if n in seen}
    return out


def build(slug):
    s = {}; exec((HERE / f"specs/{slug}.py").read_text(), s)
    g = lambda k, d="": s.get(k, d)
    groups, ps = params(s["PARAMS"]); names = [p["id"] for p in ps]
    code = textwrap.dedent(s["CODE"]).strip("\n")
    modes = [dict(zip(("id", "en", "es", "color", "wen", "wes"), r)) for r in rows(s["MODES"])]
    read = uses(code, [m["id"] for m in modes], names)
    for p in ps:
        vis = [m["id"] for m in modes if p["id"] in read[m["id"]]]
        if not vis: sys.exit(f"{slug}: {p['id']} is a dead slider")
        if len(vis) < len(modes): p["visible_in_modes"] = vis
    rules = []
    for line in g("RULES").strip().split("\n"):
        if not line.strip(): continue
        e, en, es = [x.strip() for x in line.split(";;")]
        ids = [n for n in dict.fromkeys(OPS.findall(e))]
        bad = [n for n in ids if n not in names]
        if bad: sys.exit(f"{slug}: rule reads {bad}: {e}")
        if len(e) > 256 or len(re.findall(r"[A-Za-z_]\w*|[\d.]+|&&|\|\||[<>=!]=|.", e.replace(" ", ""))) > 128: sys.exit(f"{slug}: rule too long: {e}")
        rules.append({"expression": e, "message": two(en, es), "severity": "error", "applies_to": ids})
    presets = []
    for r in rows(g("PRESETS")) if g("PRESETS").strip() else []:
        vals = {k.strip(): num(v.strip()) for k, v in (x.split("=") for x in r[4].split(","))} if len(r) > 4 and r[4] else {}
        for k in vals: assert k in names, (slug, r[0], k)
        presets.append({"id": r[0], "mode": r[1], "label": two(r[2], r[3]), "values": vals})
    env = {p["id"]: p["default"] for p in ps}
    for label, over in [("defaults", {})] + [(q["id"], q["values"]) for q in presets]:
        for r in rules:
            if not holds(r["expression"], {**env, **over}): sys.exit(f"{slug}: {label} breaks: {r['expression']}")
    ifs = [{"id": r[0], "label": two(r[1], r[2]), "geometry_type": r[3], "standard": "internal",
            "parameters": [x.strip() for x in r[4].split(",")], **({"compatible_with": [x.strip() for x in r[5].split(",")]} if len(r) > 5 else {})}
           for r in rows(s["IFACES"])]
    for i in ifs:
        for x in i["parameters"]: assert x in names, (slug, x)
    d = s["DESC"]; claim = g("NOTIME", True); none = NONE if claim is True else {"en": " No unit has been built from it" + (" and nothing is claimed about how much water it keeps out." if claim else "."), "es": " No se ha construido ninguna unidad con él" + (" y no se afirma nada sobre cuánta agua detiene." if claim else ".")}
    size = s.get("VIEW", 110)
    man = {"project": {"name": s["NAME"][0], "slug": slug, "version": "1.0.0",
             "attribution": {"author": "Innovaciones MADFAM", "license": "CERN-OHL-W-2.0"}, "engine": "cadquery", "force_backend": True,
             "difficulty": "advanced", "description": two(d[0] + none["en"] + TAIL["en"], d[1] + none["es"] + TAIL["es"]),
             "thumbnail": f"/projects/{slug}.webp", "tags": s["TAGS"] + ["horology", "hyperobject", "commons"], "hyperobject": {"is_hyperobject": True}},
           "modes": [{"id": m["id"], "label": two(m["en"], m["es"]), "scad_file": "main.py", "cq_file": "main.py", "parts": [m["id"]],
                      "estimate": {"base_time": 10, "per_unit": 2, "per_part": 10}} for m in modes],
           "parts": [{"id": m["id"], "label": two(m["en"], m["es"]), "render_mode": i, "color": m["color"]} for i, m in enumerate(modes)],
           "parameter_groups": groups, "parameters": ps, "presets": presets, "constraints": rules,
           "camera_views": [{"id": "iso", "label": two("Isometric", "Isométrica"), "position": [size * .6, -size * .7, size * .7]},
                            {"id": "front", "label": two("Front", "Frontal"), "position": [0, 0, size * 1.3]}],
           "export_formats": ["stl", "3mf", "step", "glb", "gltf", "obj"],
           "estimate_constants": {"base_time": 10, "per_unit": 2, "per_part": 10, "fn_factor": 32, "wasm_multiplier": 4, "warning_threshold_seconds": 90},
           "hyperobject": {"domain": s.get("DOMAIN", "industrial"), "cdg_interfaces": ifs,
             "material_awareness": {"shrinkage_compensation": False, "recycled_material_toggle": False, "tolerance_by_material": False},
             "societal_benefit": two(*s["BENEFIT"]), "commons_license": "CERN-OHL-W-2.0"},
           "verification": {"stages": {"geometry": {"checks": {"watertight": {"enabled": True}, "body_count": {"enabled": True, "expected": 1}}}}}}
    if g("BODIES"):
        man["verification"]["mode_overrides"] = {m: {"part_overrides": {m: {"geometry.body_count": {"expected": n}}}} for m, n in s["BODIES"].items()}
    dest = OUT / slug; (dest / "docs").mkdir(parents=True, exist_ok=True)
    (dest / "project.json").write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n")
    lic = HERE / "LICENSE.cern"; shutil.copy(lic, dest / "LICENSE")
    reads = "\n".join(f"{p['id']} = {'float' if p.get('unit') else 'int'}(PARAM(lambda: {p['id']}, {p['default']}))" for p in ps)
    wrap = lambda t: textwrap.fill(" ".join(t.split()), 98)
    table = "\n".join(f"  - {m['id']}: {m['wen'][0].lower() + m['wen'][1:]}" for m in modes)
    parts = s.get("PARTS", "clock_wheels")
    fam = f'''"""
{s["NAME"][0]} — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

{wrap(s.get("ABOUT", d[0]))}

Parts:
{table}

{wrap("Model frame: " + s["FRAME"][0])}

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write {slug}`.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import math

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "{modes[0]['id']}"))
{reads}

# inline-parts: {parts}

{code}


MAKERS = {{{", ".join(f'"{m["id"]}": {m["id"]}' for m in modes)}}}
result = MAKERS.get(target_part, {modes[0]["id"]})()
'''
    (dest / "family.py").write_text(fam)
    (dest / "main.py").write_text(inline.generate(OUT, slug))
    f = lambda x: "%g" % x; unit = {"mm": " mm", "deg": "°", None: ""}
    def tab(l):
        h = {"en": "| Parameter | Default | Range | Meaning |", "es": "| Parámetro | Valor | Rango | Significado |"}[l]
        return h + "\n| --- | ---: | --- | --- |\n" + "\n".join(
            f"| `{p['id']}` | {f(p['default'])} | {f(p['min'])}–{f(p['max'])}{unit[p.get('unit')]} | {p['label'][l]}: {p['tooltip'][l][0].lower() + p['tooltip'][l][1:]} |" for p in ps)
    fit = s["FIT"]
    (dest / "docs/README.md").write_text(f'''# {s["NAME"][0]}

{" ".join(d[0].split())}

**Unmeasured.** No unit has been built from this cartridge. {"Nothing here is a claim about how well it keeps time." if claim is True else "Nothing here is a claim about how much water it keeps out." if claim else ""}

| Mode | What it is |
| --- | --- |
{chr(10).join(f"| `{m['id']}` | {m['wen']} |" for m in modes)}

The frame: {" ".join(s["FRAME"][0].split())}

## How the parts go together

{textwrap.dedent(fit[0]).strip()}

## Parameters

{tab("en")}

## Reproduction

```sh
y4d-spec check ./{slug} --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` ({", ".join(f"`{x}`" for x in parts.split())}).

## En español

{" ".join(d[1].split())}

**Sin medir.** No se ha construido ninguna unidad con este cartucho. {"Nada de lo que se dice aquí es una afirmación sobre su exactitud." if claim is True else "Nada de lo que se dice aquí es una afirmación sobre cuánta agua detiene." if claim else ""}

| Modo | Qué es |
| --- | --- |
{chr(10).join(f"| `{m['id']}` | {m['wes']} |" for m in modes)}

El marco: {" ".join(s["FRAME"][1].split())}

### Cómo van juntas las piezas

{textwrap.dedent(fit[1]).strip()}

{tab("es")}
''')
    return man


def holds(e, env):
    e = e.replace("&&", " and ").replace("||", " or ")
    e = re.sub(r"!(?!=)", " not ", e)
    return bool(eval(e, {"__builtins__": {}}, env))


if __name__ == "__main__":
    for slug in sys.argv[1:] or sorted(p.stem for p in (HERE / "specs").glob("*.py")):
        m = build(slug); n = (OUT / slug / "family.py").read_text().count("\n")
        print(slug, len(m["modes"]), "modes", len(m["parameters"]), "params", len(m["constraints"]), "rules", n, "lines")
