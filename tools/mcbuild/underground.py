"""Underground works: Great Vault, Nether Gate, Service Level, Deepworks."""

from __future__ import annotations

from . import farms
from . import plan as PL
from .furnish import LANTERN, LANTERN_FLOOR, display_case, storage_wall
from .grid import AIR, Grid, state
from .shapes import DIRS, perp

WALL = PL.P["wall"]
TRIM = PL.P["wall_trim"]
FLOOR = PL.P["floor"]
CEIL = PL.P["ceiling"]


def hall(g: Grid, x0, z0, x1, z1, walk, ceil, floor_block=FLOOR, wall=WALL, ceiling=CEIL):
    """Carve a rectangular room: slab at walk-1, open walk..ceil-1, ceiling at ceil."""
    g.fill(x0, walk - 1, z0, x1, walk - 1, z1, floor_block)
    g.fill(x0, walk, z0, x1, ceil - 1, z1, AIR)
    g.fill(x0, ceil, z0, x1, ceil, z1, ceiling)
    for h in range(walk, ceil):
        g.set(x0, h, z0, wall)
        g.set(x1, h, z0, wall)
        g.set(x0, h, z1, wall)
        g.set(x1, h, z1, wall)
        g.fill(x0, h, z0, x1, h, z0, wall)
        g.fill(x0, h, z1, x1, h, z1, wall)
        g.fill(x0, h, z0, x0, h, z1, wall)
        g.fill(x1, h, z0, x1, h, z1, wall)


def opening(g: Grid, x, z, walk, facing, w=4, h=4):
    if facing in ("north", "south"):
        for i in range(w):
            for k in range(h):
                g.set(x + i, walk + k, z, AIR)
    else:
        for i in range(w):
            for k in range(h):
                g.set(x, walk + k, z + i, AIR)


# ---------------------------------------------------------------------------
# L2  GREAT VAULT
# ---------------------------------------------------------------------------

VAULT = (110, 209)

LABELS = [
    ["Ores"], ["Ingots"], ["Gems"], ["Stone"], ["Wood"], ["Crops"], ["Food"],
    ["Wool"], ["Redstone"], ["Rails"], ["Potions"], ["Books"], ["Nether"],
    ["End"], ["Mob Drops"], ["Shulkers"], ["Valuables"], ["Locked"],
]


