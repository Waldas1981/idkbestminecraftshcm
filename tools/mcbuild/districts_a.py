"""Districts: A2 Farm Hall, B1 Research Wing, B3 Villager Commons."""

from __future__ import annotations

from . import farms
from . import plan as PL
from .forms import dome, flat_roof, gable_roof, railing, wall_band, windows
from .furnish import LANTERN, LANTERN_FLOOR, display_case, potted_plant, storage_wall
from .grid import AIR, Grid, state
from .shapes import DIRS, perp

WALL = PL.P["wall"]
TRIM = PL.P["wall_trim"]
FLOOR = PL.P["floor"]
GLASS = PL.P["glass"]


def plaza(g: Grid, key, deck="minecraft:grass_block", build=None):
    """Grounds: lawn, perimeter path, apron path around the building, lanterns."""
    x0, z0, x1, z1 = PL.cell_box(key)
    g.fill(x0, PL.GROUND, z0, x1, PL.GROUND, z1, deck)
    path = "minecraft:polished_andesite"
    if build is None:
        bx0, bz0, bx1, bz1 = PL.building_box(key)
    else:
        bx0, bz0, bx1, bz1 = build
    # apron around the building
    g.fill(max(bx0 - 4, x0), PL.GROUND, max(bz0 - 4, z0), min(bx1 + 4, x1), PL.GROUND, max(bz0 - 4, z0), path)
    g.fill(max(bx0 - 4, x0), PL.GROUND, min(bz1 + 4, z1), min(bx1 + 4, x1), PL.GROUND, min(bz1 + 4, z1), path)
    g.fill(max(bx0 - 4, x0), PL.GROUND, max(bz0 - 4, z0), max(bx0 - 4, x0), PL.GROUND, min(bz1 + 4, z1), path)
    g.fill(min(bx1 + 4, x1), PL.GROUND, max(bz0 - 4, z0), min(bx1 + 4, x1), PL.GROUND, min(bz1 + 4, z1), path)
    # connectors to the street edges
    mx, mz = (bx0 + bx1) // 2, (bz0 + bz1) // 2
    g.fill(mx - 1, PL.GROUND, z0, mx + 1, PL.GROUND, bz0 - 5, path)
    g.fill(mx - 1, PL.GROUND, bz1 + 5, mx + 1, PL.GROUND, z1, path)
    g.fill(x0, PL.GROUND, mz - 1, bx0 - 5, PL.GROUND, mz + 1, path)
    g.fill(bx1 + 5, PL.GROUND, mz - 1, x1, PL.GROUND, mz + 1, path)
    # lawn ornaments
    for x in range(x0 + 6, x1 - 4, 10):
        for z in range(z0 + 6, z1 - 4, 10):
            if g.get(x, PL.GROUND, z) == deck and deck.startswith("minecraft:grass"):
                g.set(x, PL.GROUND, z, "minecraft:moss_block")
                g.set(x, PL.GROUND + 1, z, "minecraft:oak_sapling")
    for (lx, lz) in ((x0 + 3, z0 + 3), (x1 - 3, z0 + 3), (x0 + 3, z1 - 3), (x1 - 3, z1 - 3)):
        g.fill(lx, PL.GROUND + 1, lz, lx, PL.GROUND + 3, lz, "minecraft:dark_oak_fence")
        g.set(lx, PL.GROUND + 4, lz, LANTERN_FLOOR)


def shell(g: Grid, x0, z0, x1, z1, wall_top, floor=PL.GROUND, wall=WALL, windows_ys=(3, 5)):
    g.fill(x0, floor, z0, x1, floor, z1, FLOOR)
    g.fill(x0, floor + 1, z0, x1, wall_top, z1, AIR)
    for h in range(floor, wall_top + 1):
        g.fill(x0, h, z0, x1, h, z0, wall)
        g.fill(x0, h, z1, x1, h, z1, wall)
        g.fill(x0, h, z0, x0, h, z1, wall)
        g.fill(x1, h, z0, x1, h, z1, wall)
    for (px, pz) in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        g.fill(px, floor, pz, px, wall_top, pz, TRIM)
    wall_band(g, x0, z0, x1, z1, wall_top, TRIM)
    for y in windows_ys:
        windows(g, x0, z0, x1, z1, [floor + y], wall_glass=GLASS, every=3, offset=1)


