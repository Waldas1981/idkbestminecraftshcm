# WARNING: this replaces only the marked 64x64 arena footprint at x=0..63,z=0..63,y=78..88.
fill 0 78 0 63 84 63 air
fill 0 85 0 63 88 63 air
fill 0 78 0 63 78 63 minecraft:deepslate_bricks
fill 1 79 1 62 79 62 minecraft:polished_deepslate
fill 0 79 0 63 79 0 minecraft:deepslate_brick_wall
fill 0 79 63 63 79 63 minecraft:deepslate_brick_wall
fill 0 79 1 0 79 62 minecraft:deepslate_brick_wall
fill 63 79 1 63 79 62 minecraft:deepslate_brick_wall
fill 1 80 1 18 80 18 minecraft:cyan_concrete
fill 45 80 45 62 80 62 minecraft:red_concrete
fill 20 80 20 43 80 43 minecraft:polished_blackstone_bricks
fill 30 80 0 33 80 63 minecraft:stone_bricks
fill 0 80 30 63 80 33 minecraft:stone_bricks
fill 1 81 1 18 83 18 minecraft:air
fill 45 81 45 62 83 62 minecraft:air
fill 5 80 5 15 80 15 minecraft:cyan_terracotta
fill 48 80 48 58 80 58 minecraft:red_terracotta
setblock 8 81 8 minecraft:sea_lantern
setblock 56 81 56 minecraft:sea_lantern
setblock 8 82 8 minecraft:amethyst_block
setblock 56 82 56 minecraft:amethyst_block
setblock 8 83 8 minecraft:crying_obsidian
setblock 56 83 56 minecraft:crying_obsidian
fill 6 83 6 10 83 6 minecraft:iron_bars
fill 6 83 10 10 83 10 minecraft:iron_bars
fill 6 83 7 6 83 9 minecraft:iron_bars
fill 10 83 7 10 83 9 minecraft:iron_bars
fill 54 83 54 58 83 54 minecraft:iron_bars
fill 54 83 58 58 83 58 minecraft:iron_bars
fill 54 83 55 54 83 57 minecraft:iron_bars
fill 58 83 55 58 83 57 minecraft:iron_bars
setblock 31 81 31 minecraft:lodestone
setblock 31 82 31 minecraft:sea_lantern
setblock 8 81 13 minecraft:lightning_rod
setblock 56 81 51 minecraft:lightning_rod
fill 2 81 30 4 81 33 minecraft:gold_block
fill 59 81 30 61 81 33 minecraft:gold_block
tellraw @a {"text":"Arena deployed in the reserved 64x64 footprint (x/z 0-63). Protect or back up anything built there.","color":"yellow"}
