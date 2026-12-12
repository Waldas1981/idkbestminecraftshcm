# CORE WARS — playable host-world foundation

**Target:** Minecraft Java Edition 1.21.4 · **Build type:** vanilla data pack + optional resource pack · **License:** MIT for project-authored files.

This is a real, installable first playable slice of Core Wars—not the full feature list from the brief. Its deliberate architecture is **data-pack-first**: the host installs the pack in an existing world; players join through the host's existing multiplayer setup with vanilla clients. Match state, team assignment, timers, purchases, core health and rewards are controlled by the world's server-side functions. No dedicated server, Fabric/Forge loader, or client mod is required for these mechanics.

> **Honest scope:** there is no compiled mod JAR, bespoke client HUD/keybind, finished custom world save, full custom 3D-model library, or 100-item catalog in this delivery. A datapack cannot add native client screens/keybinds or make vanilla clients render arbitrary custom geometry. The included UI is clickable chat; custom item visuals require the optional resource pack. The arena is generated in the installed world by a function. See [what works / what is not built](docs/STATUS.md).

## Included playable systems

- Two-team match flow: 45-second preparation, 240-second battle, timer-based sudden death and one-time win/loss rewards.
- An in-world generated 64×64 arena with two marked cores and spawn pads. Core health is an authoritative scoreboard value (100 each); attacking requires a trigger from within five blocks and has a one-second per-player cooldown.
- Coin balance, timed match income, core-hit rewards, shop purchases, and core repair with a health cap.
- Four functional shop purchases: 32 wool, Ironblade, golden apple, and +10 core repair.
- Eight class selections with distinct vanilla status-effect tradeoffs; six active abilities with cooldowns.
- Five scheduled random event types: Resource Frenzy, Darkness, Speed Rush, Core Repair, and Low Gravity.
- Persistent scoreboard balances and records in the world save; clickable chat controls; original pixel-art Ironblade texture/model override.

This is a small competitive foundation. It is **not** the complete ultimate-game specification: classes do not have bespoke class-only abilities, kills/deaths are not tracked, boss/bounty/mastery/replay systems are absent, and the arena does not intercept ordinary block breaking. Full explicit status is in the feature matrix.

## Install in an existing multiplayer world

1. Back up the world. The arena generator overwrites **x=0..63, z=0..63, y=78..88**. Move the build's coordinates in `Data-Pack/data/corewars/functions/arena/build.mcfunction` before using if that footprint is occupied.
2. Copy the `Data-Pack` folder into `<your-world>/datapacks/` (folder name may be changed).
3. Optional: install the `Resource-Pack` ZIP on each client, or use your host platform's resource-pack distribution. The pack changes the iron-sword model for the Ironblade; it is not needed for game logic.
4. Load the world and run `/reload` as an operator. Open controls with `/function corewars:menu`.
5. Have two players online. Press the clickable **START MATCH** control, or run `/trigger cw_stats set 99`. The match assigns two players to teams, generates the arena, teleports them to their bases and begins preparation.
6. Build/prepare during the countdown. In battle, approach the opposing base's core marker and run `/trigger cw_attack set 1`. Each successful strike removes 5 core health, awards 5 coins, and has a 20-tick cooldown. The winner and rewards are granted once when a core reaches zero.

### Controls and operator functions

| Action | Command |
|---|---|
| Open menu | `/function corewars:menu` |
| Start match request (two players required) | `/trigger cw_stats set 99` |
| Open shop; then use choices 1–4 | `/trigger cw_shop set 99` |
| Open class selector; choose 1–8 | `/trigger cw_class set 99` |
| Open abilities; choose 1–6 | `/trigger cw_ability set 99` |
| Attack nearby enemy core | `/trigger cw_attack set 1` |
| View profile | `/trigger cw_stats set 1` |
| Cancel / reset match state | `/function corewars:admin/stop` or `/function corewars:admin/reset` |
| Rebuild arena (destructive inside reserved volume) | `/function corewars:arena/build` |
| Help | `/function corewars:help` |

Triggers are enabled by the tick function. Operator functions are ordinary datapack functions; only operators should run admin/reset/build commands. There is no custom `/corewars` command because vanilla datapacks cannot register command roots.

## Multiplayer architecture

The world host is authoritative: commands execute in the host world's server context and scoreboard transactions/rewards are not trusted to a client. Joining players do not need a mod. A resource pack is separate presentation content and must be present on each client to show custom textures. A Fabric/Forge client mod would be required on every client for a native K-key menu, client HUD, custom renderer/model geometry, or client animation; none is falsely represented as included here.

## Project map

- `Data-Pack/` — installable Java 1.21.4 pack and all function source.
- `Resource-Pack/` — optional 1.21.4 pack with original pixel art and Ironblade item override.
- `Minecraft-World/` — arena footprint/setup notes; **not a standalone world save**.
- `Mods/` — installation/architecture note; no JAR is provided or required.
- `Config/` — documented tuning values (currently must be edited in function files to change behavior).
- `Asset-Credits/` — original-asset and licensing record.
- `Source-Code/` — deterministic asset generator; datapack functions are the gameplay source.
- `tools/validate_corewars.py` — packaging/reference/JSON checks.

## Build/test and archives

Run from the repository root:

```sh
python3 CORE-WARS-COMPLETE/tools/validate_corewars.py
python3 CORE-WARS-COMPLETE/tools/package.py
```

The package script writes `Core-Wars-Datapack.zip`, `Core-Wars-Resource-Pack.zip`, and `CORE-WARS-COMPLETE.zip` alongside the project folder. These are genuine archives of the included files. A separate world ZIP and mod JAR are **not** generated because neither exists in this scope.

### Known limitations and acceptance checks

See [STATUS.md](docs/STATUS.md) for what was structurally checked versus what still requires launching Minecraft 1.21.4 with two clients. This environment does not include a Minecraft runtime, so no in-game/multiplayer acceptance test is claimed.
