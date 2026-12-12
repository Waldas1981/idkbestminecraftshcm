# Core Wars implementation status (honest checklist)

**Delivery target:** a functioning host-installed vanilla datapack foundation for Java 26.3. No claim that the full user specification is complete.

## Implemented in source

| System | Status / behavior |
|---|---|
| Host-only multiplayer architecture | Implemented as a datapack; no joining-player mod requirement for game logic. |
| Match start / preparation / battle / timer end | Implemented: request needs at least two online players, random first/second team assignment, 45s preparation, 240s battle, tie-break by remaining core health. |
| Arena placement | Function builds symmetric 64×64 arena in x/z 0–63 at y 78–88, creates visible markers and teleports assigned teams; it does not alter the world's global spawn in the existing-world install. **This overwrites blocks within that exact box.** |
| Standalone world ZIP | `Core-Wars-World.zip` is a real Java save folder (level.dat + datapack), generated as a fresh superflat world. On first load, a world-only hook builds a compact lobby/training pad and sets spawn there; match start builds the arena. It is structurally packaged, but not runtime-opened in Minecraft here. |
| Cores | Scoreboard health 100 each; five damage per trigger hit at enemy core, 20 tick attack cooldown, notifications and reward; win completion guarded by match state. The core is not a block-break-protected entity: players must use the provided attack trigger. |
| Economy and purchases | Persistent world scoreboard coin balance, 1 coin/sec in battle, 5 per core hit, match rewards, four validated coin purchases and clamped +10 repairs. No crystal/shard economy yet. |
| Classes | Eight selectable vanilla-effect profiles with trade-offs. Switching clears class effects first. These are not bespoke models, progression trees or class-exclusive skills. |
| Abilities | Blink, heal, shield, overdrive, vanish, ground slam; 100-tick shared ability cooldown. Implemented with vanilla effects/particles. |
| Events | Five random 30s events, rolled at battle time 180/120/60. |
| UI | Clickable chat menu/shop/class/ability buttons, actionbar core health and remaining seconds. No K key/native GUI. |
| Art | Original 16×16 Ironblade and core icon pixel art. Ironblade uses the 26.3 item-definition `range_dispatch` on custom model data. No external assets. |
| Host and player records | Coin/win/loss scoreboard persistence. |

## Not implemented (do not infer otherwise)

- A highly decorated final lobby/tutorial, placed NPCs, deep training course, and multiple complete maps. The save ZIP contains a compact lobby/training pad plus one generated arena, not the full requested world design.
- Fabric/Forge/NeoForge mod, compiled JAR, native keybind/menu/HUD, client networking, custom renderer, complex 3D models, animated UI or custom sounds.
- Core block-damage interception/protection against manual mining; structure durability, boundary protection or automatic arena restoration. The generator only owns its explicitly reserved region.
- Kills/deaths/assists, match history/replay, reconnect flow, disconnect resolution, admin permission system beyond vanilla operator permissions.
- 100 functional distinct items, six rarities, crystals/coreshards, complete weapon/armor catalogs, 8 fully featured class kits, upgrades, crafting discoveries, mastery, bounties, crates, black market, 8 bosses, 20 events, cinematic sequences.
- Robust use on versions other than Java 26.3.

## Validation performed here

- Python static validator parses pack metadata and all JSON; verifies datapack function references resolve, expected objectives/functions exist, and archive inputs are present.
- `package.py` creates actual datapack/resource-pack/project ZIP archives.
- It is **not** possible to certify Minecraft runtime load, command parsing, texture appearance in-game, block/entity behavior, tick performance, or two-client synchronization without launching Minecraft 26.3. Those acceptance tests remain outstanding.

## Risks to test in-game before a public match

1. Confirm all commands and item component syntax load in a 26.3 world; `load.mcfunction` uses vanilla scoreboard/team setup, which may report harmless already-exists errors on `/reload`.
2. Test start with exactly two players and then a third player; current team assignment selects two arbitrary online players.
3. Test every clickable chat action and trigger-based equivalent.
4. Confirm core hit distances and once-per-second cooldown; scoreboard cores are the authoritative objective, not breakable blocks.
5. Confirm event timing and effect strengths, then tune in the function files.
6. Verify world backup and arena coordinates before running the arena function.
