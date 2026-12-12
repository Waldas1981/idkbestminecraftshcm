# Installation

Everything you need to place `ultimate_mega_base.schem` in a Minecraft **Java Edition 1.21.4** world.

---

## 1. Requirements

| Requirement | Detail |
|---|---|
| Minecraft | **Java Edition 1.21.4** (schematic `DataVersion 4189`). 1.21–1.21.4 will load it; older versions may reject newer block states. |
| Loader | Vanilla server, Fabric, Forge or NeoForge — anything that can run WorldEdit |
| Plugin/mod | **WorldEdit 7.2.x or 7.3.x**, or **FAWE** (FastAsyncWorldEdit) |
| Storage | 80 KB for the master file; 224 KB for everything in `schematics/` |
| RAM | Give the server 4 GB+ for the master paste |
| World type | Any **overworld**; the build expects solid ground under it (see §5) |

Optional but recommended: FAWE (much faster paste), and a backup of the world before pasting.

---

## 2. Install WorldEdit

**Single-player (Fabric/Forge/NeoForge)**

1. Install the matching Fabric/Forge/NeoForge loader for 1.21.4.
2. Download WorldEdit for 1.21.4 and drop the jar into `.minecraft/mods/`.
3. Start the game once, then quit — WorldEdit creates its folders.

**Paper/Spigot server**

1. Drop `worldedit-bukkit-7.x.jar` into `plugins/`.
2. Restart. `/we version` should answer with a 7.x build.

---

## 3. Copy the schematic

Put the file where WorldEdit looks for schematics:

| Setup | Folder |
|---|---|
| Single player (Fabric/Forge) | `.minecraft/config/worldedit/schematics/` |
| Bukkit/Paper/Spigot | `plugins/WorldEdit/schematics/` |
| Client with WorldEditCUI only | not needed — CUI is display only |

Not sure? Run `/schem list` in game; WorldEdit prints the folder path it is using.

The `.schem` extension must stay as it is. Do not unzip it (the gzip container *is* the format).

---

## 4. Paste it

1. Go to the world and the spot you want. **Fly to the height you want the ground deck to be** — the
   paste puts the ground floor at your feet, 160 blocks west and 160 blocks north of you.
   * Tip: stand at y=64 above flat ground, then `//paste`, and the base's street level will be y=64.
2. Load and paste:

   ```
   //schem load ultimate_mega_base
   //paste
   ```

3. Do **not** use `//paste -a` (skip air). The underground is carved out of a solid rock mass that is
   part of the schematic; `-a` would leave the original terrain inside the rooms.
4. Wait. Plain WorldEdit on 3.7 M blocks takes 1–5 minutes and freezes the server tick during the paste;
   FAWE takes seconds. On a server, warn players or paste while nobody is building.

### Pasting in slices (recommended for weak machines)

```
//schem load level_deepworks      // y 0–15
//paste
//schem load level_vault          // y 16–29
//paste
//schem load level_service        // y 30–41
//paste
//schem load level_ground_floor   // y 42–57
//paste
```

Every crop in `schematics/additional_formats/` keeps the same offset convention, so the slices line up
exactly. District crops (e.g. `district_b2_hq`) can be pasted alone if you only want one building.

### Undo

`//undo` after a paste of this size is possible but expensive. Take a world backup first; it is faster.

---

## 5. Where to paste it

* **Flat world / superflat** — paste at y=42 so the foundation (y 0–3 of the schematic) sits on the
  bedrock-ish layer, or anywhere and accept a floating base.
* **Normal survival world** — pick a flat area at least 340 × 340. Stand on the ground; the foundation
  will bury itself into the terrain. Anything the base overlaps is replaced.
* **Ocean / void** — the base is self-supporting (it has its own floor), but you get open edges.
  Recommended: build a 320 × 320 platform first.
* **Existing builds** — the paste overwrites everything inside its 320 × 122 × 320 box. Clear the area
  or paste somewhere else.

The perimeter wall is 8 blocks thick and 12 high; the four street ends are the only openings, each with
a gate. The base does not need a specific biome, but a plains/forest biome matches the lawns.

---

## 6. First-visit checklist

1. **Light the place up if you play survival.** Interiors are lit with lanterns and sea lanterns, but a
   freshly pasted build always has a few dark corners. `/light` (FAWE) or a torch sweep fixes it.
2. **Check the four lift pools** in the plazas (around x/z 103 and 215). Soul sand rises, magma sinks.
3. **Load the farms**: each farm's sign tells you where to put the input items. Iron farm, crops and
   mob towers need a few minutes and a player nearby to start producing.
4. **Set your spawn/bed** in the HQ living quarters (floor 4, y 67) or the guest suites.
5. **Read `documentation/farm_guide.md`** before trusting any rate — it lists the AFK spot for each farm.

---

## 7. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `Schematic not found` | Wrong folder. Run `/schem list` and put the file where WorldEdit says. |
| `Unknown block state` on load | Wrong Minecraft version. This build needs 1.21.4-era block states. |
| Paste works but is hollow/terrain-filled | You used `//paste -a`. Undo and paste without `-a`. |
| `The schematic contains blocks from a newer version` | WorldEdit is older than 1.21.4 support; use 7.3+. |
| Server crashes / OOM during paste | Paste the four level slices separately, or install FAWE, or raise `-Xmx`. |
| Lifts do not move you | You are standing on the glass rim, not in the water. Swim into the 2-wide column. |
| Iron farm does nothing | See the iron farm entry in the farm guide: villagers must link beds first, and the zombie must be a zombified villager. |
| Doors/signs have no text | You loaded with a tool that drops block entities (e.g. some Bedrock converters). Use WorldEdit/FAWE. |

---

## 8. Uninstalling

Break it, or `/schem load` + `//paste` something else over it. The base leaves no lingering entities
apart from the 173 hopper minecarts in the collection rails (kill them with
`/kill @e[type=hopper_minecart]` if you want them gone).
