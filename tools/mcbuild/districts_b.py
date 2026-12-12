"""Districts: A1 Ironworks, A3 Industry & Redstone Lab, C1 Mining, C2 Mob Tower, C3 Gardens."""

from __future__ import annotations

from . import farms
from . import plan as PL
from .districts_a import doorway, plaza, shell
from .forms import barrel_vault_roof, dome, flat_roof, gable_roof, railing, hip_roof, wall_band, windows
from .furnish import LANTERN, LANTERN_FLOOR, display_case, potted_plant, storage_wall
from .grid import AIR, Grid, state
from .shapes import DIRS, perp

WALL = PL.P["wall"]
TRIM = PL.P["wall_trim"]
FLOOR = PL.P["floor"]
GLASS = PL.P["glass"]


# ---------------------------------------------------------------------------
# A1  IRONWORKS
# ---------------------------------------------------------------------------


def ironworks(g: Grid):
    plaza(g, "A1", deck="minecraft:moss_block")
    x0, z0, x1, z1 = 5, 5, 90, 90
    shell(g, x0, z0, x1, z1, 56, windows_ys=(3, 5))
    # sawtooth roof
    for i, z in enumerate(range(z0, z1, 12)):
        for k in range(6):
            g.fill(x0, 57 + k, z + k, x1, 57 + k, z + k, TRIM)
            g.fill(x0, 57 + k, z + k, x1, 57 + k, z + 11, GLASS)
    g.fill(x0, 57, z0, x1, 57, z1, FLOOR)
    g.fill(x0 + 1, 58, z0 + 1, x1 - 1, 62, z1 - 1, AIR)
    for x in range(x0, x1 + 1, 6):
        g.fill(x, 58, z0 + 1, x, 62, z1 - 1, TRIM)
    # chimneys
    for cx in (14, 78):
        g.fill(cx - 2, 57, 12, cx + 2, 74, 16, "minecraft:deepslate_tiles")
        g.fill(cx - 1, 75, 13, cx + 1, 75, 15, AIR)
        g.set(cx, 76, 14, "minecraft:campfire")
    # doorway
    doorway(g, 45, 90, PL.GROUND, "south", w=5, h=5)
    doorway(g, 90, 45, PL.GROUND, "east", w=5, h=5)
    g.sign(45, PL.GROUND + 1, 88, ["IRONWORKS", "iron farm", "smelter array"], rotation=0)
    # ---- iron farm -------------------------------------------------------
    farms.iron_farm(g, 8, 9, PL.GROUND + 1, name="Iron Farm")
    # ---- smelter banks ---------------------------------------------------
    for i in range(3):
        x = 42 + i * 16
        farms.smelter_bank(g, x, 22, PL.GROUND + 2, 12, "minecraft:furnace", name="Furnace Bank")
        farms.smelter_bank(g, x, 30, PL.GROUND + 2, 12, "minecraft:blast_furnace", name="Blast Bank")
        farms.smelter_bank(g, x, 38, PL.GROUND + 2, 12, "minecraft:smoker", name="Smoker Bank")
    g.sign(56, PL.GROUND + 1, 18, ["Smelter Array", "36 furnaces", "hopper fed"], rotation=0)
    # ---- ore and metal storage ------------------------------------------
    storage_wall(g, 10, 46, 60, 46, PL.GROUND + 1, facing="south",
                 labels=["Raw Ore", "Iron", "Gold", "Copper", "Coal", "Redstone",
                         "Lapis", "Diamond", "Emerald", "Quartz", "Netherite", "Slag"],
                 step=4)
    g.sign(30, PL.GROUND + 2, 44, ["Ore Store", "sorted by type", ""], rotation=0)
    # metal block display
    n = 0
    metals = ["minecraft:iron_block", "minecraft:gold_block", "minecraft:copper_block",
              "minecraft:netherite_block", "minecraft:diamond_block", "minecraft:emerald_block"]
    for x in range(12, 60, 6):
        display_case(g, x, PL.GROUND + 1, 52, metals[n % len(metals)])
        n += 1
    # anvil repair bay
    for x in range(66, 86, 5):
        g.set(x, PL.GROUND + 1, 50, state("minecraft:anvil", facing="north"))
        g.set(x + 1, PL.GROUND + 1, 50, "minecraft:grindstone")
        g.chest(x, PL.GROUND + 1, 48, facing="south")
    g.sign(76, PL.GROUND + 1, 46, ["Repair Bay", "", ""], rotation=0)
    # ingot overflow vault (bulk)
    for z in range(60, 86, 4):
        g.fill(70, PL.GROUND + 1, z, 86, PL.GROUND + 1, z, "minecraft:barrel[facing=up,open=false]")
    g.sign(78, PL.GROUND + 2, 58, ["Bulk Barrels", "ingots & blocks", ""], rotation=0)
    for x in range(x0 + 6, x1 - 4, 12):
        g.set(x, 56, 40, LANTERN)
        g.set(x, 56, 75, LANTERN)