def doorway(g, x, z, y, facing, w=5, h=5, frame=TRIM):
    if facing in ("north", "south"):
        for i in range(w):
            for k in range(h):
                g.set(x + i, y + 1 + k, z, AIR)
        g.fill(x - 1, y + 1, z, x - 1, y + h, z, frame)
        g.fill(x + w, y + 1, z, x + w, y + h, z, frame)
        g.fill(x, y + h + 1, z, x + w - 1, y + h + 1, z, frame)
    else:
        for i in range(w):
            for k in range(h):
                g.set(x, y + 1 + k, z + i, AIR)
        g.fill(x, y + 1, z - 1, x, y + h, z - 1, frame)
        g.fill(x, y + 1, z + w, x, y + h, z + w, frame)
        g.fill(x, y + h + 1, z, x, y + h + 1, z + w - 1, frame)


# ---------------------------------------------------------------------------
# A2  AUTOMATED FARM HALL
# ---------------------------------------------------------------------------


def farm_hall(g: Grid):
    plaza(g, "A2", deck="minecraft:grass_block")
    x0, z0, x1, z1 = 117, 5, 202, 90
    # greenhouse: glass walls with a stone frame
    g.fill(x0, PL.GROUND, z0, x1, PL.GROUND, z1, "minecraft:polished_deepslate")
    g.fill(x0, PL.GROUND + 1, z0, x1, 56, z1, AIR)
    for h in range(PL.GROUND, 57):
        for x in range(x0, x1 + 1, 4):
            g.set(x, h, z0, TRIM)
            g.set(x, h, z1, TRIM)
        for z in range(z0, z1 + 1, 4):
            g.set(x0, h, z, TRIM)
            g.set(x1, h, z, TRIM)
        g.fill(x0, h, z0, x1, h, z0, GLASS)
        g.fill(x0, h, z1, x1, h, z1, GLASS)
        g.fill(x0, h, z0, x0, h, z1, GLASS)
        g.fill(x1, h, z0, x1, h, z1, GLASS)
    wall_band(g, x0, z0, x1, z1, 57, TRIM)
    # glass roof with ridge lights
    g.fill(x0, 57, z0, x1, 57, z1, GLASS)
    for x in range(x0, x1 + 1, 8):
        g.fill(x, 57, z0, x, 57, z1, TRIM)
    for z in range(z0, z1 + 1, 8):
        g.fill(x0, 57, z, x1, 57, z, TRIM)
    for x in range(x0 + 12, x1 - 8, 24):
        g.fill(x, 58, z0 + 20, x, 60, z0 + 70, TRIM)
        g.fill(x + 4, 58, z0 + 20, x + 4, 60, z0 + 70, TRIM)
        g.fill(x, 61, z0 + 20, x + 4, 61, z0 + 70, GLASS)
    # entrances: south + west
    doorway(g, 157, 90, PL.GROUND, "south", w=5, h=5)
    doorway(g, 117, 44, PL.GROUND, "west", w=5, h=5)
    g.sign(157, PL.GROUND + 1, 88, ["FARM HALL", "6 automated bays", ""], rotation=0)
    # interior lighting
    for x in range(x0 + 4, x1, 10):
        for z in range(z0 + 4, z1, 10):
            g.set(x, 56, z, LANTERN)
    # ---- bays ------------------------------------------------------------
    # bay 1: sugar cane  (x 124..145, z 12..34)
    farms.plant_bank(g, 124, 14, PL.GROUND + 1, cols=8, rows=5, plant="cane", name="Sugar Cane")
    g.sign(123, PL.GROUND + 1, 9, ["Bay 1", "Sugar Cane", "auto"], rotation=0)
    # bay 2: cactus (x 152..173)
    farms.plant_bank(g, 152, 14, PL.GROUND + 1, cols=8, rows=5, plant="cactus", name="Cactus")
    g.sign(151, PL.GROUND + 1, 9, ["Bay 2", "Cactus", "auto"], rotation=0)
    # bay 3: bamboo (x 180..198)
    farms.plant_bank(g, 180, 14, PL.GROUND + 1, cols=6, rows=5, plant="bamboo", name="Bamboo")
    g.sign(179, PL.GROUND + 1, 9, ["Bay 3", "Bamboo", "auto / fuel"], rotation=0)
    # bay 4: melon (x 124..145, z 44..)
    farms.melon_bank(g, 124, 48, PL.GROUND + 1, cols=6, rows=5, kind="melon", name="Melons")
    g.sign(123, PL.GROUND + 1, 43, ["Bay 4", "Melon", "auto"], rotation=0)
    # bay 5: pumpkin
    farms.melon_bank(g, 152, 48, PL.GROUND + 1, cols=6, rows=5, kind="pumpkin", name="Pumpkins")
    g.sign(151, PL.GROUND + 1, 43, ["Bay 5", "Pumpkin", "auto"], rotation=0)
    # bay 6: crop patches + tree plot (x 180..198, z 46..88)
    farms.crop_patch(g, 181, 48, 197, 60, PL.GROUND + 1, crop="wheat")
    farms.crop_patch(g, 181, 63, 197, 75, PL.GROUND + 1, crop="carrots")
    farms.crop_patch(g, 181, 78, 197, 88, PL.GROUND + 1, crop="potatoes")
    g.sign(180, PL.GROUND + 1, 44, ["Bay 6", "Wheat / Carrot", "Potato", "manual"], rotation=0)
    g.sign(138, PL.GROUND + 1, 10, ["Wheat, carrot,", "potato, beetroot:", "harvest by hand"], rotation=0)
    # beetroot strip
    farms.crop_patch(g, 125, 78, 143, 88, PL.GROUND + 1, crop="beetroots")
    g.sign(124, PL.GROUND + 1, 75, ["Bay 7", "Beetroot", "manual"], rotation=0)
    # kelp tank (east wall)
    farms.kelp_tank(g, 188, 28, w=3, d=3, height=4)
    g.sign(189, PL.GROUND + 1, 28, ["Kelp tank", "fuel + food", ""], rotation=0)
    # seed / tool store
    storage_wall(g, 126, 86, 142, 86, PL.GROUND + 1, facing="north",
                 labels=["Seeds", "Bonemeal", "Hoes", "Buckets"], step=4)
    g.sign(127, PL.GROUND + 2, 84, ["Farm Store", "tools & seed", ""], rotation=0)
    # maintenance walkway between bays
    for z in range(10, 90, 2):
        if g.get(148, PL.GROUND + 1, z) == AIR:
            g.set(148, PL.GROUND + 1, z, "minecraft:smooth_stone")
        if g.get(176, PL.GROUND + 1, z) == AIR:
            g.set(176, PL.GROUND + 1, z, "minecraft:smooth_stone")


