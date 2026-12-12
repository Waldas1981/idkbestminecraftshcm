#!/usr/bin/env python3
"""Static packaging checks for the Core Wars 26.3 datapack and resource pack."""
from pathlib import Path
import json
import re
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DP = ROOT / "Data-Pack"
RP = ROOT / "Resource-Pack"
errors = []
checks = 0

def check(ok, message):
    global checks
    checks += 1
    print(f"{'PASS' if ok else 'FAIL'} {message}")
    if not ok:
        errors.append(message)

# Parse all JSON, not just the manifests.
json_files = list(DP.rglob("*.json")) + list(RP.rglob("*.json"))
json_ok = True
for path in json_files:
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        json_ok = False
        errors.append(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")
        print(f"FAIL Invalid JSON {path.relative_to(ROOT)}: {exc}")
check(json_ok, f"all {len(json_files)} JSON files parse")

try:
    dpm = json.loads((DP / "pack.mcmeta").read_text())["pack"]
    rpm = json.loads((RP / "pack.mcmeta").read_text())["pack"]
    check(dpm.get("pack_format") == 121 and dpm.get("min_format") == [121, 0] and dpm.get("max_format") == [121, 0], "data pack format targets Java 26.3 (121.0)")
    check(rpm.get("pack_format") == 97 and rpm.get("min_format") == [97, 1] and rpm.get("max_format") == [97, 1], "resource pack format targets Java 26.3 (97.1)")
except Exception as exc:
    check(False, f"pack metadata available: {exc}")

functions = {p.relative_to(DP / "data").with_suffix("").as_posix().replace("/function/", ":")
             for p in (DP / "data").rglob("*.mcfunction")}
# The namespace-to-location convention yields ids such as corewars:tick and minecraft:load.
refs = []
for p in DP.rglob("*.mcfunction"):
    for ns, name in re.findall(r"\bfunction\s+([a-z0-9_.-]+):([a-z0-9_./-]+)", p.read_text()):
        if ns == "corewars":
            refs.append((p, f"{ns}:{name}"))
missing = [(p, ref) for p, ref in refs if ref not in functions]
check(not missing, f"all {len(refs)} Core Wars function calls resolve" + (f" ({missing[:3]})" if missing else ""))

required = ["corewars:load", "corewars:tick", "corewars:menu", "corewars:match/start_ready",
            "corewars:match/attack", "corewars:match/check_cores", "corewars:shop/buy",
            "corewars:classes/select", "corewars:ability/use", "corewars:arena/build"]
for ref in required:
    check(ref in functions, f"required function exists: {ref}")

# Static guardrails for commands that have caused common datapack deployment failures.
cmd_errors = []
for path in (DP / "data/corewars/function").rglob("*.mcfunction"):
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "tellraw " in line:
            component = line.split("tellraw ", 1)[1].split(" ", 1)[1]
            try:
                json.loads(component)
            except Exception as exc:
                cmd_errors.append(f"{path.relative_to(ROOT)}:{lineno} tellraw JSON: {exc}")
        if line.startswith("fill "):
            parts = line.split()
            try:
                x1,y1,z1,x2,y2,z2 = map(int, parts[1:7])
                volume = (abs(x2-x1)+1)*(abs(y2-y1)+1)*(abs(z2-z1)+1)
                if volume > 32768:
                    cmd_errors.append(f"{path.relative_to(ROOT)}:{lineno} fill volume {volume} exceeds default command limit")
            except Exception as exc:
                cmd_errors.append(f"{path.relative_to(ROOT)}:{lineno} malformed fill: {exc}")
check(not cmd_errors, f"tellraw components parse and all fill commands stay within 32,768 blocks" + (f" ({cmd_errors[:3]})" if cmd_errors else ""))

for path in [DP / "data/minecraft/tags/function/load.json", DP / "data/minecraft/tags/function/tick.json",
             RP / "assets/corewars/textures/item/ironblade.png", RP / "assets/corewars/models/item/ironblade.json",
             RP / "assets/minecraft/items/iron_sword.json"]:
    check(path.is_file() and path.stat().st_size > 0, f"required asset exists: {path.relative_to(ROOT)}")

# Validate the Blockbench-importable Java item geometry and every texture reference.
model_path = RP / "assets/corewars/models/item/ironblade.json"
model_ok = True
try:
    model = json.loads(model_path.read_text(encoding="utf-8"))
    texture_paths = [value.split(":", 1) for key, value in model["textures"].items() if key != "particle"]
    for namespace, texture_path in texture_paths:
        model_ok = model_ok and (RP / "assets" / namespace / "textures" / (texture_path + ".png")).is_file()
    elements = model.get("elements", [])
    model_ok = model_ok and len(elements) >= 4
    for element in elements:
        model_ok = model_ok and len(element["from"]) == 3 and len(element["to"]) == 3
        model_ok = model_ok and all(0 <= a < b <= 16 for a, b in zip(element["from"], element["to"]))
        model_ok = model_ok and set(element["faces"]) == {"north", "south", "east", "west", "up", "down"}
except Exception:
    model_ok = False
check(model_ok, "Ironblade Blockbench-importable model has valid cuboids and all referenced textures")
item_definition_ok = False
try:
    definition = json.loads((RP / "assets/minecraft/items/iron_sword.json").read_text(encoding="utf-8"))["model"]
    item_definition_ok = (
        definition.get("type") == "minecraft:range_dispatch"
        and definition.get("property") == "minecraft:custom_model_data"
        and definition.get("index") == 0
        and definition.get("entries", [{}])[0].get("model", {}).get("model") == "corewars:item/ironblade"
        and (RP / "assets/corewars/models/item/ironblade.json").is_file()
    )
except Exception:
    item_definition_ok = False
check(item_definition_ok, "Java 26.3 item definition routes custom model data to the Ironblade geometry")

# Verify the standalone saves-folder world is a single-root save ZIP with installed pack.
world_zip = ROOT.parent / "Core-Wars-World.zip"
world_ok = world_zip.is_file()
if world_ok:
    try:
        with ZipFile(world_zip) as archive:
            names = archive.namelist()
            world_ok = archive.testzip() is None
            world_ok = world_ok and "Core Wars Arena/level.dat" in names
            world_ok = world_ok and "Core Wars Arena/level.dat_old" in names
            world_ok = world_ok and "Core Wars Arena/session.lock" in names
            world_ok = world_ok and "Core Wars Arena/icon.png" in names
            world_ok = world_ok and all(f"Core Wars Arena/{folder}/" in names for folder in ("data", "datapacks", "dimensions", "players", "playerdata", "region"))
            world_ok = world_ok and "Core Wars Arena/datapacks/CoreWarsWorld/pack.mcmeta" in names
            world_ok = world_ok and "Core Wars Arena/datapacks/CoreWarsWorld/data/corewars/function/world_setup.mcfunction" in names
            world_ok = world_ok and all(name.startswith("Core Wars Arena/") for name in names)
    except Exception:
        world_ok = False
check(world_ok, "Core-Wars-World.zip is CRC-valid and contains one saves-folder world with the world setup datapack")

print(f"\n{checks} checks, {len(errors)} failures")
sys.exit(1 if errors else 0)
