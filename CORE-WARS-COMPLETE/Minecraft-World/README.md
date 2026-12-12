# Existing-world installation (not a standalone world download)

This package targets the user's existing Java multiplayer world. Copy `../Data-Pack` into that world's `datapacks/` directory. It is not a self-contained `level.dat` world save and no separate world ZIP is provided.

At match start the datapack builds the arena into the fixed footprint **x=0..63, z=0..63, y=78..88**, sends players to their team spawn without changing the world's global spawn. Back up the world and move the footprint coordinates in `Data-Pack/data/corewars/functions/arena/build.mcfunction` if that volume overlaps anything valuable. Arena reset/restoration is not automated.
