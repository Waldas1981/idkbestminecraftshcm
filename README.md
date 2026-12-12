# Minecraft Ultimate Mega Base

One connected, fully furnished mega base for **Minecraft Java Edition 1.21.4**, generated as a single
Sponge schematic: **320 × 122 × 320 blocks, 3,693,453 placed blocks, 131 materials, 187 block states,
955 block entities.** Nine districts, four underground levels, ~40 working farm and utility systems,
and a walkable route between every part of it.

![Isometric overview of the finished base](previews/preview_overview.png)

| | |
|---|---|
| **Minecraft version** | Java Edition **1.21.4** (`DataVersion 4189`) |
| **Edition** | Java only. Not Bedrock. Several farms rely on Java-only mechanics (see [compatibility](technical/compatibility.md)) |
| **Format** | Sponge Schematic **v2** (`.schem`, gzip). WorldEdit 7.2+/7.3, FAWE, or any v2-capable tool |
| **Dimensions** | 320 (X) × 122 (Y) × 320 (Z) = 12,492,800 cells |
| **Origin / offset** | `[160, 42, 160]` — paste so the ground deck lands on y=42 |
| **Download** | [`ultimate_mega_base.schem`](https://github.com/Waldas1981/idkbestminecraftshcm/raw/main/schematics/ultimate_mega_base.schem) (80 KB) · [all 13 crops + master as a zip](https://github.com/Waldas1981/idkbestminecraftshcm/raw/main/schematics/ultimate_mega_base_bundle.zip) (126 KB) |
| **Repository / release** | <https://github.com/Waldas1981/idkbestminecraftshcm> · [release v1.0.0](https://github.com/Waldas1981/idkbestminecraftshcm/releases/tag/v1.0.0) |
| **Licence** | MIT |

---

## What it is

A single structure, not a pack of buildings. A 3 × 3 grid of 96 × 96 blocks with 16-wide streets
between the cells; every district is entered from the street ring, and the four street intersections
are plazas with crossroads that also lead down into the underground works. The HQ at the centre is the
hub: surface districts on one side, the vault and deepworks on the other.

```
     z →        x = 0                                         x = 319
   z = 0    ┌─────────────┬──────────────┬─────────────┐
            │ A1 ironworks│ A2 farm hall │ A3 industry │
            │             │              │ + redstone  │
            ├─────────────┼──────────────┼─────────────┤
            │ B1 research │  B2  HQ      │ B3 villagers│
            │ + enchanting│  8 floors    │ + market    │
            ├─────────────┼──────────────┼─────────────┤
            │ C1 mining   │ C2 mob towers│ C3 gardens  │
            └─────────────┴──────────────┴─────────────┘
             streets at x/z 96–111 and 208–223, plazas at the four crossings
```

### Vertical layout

| y | Level | Contents |
|---|---|---|
| 0–3 | Foundation | Solid deepslate mass; the whole underground is carved out of it |
| 4–15 | **L1 Deepworks** | Slime room, lava works, deep store, ring rail line, emergency bunker |
| 18–29 | **L2 Great Vault** | Categorised chest aisles, secure vault, shulker bay, ender annex, nether gate |
| 32–41 | **L3 Service level** | Hopper buses, overflow storage, maintenance, service stair to the farm hall |
| 42 | Ground deck | Streets, plazas, pavements, four bubbling lift pools |
| 43–49 | HQ floor 1 | Great hall, reception, crafting bays, furnace hall, medical bay, stairs |
| 51–57 | HQ floor 2 | Categorised storage vault, brewing lab, survey room, potion store |
| 59–65 | HQ floor 3 | Bulk storage, shulker vault |
| 67–73 | HQ floor 4 | Living quarters: 12 bedrooms, lounges, galley |
| 75–81 | HQ floor 5 | Armoury, smithing bay, emergency kit |
| 83–89 | HQ floor 6 | Arcane wing (level-30 enchanting), map room |
| 91–97 | HQ floor 7 | Trophy hall / museum |
| 99–105 | HQ floor 8 | Guest suites |
| 107–113 | HQ floor 9 | Netherite works (forge + smithing) |
| 114–121 | Roof | Roof deck, beacon tower, roof access |

---

## Features

**HQ (B2, x 117–202 / z 117–202)** — 9 storeys plus a roof deck: great hall and info desk, 6-bay bulk
crafting, 36-furnace bank, enchantment room, medical bay, 12 bedrooms + respawn beds, galley, armoury,
smithing bay, level-30 enchanting wing with 15 shelves, potion nook, map room with a 35 × 35 floor map,
trophy hall, guest suites, netherite works, roof garden and beacon tower.

**Storage** — categorised storage vault (aisles A–H, sign-labelled chest walls), bulk barrel store,
shulker bay, secure iron-door vault, L2 great vault (20 categories), overflow store on L3, per-farm
collection chests. 3,907 chests and 516 bookshelves-worth of shelving.

**Automated farms** — iron farm (villager + zombie, lava blade), sugar cane, cactus, bamboo, kelp,
melon, pumpkin, wheat/carrot/potato/beetroot beds, tree plots, wool cells, chicken/beef/pork/mutton,
honey, slime, gunpowder, mob XP tower, villager trading hall (18 cells), villager breeder.

**Industry** — 12 furnace + 12 blast furnace + 12 smoker banks, ore processing, deep stone processing,
concrete works, hopper-bus item transport, redstone lab with 6 test benches, a master shut-off panel
with 8 kill switches (no always-on clocks anywhere in the build).

**Mining** — mine entrance with headframe and winding wheel, shaft to L1, ring rail line with powered
rails, ore store sorted by type, lava works, auto-smelting feed.

**Nether / End** — obsidian nether gate with airlock and lava moats, nether kit store, ender annex with
ender chests and a written End-prep checklist, ender chest points in the HQ and deepworks.

**Transport** — 16-wide street grid, four plaza crossroads with stair/lift access to all levels, four
express bubble lifts (soul-sand up / magma down) from the plaza to the deepworks, grand stair in the HQ
serving all 9 floors, minecart rail loop on L1.

**Security / defence** — 8-block perimeter wall with crenellations and lanterns, single gated main
entrances, emergency bunker with beds and supplies, emergency medical bay, secure vault with iron doors.

**Quality of life** — map room, trophy museum, beacon tower, gardens with koi pond and fishing dock,
apiary, pet/stable area, rooftop gardens on three districts.

---

## Install (short version)

1. Minecraft **Java 1.21.4**, a world, and **WorldEdit 7.2+/7.3** (or FAWE) on the server or in single
   player. Fabric/Forge/NeoForge all work.
2. Put `ultimate_mega_base.schem` in `config/worldedit/schematics/` (or your WorldEdit schematics
   folder — `/schem list` shows where it looks).
3. Stand where you want the base, then:
   ```
   //schem load ultimate_mega_base
   //paste
   ```
   The paste corner is 160 blocks west, 42 blocks down and 160 blocks north of where you stand, so the
   ground deck lands at your feet's y level + 0. **Stand at the height you want the ground floor.**
4. Wait. This is 3.7 million blocks: with FAWE it is seconds, with plain WorldEdit expect 1–5 minutes
   and a lag spike. `/fawe` users can add `-a` to skip nothing (see the note below) — do **not** use
   `//paste -a`, the underground is hollowed out of solid rock and air is part of the design.

Full walkthrough, world settings and troubleshooting: **[documentation/installation.md](documentation/installation.md)**.

The `.schem` files are committed to this repository and linked above with raw download links (the
release page `v1.0.0` carries the same notes and source snapshot).

---

## Verification status — read this

This project was **generated and checked by software, not played through in a running game.** What is
automated and repeatable (`python3 tools/validate.py`, 15 checks, 0 failures, 0 warnings):

* the file exists, is valid gzip, parses as Sponge v2, has all required keys;
* dimensions are exactly 320 × 122 × 320 and every block index is inside the palette;
* all 187 block states parse, use legal property names/values and alphabetical property order;
* all 955 block entities sit on a block that can carry them (signs on signs, etc.);
* **all 1,255 hoppers push into a container** — no farm can silently drop items on the floor;
* no water block touches a lava block anywhere (no accidental obsidian/cobble generation);
* a walking flood-fill from the north plaza reaches all nine districts on the ground floor;
* every listed farm component actually exists in the file (counts in
  [technical/qc_report.md](technical/qc_report.md)).

What is **not** verified, and is documented per farm in
**[documentation/farm_guide.md](documentation/farm_guide.md)**: production rates, redstone timing,
mob-spawn behaviour, villager linking, and chunk-loading/AFK behaviour. Those need a running world.
Each farm entry says exactly what to expect, where to AFK, and what still needs a manual check. Where a
mechanism is decorative or manual, it says so — there are no invented numbers in this repository.

---

## Known limitations

* **Java Edition only.** The iron farm (villager panic summon), the double-height flower/crop farms and
  the bubble lifts do not behave the same on Bedrock.
* **Huge paste.** 3.69 M blocks, 2.78 M of which are the solid deepslate foundation the underground is
  carved from. Use FAWE or paste in slices (`schematics/additional_formats/level_*.schem`).
* **Survival cost is enormous.** As a survival build the deepslate mass alone is ~43,000 stacks. Treat
  this as a creative/world-edit build or a template to carve into.
* **Mob tower and slime room need a spawn check.** Slimes only spawn in slime chunks; the room is built
  where a slime chunk is *likely* but the in-game check (`F3+G`) is required.
* **Automated mob farms are capped by simulation distance.** With the vanilla default (simulation
  distance 10, 128-block mob range) the towers work at the marked AFK spot; on a server with a lower
  simulation distance, rates drop or stop.
* **Some farms are manual by design** (wheat/carrot/potato/beetroot beds, fishing dock, tree plots) and
  are labelled as manual on their in-world signs.
* The wool/sheep pens have no verified automatic collection — shear by hand. Disclosed in the farm guide.

---

## Repository layout

```
README.md                                  this file
LICENSE                                    MIT
schematics/ultimate_mega_base.schem        the build (Sponge v2, gzip)
schematics/additional_formats/             13 verified crops: 9 districts + 4 levels, plus a README
previews/preview_overview.png              isometric render of the whole base
previews/preview_cutaway.png               cut-away at y=52 (ground floor interiors)
previews/preview_hq.png                    HQ close-up
previews/preview_underground.png           underground cut-away
previews/plan_ground.png                   flat plan of the ground deck
previews/plan_vault.png                    flat plan of the vault level
documentation/installation.md              WorldEdit install, paste, world settings, troubleshooting
documentation/building_guide.md            how the base is laid out, floor by floor, district by district
documentation/farm_guide.md                every farm: mechanism, AFK spot, collection, status
documentation/coordinates.md               every coordinate table and the full sign index
materials/complete_material_list.csv       every block with count, shulker boxes and stacks
technical/build_stats.json                 machine-readable build summary
technical/compatibility.md                 version/edition notes and mechanic-by-mechanic caveats
technical/qc_report.json / .md             the 15 automated checks and their results
technical/sign_index.txt                   all 955 in-world signs with their coordinates
tools/                                     the generator (Python) — rebuild the whole thing yourself
```

## Rebuilding it

Everything in this repository is generated by the code in `tools/` (pure Python, no Minecraft needed):

```bash
python3 tools/build_megabase.py      # schematic + material list + stats + previews (~25 s)
python3 tools/validate.py            # the 15 QC checks
python3 tools/make_formats.py        # district and level crops
```

`tools/mcbuild/plan.py` holds every coordinate in the build; change the palette or a district layout
there and re-run.

## Credits

Generated with the `mcbuild` toolkit in this repository (custom NBT writer, Sponge v2 exporter,
isometric renderer). Material palette: deepslate family with oxidised copper roofs and stone-brick
trim. No mods are required to use the schematic.