# ---------------------------------------------------------------------------
# A3  INDUSTRY & REDSTONE LAB
# ---------------------------------------------------------------------------


def industry(g: Grid):
    plaza(g, "A3", deck="minecraft:polished_andesite")
    x0, z0, x1, z1 = 229, 5, 314, 90
    shell(g, x0, z0, x1, z1, 58, windows_ys=(3, 5, 8))
    g.fill(x0 + 1, 59, z0 + 1, x1 - 1, 59, z1 - 1, FLOOR)
    g.fill(x0 + 1, 60, z0 + 1, x1 - 1, 64, z1 - 1, AIR)
    wall_band(g, x0, z0, x1, z1, 59, TRIM)
    for h in range(60, 65):
        for (px, pz) in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
            g.set(px, h, pz, TRIM)
        g.fill(x0, h, z0, x1, h, z0, GLASS)
        g.fill(x0, h, z1, x1, h, z1, GLASS)
        g.fill(x0, h, z0, x0, h, z1, GLASS)
        g.fill(x1, h, z0, x1, h, z1, GLASS)
    flat_roof(g, x0, z0, x1, z1, 65, "minecraft:polished_deepslate", TRIM, 1, garden=True)
    # antenna mast
    g.fill(268, 66, 46, 268, 84, 46, "minecraft:iron_bars")
    g.set(268, 85, 46, "minecraft:end_rod")
    for y in (70, 76, 82):
        g.fill(265, y, 46, 271, y, 46, TRIM)
    doorway(g, 269, 90, PL.GROUND, "south", w=5, h=5)
    doorway(g, 229, 45, PL.GROUND, "west", w=5, h=5)
    g.sign(269, PL.GROUND + 1, 88, ["INDUSTRY", "craft hall", "redstone lab"], rotation=0)
    # ---- bulk crafting hall ---------------------------------------------
    for i, x in enumerate(range(236, 306, 12)):
        g.fill(x, PL.GROUND + 1, 18, x + 4, PL.GROUND + 1, 18, "minecraft:dark_oak_planks")
        g.set(x, PL.GROUND + 1, 16, "minecraft:crafting_table")
        g.set(x + 1, PL.GROUND + 1, 16, "minecraft:stonecutter")
        g.set(x + 2, PL.GROUND + 1, 16, "minecraft:loom")
        g.set(x + 3, PL.GROUND + 1, 16, "minecraft:fletching_table")
        g.set(x + 4, PL.GROUND + 1, 16, "minecraft:cartography_table")
        g.sign(x + 2, PL.GROUND + 2, 18, ["Craft Bay", str(i + 1), ""], rotation=0)
        g.chest(x, PL.GROUND + 1, 20, facing="south")
        g.chest(x + 4, PL.GROUND + 1, 20, facing="south")
    g.sign(269, PL.GROUND + 1, 14, ["BULK CRAFTING", "6 bays", ""], rotation=0)
    # ---- redstone laboratory --------------------------------------------
    g.fill(236, PL.GROUND, 40, 306, PL.GROUND, 76, "minecraft:smooth_stone")
    for h in (1, 2, 3):
        g.fill(236, PL.GROUND + h, 40, 306, PL.GROUND + h, 40, WALL)
        g.fill(236, PL.GROUND + h, 76, 306, PL.GROUND + h, 76, WALL)
        g.fill(236, PL.GROUND + h, 40, 236, PL.GROUND + h, 76, WALL)
        g.fill(306, PL.GROUND + h, 40, 306, PL.GROUND + h, 76, WALL)
    g.set(269, PL.GROUND + 2, 40, state("minecraft:oak_fence_gate", facing="east", in_wall="false", open="false", powered="false"))
    g.sign(269, PL.GROUND + 1, 42, ["REDSTONE LAB", "test benches", "component store"], rotation=0)
    # component storage wall
    storage_wall(g, 240, 44, 268, 44, PL.GROUND + 1, facing="south",
                 labels=["Dust", "Torches", "Repeaters", "Comparators", "Pistons", "Sticky", "Observers", "Droppers"],
                 step=4)
    # working test benches: lever -> lamp, and a toggle flip-flop
    for i, bx in enumerate(range(244, 300, 14)):
        g.fill(bx, PL.GROUND + 1, 56, bx + 6, PL.GROUND + 1, 56, "minecraft:smooth_stone_slab")
        g.set(bx, PL.GROUND + 2, 56, state("minecraft:redstone_lamp", lit="false"))
        g.set(bx + 1, PL.GROUND + 2, 56, "minecraft:redstone_wire")
        g.set(bx + 2, PL.GROUND + 2, 56, "minecraft:repeater")
        g.set(bx + 3, PL.GROUND + 2, 56, "minecraft:redstone_wire")
        g.set(bx + 4, PL.GROUND + 2, 56, state("minecraft:lever", face="floor", facing="north", powered="false"))
        g.sign(bx + 2, PL.GROUND + 3, 58, ["Bench", "lever -> lamp", ""], rotation=0)
    # "emergency shutdown" lever wall (each lever drives a lamp showing farm state)
    for i, x in enumerate(range(240, 304, 8)):
        g.set(x, PL.GROUND + 2, 74, state("minecraft:lever", face="wall", facing="north", powered="false"))
        g.set(x, PL.GROUND + 3, 74, state("minecraft:redstone_lamp", lit="false"))
        g.sign(x, PL.GROUND + 1, 72, [f"CIRCUIT {i + 1}", "kill switch", ""], rotation=0)
    g.sign(272, PL.GROUND + 1, 70, ["MASTER PANEL", "farm shut-offs", ""], rotation=0)
    # ---- item transport demo --------------------------------------------
    for x in range(240, 302):
        g.set(x, PL.GROUND + 1, 82, "minecraft:hopper[facing=east,enabled=true]")
    g.chest(302, PL.GROUND + 1, 82, facing="west")
    g.sign(270, PL.GROUND + 2, 84, ["Transport", "hopper bus", ""], rotation=0)
    for x in range(x0 + 6, x1 - 4, 10):
        g.set(x, 58, 30, LANTERN)
        g.set(x, 58, 66, LANTERN)


