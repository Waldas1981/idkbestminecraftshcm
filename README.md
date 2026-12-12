# Core Wars — Minecraft Java minigame foundation

Core Wars is a host-installed Minecraft Java 1.21.4 datapack for multiplayer worlds. The host controls match state, teams, scoreboard cores, purchases and rewards. Friends can join through the host's existing multiplayer method; no dedicated server or client mod is required for the included gameplay.

## Ready-to-play world

Download the single world archive **`Core-Wars-World.zip`** from the Core Wars world release. Extract it into Minecraft's `saves` folder so it creates `saves/Core Wars Arena/level.dat`, then open **Core Wars Arena** in Java 1.21.4. The included datapack builds the lobby on first load and creates the match arena when a two-player match starts.

The world is a new flat map with a compact lobby/training pad and a 64×64 PvP arena. It is a playable foundation, not the fully art-directed world described in the original design brief.

## Repo contents

- `CORE-WARS-COMPLETE/` — datapack source, optional resource pack, asset credits, configs, world builder, install guide and honest feature/test status.
- `Core-Wars-World.zip` — one save-folder archive for the Minecraft `saves` directory.
- `Core-Wars-Datapack.zip` and `Core-Wars-Resource-Pack.zip` — optional separate installs for existing worlds/clients.
- `CORE-WARS-COMPLETE.zip` — complete project archive.

Install instructions and controls: [`CORE-WARS-COMPLETE/README.md`](CORE-WARS-COMPLETE/README.md). Current implementation limits and tests: [`CORE-WARS-COMPLETE/docs/STATUS.md`](CORE-WARS-COMPLETE/docs/STATUS.md).

## Validation caveat

The world archive's level.dat and ZIP contents were structurally checked, and the datapack passed static validation. It was not launched in Minecraft in this environment; runtime/world-opening and multiplayer acceptance tests remain outstanding. Do not treat the project as the full final feature list until those tests and remaining systems are implemented.