def great_vault(g: Grid):
    x0, z0, x1, z1 = VAULT[0], VAULT[0], VAULT[1], VAULT[1]
    walk, ceil = PL.L2_FLOOR, PL.L2_CEIL
    hall(g, x0, z0, x1, z1, walk, ceil)
    # colonnade
    for x in range(x0 + 10, x1, 12):
        for z in range(z0 + 10, z1, 12):
            if 150 <= x <= 170 and 150 <= z <= 170:
                continue
            g.fill(x, walk, z, x, ceil - 1, z, TRIM)
            g.set(x, ceil - 1, z, PL.P["lamp_sea"])
    # aisles of chests (west and east of the stair well)
    idx = 0
    for (ax0, ax1, side) in ((x0 + 2, 150, 0), (170, x1 - 2, 1)):
        for z in range(z0 + 4, z1 - 2, 7):
            for k in (0, 1):
                zz = z + k * 2
                storage_wall(g, ax0, zz, ax1, zz, walk, facing="south" if k == 0 else "north",
                             labels=LABELS[idx % len(LABELS)], step=5)
                idx += 1
            for x in range(ax0 + 3, ax1, 8):
                g.set(x, ceil - 1, z + 1, LANTERN_FLOOR)
    # secure vault (iron door) in the north-west corner
    g.fill(x0 + 2, walk, z0 + 2, x0 + 14, walk, z0 + 12, "minecraft:deepslate_tiles")
    for h in range(walk + 1, walk + 4):
        g.fill(x0 + 2, h, z0 + 2, x0 + 14, h, z0 + 2, WALL)
        g.fill(x0 + 2, h, z0 + 12, x0 + 14, h, z0 + 12, WALL)
        g.fill(x0 + 2, h, z0 + 2, x0 + 2, h, z0 + 12, WALL)
        g.fill(x0 + 14, h, z0 + 2, x0 + 14, h, z0 + 12, WALL)
    g.fill(x0 + 2, walk + 4, z0 + 2, x0 + 14, walk + 4, z0 + 12, "minecraft:deepslate_tiles")
    for h in (walk + 1, walk + 2):
        g.set(x0 + 8, h, z0 + 12, state("minecraft:iron_door", facing="north", half="lower" if h == walk + 1 else "upper", powered="false", open="false"))
    g.set(x0 + 7, walk + 1, z0 + 12, state("minecraft:stone_button", face="wall", facing="north", powered="false"))
    for x in range(x0 + 4, x0 + 13, 2):
        g.chest(x, walk + 1, z0 + 10, facing="north")
        g.chest(x, walk + 1, z0 + 4, facing="south")
    for (cx, cz) in ((x0 + 5, z0 + 6), (x0 + 11, z0 + 6)):
        display_case(g, cx, walk + 1, cz, "minecraft:netherite_block")
    g.sign(x0 + 8, walk + 1, z0 + 13, ["SECURE VAULT", "authorised only", ""], rotation=0)
    # shulker storage bay
    for z in range(z0 + 14, z0 + 30, 3):
        for x in range(x0 + 3, x0 + 20, 2):
            g.chest(x, walk, z, facing="up")
    g.sign(x0 + 10, walk + 1, z0 + 13, ["Shulker Bay", "box storage", ""], rotation=0)
    # ender annex: shared-inventory ender chests + end preparation board
    ex, ez = x0 + 26, z0 + 20
    g.fill(ex - 2, walk, ez - 2, ex + 4, walk, ez + 2, "minecraft:deepslate_tiles")
    for x in range(ex, ex + 3):
        g.set(x, walk + 1, ez, "minecraft:ender_chest")
        g.set(x, walk + 2, ez, "minecraft:deepslate_tiles")
    g.set(ex + 4, walk + 1, ez, "minecraft:chest")
    g.sign(ex + 1, walk + 1, ez + 1, ["Ender Annex", "shared storage", ""], rotation=0)
    g.sign(ex + 1, walk + 1, ez + 2, ["End Prep", "12 eyes • pearls", "slow falling"], rotation=0)
    # signage at the stair well
    for (sx, sz, rot) in ((150, 152, 0), (170, 168, 8), (152, 170, 12), (168, 152, 4)):
        g.set(sx, walk, sz, "minecraft:polished_deepslate")
        g.sign(sx, walk + 1, sz, ["GREAT VAULT", "y=18", "HQ stair"], rotation=rot)


# ---------------------------------------------------------------------------
# L2  NETHER GATE
# ---------------------------------------------------------------------------


