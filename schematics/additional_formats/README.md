# Additional formats

Every file below is a real Sponge Schematic v2 (`.schem`) cut from the same build as
`ultimate_mega_base.schem`, so it imports with WorldEdit 7.x / FAWE on Minecraft Java
1.21.4 (DataVersion 4189). Dimensions are `x y z` in blocks, offset is `[x, y, z]`.

| File | Dimensions | Offset | Blocks | Contents |
|---|---|---|---|---|
| `district_a1_ironworks.schem` | 98 x 79 x 98 | `[0, 40, 0]` | 48,903 | Iron works, 36-furnace smelter array, storage annex |
| `district_a2_farm_hall.schem` | 100 x 79 x 98 | `[110, 40, 0]` | 40,463 | Glass farm hall: crops, cane, bamboo, cactus, kelp, melons |
| `district_a3_industry_redstone.schem` | 98 x 79 x 98 | `[222, 40, 0]` | 48,324 | Industry hall + redstone laboratory |
| `district_b1_research.schem` | 98 x 79 x 100 | `[0, 40, 110]` | 45,283 | Research wing, map room, library, dome |
| `district_b2_hq.schem` | 100 x 79 x 100 | `[110, 40, 110]` | 92,341 | Main HQ: six floors plus roof terrace |
| `district_b3_villager_commons.schem` | 98 x 79 x 100 | `[222, 40, 110]` | 91,854 | Villager trading hall, breeder, market |
| `district_c1_mining.schem` | 98 x 79 x 98 | `[0, 40, 222]` | 93,492 | Mining works, headframe, ore processing |
| `district_c2_mob_towers.schem` | 100 x 79 x 98 | `[110, 40, 222]` | 43,791 | Mob tower + creeper tower (XP and gunpowder) |
| `district_c3_gardens.schem` | 98 x 79 x 98 | `[222, 40, 222]` | 34,735 | Gardens, animal pens, apiary, fishing pond |
| `level_ground_floor.schem` | 320 x 16 x 320 | `[0, 42, 0]` | 253,633 | Ground floor deck, streets and plazas |
| `level_service.schem` | 320 x 12 x 320 | `[0, 30, 0]` | 895,089 | L3 service level under the farm hall |
| `level_vault.schem` | 320 x 14 x 320 | `[0, 16, 0]` | 1,080,618 | L2 great vault and nether gate |
| `level_deepworks.schem` | 320 x 16 x 320 | `[0, 0, 0]` | 1,249,277 | L1 deepworks: slime room, lava works, rail loop |

## Using a crop

A crop is a slice of the finished base. Paste it with the same offset convention as the
full file and it lines up exactly with the other crops and with the master schematic.
District crops start at `y=40` (two blocks below the ground deck) so they drop straight
onto flat terrain; level crops span the full 320 x 320 footprint of one underground floor.

```
// load ultimate_mega_base.schem
// paste   (or //paste -a to skip air)
```

The full build already includes every crop, so you only need these files if you want to
place a single district, move a district, or rebuild the base one level at a time.