# ---------------------------------------------------------------------------
# B1  RESEARCH WING - enchanting / brewing / library
# ---------------------------------------------------------------------------


def research(g: Grid):
    plaza(g, "B1", deck="minecraft:grass_block")
    x0, z0, x1, z1 = 5, 117, 90, 202
    g.fill(x0, PL.GROUND, z0, x1, PL.GROUND, z1, FLOOR)
    g.fill(x0, PL.GROUND + 1, z0, x1, 50, z1, AIR)
    for h in range(PL.GROUND, 51):
        g.fill(x0, h, z0, x0, h, z1, WALL)
        g.fill(x1, h, z0, x1, h, z1, WALL)
        g.fill(x0, h, z0, x1, h, z0, WALL)
        g.fill(x0, h, z1, x1, h, z1, WALL)
    # first floor
    g.fill(x0 + 1, 50, z0 + 1, x1 - 1, 50, z1 - 1, FLOOR)
    for h in range(51, 58):
        g.fill(x0, h, z0, x0, h, z1, WALL)
        g.fill(x1, h, z0, x1, h, z1, WALL)
        g.fill(x0, h, z0, x1, h, z0, WALL)
        g.fill(x0, h, z1, x1, h, z1, WALL)
        g.fill(x0 + 1, h, z0 + 1, x1 - 1, h, z1 - 1, AIR)
    for (px, pz) in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        g.fill(px, PL.GROUND, pz, px, 58, pz, TRIM)
    windows(g, x0, z0, x1, z1, [PL.GROUND + 3, PL.GROUND + 5, 53, 56], every=3, offset=2)
    wall_band(g, x0, z0, x1, z1, 50, TRIM)
    wall_band(g, x0, z0, x1, z1, 58, TRIM)
    flat_roof(g, x0, z0, x1, z1, 58, "minecraft:polished_deepslate", TRIM, 1, garden=True)
    # octagonal drum + copper dome
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    for h in range(59, 66):
        for dx in range(-9, 10):
            for dz in range(-9, 10):
                d = abs(dx) + abs(dz)
                if 15 <= d <= 17:
                    g.set(cx + dx, h, cz + dz, TRIM if h % 2 else GLASS)
    dome(g, cx, cz, 9, 66, block="minecraft:oxidized_copper", rib=TRIM, height_scale=0.8)
    # entrances
    doorway(g, 44, 117, PL.GROUND, "north", w=5, h=5)
    doorway(g, 5, 157, PL.GROUND, "west", w=5, h=5)
    g.sign(44, PL.GROUND + 1, 115, ["RESEARCH WING", "enchant • brew", "library"], rotation=0)
    # ---- ground floor: enchanting -----------------------------------------
    ex, ez = 40, 150
    g.fill(ex - 4, PL.GROUND, ez - 4, ex + 4, PL.GROUND, ez + 4, "minecraft:deepslate_tiles")
    # 5x5 bookshelf ring at distance 2, two high
    for dx in range(-2, 3):
        for dz in range(-2, 3):
            if max(abs(dx), abs(dz)) == 2:
                for h in (1, 2):
                    g.set(ex + dx, PL.GROUND + h, ez + dz, "minecraft:bookshelf")
    # air gap ring at distance 1 stays clear (the table cell itself is spared)
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            if dx or dz:
                for h in (1, 2):
                    g.set(ex + dx, PL.GROUND + h, ez + dz, AIR)
    g.set(ex, PL.GROUND + 1, ez, "minecraft:enchanting_table")
    g.set(ex, PL.GROUND + 2, ez + 3, LANTERN)
    for (px, pz) in ((ex - 4, ez - 4), (ex + 4, ez - 4), (ex - 4, ez + 4), (ex + 4, ez + 4)):
        g.set(px, PL.GROUND + 1, pz, "minecraft:bookshelf")
        g.set(px, PL.GROUND + 2, pz, LANTERN_FLOOR)
    g.sign(ex, PL.GROUND + 1, ez + 5, ["Enchanting", "15+ shelves", "level 30"], rotation=0)
    # anvil + smithing + grindstone bay
    g.set(58, PL.GROUND + 1, 140, state("minecraft:anvil", facing="north"))
    g.set(60, PL.GROUND + 1, 140, "minecraft:smithing_table")
    g.set(62, PL.GROUND + 1, 140, "minecraft:grindstone")
    g.set(64, PL.GROUND + 1, 140, "minecraft:stonecutter")
    g.chest(58, PL.GROUND + 1, 143, facing="north")
    g.chest(60, PL.GROUND + 1, 143, facing="north")
    g.sign(60, PL.GROUND + 1, 138, ["Repair Bay", "anvil • smith", ""], rotation=0)
    # library stacks
    for x in range(18, 34, 3):
        for z in range(140, 175, 8):
            g.fill(x, PL.GROUND + 1, z, x, PL.GROUND + 3, z + 4, "minecraft:bookshelf")
            g.set(x, PL.GROUND + 4, z, LANTERN)
    g.sign(24, PL.GROUND + 1, 138, ["Library", "stacks A-D", ""], rotation=0)
    # study tables
    for x in range(18, 34, 6):
        g.set(x, PL.GROUND + 1, 182, "minecraft:lectern")
        g.set(x + 1, PL.GROUND + 1, 182, "minecraft:cartography_table")
        g.sign(x, PL.GROUND + 1, 184, ["Study", "", ""], rotation=0)
    # ---- first floor: brewing --------------------------------------------
    for x in range(18, 80, 14):
        g.fill(x, 50, 124, x + 10, 50, 132, "minecraft:deepslate_tiles")
        for k in range(4):
            g.set(x + 2 + k * 2, 51, 126, state("minecraft:brewing_stand",
                  has_bottle_0="false", has_bottle_1="false", has_bottle_2="false"))
        g.chest(x + 1, 51, 130, facing="south")
        g.set(x + 5, 51, 130, "minecraft:cauldron")
        g.sign(x + 4, 51, 129, ["Brewing Lab", "stand + water", ""], rotation=0)
    # potion store
    storage_wall(g, 20, 190, 80, 190, 51, facing="north",
                 labels=["Potions", "Splash", "Lingering", "Ingred."], step=6)
    g.sign(48, 51, 188, ["Potion Store", "labelled chests", ""], rotation=0)
    # map tables upstairs
    for x in range(20, 80, 8):
        g.set(x, 51, 160, "minecraft:cartography_table")
        g.set(x + 1, 51, 160, "minecraft:lectern")
    g.sign(48, 51, 158, ["Survey Room", "maps & charts", ""], rotation=0)
    # stair well between floors
    for i in range(9):
        g.set(80 - i, 50 - i + 0, 157, state("minecraft:deepslate_tile_stairs", facing="west",
              half="bottom", shape="straight", waterlogged="false")) if False else None
    for i in range(8):
        y = PL.GROUND + 1 + i
        g.set(78, y, 157, state("minecraft:deepslate_tile_stairs", facing="west", half="bottom",
              shape="straight", waterlogged="false"))
        g.set(78, y, 156, state("minecraft:deepslate_tile_stairs", facing="west", half="bottom",
              shape="straight", waterlogged="false"))
        g.set(78, y, 158, state("minecraft:deepslate_tile_stairs", facing="west", half="bottom",
              shape="straight", waterlogged="false"))
        g.fill(78, PL.GROUND, 156, 78, y - 1, 158, PL.P["stonebrick"])
    g.fill(72, 50, 156, 78, 50, 158, FLOOR)
    for x in range(73, 78):
        g.set(x, 50, 157, AIR)
    g.sign(76, PL.GROUND + 1, 159, ["Stairs", "to Brewing", "Level 1"], rotation=0)
    # lanterns
    for x in range(x0 + 6, x1 - 4, 12):
        g.set(x, 55, 130, LANTERN)
        g.set(x, PL.GROUND + 6, 170, LANTERN)