def nether_gate(g: Grid):
    """Sealed nether portal hall under the research wing."""
    x0, z0, x1, z1 = 18, 130, 82, 186
    walk, ceil = PL.L2_FLOOR, PL.L2_CEIL
    hall(g, x0, z0, x1, z1, walk, ceil, floor_block="minecraft:blackstone",
         wall="minecraft:polished_blackstone", ceiling="minecraft:nether_bricks")
    # obsidian portal frame 4x5 (interior 2x3)
    px, pz = 50, 148
    for h in range(walk + 1, walk + 5):
        g.set(px - 1, h, pz, "minecraft:obsidian")
        g.set(px + 2, h, pz, "minecraft:obsidian")
    g.fill(px, walk + 5, pz, px + 1, walk + 5, pz, "minecraft:obsidian")
    g.fill(px, walk + 1, pz, px + 1, walk + 4, pz, AIR)
    g.set(px, walk + 1, pz, "minecraft:obsidian")
    g.set(px, walk, pz, "minecraft:polished_blackstone")
    g.set(px + 1, walk, pz, "minecraft:polished_blackstone")
    for (dx, dz) in ((-2, 0), (3, 0)):
        g.fill(px + dx, walk + 1, pz, px + dx, walk + 5, pz, "minecraft:polished_blackstone")
    g.fill(px - 2, walk + 6, pz, px + 3, walk + 6, pz, "minecraft:polished_blackstone")
    # lava moat + glow
    g.fill(x0 + 4, walk - 1, z0 + 4, x1 - 4, walk - 1, z0 + 5, "minecraft:lava[level=0]")
    g.fill(x0 + 4, walk - 1, z1 - 5, x1 - 4, walk - 1, z1 - 4, "minecraft:lava[level=0]")
    g.fill(x0 + 4, walk - 2, z0 + 4, x1 - 4, walk - 2, z0 + 5, "minecraft:obsidian")
    g.fill(x0 + 4, walk - 2, z1 - 5, x1 - 4, walk - 2, z1 - 4, "minecraft:obsidian")
    for x in range(x0 + 6, x1 - 4, 6):
        g.set(x, ceil - 1, z0 + 8, "minecraft:shroomlight")
        g.set(x, ceil - 1, z1 - 8, "minecraft:shroomlight")
    # nether supplies
    storage_wall(g, x0 + 6, z0 + 10, x1 - 6, z0 + 10, walk, facing="south",
                 labels=["Nether Kit", "Fire Res", "Gold", "Obsidian", "Flint"], step=6)
    g.sign(px, walk + 1, pz + 3, ["NETHER GATE", "light with flint", "airlock ahead"], rotation=0)
    # airlock with iron doors
    for h in (walk + 1, walk + 2):
        g.set(px - 6, h, z0 + 8, state("minecraft:iron_door", facing="east", half="lower" if h == walk + 1 else "upper", powered="false", open="false"))
    g.set(px - 7, walk + 1, z0 + 8, state("minecraft:stone_button", face="wall", facing="east", powered="false"))


# ---------------------------------------------------------------------------
# L3  SERVICE LEVEL (item collection + maintenance)
# ---------------------------------------------------------------------------


def service_level(g: Grid):
    walk, ceil = PL.L3_FLOOR, PL.L3_CEIL
    # hall under the farm hall
    hall(g, 120, 8, 199, 87, walk, ceil)
    for x in range(124, 196, 6):
        for z in (14, 40, 66, 84):
            g.set(x, ceil - 1, z, PL.P["lamp_sea"])
    # hopper bus collecting from the farms above
    for z in (20, 46, 66):
        for x in range(124, 196):
            g.set(x, walk, z, "minecraft:hopper[facing=east,enabled=true]")
        g.chest(196, walk, z, facing="west")
        for x in range(126, 194, 16):
            g.sign(x, walk + 1, z + 1, ["Maintenance", "hopper bus", ""], rotation=0)
    # service stairs up to the farm hall
    for i in range(10):
        y = PL.GROUND - i
        g.set(190, y, 60 + i, state("minecraft:stone_brick_stairs", facing="south", half="bottom",
              shape="straight", waterlogged="false"))
        g.fill(189, walk, 60 + i, 189, y - 1, 60 + i, PL.P["stonebrick"])
        g.fill(190, walk, 60 + i, 191, y - 1, 60 + i, PL.P["stonebrick"])
    g.fill(190, walk, 70, 196, walk, 74, FLOOR)
    g.sign(192, walk + 1, 58, ["Service Stair", "up to Farm Hall", ""], rotation=0)
    # maintenance store
    for x in range(126, 160, 2):
        g.barrel(x, walk, 30, facing="up")
        g.barrel(x, walk + 1, 30, facing="up")
    g.sign(140, walk + 1, 28, ["Maintenance", "spare parts", ""], rotation=0)
    # water/wiring chase along the east wall
    for z in range(10, 86, 4):
        g.set(196, walk + 1, z, "minecraft:copper_block")
        g.set(196, walk + 2, z, PL.P["wall"])
    # hall under the villager commons (storage + sorting)
    hall(g, 232, 120, 311, 199, walk, ceil)
    for x in range(236, 308, 8):
        for z in (126, 150, 174, 196):
            g.set(x, ceil - 1, z, PL.P["lamp_sea"])
    for z in (134, 158, 182):
        for x in range(236, 308):
            g.set(x, walk, z, "minecraft:hopper[facing=east,enabled=true]")
        g.chest(308, walk, z, facing="west")
    storage_wall(g, 236, 196, 306, 196, walk, facing="north",
                 labels=["Overflow", "Excess", "Reserve"], step=8)