# ---------------------------------------------------------------------------
# C1  MINING WORKS
# ---------------------------------------------------------------------------


def mining(g: Grid):
    plaza(g, "C1", deck="minecraft:coarse_dirt")
    x0, z0, x1, z1 = 5, 229, 90, 314
    shell(g, x0, z0, x1, z1, 54, windows_ys=(3,))
    gable_roof(g, x0 + 1, z0 + 1, x1 - 1, z1 - 1, 55, stair="minecraft:oxidized_cut_copper_stairs",
               ridge="minecraft:oxidized_cut_copper", overhang=2, axis="x", gable=WALL, max_rise=8)
    doorway(g, 45, 229, PL.GROUND, "north", w=5, h=5)
    g.sign(45, PL.GROUND + 1, 231, ["MINING WORKS", "shaft + rail", "ore processing"], rotation=0)
    # headframe tower with winding wheel
    hx, hz = 30, 260
    for h in range(43, 74):
        for (px, pz) in ((hx - 5, hz - 5), (hx + 5, hz - 5), (hx - 5, hz + 5), (hx + 5, hz + 5)):
            g.set(px, h, pz, TRIM)
        if h % 6 == 0:
            g.fill(hx - 5, h, hz - 5, hx + 5, h, hz - 5, TRIM)
            g.fill(hx - 5, h, hz + 5, hx + 5, h, hz + 5, TRIM)
            g.fill(hx - 5, h, hz - 5, hx - 5, h, hz + 5, TRIM)
            g.fill(hx + 5, h, hz - 5, hx + 5, h, hz + 5, TRIM)
    g.fill(hx - 6, 74, hz - 6, hx + 6, 74, hz + 6, "minecraft:deepslate_tiles")
    g.fill(hx - 4, 75, hz - 1, hx + 4, 78, hz + 1, "minecraft:oak_fence")
    g.set(hx, 79, hz, "minecraft:lantern")
    # winding house
    g.fill(hx - 8, 43, hz + 8, hx + 8, 48, hz + 14, "minecraft:deepslate_bricks")
    g.fill(hx - 7, 43, hz + 9, hx + 7, 47, hz + 13, AIR)
    g.fill(hx - 7, 43, hz + 9, hx + 7, 43, hz + 13, "minecraft:polished_deepslate")
    # ---- the shaft -------------------------------------------------------
    sx, sz = 30, 258
    g.fill(sx - 1, 4, sz - 1, sx + 1, 41, sz + 1, AIR)
    for y in range(4, 42):
        for (px, pz) in ((sx - 2, sz - 2), (sx + 2, sz - 2), (sx - 2, sz + 2), (sx + 2, sz + 2)):
            g.set(px, y, pz, TRIM)
    for y in range(5, 42):
        g.set(sx - 1, y, sz - 1, state("minecraft:ladder", facing="south", waterlogged="false"))
        g.set(sx - 1, y, sz - 2, WALL)
    g.fill(sx - 1, 4, sz - 1, sx + 1, 4, sz + 1, "minecraft:deepslate_tiles")
    # rails at the shaft bottom into the L1 corridor
    for z in range(sz + 2, 283):
        g.set(sx, 4, z, state("minecraft:rail", shape="north_south", waterlogged="false"))
        g.set(sx, 3, z, PL.P["dirt"]) if False else None
    g.sign(sx, 43, sz + 3, ["SHAFT", "down to L1", "y=4"], rotation=0)
    # ---- ore processing --------------------------------------------------
    for i in range(3):
        farms.smelter_bank(g, 52 + i * 12, 244, PL.GROUND + 2, 8, "minecraft:furnace", name="Ore Smelter")
    g.sign(64, PL.GROUND + 1, 240, ["Ore Smelter", "auto feed", ""], rotation=0)
    storage_wall(g, 12, 296, 70, 296, PL.GROUND + 1, facing="north",
                 labels=["Ore", "Deepslate", "Tuff", "Coal", "Cobble", "Rubble"], step=6)
    g.sign(40, PL.GROUND + 2, 294, ["Ore Store", "", ""], rotation=0)
    # mining equipment room
    for x in range(12, 40, 4):
        g.set(x, PL.GROUND + 1, 240, "minecraft:barrel")
        g.set(x + 1, PL.GROUND + 1, 240, "minecraft:chest")
    g.set(14, PL.GROUND + 1, 244, "minecraft:crafting_table")
    g.set(16, PL.GROUND + 1, 244, "minecraft:anvil")
    g.set(18, PL.GROUND + 1, 244, "minecraft:grindstone")
    g.sign(20, PL.GROUND + 1, 238, ["Equipment", "pick • torch", "bucket • food"], rotation=0)
    # ---- lava collection -------------------------------------------------
    g.fill(70, PL.GROUND, 268, 82, PL.GROUND, 280, "minecraft:blackstone")
    g.fill(72, PL.GROUND, 270, 80, PL.GROUND, 278, "minecraft:lava[level=0]")
    g.fill(72, PL.GROUND + 1, 270, 80, PL.GROUND + 1, 278, "minecraft:cauldron")
    g.init = None
    for x in range(74, 79, 2):
        g.set(x, PL.GROUND + 2, 274, "minecraft:pointed_dripstone")
    g.sign(76, PL.GROUND + 1, 266, ["Lava Works", "dripstone +", "cauldron"], rotation=0)
    for x in range(x0 + 6, x1 - 4, 12):
        g.set(x, 53, 250, LANTERN)


