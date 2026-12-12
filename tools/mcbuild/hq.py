"""B2 - Central Headquarters: 9-storey stepped tower around a spiral stair well."""

from __future__ import annotations

from . import plan as PL
from .forms import flat_roof, gable_roof, railing, square_spiral, wall_band, windows
from .furnish import LANTERN, LANTERN_FLOOR, display_case, lantern_row, potted_plant, storage_wall, table
from .grid import AIR, Grid, state
from .shapes import DIRS, perp

# storey floors and their footprints
STOREYS = [
    (42, 117, 202),
    (50, 123, 196),
    (58, 123, 196),
    (66, 123, 196),
    (74, 123, 196),
    (82, 129, 190),
    (90, 129, 190),
    (98, 129, 190),
    (106, 129, 190),
]
ROOF_Y = 114
ROOF_RECT = (129, 190)
WELL = (154, 165)
CORE = (158, 161)

WALL = PL.P["wall"]
TRIM = PL.P["wall_trim"]
FLOOR = PL.P["floor"]
CEIL = PL.P["ceiling"]
GLASS = PL.P["glass"]
ACCENT = PL.P["accent"]
ACCENT2 = PL.P["accent2"]


def rect_for(y):
    for fy, a, b in STOREYS:
        if fy == y:
            return a, b
    if y == ROOF_Y:
        return ROOF_RECT
    raise KeyError(y)


def hq_shell(g: Grid):
    # floor plates
    for (y, a, b) in STOREYS:
        g.fill(a, y, a, b, y, b, FLOOR)
        if y > 42:
            g.fill(WELL[0], y, WELL[1], WELL[1], y, WELL[0], AIR)
        # decorative floor inlay ring
        for t in (3, 4):
            if a + t < WELL[0]:
                wall_band(g, a + t, a + t, b - t, b - t, y, "minecraft:smooth_stone") if False else None
    # walls per storey
    for i, (y, a, b) in enumerate(STOREYS):
        top = y + 7 if i < len(STOREYS) - 1 else ROOF_Y - 1
        # clearing
        g.fill(a + 1, y + 1, a + 1, b - 1, top, b - 1, AIR)
        for h in range(y, top + 1):
            g.fill(a, h, a, b, h, a, WALL if h % 8 else TRIM)
            g.fill(a, h, b, b, h, b, WALL if h % 8 else TRIM)
            g.fill(a, h, a, a, h, b, WALL if h % 8 else TRIM)
            g.fill(b, h, a, b, h, b, WALL if h % 8 else TRIM)
        # corner pilasters
        for (px, pz) in ((a, a), (b, a), (a, b), (b, b)):
            g.fill(px, y, pz, px, top, pz, TRIM)
        # glazing bands
        windows(g, a, a, b, b, [y + 2, y + 5], wall_glass=GLASS, every=3, offset=2)
        # horizontal trim course
        wall_band(g, a, a, b, b, top, TRIM)
    # terraces at the setbacks
    for (yy, ox0, ox1, ix0, ix1) in ((50, 117, 202, 123, 196), (82, 123, 196, 129, 190)):
        bands = [
            (ox0, ox0, ox1, ix0 - 1),
            (ox0, ix1 + 1, ox1, ox1),
            (ox0, ox0, ix0 - 1, ox1),
            (ix1 + 1, ox0, ox1, ox1),
        ]
        for (bx0, bz0, bx1, bz1) in bands:
            g.fill(bx0, yy, bz0, bx1, yy, bz1, "minecraft:polished_andesite")
        railing(g, ox0, ox0, ox1, ox1, yy + 1)
        for x in range(ox0 + 2, ox1 - 1, 4):
            for z in (ox0 + 2, ox1 - 2):
                if g.get(x, yy + 1, z) == AIR:
                    g.set(x, yy + 1, z, "minecraft:grass_block")
                    g.set(x, yy + 2, z, "minecraft:oak_sapling")
        for z in range(ox0 + 3, ox1 - 1, 5):
            for x in (ox0 + 2, ox1 - 2):
                if g.get(x, yy + 1, z) == AIR:
                    g.set(x, yy + 1, z, PL.P["lamp_sea"])
    # roof deck + skylight
    a, b = ROOF_RECT
    g.fill(a, ROOF_Y, a, b, ROOF_Y, b, "minecraft:polished_deepslate")
    g.fill(WELL[0], ROOF_Y, WELL[1], WELL[1], ROOF_Y, WELL[0], AIR)
    railing(g, a, a, b, b, ROOF_Y + 1)
    # glass pyramid over the well
    cx, cz = (WELL[0] + WELL[1]) // 2, (WELL[0] + WELL[1]) // 2
    for k in range(6):
        r = 6 - k
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if abs(dx) == r or abs(dz) == r or k == 5:
                    g.set(cx + dx, ROOF_Y + 1 + k, cz + dz, GLASS)
    g.set(cx, ROOF_Y + 7, cz, "minecraft:end_rod")