# ---------------------------------------------------------------------------
# B3  VILLAGER COMMONS
# ---------------------------------------------------------------------------

PROFESSIONS = [
    ("Librarian", "minecraft:lectern"),
    ("Cartographer", "minecraft:cartography_table"),
    ("Fletcher", "minecraft:fletching_table"),
    ("Toolsmith", "minecraft:smithing_table"),
    ("Weaponsmith", "minecraft:grindstone"),
    ("Armorer", "minecraft:blast_furnace"),
    ("Butcher", "minecraft:smoker"),
    ("Farmer", "minecraft:composter"),
    ("Fisherman", "minecraft:barrel"),
    ("Shepherd", "minecraft:loom"),
    ("Mason", "minecraft:stonecutter"),
    ("Cleric", "minecraft:brewing_stand"),
    ("Leatherworker", "minecraft:cauldron"),
]


def villager_commons(g: Grid):
    plaza(g, "B3", deck="minecraft:polished_andesite")
    x0, z0, x1, z1 = 229, 117, 314, 202
    g.fill(x0, PL.GROUND, z0, x1, PL.GROUND, z1, FLOOR)
    g.fill(x0, PL.GROUND + 1, z0, x1, 56, z1, AIR)
    for h in range(PL.GROUND, 57):
        g.fill(x0, h, z0, x0, h, z1, WALL)
        g.fill(x1, h, z0, x1, h, z1, WALL)
        g.fill(x0, h, z0, x1, h, z0, WALL)
        g.fill(x0, h, z1, x1, h, z1, WALL)
    for (px, pz) in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        g.fill(px, PL.GROUND, pz, px, 56, pz, TRIM)
    windows(g, x0, z0, x1, z1, [PL.GROUND + 3], every=3, offset=1)
    # pitched roof over the market hall
    gable_roof(g, x0 + 1, z0 + 1, x1 - 1, z1 - 1, 57, stair="minecraft:oxidized_cut_copper_stairs",
               ridge="minecraft:oxidized_cut_copper", overhang=2, axis="z", gable=WALL, max_rise=8)
    # bell tower
    bx, bz = 271, 130
    g.fill(bx - 4, PL.GROUND, bz - 4, bx + 4, 70, bz + 4, AIR)
    for h in range(PL.GROUND, 71):
        for (px, pz) in ((bx - 4, bz - 4), (bx + 4, bz - 4), (bx - 4, bz + 4), (bx + 4, bz + 4)):
            g.set(px, h, pz, TRIM)
    for h in range(58, 70):
        if h < 64:
            g.fill(bx - 4, h, bz - 4, bx - 4, h, bz + 4, WALL)
            g.fill(bx + 4, h, bz - 4, bx + 4, h, bz + 4, WALL)
            g.fill(bx - 4, h, bz - 4, bx + 4, h, bz - 4, WALL)
            g.fill(bx - 4, h, bz + 4, bx + 4, h, bz + 4, WALL)
    g.fill(bx - 3, 64, bz - 3, bx + 3, 68, bz + 3, GLASS)
    g.set(bx, 68, bz, "minecraft:bell")
    g.fill(bx - 5, 69, bz - 5, bx + 5, 69, bz + 5, TRIM)
    g.fill(bx - 4, 70, bz - 4, bx + 4, 70, bz + 4, TRIM)
    g.set(bx, 71, bz, "minecraft:end_rod")
    # entrances
    doorway(g, 269, 117, PL.GROUND, "north", w=5, h=5)
    doorway(g, 314, 157, PL.GROUND, "east", w=5, h=5)
    g.sign(269, PL.GROUND + 1, 115, ["VILLAGER", "COMMONS", "trading hall"], rotation=0)
    # ---- trading hall: two rows of cells ---------------------------------
    # aisle runs along x at z = 160..163
    for row in (0, 1):
        zc = 150 if row == 0 else 172
        for i in range(9):
            cx = 240 + i * 8
            # cell 2 deep
            for x in range(cx, cx + 2):
                for z in (zc, zc + 1):
                    g.set(x, PL.GROUND + 1, z, "minecraft:polished_deepslate")
                g.set(x, PL.GROUND + 2, zc, AIR)
                g.set(x, PL.GROUND + 2, zc + 1, AIR)
                g.set(x, PL.GROUND + 3, zc, AIR)
                g.set(x, PL.GROUND + 3, zc + 1, AIR)
            # workstation at the back of the cell
            prof, block = PROFESSIONS[(i + row * 9) % len(PROFESSIONS)]
            g.set(cx, PL.GROUND + 2, zc + (1 if row == 0 else 0), block)
            # side walls
            for h in (1, 2, 3):
                g.set(cx - 1, PL.GROUND + h, zc, WALL)
                g.set(cx - 1, PL.GROUND + h, zc + 1, WALL)
                g.set(cx + 2, PL.GROUND + h, zc, WALL)
                g.set(cx + 2, PL.GROUND + h, zc + 1, WALL)
            # front fence gate
            g.set(cx, PL.GROUND + 2, zc + (2 if row == 0 else -1),
                  state("minecraft:oak_fence_gate", facing="east", in_wall="false", open="false", powered="false"))
            g.set(cx + 1, PL.GROUND + 2, zc + (2 if row == 0 else -1),
                  state("minecraft:oak_fence_gate", facing="east", in_wall="false", open="false", powered="false"))
            g.sign(cx, PL.GROUND + 4, zc + (2 if row == 0 else -1), [prof, "cell", "ring bell"], rotation=0)
            # bed for the villager (needed for panic-free rest)
            g.set(cx, PL.GROUND + 2, zc + (0 if row == 0 else 1),
                  state("minecraft:white_bed", facing="north" if row == 0 else "south",
                        occupied="false", part="foot"))
    g.sign(266, PL.GROUND + 1, 161, ["TRADING HALL", "18 cells", "ring the bell"], rotation=0)
    # ---- breeder ----------------------------------------------------------
    g.fill(236, PL.GROUND, 182, 262, PL.GROUND, 198, "minecraft:dark_oak_planks")
    for h in (1, 2, 3):
        g.fill(236, PL.GROUND + h, 182, 262, PL.GROUND + h, 182, WALL)
        g.fill(236, PL.GROUND + h, 198, 262, PL.GROUND + h, 198, WALL)
        g.fill(236, PL.GROUND + h, 182, 236, PL.GROUND + h, 198, WALL)
        g.fill(262, PL.GROUND + h, 182, 262, PL.GROUND + h, 198, WALL)
    for i in range(3):
        for j in range(2):
            bx = 241 + i * 6
            bz = 186 + j * 5
            g.set(bx, PL.GROUND + 1, bz, state("minecraft:white_bed", facing="south", occupied="false", part="foot"))
            g.set(bx, PL.GROUND + 1, bz + 1, state("minecraft:white_bed", facing="south", occupied="false", part="head"))
    g.set(240, PL.GROUND + 1, 195, state("minecraft:dispenser", facing="north", triggered="false"))
    g.set(242, PL.GROUND + 1, 195, "minecraft:composter")
    # baby drop shaft into the holding cell
    g.fill(258, PL.GROUND, 190, 259, PL.GROUND, 191, "minecraft:hopper[facing=down,enabled=true]")
    g.chest(258, PL.GROUND - 1, 190, facing="east")
    g.sign(249, PL.GROUND + 1, 184, ["Breeder", "2 villagers, 6 beds", "feed carrots"], rotation=0)
    # ---- market stalls ----------------------------------------------------
    for i in range(3):
        sx = 240 + i * 12
        g.fill(sx, PL.GROUND + 1, 124, sx + 6, PL.GROUND + 1, 128, "minecraft:dark_oak_planks")
        for (px, pz) in ((sx, 124), (sx + 6, 124), (sx, 128), (sx + 6, 128)):
            g.set(px, PL.GROUND + 2, pz, "minecraft:dark_oak_fence")
        g.fill(sx, PL.GROUND + 3, 124, sx + 6, PL.GROUND + 3, 128, "minecraft:red_wool")
        g.set(sx + 3, PL.GROUND + 2, 126, "minecraft:composter")
    g.sign(252, PL.GROUND + 1, 122, ["Market", "stalls", ""], rotation=0)
    # lanterns
    for x in range(x0 + 6, x1 - 4, 10):
        g.set(x, 55, 145, LANTERN)
        g.set(x, 55, 178, LANTERN)
