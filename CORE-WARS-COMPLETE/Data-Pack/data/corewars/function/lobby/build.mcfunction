# Fixed lobby/training footprint x=80..159,z=0..63; only called once in the packaged world.
fill 80 78 0 127 78 63 minecraft:polished_deepslate
fill 82 79 2 125 79 61 minecraft:stone_bricks
fill 84 78 4 123 78 59 minecraft:polished_blackstone_bricks
fill 87 78 7 120 78 56 minecraft:quartz_block
fill 89 78 9 118 78 54 minecraft:polished_deepslate
fill 92 78 12 115 78 51 minecraft:light_gray_concrete
fill 94 78 14 113 78 49 minecraft:cyan_terracotta
fill 96 78 16 111 78 47 minecraft:polished_blackstone
fill 99 78 19 108 78 44 minecraft:purple_concrete
fill 101 78 21 106 78 42 minecraft:cyan_concrete
fill 103 78 23 104 78 40 minecraft:amethyst_block
fill 82 79 2 82 86 2 minecraft:cyan_concrete
fill 125 79 2 125 86 2 minecraft:magenta_concrete
fill 82 79 61 82 86 61 minecraft:magenta_concrete
fill 125 79 61 125 86 61 minecraft:cyan_concrete
fill 82 87 2 125 87 2 minecraft:sea_lantern
fill 82 87 61 125 87 61 minecraft:sea_lantern
fill 82 87 3 82 87 60 minecraft:sea_lantern
fill 125 87 3 125 87 60 minecraft:sea_lantern
fill 90 79 30 90 83 34 minecraft:gold_block
fill 90 79 30 94 79 30 minecraft:gold_block
fill 90 79 34 94 79 34 minecraft:gold_block
fill 94 79 30 94 83 34 minecraft:gold_block
setblock 92 80 32 minecraft:sea_lantern
fill 110 79 30 110 83 34 minecraft:diamond_block
fill 110 79 30 114 79 30 minecraft:diamond_block
fill 110 79 34 114 79 34 minecraft:diamond_block
fill 114 79 30 114 83 34 minecraft:diamond_block
setblock 112 80 32 minecraft:amethyst_block
fill 99 79 25 101 79 25 minecraft:gold_block
fill 106 79 25 108 79 25 minecraft:cyan_concrete
fill 99 79 39 101 79 39 minecraft:green_concrete
fill 106 79 39 108 79 39 minecraft:purple_concrete
fill 90 79 12 94 79 16 minecraft:gold_block
fill 110 79 12 114 79 16 minecraft:blue_concrete
fill 90 79 44 94 79 48 minecraft:lime_concrete
fill 110 79 44 114 79 48 minecraft:red_concrete
fill 128 78 8 159 78 56 minecraft:deepslate_bricks
fill 130 78 10 157 78 54 minecraft:stone_bricks
fill 131 78 11 156 78 53 minecraft:polished_deepslate
fill 138 79 16 138 83 16 minecraft:oak_fence
setblock 138 84 16 minecraft:sea_lantern
fill 138 79 24 138 83 24 minecraft:oak_fence
setblock 138 84 24 minecraft:sea_lantern
fill 138 79 32 138 83 32 minecraft:oak_fence
setblock 138 84 32 minecraft:sea_lantern
fill 138 79 40 138 83 40 minecraft:oak_fence
setblock 138 84 40 minecraft:sea_lantern
fill 138 79 48 138 83 48 minecraft:oak_fence
setblock 138 84 48 minecraft:sea_lantern
fill 82 65 2 82 77 2 minecraft:deepslate_bricks
fill 125 65 2 125 77 2 minecraft:deepslate_bricks
fill 82 65 61 82 77 61 minecraft:deepslate_bricks
fill 125 65 61 125 77 61 minecraft:deepslate_bricks
fill 130 65 10 130 77 10 minecraft:deepslate_bricks
fill 157 65 10 157 77 10 minecraft:deepslate_bricks
setworldspawn 102 79 32
tellraw @a {"text":"Core Wars arena world ready. Open /function corewars:menu; use the start control with two players.","color":"aqua"}
