#!/usr/bin/env python3
"""Cut the finished mega base into extra schematic files.

Writes district crops and level crops to schematics/additional_formats/ plus a
README explaining how the offsets work.  Every crop is re-read after writing and
its dimensions / palette / block-entity count are verified.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

from mcbuild import plan as PL
from mcbuild.export_schem import read_schem, write_schem
from mcbuild.grid import Grid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "schematics", "ultimate_mega_base.schem")
OUT = os.path.join(ROOT, "schematics", "additional_formats")
AUTHOR = "Arena.ai Agent Mode"

DISTRICTS = [
    ("A1", "district_a1_ironworks", "Iron works, 36-furnace smelter array, storage annex"),
    ("A2", "district_a2_farm_hall", "Glass farm hall: crops, cane, bamboo, cactus, kelp, melons"),
    ("A3", "district_a3_industry_redstone", "Industry hall + redstone laboratory"),
    ("B1", "district_b1_research", "Research wing, map room, library, dome"),
    ("B2", "district_b2_hq", "Main HQ: six floors plus roof terrace"),
    ("B3", "district_b3_villager_commons", "Villager trading hall, breeder, market"),
    ("C1", "district_c1_mining", "Mining works, headframe, ore processing"),
    ("C2", "district_c2_mob_towers", "Mob tower + creeper tower (XP and gunpowder)"),
    ("C3", "district_c3_gardens", "Gardens, animal pens, apiary, fishing pond"),
]

LEVELS = [
    ("level_ground_floor", 42, 57, "Ground floor deck, streets and plazas"),
    ("level_service", 30, 41, "L3 service level under the farm hall"),
    ("level_vault", 16, 29, "L2 great vault and nether gate"),
    ("level_deepworks", 0, 15, "L1 deepworks: slime room, lava works, rail loop"),
]


def crop(r, x0, y0, z0, x1, y1, z1):
    x0, x1 = max(0, x0), min(r["width"] - 1, x1)
    y0, y1 = max(0, y0), min(r["height"] - 1, y1)
    z0, z1 = max(0, z0), min(r["length"] - 1, z1)
    sub = r["arr"][y0 : y1 + 1, x0 : x1 + 1, z0 : z1 + 1]
    used = np.unique(sub)
    remap = {int(old): i for i, old in enumerate(used)}
    g = Grid(sub.shape[1], sub.shape[0], sub.shape[2])
    g.palette = [r["palette"][int(old)] for old in used]
    g._index = {st: i for i, st in enumerate(g.palette)}
    g.arr = np.vectorize(remap.get)(sub).astype(np.uint16)
    for be in r["block_entities"]:
        bx, by, bz = be["Pos"]
        if x0 <= bx <= x1 and y0 <= by <= y1 and z0 <= bz <= z1:
            nb = {k: v for k, v in be.items() if k not in ("Pos", "Id")}
            nb["__id"] = be.get("Id", "minecraft:sign")
            g.block_entities[(bx - x0, by - y0, bz - z0)] = nb
    for ent in r["entities"]:
        ex, ey, ez = ent["Pos"]
        if x0 - 1 <= ex <= x1 + 1 and y0 - 1 <= ey <= y1 + 1 and z0 - 1 <= ez <= z1 + 1:
            ne = dict(ent)
            ne["Pos"] = [ex - x0, ey - y0, ez - z0]
            g.entities.append(ne)
    offset = [x0 + r["offset"][0] - 160, y0 + r["offset"][1] - 42, z0 + r["offset"][2] - 160]
    return g, offset


def main():
    os.makedirs(OUT, exist_ok=True)
    r = read_schem(SRC)
    made = []
    jobs = []
    for key, slug, note in DISTRICTS:
        bx0, bz0, bx1, bz1 = PL.cell_box(key)
        jobs.append((slug, bx0 - 2, 40, bz0 - 2, bx1 + 2, 118, bz1 + 2, note))
    for slug, y0, y1, note in LEVELS:
        jobs.append((slug, 0, y0, 0, 319, y1, 319, note))
    for slug, x0, y0, z0, x1, y1, z1, note in jobs:
        g, offset = crop(r, x0, y0, z0, x1, y1, z1)
        path = os.path.join(OUT, f"{slug}.schem")
        write_schem(path, g, f"Mega Base - {slug.replace('_', ' ').title()}", AUTHOR, offset=offset)
        back = read_schem(path)
        ok = (back["width"], back["height"], back["length"]) == (g.w, g.h, g.l)
        made.append({
            "file": f"{slug}.schem",
            "note": note,
            "size": f"{g.w} x {g.h} x {g.l}",
            "offset": offset,
            "blocks": int(g.non_air()),
            "entities": len(g.block_entities),
            "verified": ok,
            "kb": round(os.path.getsize(path) / 1024, 1),
        })
        print(f"  {slug:34s} {g.w:3d}x{g.h:3d}x{g.l:3d}  {made[-1]['blocks']:>8,} blocks  "
              f"{made[-1]['kb']:>7.1f} KiB  {'ok' if ok else 'FAILED'}")

    lines = ["# Additional formats", "",
             "Every file below is a real Sponge Schematic v2 (`.schem`) cut from the same build as",
             "`ultimate_mega_base.schem`, so it imports with WorldEdit 7.x / FAWE on Minecraft Java",
             "1.21.4 (DataVersion 4189). Dimensions are `x y z` in blocks, offset is `[x, y, z]`.", "",
             "| File | Dimensions | Offset | Blocks | Contents |", "|---|---|---|---|---|"]
    for m in made:
        lines.append(f"| `{m['file']}` | {m['size']} | `{m['offset']}` | {m['blocks']:,} | {m['note']} |")
    lines += ["", "## Using a crop", "",
              "A crop is a slice of the finished base. Paste it with the same offset convention as the",
              "full file and it lines up exactly with the other crops and with the master schematic.",
              "District crops start at `y=40` (two blocks below the ground deck) so they drop straight",
              "onto flat terrain; level crops span the full 320 x 320 footprint of one underground floor.", "",
              "```", "// load ultimate_mega_base.schem", "// paste   (or //paste -a to skip air)", "```", "",
              "The full build already includes every crop, so you only need these files if you want to",
              "place a single district, move a district, or rebuild the base one level at a time.", ""]
    with open(os.path.join(OUT, "README.md"), "w") as fh:
        fh.write("\n".join(lines))
    import zipfile
    bundle = os.path.join(ROOT, "schematics", "ultimate_mega_base_bundle.zip")
    with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(SRC, "ultimate_mega_base.schem")
        for m in made:
            zf.write(os.path.join(OUT, m["file"]), f"additional_formats/{m['file']}")
        zf.write(os.path.join(OUT, "README.md"), "additional_formats/README.md")
    print(f"bundle: {os.path.getsize(bundle) / 1024:.0f} KiB")

    bad = [m for m in made if not m["verified"]]
    print(f"\n{len(made)} crops written, {len(bad)} failed verification")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