# ---------------------------------------------------------------------------
# L1  DEEPWORKS
# ---------------------------------------------------------------------------


def deepworks(g: Grid):
    walk, ceil = PL.L1_FLOOR, PL.L1_CEIL
    # slime-ready room under the mob tower
    farms.slime_room(g, 120, 240, 164, 284, walk)
    g.sign(142, walk + 1, 238, ["Slime Room", "verify slime chunk", "F3+G in game"], rotation=0)
    # lava collection chamber under the mining works
    hall(g, 20, 236, 84, 300, walk, ceil, floor_block="minecraft:blackstone",
         wall="minecraft:polished_blackstone", ceiling="minecraft:nether_bricks")
    g.fill(30, walk - 1, 250, 70, walk - 1, 258, "minecraft:lava[level=0]")
    g.fill(30, walk - 2, 250, 70, walk - 2, 258, "minecraft:obsidian")
    for x in range(32, 70, 4):
        g.set(x, walk, 254, "minecraft:polished_blackstone")
    g.sign(44, walk + 1, 260, ["Lava Works", "renewable source", ""], rotation=0)
    # deep storage: bulk barrels under the HQ
    hall(g, 118, 118, 202, 202, walk, ceil)
    for x in range(122, 198, 4):
        for z in range(122, 198, 4):
            if 150 <= x <= 170 and 150 <= z <= 170:
                continue
            g.barrel(x, walk, z, facing="up")
            g.barrel(x, walk + 1, z, facing="up")
    g.sign(160, walk + 1, 176, ["Deep Store", "bulk barrels", "y=4"], rotation=0)
    for x in range(124, 196, 10):
        g.set(x, ceil - 1, 140, PL.P["lamp_sea"])
        g.set(x, ceil - 1, 180, PL.P["lamp_sea"])
    # rail loop along the ring corridors
    for (a, b) in PL.STREETS:
        for z in range(4, PL.L - 4):
            if g.get(a + 5, walk, z) == AIR:
                g.set(a + 5, walk, z, state("minecraft:rail", shape="north_south", waterlogged="false"))
        for x in range(4, PL.W - 4):
            if g.get(x, walk, a + 5) == AIR:
                g.set(x, walk, a + 5, state("minecraft:rail", shape="east_west", waterlogged="false"))
    # powered rail every 16 with a redstone block (no clocks, always on)
    for z in range(20, PL.L - 20, 32):
        g.set(98 + 5, walk, z, state("minecraft:powered_rail", powered="true", shape="north_south", waterlogged="false"))
        g.set(98 + 5, walk - 1, z, "minecraft:redstone_block")
        g.set(210 + 5, walk, z, state("minecraft:powered_rail", powered="true", shape="north_south", waterlogged="false"))
        g.set(210 + 5, walk - 1, z, "minecraft:redstone_block")
    # mine shaft connection (C1 shaft at 30,258 -> L1)
    g.fill(28, walk, 258, 34, walk, 262, "minecraft:deepslate_tiles")
    g.set(30, walk, 262, state("minecraft:rail", shape="north_south", waterlogged="false"))
    g.sign(26, walk + 1, 260, ["Mining Shaft", "C1 headframe", ""], rotation=0)
    # bunker under the industry wing
    hall(g, 236, 20, 306, 78, walk, ceil)
    for h in (walk + 1, walk + 2):
        g.fill(238, h, 22, 304, h, 22, WALL)
    for x in range(240, 304, 4):
        g.set(x, walk, 26, state("minecraft:white_bed", facing="south", occupied="false", part="foot"))
        g.set(x, walk, 27, state("minecraft:white_bed", facing="south", occupied="false", part="head"))
    storage_wall(g, 240, 40, 300, 40, walk, facing="south",
                 labels=["Rations", "Water", "Arrows", "Blocks"], step=8)
    g.fill(250, walk, 60, 292, walk, 74, "minecraft:stone_bricks")
    g.sign(270, walk + 1, 58, ["EMERGENCY BUNKER", "beds + supplies", ""], rotation=0)
    for x in range(240, 300, 10):
        g.set(x, ceil - 1, 50, PL.P["lamp_sea"])