def hq_well(g: Grid):
    """Corner columns + grand spiral stair: L1 (y=4) all the way to the roof."""
    well = (WELL[0], WELL[1])
    # carve the shaft below the ground floor
    g.fill(well[0], PL.L1_FLOOR, well[1], well[1], PL.GROUND - 1, well[0], AIR)
    for (px, pz) in ((153, 153), (166, 153), (153, 166), (166, 166)):
        g.fill(px, PL.L1_FLOOR, pz, px, ROOF_Y - 1, pz, TRIM)
        for y in range(PL.L1_FLOOR + 4, ROOF_Y, 8):
            g.set(px, y, pz, ACCENT)
    landings = square_spiral(
        g, well[0], well[1], 12, ROOF_Y - 1, PL.L1_FLOOR, inset=2, stair="minecraft:stone_brick_stairs",
        fill=PL.P["stonebrick"], solid_core=(CORE[0], CORE[1], CORE[0], CORE[1]), tread=2,
    )
    g.fill(CORE[0], PL.L1_FLOOR, CORE[0], CORE[1], ROOF_Y - 1, CORE[1], WALL)
    g.fill(CORE[0] + 1, PL.L1_FLOOR, CORE[0] + 1, CORE[1] - 1, ROOF_Y - 1, CORE[1] - 1, "minecraft:copper_block")
    for y in range(PL.L1_FLOOR + 2, ROOF_Y, 6):
        g.set(well[0], y, (well[0] + well[1]) // 2, LANTERN_FLOOR)
        g.set(well[1], y, (well[0] + well[1]) // 2, LANTERN_FLOOR)
    # doorways from the shaft into each underground level
    for (y, label) in ((PL.L1_FLOOR, "Deepworks"), (PL.L2_FLOOR, "Vault Level"), (PL.L3_FLOOR, "Service Level")):
        for side in ("north", "south", "east", "west"):
            if side in ("north", "south"):
                cz = 153 if side == "north" else 166
                for x in range(157, 163):
                    for h in range(1, 4):
                        g.set(x, y + h, cz, AIR)
            else:
                cx = 153 if side == "west" else 166
                for z in range(157, 163):
                    for h in range(1, 4):
                        g.set(cx, y + h, z, AIR)
        g.sign(159, y + 1, 152, [label, f"y={y}", "HQ shaft"], rotation=0)
    return landings


# ---------------------------------------------------------------------------
# ground floor: grand hall
# ---------------------------------------------------------------------------

TROPHY = [
    "minecraft:ancient_debris", "minecraft:netherite_block", "minecraft:diamond_block",
    "minecraft:emerald_block", "minecraft:gold_block", "minecraft:lapis_block",
    "minecraft:amethyst_block", "minecraft:sea_lantern", "minecraft:beacon",
    "minecraft:end_stone", "minecraft:purpur_block", "minecraft:redstone_block",
]


def hq_ground(g: Grid):
    a, b = 117, 202
    y = 42
    # entrances on the four axes
    for (x, z, f) in ((157, 117, "north"), (157, 202, "south"), (117, 157, "west"), (202, 157, "east")):
        if f in ("north", "south"):
            for i in range(7):
                for h in range(6):
                    g.set(x + i - 1, y + 1 + h, z, AIR)
            g.fill(x - 2, y + 1, z, x - 2, y + 6, z, TRIM)
            g.fill(x + 6, y + 1, z, x + 6, y + 6, z, TRIM)
            g.fill(x - 1, y + 7, z, x + 5, y + 7, z, TRIM)
        else:
            for i in range(7):
                for h in range(6):
                    g.set(x, y + 1 + h, z + i - 1, AIR)
            g.fill(x, y + 1, z - 2, x, y + 6, z - 2, TRIM)
            g.fill(x, y + 1, z + 6, x, y + 6, z + 6, TRIM)
            g.fill(x, y + 7, z - 1, x, y + 7, z + 5, TRIM)
    # inlaid axis paths
    g.fill(159, y, 118, 160, y, 153, "minecraft:smooth_quartz")
    g.fill(159, y, 166, 160, y, 201, "minecraft:smooth_quartz")
    g.fill(118, y, 159, 153, y, 160, "minecraft:smooth_quartz")
    g.fill(166, y, 159, 201, y, 160, "minecraft:smooth_quartz")
    g.fill(152, y, 152, 167, y, 167, "minecraft:quartz_bricks")
    # reception desks (four)
    for (dx, dz, rot) in ((0, -1, 0), (0, 1, 8), (-1, 0, 12), (1, 0, 4)):
        cx = 159 + dx * 8
        cz = 159 + dz * 8
        if dx == 0:
            g.fill(cx - 5, y, cz, cx + 5, y, cz, "minecraft:dark_oak_planks")
            g.set(cx, y + 1, cz, "minecraft:bell")
            g.sign(cx - 4, y + 1, cz, ["Reception", "Info Desk", ""], rotation=rot)
            g.sign(cx + 4, y + 1, cz, ["Visitors", "Sign In", ""], rotation=rot)
        else:
            g.fill(cx, y, cz - 5, cx, y, cz + 5, "minecraft:dark_oak_planks")
            g.set(cx, y + 1, cz, "minecraft:bell")
            g.sign(cx, y + 1, cz - 4, ["Reception", "Info Desk", ""], rotation=rot)
            g.sign(cx, y + 1, cz + 4, ["Visitors", "Sign In", ""], rotation=rot)
    # trophy alcoves along the four walls
    n = 0
    for x in range(124, 196, 9):
        for z in (119, 200):
            display_case(g, x, y, z, TROPHY[n % len(TROPHY)])
            n += 1
    for z in range(124, 196, 9):
        for x in (119, 200):
            display_case(g, x, y, z, TROPHY[n % len(TROPHY)])
            n += 1
    # direction boards
    g.sign(159, y + 1, 121, ["== NORTH ==", "A2 Farm Hall", "A1 Ironworks W", "A3 Industry E"], rotation=8)
    g.sign(159, y + 1, 198, ["== SOUTH ==", "C2 Mob Tower", "C1 Mining W", "B3 Villagers E"], rotation=0)
    g.sign(121, y + 1, 159, ["== WEST ==", "B1 Research", "A1/C1 Works", ""], rotation=12)
    g.sign(198, y + 1, 159, ["== EAST ==", "B3 Villagers", "A3/C3 E", ""], rotation=4)
    g.sign(155, y + 1, 168, ["Grand Stair", "Floors 1-8", "Roof access"], rotation=0)
    # seating + greenery
    for (sx, sz) in ((134, 134), (185, 134), (134, 185), (185, 185)):
        g.fill(sx - 2, y, sz - 2, sx + 2, y, sz + 2, "minecraft:moss_block")
        g.fill(sx - 1, y + 1, sz - 1, sx + 1, y + 1, sz + 1, "minecraft:oak_leaves")
        for p in ((sx - 2, sz - 2), (sx + 2, sz - 2), (sx - 2, sz + 2), (sx + 2, sz + 2)):
            potted_plant(g, p[0], y + 1, p[1])
    for x in range(126, 196, 8):
        for z in (130, 189):
            g.set(x, y + 6, z, LANTERN)
    for z in range(126, 196, 8):
        for x in (130, 189):
            g.set(x, y + 6, z, LANTERN)


# ---------------------------------------------------------------------------
# floor 1 & 2: storage
# ---------------------------------------------------------------------------

CATEGORIES = [
    ["Ores", "Raw", "Blocks"], ["Iron", "Gold", "Copper"], ["Redstone", "Lapis", "Quartz"],
    ["Diamonds", "Emeralds", "Netherite"], ["Stone", "Deepslate", "Tuff"], ["Dirt", "Sand", "Gravel"],
    ["Logs", "Planks", "Leaves"], ["Crops", "Seeds", "Food"], ["Meat", "Fish", "Stew"],
    ["Wool", "Dyes", "Carpets"], ["Tools", "Armour", "Weapons"], ["Potions", "Brewing", "Books"],
    ["Redstone", "Rails", "Machines"], ["Mob Drops", "Bones", "String"], ["Nether", "Blaze", "Souls"],
    ["End", "Chorus", "Shulkers"], ["Glass", "Clay", "Terra"], ["Valuables", "Trophy", "Locked"],
]


def hq_storage(g: Grid):
    a, b = 123, 196
    y = 50
    labels = list(CATEGORIES)
    # aisles west and east of the well
    idx = 0
    for side in (-1, 1):
        if side < 0:
            xa, xb = a + 1, 148
        else:
            xa, xb = 171, b - 1
        for zi in range(128, 193, 8):
            # chests on both sides of the aisle
            storage_wall(g, xa, zi - 1, xb, zi - 1, y, facing="south", labels=labels[idx % len(labels)], step=6)
            storage_wall(g, xa, zi + 1, xb, zi + 1, y, facing="north", labels=labels[(idx + 1) % len(labels)], step=6)
            idx += 2
            # aisle lighting
            for x in range(xa + 2, xb, 8):
                g.set(x, y + 5, zi, LANTERN)
    # central crafting island on the ring
    for (x, z) in ((151, 130), (168, 130), (151, 188), (168, 188)):
        g.set(x, y, z, "minecraft:crafting_table")
        g.set(x + 1, y, z, "minecraft:cartography_table")
        g.set(x - 1, y, z, "minecraft:smithing_table")
        g.set(x, y, z + 1, LANTERN)
    g.sign(151, y + 1, 126, ["Storage Vault", "Floor 1 of 2", "Aisles A-H"], rotation=0)
    g.sign(150, y + 1, 168, ["Bulk goods on", "Floor 2 (up)", ""], rotation=0)


def hq_bulk(g: Grid):
    a, b = 123, 196
    y = 58
    # barrel aisles in the west half
    for zi in range(128, 193, 6):
        for x in range(a + 2, 148, 1):
            g.barrel(x, y, zi, facing="up")
            g.barrel(x, y + 1, zi, facing="up")
        g.sign(a + 6, y + 2, zi, ["Bulk Store", f"Aisle {zi - 127}"], rotation=0)
    # shulker vault east
    for zi in range(128, 193, 8):
        g.fill(171, y, zi, 194, y, zi, "minecraft:deepslate_tiles")
        for x in range(172, 194, 2):
            g.chest(x, y + 1, zi, facing="north")
        g.sign(180, y + 2, zi, ["Shulker Vault", "Boxes only", ""], rotation=0)
    # overflow chests against the north wall
    storage_wall(g, a + 1, a + 1, b - 1, a + 1, y, facing="south", labels=["Overflow", "Overflow", "Overflow"], step=4)
    g.sign(159, y + 1, 126, ["Floor 2", "Bulk + Shulkers", ""], rotation=0)


# ---------------------------------------------------------------------------
# floor 3: living quarters
# ---------------------------------------------------------------------------


def perimeter_rooms(g: Grid, a, b, y, room_d=9, corr_w=3, wall=WALL, floor=FLOOR, door_h=3, label="Room"):
    """Ring corridor + bedrooms around the perimeter of a floor plate."""
    rooms = []
    inner = a + room_d + corr_w + 1
    # north band
    for x0 in range(a + 1, b, 9):
        x1 = min(x0 + 8, b - 1)
        g.fill(x0, y, a + 1, x0, y + 6, a + room_d, wall)
        g.fill(x0, y + 1, a + 1, x0, y + 6, a + room_d, AIR)
        rooms.append((x0 + 1, a + 1, x1 - 1, a + room_d - 1))
        for dx in range(1, 3):
            for h in range(1, 4):
                g.set(x0 + dx, y + h, a + room_d, AIR)
    g.fill(a + 1, y, a + room_d, b - 1, y, a + room_d, wall)
    g.fill(a + 1, y + 1, a + room_d, b - 1, y + 6, a + room_d, AIR)
    g.fill(a + 1, y + 7, a + 1, b - 1, y + 7, a + room_d, CEIL)
    return rooms


def hq_living(g: Grid):
    a, b = 123, 196
    y = 66
    colours = ["red", "blue", "white", "red", "blue", "white"]
    # 12 bedrooms along the perimeter (north/south bands)
    n = 0
    for side in (0, 1):
        za = a + 1 if side == 0 else b - 11
        zb = a + 10 if side == 0 else b - 2
        for x0 in range(a + 2, b - 8, 9):
            for x in (x0, x0 + 8):
                g.fill(x, y + 1, za, x, y + 6, zb, WALL)
            g.fill(x0 + 1, y + 1, za, x0 + 7, y + 6, zb, AIR)
            g.fill(x0 + 1, y, za, x0 + 7, y, zb, PL.P["wood"])
            g.set(x0 + 5, y + 1, za + 1 if side == 0 else zb - 1, LANTERN_FLOOR)
            # bed
            bx, bz = x0 + 1, za + 3 if side == 0 else zb - 3
            c = colours[n % len(colours)]
            g.set(bx, y + 1, bz, state(f"minecraft:{c}_bed", facing="east", occupied="false", part="foot"))
            g.set(bx + 1, y + 1, bz, state(f"minecraft:{c}_bed", facing="east", occupied="false", part="head"))
            g.chest(x0 + 6, y + 1, zb - 1, facing="west")
            # door
            dxx = x0 + 4
            for h in range(1, 4):
                g.set(dxx, y + h, zb if side == 0 else za, AIR)
                g.set(dxx + 1, y + h, zb if side == 0 else za, AIR)
            n += 1
    # lounge on the east and west bands: sofas + tables + plants
    for xside in (a + 1, b - 12):
        g.fill(xside, y + 1, a + 14, xside + 10, y + 1, b - 15, PL.P["floor"])
        for z in range(a + 16, b - 16, 6):
            g.fill(xside + 2, y + 1, z, xside + 8, y + 1, z + 1, "minecraft:red_wool")
            g.fill(xside + 2, y + 2, z, xside + 8, y + 2, z, "minecraft:dark_oak_planks")
            g.set(xside + 5, y + 1, z + 3, "minecraft:flower_pot")
            g.set(xside + 5, y + 4, z + 1, LANTERN)
    # kitchen in the middle of the south side
    g.fill(150, y, 186, 168, y, 190, "minecraft:smooth_stone")
    for x in range(151, 168, 3):
        g.set(x, y + 1, 188, state("minecraft:smoker", facing="north", lit="false"))
        g.set(x + 1, y + 1, 188, state("minecraft:furnace", facing="north", lit="false"))
    g.sign(158, y + 1, 186, ["Galley", "Meals for 20", ""], rotation=0)
    # respawn / bed checkpoint near the stair
    g.sign(150, y + 1, 168, ["Living Quarters", "Floor 3", "12 beds"], rotation=0)
    for x in range(128, 192, 10):
        g.set(x, y + 6, 159, LANTERN)


# ---------------------------------------------------------------------------
# floor 4: armoury & forge
# ---------------------------------------------------------------------------


def hq_armoury(g: Grid):
    a, b = 123, 196
    y = 74
    # armour display pedestals along the walls
    armours = ["minecraft:iron_block", "minecraft:gold_block", "minecraft:diamond_block", "minecraft:netherite_block"]
    n = 0
    for x in range(a + 3, b - 2, 6):
        for z in (a + 2, b - 2):
            display_case(g, x, y, z, armours[n % len(armours)])
            n += 1
    for z in range(a + 5, b - 4, 6):
        for x in (a + 2, b - 2):
            display_case(g, x, y, z, armours[n % len(armours)])
            n += 1
    # smithing bay
    for x in range(140, 152, 3):
        g.set(x, y, 178, state("minecraft:anvil", facing="north"))
        g.set(x + 1, y, 178, "minecraft:smithing_table")
        g.set(x + 2, y, 178, "minecraft:grindstone")
        g.chest(x, y, 177, facing="north")
    g.sign(146, y + 1, 180, ["Smithing Bay", "Anvils + forge", ""], rotation=0)
    # emergency equipment room
    g.fill(126, y, 126, 136, y, 138, "minecraft:polished_deepslate")
    for x in range(127, 136, 2):
        g.chest(x, y + 1, 127, facing="south")
    g.chest(127, y + 1, 130, facing="east")
    g.chest(127, y + 1, 133, facing="east")
    g.set(131, y + 1, 135, "minecraft:brewing_stand")
    g.set(133, y + 1, 135, "minecraft:crafting_table")
    g.sign(131, y + 2, 138, ["Emergency Kit", "Armour • Food", "Potions • Tools"], rotation=0)
    # weapon/armour racks
    for z in range(146, 174, 3):
        g.fill(140, y + 1, z, 140, y + 2, z, "minecraft:deepslate_brick_wall")
        g.set(139, y + 1, z, "minecraft:iron_block")
        g.fill(179, y + 1, z, 179, y + 2, z, "minecraft:deepslate_brick_wall")
        g.set(180, y + 1, z, "minecraft:iron_block")
    for x in range(126, 194, 8):
        g.set(x, y + 6, 160, LANTERN)


# ---------------------------------------------------------------------------
# floor 5: map room / floor 6: trophy hall / floor 7: guest suites
# ---------------------------------------------------------------------------


def hq_arcana(g: Grid):
    """Floor 4 arcane wing: level-30 enchanting table, smithy corner, grindstone."""
    y = 82
    x0, z0, x1, z1 = 170, 132, 190, 152
    g.fill(x0, y + 1, z0, x1, y + 7, z1, AIR)
    for h in range(1, 7):
        for x in range(x0, x1 + 1):
            g.set(x, y + h, z0, WALL)
            g.set(x, y + h, z1, WALL)
        for z in range(z0, z1 + 1):
            g.set(x0, y + h, z, WALL)
            g.set(x1, y + h, z, WALL)
    g.fill(x0 + 1, y, z0 + 1, x1 - 1, y, z1 - 1, PL.P["floor_light"])
    g.fill(x0 + 1, y + 7, z0 + 1, x1 - 1, y + 7, z1 - 1, PL.P["ceiling"])
    # door on the west wall
    for h in range(1, 4):
        g.set(x0, y + h, z0 + 9, AIR)
        g.set(x0, y + h, z0 + 10, AIR)
    g.sign(x0 - 1, y + 3, z0 + 9, ["Arcane Wing", "level 30", "table + shelves"], rotation=0)
    # enchanting table with a 15-shelf ring two blocks out
    tx, tz = (x0 + x1) // 2, (z0 + z1) // 2
    g.set(tx, y + 1, tz, "minecraft:enchanting_table")
    g.fill(tx - 1, y + 1, tz - 1, tx + 1, y + 1, tz + 1, "minecraft:red_carpet") if False else None
    g.set(tx, y + 1, tz - 1, "minecraft:red_carpet")
    g.set(tx, y + 1, tz + 1, "minecraft:red_carpet")
    g.set(tx - 1, y + 1, tz, "minecraft:red_carpet")
    g.set(tx + 1, y + 1, tz, "minecraft:red_carpet")
    ring = [(dx, dz) for dx in (-2, -1, 0, 1, 2) for dz in (-2, -1, 0, 1, 2)
            if max(abs(dx), abs(dz)) == 2]
    ring = [p for p in ring if p != (2, -2)]  # 15 shelves
    for dx, dz in ring:
        g.set(tx + dx, y + 1, tz + dz, "minecraft:bookshelf")
        g.set(tx + dx, y + 2, tz + dz, "minecraft:bookshelf")
    for (dx, dz) in ((0, -3), (0, 3), (-3, 0), (3, 0)):
        g.set(tx + dx, y + 4, tz + dz, LANTERN)
    # smithy corner: anvils, grindstone, smithing tables, armour stands
    for x, k in ((x0 + 2, "minecraft:anvil"), (x0 + 3, "minecraft:chipped_anvil"),
                 (x0 + 4, "minecraft:smithing_table"), (x0 + 5, "minecraft:grindstone")):
        g.set(x, y + 1, z1 - 2, k)
    for x in (x0 + 2, x0 + 4):
        g.set(x, y + 1, z1 - 4, "minecraft:cartography_table") if False else None
    g.set(x0 + 7, y + 1, z1 - 2, "minecraft:ender_chest")
    g.sign(x0 + 4, y + 2, z1 - 3, ["Smithy", "anvil • grindstone", "smithing"], rotation=0)
    # potion nook on the north wall
    for x in range(x0 + 2, x0 + 6):
        g.set(x, y + 1, z0 + 2, "minecraft:brewing_stand") if x % 2 == 0 else g.set(x, y + 1, z0 + 2, "minecraft:cauldron")
    g.set(x0 + 2, y + 2, z0 + 1, "minecraft:water_cauldron") if False else None
    g.sign(x0 + 2, y + 2, z0 + 3, ["Potion Nook", "stands + cauldron", ""], rotation=0)
    for x in range(x0 + 2, x1 - 1, 4):
        g.set(x, y + 6, z0 + 4, LANTERN)


def hq_map(g: Grid):
    a, b = 129, 190
    y = 82
    # floor mosaic map of the compound
    for x in range(134, 169):
        for z in range(134, 169):
            bx = int((x - 134) / 35 * 320)
            bz = int((z - 134) / 35 * 320)
            street = 96 <= bx <= 111 or 208 <= bx <= 223 or 96 <= bz <= 111 or 208 <= bz <= 223
            ring = 0 <= bx <= 6 or 313 <= bx <= 319 or 0 <= bz <= 6 or 313 <= bz <= 319
            if street:
                g.set(x, y, z, "minecraft:light_gray_concrete")
            elif ring:
                g.set(x, y, z, "minecraft:gray_concrete")
            elif (112 <= bx <= 207) and (112 <= bz <= 207):
                g.set(x, y, z, "minecraft:yellow_concrete")
            else:
                g.set(x, y, z, "minecraft:green_concrete")
    # cartography stations
    for x in range(134, 166, 6):
        g.set(x, y, 131, "minecraft:cartography_table")
        g.set(x + 1, y, 131, "minecraft:lectern")
        g.sign(x, y + 1, 132, ["Chart Desk", "", ""], rotation=0)
    g.sign(159, y + 1, 133, ["Map Room", "Compound survey", "1:64 scale"], rotation=0)
    for x in range(138, 182, 8):
        g.set(x, y + 6, 160, LANTERN)


def hq_trophy(g: Grid):
    a, b = 129, 190
    y = 90
    heads = ["minecraft:zombie_head", "minecraft:creeper_head", "minecraft:skeleton_skull", "minecraft:wither_skeleton_skull"]
    for i, x in enumerate(range(138, 182, 4)):
        g.set(x, y + 3, a + 1, "minecraft:deepslate_brick_wall")
        g.set(x, y + 4, a + 1, state(heads[i % len(heads)], rotation="0"))
    # pedestals
    n = 0
    for x in range(136, 186, 5):
        for z in (136, 160, 183):
            display_case(g, x, y, z, TROPHY[(n + 3) % len(TROPHY)])
            n += 1
    g.sign(159, y + 1, 133, ["Trophy Hall", "Museum of", "Achievements"], rotation=0)
    # dragon trophy
    display_case(g, 159, y, 148, "minecraft:netherite_block")
    g.set(159, y + 3, 148, "minecraft:end_rod")
    g.fill(157, y, 150, 161, y, 150, "minecraft:purpur_block")


def hq_guest(g: Grid):
    a, b = 129, 190
    y = 98
    colours = ["white", "blue", "red", "white"]
    n = 0
    for x in range(a + 4, b - 6, 11):
        for z in (a + 4, b - 8):
            g.fill(x - 1, y + 1, z - 1, x + 7, y + 4, z + 5, WALL)
            g.fill(x, y + 1, z, x + 6, y + 4, z + 4, AIR)
            g.fill(x, y, z, x + 6, y, z + 4, PL.P["wood"])
            c = colours[n % len(colours)]
            g.set(x + 1, y + 1, z + 1, state(f"minecraft:{c}_bed", facing="south", occupied="false", part="foot"))
            g.set(x + 1, y + 1, z + 2, state(f"minecraft:{c}_bed", facing="south", occupied="false", part="head"))
            g.set(x + 5, y + 1, z + 3, LANTERN_FLOOR)
            g.chest(x + 6, y + 1, z + 4, facing="west")
            n += 1
    # central lounge
    g.fill(148, y, 148, 170, y, 170, "minecraft:spruce_planks")
    table(g, 155, 155, 163, 163, y + 1, wood="minecraft:dark_oak_planks")
    for (px, pz) in ((150, 150), (168, 150), (150, 168), (168, 168)):
        g.set(px, y + 2, pz, "minecraft:flower_pot")
        g.set(px, y + 1, pz, "minecraft:oak_fence")
    for x in range(150, 170, 5):
        g.set(x, y + 6, 150, LANTERN)
    g.sign(159, y + 1, 146, ["Guest Suites", "Floor 7", "Lounge + 8 rooms"], rotation=0)


def hq_forge(g: Grid):
    a, b = 129, 190
    y = 106
    # netherite works: magma + lava channel
    g.fill(140, y, 140, 178, y, 178, "minecraft:blackstone")
    g.fill(150, y, 145, 168, y, 148, "minecraft:magma_block")
    g.fill(150, y, 152, 168, y, 152, "minecraft:nether_bricks")
    for x in range(152, 167, 4):
        g.set(x, y + 1, 150, state("minecraft:furnace", facing="north", lit="true"))
        g.set(x + 1, y + 1, 150, state("minecraft:blast_furnace", facing="north", lit="true"))
        g.set(x + 2, y + 1, 150, state("minecraft:smoker", facing="north", lit="false"))
    for x in range(146, 173, 4):
        g.set(x, y + 1, 172, state("minecraft:anvil", facing="north"))
        g.set(x + 1, y + 1, 172, "minecraft:smithing_table")
    g.sign(159, y + 1, 174, ["Netherite Works", "Smithing • Smelting", ""], rotation=0)
    # lava cauldron
    g.set(135, y, 135, "minecraft:cauldron")
    g.set(135, y + 1, 135, "minecraft:lava[level=0]")
    g.fill(133, y, 133, 137, y, 137, "minecraft:polished_blackstone")
    # roof access hatch
    g.fill(156, ROOF_Y, 156, 163, ROOF_Y, 163, AIR)
    for h in range(1, 4):
        g.fill(155, ROOF_Y + h, 155, 164, ROOF_Y + h, 155, "minecraft:iron_bars")
    g.sign(158, y + 1, 158, ["Roof Access", "Beacon deck", "above"], rotation=0)
    for x in range(134, 186, 8):
        g.set(x, y + 6, 160, LANTERN)


def hq_roof(g: Grid):
    a, b = ROOF_RECT
    y = ROOF_Y + 1
    # beacon pyramid (4 tiers) at the centre-east
    cx, cz = 170, 170
    tiers = [(7, "minecraft:iron_block"), (5, "minecraft:iron_block"), (3, "minecraft:gold_block"), (1, "minecraft:diamond_block")]
    for i, (r, blk) in enumerate(tiers):
        for x in range(cx - r, cx + r + 1):
            for z in range(cz - r, cz + r + 1):
                g.set(x, y + i, z, blk)
    g.set(cx, y + 4, cz, "minecraft:beacon")
    g.fill(cx - 1, y + 5, cz - 1, cx + 1, y + 8, cz + 1, AIR)
    # roof garden
    for x in range(132, 156):
        for z in range(132, 156):
            g.set(x, y, z, "minecraft:grass_block" if (x + z) % 7 else "minecraft:moss_block")
    for x in range(134, 154, 4):
        for z in range(134, 154, 4):
            g.set(x, y + 1, z, "minecraft:oak_sapling")
    for x in range(132, 156, 6):
        g.set(x, y + 1, 131, "minecraft:flower_pot")
    # helipad-ish observation deck
    g.fill(132, y, 160, 150, y, 186, "minecraft:smooth_stone")
    g.fill(140, y, 160, 142, y, 186, "minecraft:white_concrete")
    g.fill(132, y, 172, 150, y, 174, "minecraft:white_concrete")
    # roof lanterns
    for (px, pz) in ((133, 132), (188, 132), (133, 188), (188, 188), (159, 133), (159, 188)):
        g.fill(px, y, pz, px, y + 2, pz, "minecraft:deepslate_brick_wall")
        g.set(px, y + 3, pz, LANTERN_FLOOR)
    g.sign(159, y + 1, 166, ["Roof Deck", "Beacon Tower", "Elev. 114"], rotation=0)


def build(g: Grid):
    hq_shell(g)
    hq_well(g)
    hq_ground(g)
    hq_storage(g)
    hq_bulk(g)
    hq_living(g)
    hq_arcana(g)
    hq_armoury(g)
    hq_map(g)
    hq_trophy(g)
    hq_guest(g)
    hq_forge(g)
    hq_roof(g)