# ---------------------------------------------------------------------------
# C2  MOB TOWER & XP WORKS
# ---------------------------------------------------------------------------


def mob_tower(g: Grid):
    plaza(g, "C2", deck="minecraft:grass_block")
    x0, z0, x1, z1 = 117, 229, 202, 314
    towers = [
        ("Mob Tower", 128, 236, 26, 26, 82, "minecraft:deepslate_bricks"),
        ("Creeper Tower", 164, 236, 26, 26, 78, "minecraft:deepslate_tiles"),
    ]
    for (name, tx, tz, tw, td, top, mat) in towers:
        g.fill(tx, PL.GROUND, tz, tx + tw, PL.GROUND, tz + td, FLOOR)
        g.fill(tx, PL.GROUND + 1, tz, tx + tw, top + 6, tz + td, AIR)
        for h in range(PL.GROUND, top + 7):
            g.fill(tx, h, tz, tx + tw, h, tz, mat)
            g.fill(tx, h, tz + td, tx + tw, h, tz + td, mat)
            g.fill(tx, h, tz, tx, h, tz + td, mat)
            g.fill(tx + tw, h, tz, tx + tw, h, tz + td, mat)
        for (px, pz) in ((tx, tz), (tx + tw, tz), (tx, tz + td), (tx + tw, tz + td)):
            g.fill(px, PL.GROUND, pz, px, top + 7, pz, TRIM)
        for h in range(PL.GROUND + 2, top, 5):
            g.set(tx, h, tz + td // 2, GLASS)
            g.set(tx + tw, h, tz + td // 2, GLASS)
        # crown
        g.fill(tx - 1, top + 7, tz - 1, tx + tw + 1, top + 7, tz + td + 1, TRIM)
        g.fill(tx, top + 8, tz, tx + tw, top + 8, tz + td, "minecraft:grass_block")
        for k in range(3):
            g.fill(tx + 6 + k, top + 8 + k, tz + 6 + k, tx + tw - 6 - k, top + 8 + k, tz + td - 6 - k, mat)
        g.set(tx + tw // 2, top + 12, tz + td // 2, "minecraft:end_rod")
        for h in (top + 8, top + 9):
            for (px, pz) in ((tx + 6, tz + 6), (tx + tw - 6, tz + 6), (tx + 6, tz + td - 6), (tx + tw - 6, tz + td - 6)):
                g.set(px, h, pz, TRIM)
        g.sign(tx + tw // 2, PL.GROUND + 1, tz + td + 2, [name, "dark farm", "XP below"], rotation=0)
    # ---- mob tower internals: 4 dark floors with water blades -------------
    tx, tz = 128, 236
    cx, cz = tx + 13, tz + 13
    floors = [58, 66, 74, 82]
    for fy in floors:
        # floor with a 2x2 hole at the centre, trapdoors stop the water
        g.fill(tx + 2, fy, tz + 2, tx + 24, fy, tz + 24, "minecraft:cobbled_deepslate")
        g.fill(cx - 1, fy, cz - 1, cx, fy, cz, AIR)
        for dx in (0, 1):
            for dz in (0, 1):
                g.set(cx - 1 + dx, fy, cz - 1 + dz,
                      state("minecraft:oak_trapdoor", facing="north", half="bottom", open="true",
                            powered="false", waterlogged="false"))
        # water sources at the four corners of the floor
        for (wx, wz) in ((tx + 3, tz + 3), (tx + 23, tz + 3), (tx + 3, tz + 23), (tx + 23, tz + 23)):
            g.set(wx, fy + 1, wz, PL.P["water"])
        g.fill(tx + 2, fy + 3, tz + 2, tx + 24, fy + 3, tz + 24, "minecraft:deepslate_tiles")
    # the drop shaft runs from the lowest floor to the kill chamber
    for y in range(PL.GROUND + 2, floors[0]):
        g.fill(cx - 1, y, cz - 1, cx, y, cz, AIR)
    for y in range(PL.GROUND + 2, floors[0]):
        for (px, pz) in ((cx - 2, cz - 2), (cx + 1, cz - 2), (cx - 2, cz + 1), (cx + 1, cz + 1)):
            g.set(px, y, pz, WALL)
    # kill chamber at ground level
    kx, kz = cx, cz
    farms.hopper_floor(g, kx - 2, kz - 2, kx + 1, kz + 1, PL.GROUND + 1)
    for h in range(1, 4):
        g.fill(kx - 3, PL.GROUND + h, kz - 3, kx + 3, PL.GROUND + h, kz - 3, WALL)
        g.fill(kx + 2, PL.GROUND + h, kz - 2, kx + 2, PL.GROUND + h, kz + 2, WALL)
    # player stall: stand here and kill for XP
    g.set(kx - 1, PL.GROUND + 4, kz - 1 + 0, LANTERN_FLOOR)
    g.sign(kx - 4, PL.GROUND + 1, kz + 4, ["XP Stall", "stand under", "the drop"], rotation=0)
    # ---- creeper tower: 1.8 gap platforms, 22 block fall -----------------
    tx2, tz2 = 164, 236
    cx2, cz2 = tx2 + 13, tz2 + 13
    for fy in (56, 64, 72):
        g.fill(tx2 + 2, fy, tz2 + 2, tx2 + 24, fy, tz2 + 24, "minecraft:cobbled_deepslate")
        g.fill(cx2 - 1, fy, cz2 - 1, cx2, fy, cz2, AIR)
        for dx in (0, 1):
            for dz in (0, 1):
                g.set(cx2 - 1 + dx, fy, cz2 - 1 + dz,
                      state("minecraft:oak_trapdoor", facing="north", half="bottom", open="true",
                            powered="false", waterlogged="false"))
            # trapdoors on the ceiling make the gap 1.8 blocks: creepers only
        for x in range(tx2 + 2, tx2 + 25, 2):
            for z in range(tz2 + 2, tz2 + 25, 2):
                g.set(x, fy + 2, z, state("minecraft:oak_trapdoor", facing="north", half="bottom",
                                          open="false", powered="false", waterlogged="false"))
        for (wx, wz) in ((tx2 + 3, tz2 + 3), (tx2 + 23, tz2 + 3), (tx2 + 3, tz2 + 23), (tx2 + 23, tz2 + 23)):
            g.set(wx, fy + 1, wz, PL.P["water"])
        g.fill(tx2 + 2, fy + 3, tz2 + 2, tx2 + 24, fy + 3, tz2 + 24, "minecraft:deepslate_tiles")
    for y in range(PL.GROUND + 2, 56):
        g.fill(cx2 - 1, y, cz2 - 1, cx2, y, cz2, AIR)
        for (px, pz) in ((cx2 - 2, cz2 - 2), (cx2 + 1, cz2 - 2), (cx2 - 2, cz2 + 1), (cx2 + 1, cz2 + 1)):
            g.set(px, y, pz, WALL)
    # creeper drop chamber: 22 block fall kills them, hoppers collect gunpowder
    farms.hopper_floor(g, cx2 - 2, cz2 - 2, cx2 + 1, cz2 + 1, PL.GROUND + 1)
    g.set(cx2, 57, cz2, "minecraft:cobweb") if False else None
    g.sign(cx2 - 4, PL.GROUND + 1, cz2 + 4, ["Gunpowder", "fall damage", "collector"], rotation=0)
    # maintenance ladders up the towers
    for y in range(PL.GROUND + 1, 90):
        g.set(tx + 25, y, tz + 2, state("minecraft:ladder", facing="east", waterlogged="false"))
        g.set(tx + 26, y, tz + 2, WALL)
    for y in range(PL.GROUND + 1, 86):
        g.set(tx2 + 25, y, tz2 + 2, state("minecraft:ladder", facing="east", waterlogged="false"))
        g.set(tx2 + 26, y, tz2 + 2, WALL)
    # AFK platform between the towers
    g.fill(158, PL.GROUND + 1, 288, 166, PL.GROUND + 1, 296, "minecraft:dark_oak_planks")
    g.set(162, PL.GROUND + 2, 292, LANTERN_FLOOR)
    g.sign(160, PL.GROUND + 1, 290, ["AFK Point", "mob farm", "spawn radius"], rotation=0)


# ---------------------------------------------------------------------------
# C3  GARDENS, WATERWORKS & ANIMALS
# ---------------------------------------------------------------------------


def gardens(g: Grid):
    plaza(g, "C3", deck="minecraft:grass_block")
    x0, z0, x1, z1 = 224, 224, 319, 319
    # low pavilion (potion/fishing retreat) NW corner
    px0, pz0, px1, pz1 = 232, 232, 274, 258
    g.fill(px0, PL.GROUND, pz0, px1, PL.GROUND, pz1, "minecraft:polished_andesite")
    g.fill(px0, PL.GROUND + 1, pz0, px1, PL.GROUND + 4, pz1, AIR)
    for (px, pz) in ((px0, pz0), (px1, pz0), (px0, pz1), (px1, pz1)):
        g.fill(px, PL.GROUND, pz, px, PL.GROUND + 4, pz, TRIM)
    hip_roof(g, px0, pz0, px1, pz1, PL.GROUND + 5, stair="minecraft:oxidized_cut_copper_stairs",
             ridge="minecraft:oxidized_cut_copper", overhang=2, max_rise=4)
    g.fill(px0 + 6, PL.GROUND + 1, pz0 + 6, px0 + 14, PL.GROUND + 1, pz0 + 14, "minecraft:water[level=0]")
    g.fill(px0 + 6, PL.GROUND, pz0 + 6, px0 + 14, PL.GROUND, pz0 + 14, "minecraft:prismarine")
    g.set(px0 + 10, PL.GROUND + 1, pz0 + 10, "minecraft:sea_lantern")
    for x in range(px0 + 3, px1 - 2, 5):
        g.set(x, PL.GROUND + 1, pz1 - 2, state("minecraft:oak_stairs", facing="north", half="bottom",
              shape="straight", waterlogged="false"))
    g.sign(px0 + 4, PL.GROUND + 1, pz1 - 3, ["Water Garden", "koi pond", "seating"], rotation=0)
    # greenhouse with crops and saplings
    gx0, gz0, gx1, gz1 = 280, 232, 312, 252
    g.fill(gx0, PL.GROUND, gz0, gx1, PL.GROUND, gz1, "minecraft:polished_andesite")
    g.fill(gx0, PL.GROUND + 1, gz0, gx1, PL.GROUND + 4, gz1, AIR)
    for h in range(PL.GROUND, PL.GROUND + 5):
        g.fill(gx0, h, gz0, gx1, h, gz0, GLASS)
        g.fill(gx0, h, gz1, gx1, h, gz1, GLASS)
        g.fill(gx0, h, gz0, gx0, h, gz1, GLASS)
        g.fill(gx1, h, gz0, gx1, h, gz1, GLASS)
    g.fill(gx0, PL.GROUND + 5, gz0, gx1, PL.GROUND + 5, gz1, GLASS)
    farms.crop_patch(g, gx0 + 1, gz0 + 1, gx1 - 1, gz0 + 7, PL.GROUND + 1, crop="carrots")
    farms.tree_plot(g, gx0 + 1, gz0 + 9, gx1 - 1, gz1 - 1, PL.GROUND + 1)
    g.sign(gx0 + 2, PL.GROUND + 1, gz0 + 8, ["Greenhouse", "carrots +", "saplings"], rotation=0)
    # animal pens
    farms.cow_pen(g, 232, 266, w=9, d=9)
    g.sign(236, PL.GROUND + 1, 264, ["Cattle", "beef + leather", ""], rotation=0)
    farms.cow_pen(g, 248, 266, w=9, d=9)
    g.sign(252, PL.GROUND + 1, 264, ["Pigs", "pork", ""], rotation=0)
    farms.sheep_pen(g, 264, 266, w=9, d=9)
    g.sign(268, PL.GROUND + 1, 264, ["Sheep", "wool + mutton", ""], rotation=0)
    farms.chicken_pen(g, 280, 264, w=7, d=7)
    g.sign(283, PL.GROUND + 1, 262, ["Chickens", "eggs + feathers", ""], rotation=0)
    # apiary
    farms.bee_wall(g, 292, 264, PL.GROUND + 1, hives=4)
    g.sign(296, PL.GROUND + 1, 261, ["Apiary", "honey + wax", ""], rotation=0)
    # wool cells (auto shearing)
    g.fill(232, PL.GROUND, 282, 262, PL.GROUND, 296, "minecraft:grass_block")
    for i in range(3):
        x = 236 + i * 8
        g.fill(x - 1, PL.GROUND + 1, 284, x + 3, PL.GROUND + 2, 284, WALL)
        g.fill(x - 1, PL.GROUND + 1, 288, x + 3, PL.GROUND + 2, 288, WALL)
        g.set(x - 1, PL.GROUND + 1, 285, WALL)
        g.set(x + 3, PL.GROUND + 1, 285, WALL)
        g.set(x - 1, PL.GROUND + 1, 287, WALL)
        g.set(x + 3, PL.GROUND + 1, 287, WALL)
        # sheep stand on the grass at 285..287
        g.set(x + 1, PL.GROUND + 1, 286, state("minecraft:dispenser", facing="south", triggered="false"))
        for zz in (285, 287):
            g.set(x + 1, PL.GROUND, zz, state("minecraft:observer", facing="up", powered="false"))
            g.set(x + 1, PL.GROUND + 2, zz, PL.P["lamp_sea"])
        g.set(x + 1, PL.GROUND + 1, 284, state("minecraft:observer", facing="south", powered="false"))
        farms.hopper_cart(g, x + 1, PL.GROUND - 1, 286)
        g.hopper(x + 1, PL.GROUND - 2, 286, facing="east")
        g.chest(x + 2, PL.GROUND - 2, 286, facing="west")
    g.sign(240, PL.GROUND + 1, 281, ["Wool Cells", "auto shear", ""], rotation=0)
    # fishing dock over the moat
    g.fill(300, PL.GROUND, 292, 318, PL.GROUND, 296, "minecraft:oak_planks")
    g.fill(302, PL.GROUND - 1, 290, 318, PL.GROUND - 1, 298, "minecraft:water[level=0]")
    g.fill(302, PL.GROUND - 2, 290, 318, PL.GROUND - 2, 298, "minecraft:gravel")
    for x in range(302, 318, 4):
        g.set(x, PL.GROUND + 1, 294, "minecraft:oak_fence")
    g.set(316, PL.GROUND + 1, 292, "minecraft:barrel")
    g.set(316, PL.GROUND + 1, 293, "minecraft:chest")
    g.sign(306, PL.GROUND + 1, 293, ["Fishing Dock", "manual (1.16+)", ""], rotation=0)
    # pet / stable area
    g.fill(232, PL.GROUND + 1, 300, 270, PL.GROUND + 1, 316, "minecraft:grass_block")
    for x in range(232, 270, 6):
        g.set(x, PL.GROUND + 2, 300, "minecraft:oak_fence")
        g.set(x, PL.GROUND + 2, 316, "minecraft:oak_fence")
    g.fill(232, PL.GROUND + 2, 300, 270, PL.GROUND + 2, 300, "minecraft:oak_fence")
    g.fill(232, PL.GROUND + 2, 316, 270, PL.GROUND + 2, 316, "minecraft:oak_fence")
    for x in range(238, 266, 8):
        g.set(x, PL.GROUND + 2, 308, "minecraft:flower_pot")
    g.sign(250, PL.GROUND + 1, 298, ["Pet & Stable", "horses • dogs", "cats"], rotation=0)
    # ornamental garden paths + trees
    for x in range(228, 316, 8):
        for z in range(228, 316, 8):
            if g.get(x, PL.GROUND, z) == "minecraft:grass_block":
                g.set(x, PL.GROUND, z, "minecraft:moss_block")
                g.set(x, PL.GROUND + 1, z, "minecraft:oak_sapling")
    for (lx, lz) in ((276, 300), (276, 316), (296, 300)):
        g.fill(lx, PL.GROUND + 1, lz, lx, PL.GROUND + 3, lz, "minecraft:dark_oak_fence")
        g.set(lx, PL.GROUND + 4, lz, LANTERN_FLOOR)
