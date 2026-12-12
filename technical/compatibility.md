# Compatibility

## Target platform

| Item | Value |
|---|---|
| Game | **Minecraft: Java Edition 1.21.4** |
| Data version | **4189** |
| Edition | Java only — **not** Bedrock, not Pocket, not console |
| Schematic format | **Sponge Schematic v2** (`.schem`, gzip-compressed NBT) |
| Block states used | 187 (131 distinct block types) |
| Entities in file | 173 hopper minecarts (collection rails) |
| Block entities in file | 955 (signs, chests) |
| Mods required to *use* it | none — vanilla blocks only |

No modded blocks, no custom items, no data packs. Every block is a 1.21.4 vanilla block state.

---

## Schematic format support

| Tool | Support | Notes |
|---|---|---|
| **WorldEdit 7.2 / 7.3** | ✅ reference | `//schem load <name>` then `//paste`. Tested format-wise by our own v2 reader/writer round-trip. |
| **FAWE** | ✅ | Same commands, much faster on 3.7 M blocks. |
| **Litematica** | ⚠️ likely | Litematica reads Sponge `.schem` through its schematic manager, but this file was not tested there. Use `//paste` if in doubt. |
| **Axiom / Building Gadgets / Amulet** | ⚠️ untested | These accept `.schem` variants; the file is spec-conformant v2, so they should load, but we make no claim. |
| **MCEdit / old tools** | ❌ | Pre-v2, cannot read this file. |
| **Bedrock structure blocks** | ❌ | Different format (`.mcstructure`). A conversion via a third-party tool would lose block states and sign text. |
| **Minecraft 1.20.x or older** | ⚠️ | Will load, but newer block states (e.g. 1.21 variants) may be substituted or rejected. Use 1.21.4. |
| **Minecraft 1.21.5+** | ⚠️ | DataVersion 4189 may trigger an upgrade prompt; block states are stable but sign NBT may migrate. |

### Checks performed on the file itself

* gzip container valid; NBT root parses; `Version=2`, `DataVersion=4189`;
* `Width/Height/Length = 320/122/320`; `BlockData` decodes to exactly 12,492,800 varints;
* every palette index is inside the palette; every state string is well formed, with legal property
  names/values in alphabetical order;
* every block entity sits on a block that can carry it;
* full round-trip: our writer → our reader → identical dimensions and palette.

---

## Mechanic-by-mechanic: Java vs Bedrock

Every farm in this build was designed against **Java 1.21.4** behaviour. The table lists the mechanics
that actually differ, so you know what breaks on Bedrock or on a heavily modified server.

| Mechanic | Used in | Java 1.21.4 | Bedrock / caveats |
|---|---|---|---|
| Villager panic → iron golem summon | A1 iron farm | ✅ works, needs 3 villagers + beds + a *zombified villager* | ❌ Bedrock villagers do not panic-summon; the farm will not work |
| Lava blade on wall signs | iron farm, mob drop | ✅ signs have no collision, hold lava, drops fall through | ✅ same, but check server plugins that alter sign collision |
| Observer → dust → piston | cane, cactus, bamboo, kelp, melon, pumpkin | ✅ | ✅ mostly, piston/observer timing quirks differ |
| Hopper minecart collecting through a block | crop bays | ✅ | ✅ |
| Hopper chain throughput | every farm | 1 item / 8 game ticks per hopper | same, but long chains are the bottleneck — that is why every chain ends in a chest, not a single hopper |
| Bubble elevator (soul sand up / magma down) | 4 plaza lifts | ✅ | ⚠️ works, but column height limits differ |
| Waterlogged wall signs holding water | kelp/cane columns | ✅ | ✅ |
| Slime chunk spawning | L1 slime room | ✅ only in slime chunks (F3+G) | ⚠️ seed-dependent, different algorithm |
| Mob spawning in dark rooms | C2 towers | ✅ needs a player within 128 blocks | ⚠️ Bedrock spawn rules differ (light level 0 vs 7) |
| Villager professions/workstations | B3 hall | ✅ | ✅ |
| Dripstone lava refill | C1 lava works | ✅ slow, manual collection | ✅ |
| Beacon beam | HQ roof | ✅ needs a pyramid (built) | ✅ |
| Smithing table / netherite upgrade | HQ forge | ✅ 1.20+ smithing templates apply | ✅ |

### Server settings that change behaviour

| Setting | Effect on this base |
|---|---|
| `simulation-distance` (or spigot `view-distance`) | Below 8: mob farms and redstone stop when you are not close. The AFK spots are all within 60 blocks. |
| `mob-spawning: false` / `gamerule doMobSpawning false` | Iron farm, mob towers and slime room produce nothing. |
| `spawn-limits` / paper `mob-spawn-range` | Lower values reduce mob tower output proportionally. |
| `hopper-transfer-cooldown` (paper) | Raise it and hopper buses slow down; nothing breaks. |
| Plugins that disable redstone in unloaded chunks | Lifts and farm circuits idle; nothing is destroyed. |
| `keep-inventory` / `keepInventory` | No effect on the build. |

---

## Performance profile

* **3,693,453 blocks**, of which **2,779,308 are the deepslate underground mass**. Pasting is the heavy
  moment (1–5 min vanilla WorldEdit, seconds with FAWE).
* **1,255 hoppers.** Vanilla caps hopper ticking per chunk; they are idle unless they contain items.
* **3,907 chests, 955 block entities.** Chests are cheap; signs are cheaper.
* **173 hopper minecarts** — the most entity-heavy part of the build. If your server dislikes entities,
  `/kill @e[type=hopper_minecart]` and let the hopper under each rail do the collecting (the cart is the
  through-block pickup; without it, items on the block above the hopper are not picked up).
* **No always-on redstone clocks anywhere.** Eight lever-controlled farm circuits, all default-off.
* **Lighting:** 2,290 light sources (lanterns, sea lanterns, glowstone, lava, campfires) across
  3.69 M blocks — enough to keep the interiors spawn-proof along routes, but a few corners will want a
  torch after pasting.

---

## Known rendering/consumer quirks

* **Sign text** is stored as 1.20+ components (`front_text.messages` JSON strings), which is what 1.21.4
  expects. Tools that only read the old `Text1..Text4` tags will show blank signs.
* **Chests are empty** — no loot tables. Fill them yourself, or they will fill from the farms.
* **Villagers, animals, bees are not included.** A schematic cannot ship live, linked, professed
  villagers. Population instructions are in the farm guide.
* **The 13 crops** include district and level slices cut from the same build, so they can be pasted on
  their own and still align with each other.
