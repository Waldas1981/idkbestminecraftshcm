#!/usr/bin/env python3
"""Build the Ultimate Minecraft Mega Base and write every deliverable.

Usage:  python3 tools/build_megabase.py [--no-render]
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


from mcbuild import districts_a, districts_b, hq, plan as PL, site, underground
from mcbuild.export_schem import write_schem, read_schem
from mcbuild.grid import Grid, base_name
from mcbuild.render import render_iso, render_plan

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEM_DIR = os.path.join(ROOT, "schematics")
PREVIEW_DIR = os.path.join(ROOT, "previews")
MATERIAL_DIR = os.path.join(ROOT, "materials")

TITLE = "Minecraft Ultimate Mega Base"
AUTHOR = "Arena.ai Agent Mode"
DATA_VERSION = 4189


def build() -> Grid:
    t0 = time.time()
    g = Grid(PL.W, PL.H, PL.L)
    print("[1/4] site works")
    site.foundation(g)
    site.underground_mass(g)
    site.ground_deck(g)
    site.streets(g)
    site.underground_ring(g)
    site.junctions(g)
    site.perimeter(g)
    print("[2/4] underground")
    underground.great_vault(g)
    underground.nether_gate(g)
    underground.service_level(g)
    underground.deepworks(g)
    print("[3/4] districts")
    hq.build(g)
    districts_a.farm_hall(g)
    districts_a.research(g)
    districts_a.villager_commons(g)
    districts_b.ironworks(g)
    districts_b.industry(g)
    districts_b.mining(g)
    districts_b.mob_tower(g)
    districts_b.gardens(g)
    # every hopper must push into a container: add a chest where one is missing
    rep = repair_hoppers(g)
    if rep:
        print(f"      hopper repair: {rep} collection chests added")

    # glazing that starts on the ground slab gets a stone plinth course so every
    # doorway has a solid threshold rather than a glass step
    glass = g.state_id("minecraft:glass")
    layer = g.arr[PL.GROUND]
    layer[layer == glass] = g.state_id("minecraft:stone_bricks")
    print(f"      {g.non_air():,} non-air blocks, {len(g.palette)} palette states, {time.time() - t0:.1f}s")
    return g


def repair_hoppers(g: Grid) -> int:
    """Insert a chest in front of any hopper that would otherwise eject items."""
    from mcbuild.grid import base_name, state
    containers = {"minecraft:chest", "minecraft:trapped_chest", "minecraft:barrel", "minecraft:hopper",
                  "minecraft:furnace", "minecraft:blast_furnace", "minecraft:smoker", "minecraft:dropper",
                  "minecraft:dispenser", "minecraft:brewing_stand", "minecraft:ender_chest"}
    dirs = {"north": (0, 0, -1), "south": (0, 0, 1), "east": (1, 0, 0), "west": (-1, 0, 0),
            "down": (0, -1, 0), "up": (0, 1, 0)}
    added = 0
    for y in range(g.h):
        for x in range(g.w):
            for z in range(g.l):
                st = g.palette[g.arr[y, x, z]]
                if base_name(st) != "minecraft:hopper":
                    continue
                face = st.split("facing=")[1].split(",")[0].rstrip("]") if "facing=" in st else "down"
                dx, dy, dz = dirs[face]
                tx, ty, tz = x + dx, y + dy, z + dz
                if not g.inside(tx, ty, tz):
                    continue
                if base_name(g.get(tx, ty, tz)) in containers:
                    continue
                g.chest(tx, ty, tz, facing="north")
                added += 1
    return added


def materials(g: Grid, path: str):
    counts = g.base_counts()
    counts.pop("minecraft:air", None)
    total = sum(counts.values())
    rows = []
    for name, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        rows.append({
            "block": name.replace("minecraft:", ""),
            "block_id": name,
            "count": n,
            "shulker_boxes": (n + 1727) // 1728,
            "stacks": (n + 63) // 64,
        })
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["block", "block_id", "count", "shulker_boxes", "stacks"])
        w.writeheader()
        w.writerows(rows)
    return {"total_blocks": total, "types": len(rows), "rows": rows}


def main():
    render = "--no-render" not in sys.argv
    g = build()
    print("[4/4] export")
    x_off, y_off, z_off = g.trim()
    print(f"      trimmed origin {x_off, y_off, z_off} -> {g.w}x{g.h}x{g.l}")
    name = "ultimate_mega_base"
    info = write_schem(
        os.path.join(SCHEM_DIR, f"{name}.schem"), g, TITLE, AUTHOR,
        offset=(160, 42, 160), data_version=DATA_VERSION,
    )
    print(f"      wrote {name}.schem  raw={info['bytes_raw'] / 1e6:.1f} MB")
    m = materials(g, os.path.join(MATERIAL_DIR, "complete_material_list.csv"))
    print(f"      {m['total_blocks']:,} blocks across {m['types']} types")

    if render:
        print("      previews")
        ys = []
        render_iso(g, os.path.join(PREVIEW_DIR, "preview_overview.png"), scale=1.0,
                   title=f"{TITLE} - {g.w}x{g.h}x{g.l}")
        render_iso(g, os.path.join(PREVIEW_DIR, "preview_cutaway.png"), scale=1.0, y_max=57,
                   title="Cut-away at y=57 (ground floor)")
        render_iso(g, os.path.join(PREVIEW_DIR, "preview_hq.png"), scale=2.0,
                   x_range=(108, 212), z_range=(108, 212), y_min=34,
                   title="Central Headquarters")
        render_iso(g, os.path.join(PREVIEW_DIR, "preview_underground.png"), scale=1.2, y_max=PL.L2_CEIL,
                   title="Underground - vault level")
        render_plan(g, os.path.join(PREVIEW_DIR, "plan_ground.png"), y=PL.GROUND, cell=3,
                    title="Ground plan y=42")
        render_plan(g, os.path.join(PREVIEW_DIR, "plan_vault.png"), y=PL.L2_FLOOR, cell=3,
                    title="Vault level plan y=18")

    meta = {
        "name": TITLE,
        "dimensions": [g.w, g.h, g.l],
        "non_air": g.non_air(),
        "palette_states": len(g.palette),
        "data_version": DATA_VERSION,
        "materials_total": m["total_blocks"],
        "materials_types": m["types"],
        "entities": len(g.entities),
        "block_entities": len(g.block_entities),
    }
    with open(os.path.join(ROOT, "technical", "build_stats.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
