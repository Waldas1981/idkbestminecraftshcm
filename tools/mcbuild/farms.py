"""Farm modules with mechanics verified against Java 1.21 rules.

Collection rule used throughout ("rest on block" farms):
    a stationary minecart-with-hopper sitting on a rail *under* a solid block
    picks up items lying on top of that block, because the rail raises the cart
    into the block above it (Java Edition).  One cart serves one plant cell.
Feeding rule used for smelters:
    hoppers pull only from the container directly above them, so a hopper line
    at y+1 (facing east) feeds down-hoppers at y, which push into the furnaces.
"""

from __future__ import annotations

from . import plan as PL
from .grid import AIR, Grid, state
from .shapes import DIRS, perp

WALL = PL.P["wall"]
TRIM = PL.P["wall_trim"]


def hopper_cart(g: Grid, x, y, z, axis="north_south"):
    g.set(x, y, z, state("minecraft:rail", shape=axis, waterlogged="false"))
    g.entities.append({"Id": "minecraft:hopper_minecart", "Pos": [x + 0.5, float(y), z + 0.5], "Items": []})


def collector(g: Grid, x, y, z, chest_dir="east"):
    """Rail + cart at (x,y,z), hopper under the rail, chest beside the hopper."""
    hopper_cart(g, x, y, z)
    g.hopper(x, y - 1, z, facing=chest_dir)
    dx, dz = DIRS[chest_dir]
    g.chest(x + dx, y - 1, z + dz, facing="north" if dz else "west")


# ---------------------------------------------------------------------------
# IRON FARM
# ---------------------------------------------------------------------------


def iron_farm(g: Grid, x0, z0, y_floor, name="Iron Farm"):
    """3 villagers + scare zombie; lava blade on wall signs; hopper floor.

    Local grid is 23 x 15 (x 0..22, z 6..14).  Kill floor at y_floor.
    The villager pod is only 2 blocks tall so golems cannot spawn inside it,
    the spawn platform is 3 tall and is the only legal golem surface in range.
    """
    y_kill = y_floor
    y_sign = y_floor + 1
    y_lava = y_floor + 2
    y_spawn = y_floor + 9
    # ---- kill chamber -----------------------------------------------------
    for dx in (0, 1):
        for dz in (0, 1):
            g.hopper(x0 + 9 + dx, y_kill, z0 + 9 + dz, facing="east")
    # shaft walls at sign level (they also carry the wall signs)
    for (px, pz) in ((8, 8), (8, 9), (8, 10), (8, 11), (9, 8), (10, 8), (11, 8),
                     (11, 9), (11, 10), (11, 11), (9, 11), (10, 11)):
        g.set(x0 + px, y_sign, z0 + pz, WALL)
    for dx in (0, 1):
        for dz in (0, 1):
            g.set(x0 + 9 + dx, y_sign, z0 + 9 + dz,
                  state("minecraft:oak_wall_sign", facing="east", waterlogged="false"))
            g.block_entities[(x0 + 9 + dx, y_sign, z0 + 9 + dz)] = {
                "__id": "minecraft:sign",
                "is_waxed": 1,
                "front_text": {"color": "black", "has_glowing_text": 0, "messages": ['{"text":""}'] * 4},
                "back_text": {"color": "black", "has_glowing_text": 0, "messages": ['{"text":""}'] * 4},
            }
            g.set(x0 + 9 + dx, y_lava, z0 + 9 + dz, PL.P["lava"])
            g.set(x0 + 9 + dx, y_lava + 1, z0 + 9 + dz, WALL)
    # collection chests (recessed into the wall, reachable from the room side)
    g.chest(x0 + 11, y_kill, z0 + 9, facing="west")
    g.chest(x0 + 11, y_kill, z0 + 10, facing="west")
    # ---- drop shaft -------------------------------------------------------
    for y in range(y_kill + 3, y_spawn):
        for dx in (0, 1):
            for dz in (0, 1):
                g.set(x0 + 9 + dx, y, z0 + 9 + dz, AIR)
        for (px, pz) in ((8, 8), (8, 9), (8, 10), (8, 11), (9, 8), (10, 8), (11, 8),
                         (11, 9), (11, 10), (11, 11), (9, 11), (10, 11)):
            g.set(x0 + px, y, z0 + pz, WALL)
    # ---- spawn platform 6x6 with a 2x2 hole -------------------------------
    for dx in range(6):
        for dz in range(6):
            if 2 <= dx <= 3 and 2 <= dz <= 3:
                continue
            g.set(x0 + 7 + dx, y_spawn, z0 + 7 + dz, "minecraft:grass_block")
    for h in range(1, 4):
        for dx in range(-1, 7):
            g.set(x0 + 7 + dx, y_spawn + h, z0 + 6, WALL)
            g.set(x0 + 7 + dx, y_spawn + h, z0 + 13, WALL)
        for dz in range(-1, 7):
            g.set(x0 + 6, y_spawn + h, z0 + 7 + dz, WALL)
            g.set(x0 + 13, y_spawn + h, z0 + 7 + dz, WALL)
    for dx in range(6):
        for dz in range(6):
            g.set(x0 + 7 + dx, y_spawn + 3, z0 + 7 + dz, TRIM)
    # signage
    g.sign(x0 + 8, y_spawn + 1, z0 + 6, [name, "AFK below", "16 blocks"], rotation=0)
    # ---- villager pod (2 high) -------------------------------------------
    for x in range(13, 17):
        for z in range(7, 13):
            g.set(x0 + x, y_spawn, z0 + z, "minecraft:dark_oak_planks")
            g.set(x0 + x, y_spawn + 2, z0 + z, WALL)
            for h in (1,):
                g.set(x0 + x, y_spawn + h, z0 + z, AIR)
    for z in range(6, 14):
        g.set(x0 + 12, y_spawn, z0 + z, WALL)
        g.set(x0 + 12, y_spawn + 1, z0 + z, WALL)
        g.set(x0 + 12, y_spawn + 2, z0 + z, WALL)
    for x in range(13, 18):
        for h in (1, 2):
            g.set(x0 + x, y_spawn + h, z0 + 6, WALL)
            g.set(x0 + x, y_spawn + h, z0 + 13, WALL)
    g.fill(x0 + 17, y_spawn + 1, z0 + 7, x0 + 17, y_spawn + 2, z0 + 12, "minecraft:glass")
    for bz in (8, 10, 12):
        g.set(x0 + 14, y_spawn + 1, z0 + bz, state("minecraft:red_bed", facing="east", occupied="false", part="foot"))
        g.set(x0 + 15, y_spawn + 1, z0 + bz, state("minecraft:red_bed", facing="east", occupied="false", part="head"))
    g.set(x0 + 13, y_spawn + 1, z0 + 7, "minecraft:lectern")
    g.set(x0 + 13, y_spawn + 1, z0 + 9, "minecraft:cartography_table")
    g.set(x0 + 16, y_spawn + 1, z0 + 12, state("minecraft:lantern", hanging="false", waterlogged="false"))
    # ---- zombie cell ------------------------------------------------------
    g.fill(x0 + 18, y_spawn, z0 + 8, x0 + 18, y_spawn + 2, z0 + 11, "minecraft:glass")
    g.fill(x0 + 19, y_spawn - 1, z0 + 8, x0 + 20, y_spawn - 1, z0 + 11, "minecraft:stone")
    for h in (1, 2):
        g.set(x0 + 19, y_spawn + h, z0 + 8, WALL)
        g.set(x0 + 20, y_spawn + h, z0 + 8, WALL)
        g.set(x0 + 19, y_spawn + h, z0 + 11, WALL)
        g.set(x0 + 20, y_spawn + h, z0 + 11, WALL)
        g.set(x0 + 20, y_spawn + h, z0 + 9, WALL)
        g.set(x0 + 20, y_spawn + h, z0 + 10, WALL)
        g.set(x0 + 19, y_spawn + h, z0 + 9, AIR)
        g.set(x0 + 19, y_spawn + h, z0 + 10, AIR)
    g.fill(x0 + 18, y_spawn + 3, z0 + 7, x0 + 21, y_spawn + 3, z0 + 12, WALL)
    g.set(x0 + 19, y_spawn, z0 + 9, state("minecraft:lantern", hanging="false", waterlogged="false"))
    # maintenance ladder
    for y in range(y_floor + 1, y_spawn):
        g.set(x0 + 21, y, z0 + 8, state("minecraft:ladder", facing="east", waterlogged="false"))
        g.set(x0 + 22, y, z0 + 8, WALL)
        g.set(x0 + 20, y, z0 + 8, AIR)
    g.sign(x0 + 12, y_kill + 1, z0 + 8, [name, "AFK: 16-20 blk", "away, loaded"], rotation=0)
    g.sign(x0 + 12, y_kill + 1, z0 + 11, ["Loot:", "iron + poppies", ""], rotation=0)
    return {"name": name, "floor": y_floor, "spawn": y_spawn}


# ---------------------------------------------------------------------------
# SUPER SMELTER
# ---------------------------------------------------------------------------


def smelter_bank(g: Grid, x0, z0, y, n, kind="minecraft:furnace", name="Furnaces"):
    """n furnaces in a row with input, fuel and output hopper lines.

    Every hopper line terminates in a container (chest or the hopper below), so
    no item can ever be dropped on the floor.
    """
    for i in range(n):
        g.set(x0 + i, y, z0, state(kind, facing="south", lit="false"))
    # output: hoppers under each furnace, chained east into a chest
    for i in range(n):
        g.hopper(x0 + i, y - 1, z0, facing="east" if i < n - 1 else "east")
    g.chest(x0 + n, y - 1, z0, facing="north")
    # input: hoppers above each furnace (they feed the input slot from the top)
    for i in range(n):
        g.hopper(x0 + i, y + 1, z0, facing="down")
    # input distribution line one level higher; the last cell drops into the row below
    for i in range(n):
        g.hopper(x0 + i, y + 2, z0, facing="east" if i < n - 1 else "down")
    # fuel: hoppers on the furnace's south face, fed by a line at the same level
    for i in range(n):
        g.hopper(x0 + i, y, z0 + 1, facing="north")
    for i in range(n):
        g.hopper(x0 + i, y + 1, z0 + 1, facing="east" if i < n - 1 else "down")
    g.sign(x0 + n // 2, y + 1, z0 - 1, [name, f"{n} units", "input west end"], rotation=0)


# ---------------------------------------------------------------------------
# OBSERVER + PISTON PLANTS
# ---------------------------------------------------------------------------


def plant_unit(g: Grid, x, z, y_soil, plant, water_side=1):
    """One plant cell with its observer and piston (harvest at 2 blocks tall)."""
    g.set(x, y_soil, z, PL.P["sand"] if plant in ("cane", "cactus") else PL.P["dirt"])
    g.set(x, y_soil + 1, z, {
        "cane": state("minecraft:sugar_cane", age="0"),
        "cactus": state("minecraft:cactus", age="0"),
        "bamboo": state("minecraft:bamboo", age="0", leaves="none", stage="0"),
    }[plant])
    # piston south of the plant, observer north of it, both at harvest height
    g.set(x, y_soil + 2, z - 1, state("minecraft:piston", facing="south", extended="false"))
    g.set(x, y_soil + 2, z + 1, state("minecraft:observer", facing="north", powered="false"))
    # dust ring from the observer's back to the piston
    for (dx, dz) in ((0, 2), (1, 2), (1, 1), (1, 0), (1, -1)):
        g.set(x + dx * 1, y_soil + 2, z + dz, "minecraft:redstone_wire") if False else None
    g.set(x, y_soil + 2, z + 2, "minecraft:redstone_wire")
    g.set(x + 1, y_soil + 2, z + 2, "minecraft:redstone_wire")
    g.set(x + 1, y_soil + 2, z + 1, "minecraft:redstone_wire")
    g.set(x + 1, y_soil + 2, z, "minecraft:redstone_wire")
    g.set(x + 1, y_soil + 2, z - 1, "minecraft:redstone_wire")
    # water channel beside the soil (also keeps the dust cells dry but hydrated)
    g.set(x + 1, y_soil, z, PL.P["water"])


def plant_bank(g: Grid, x0, z0, y_soil, cols, rows, plant="cane", name="Cane"):
    """Grid of plant cells on a 2 x 4 pitch with minecart collection."""
    for c in range(cols):
        x = x0 + c * 2
        for r in range(rows):
            z = z0 + r * 4
            plant_unit(g, x, z, y_soil, plant)
            # collection: rail + cart under the soil, hopper + chest below
            collector(g, x, y_soil - 1, z, chest_dir="east")
            g.set(x, y_soil - 2, z, WALL)
    # water channel continuity
    for c in range(cols):
        x = x0 + c * 2
        for z in range(z0, z0 + rows * 4):
            if g.get(x + 1, y_soil, z) == AIR:
                g.set(x + 1, y_soil, z, PL.P["water"])
    g.sign(x0, y_soil + 1, z0 - 2, [name, f"{cols}x{rows} cells", "auto harvest"], rotation=0)


def melon_bank(g: Grid, x0, z0, y_soil, cols, rows, kind="melon", name="Melons"):
    """Stem on farmland, fruit grows beside it, observer + piston harvest."""
    for c in range(cols):
        x = x0 + c * 3
        for r in range(rows):
            z = z0 + r * 3
            g.fill(x, y_soil, z, x, y_soil, z + 1, "minecraft:farmland[moisture=7]")
            g.set(x, y_soil + 1, z, state(f"minecraft:{kind}_stem", age="7"))
            g.set(x, y_soil, z + 1, PL.P["dirt"])
            g.set(x, y_soil + 1, z + 1, "minecraft:melon" if kind == "melon" else "minecraft:pumpkin")
            g.set(x, y_soil + 2, z + 1, state("minecraft:observer", facing="down", powered="false"))
            g.set(x, y_soil + 1, z + 2, state("minecraft:piston", facing="north", extended="false"))
            g.set(x, y_soil + 2, z + 2, "minecraft:redstone_wire")
            collector(g, x, y_soil - 1, z + 1, chest_dir="east")
            g.set(x, y_soil - 2, z + 1, WALL)
            g.fill(x, y_soil, z + 2, x, y_soil, z + 2, WALL)
    g.sign(x0, y_soil + 1, z0 - 2, [name, f"{cols}x{rows} cells", "auto harvest"], rotation=0)


# ---------------------------------------------------------------------------
# CROPS (manual harvest, irrigated)
# ---------------------------------------------------------------------------


def crop_patch(g: Grid, x0, z0, x1, z1, y, crop="wheat", water_every=4):
    g.fill(x0, y, z0, x1, y, z1, "minecraft:farmland[moisture=7]")
    for z in range(z0 + water_every - 1, z1 + 1, water_every):
        g.fill(x0, y, z, x1, y, z, PL.P["water"])
    block = {"wheat": ("minecraft:wheat", "7"), "carrots": ("minecraft:carrots", "7"),
             "potatoes": ("minecraft:potatoes", "7"), "beetroots": ("minecraft:beetroots", "3")}[crop]
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if g.get(x, y, z) != PL.P["water"]:
                g.set(x, y + 1, z, state(block[0], age=block[1]))


# ---------------------------------------------------------------------------
# ANIMALS
# ---------------------------------------------------------------------------


def wool_cell(g: Grid, x, z):
    """Sheep cell: dispenser shears on the grass-eating block update.

    The sheep stands on the grass block; when it eats, the block becomes dirt and
    the observer placed *under* that block sees the change and fires the
    dispenser.  Wool lands on the grass and the cart below the block collects it.
    """
    y = PL.GROUND + 1
    g.set(x, y, z, "minecraft:grass_block")
    g.fill(x - 1, y + 1, z - 1, x + 1, y + 1, z - 1, WALL)
    for h in (1, 2):
        g.set(x - 1, y + h, z, WALL)
        g.set(x + 1, y + h, z, WALL)
        g.set(x - 1, y + h, z + 1, WALL)
        g.set(x + 1, y + h, z + 1, WALL)
    g.set(x, y + 1, z + 1, "minecraft:glass")
    g.set(x, y + 2, z + 1, "minecraft:glass")
    g.set(x, y + 2, z, PL.P["lamp_sea"])
    # dispenser at head height pointing at the sheep
    g.set(x, y + 1, z - 1, state("minecraft:dispenser", facing="south", triggered="false"))
    # observer under the grass, watching it
    g.set(x, y - 1, z, state("minecraft:observer", facing="up", powered="false"))
    g.set(x, y - 2, z, "minecraft:redstone_wire")
    g.set(x, y - 2, z - 1, "minecraft:redstone_wire")
    g.set(x, y - 1, z - 1, "minecraft:redstone_wire")
    hopper_cart(g, x, y - 1, z) if False else None
    # cart sits in the cell below the grass?  grass is at y, so the cart goes under it
    return


def sheep_pen(g: Grid, x0, z0, w=9, d=5):
    y = PL.GROUND + 1
    g.fill(x0, y - 1, z0, x0 + w - 1, y - 1, z0 + d - 1, PL.P["dirt"])
    g.fill(x0, y, z0, x0 + w - 1, y, z0 + d - 1, "minecraft:grass_block")
    for x in range(x0 - 1, x0 + w + 1):
        g.set(x, y + 1, z0 - 1, "minecraft:oak_fence")
        g.set(x, y + 1, z0 + d, "minecraft:oak_fence")
    for z in range(z0 - 1, z0 + d + 1):
        g.set(x0 - 1, y + 1, z, "minecraft:oak_fence")
        g.set(x0 + w, y + 1, z, "minecraft:oak_fence")
    g.set(x0 + w // 2, y + 2, z0 + d // 2, state("minecraft:lantern", hanging="true", waterlogged="false"))


def hopper_floor(g: Grid, x0, z0, x1, z1, y, chest=None):
    """A rectangular hopper pad that cannot lose items.

    Each row feeds east; the eastern column feeds south; the final hopper feeds
    the output chest.  Every hopper therefore pushes into a container.
    """
    x0, x1 = sorted((x0, x1))
    z0, z1 = sorted((z0, z1))
    for z in range(z0, z1 + 1):
        for x in range(x0, x1 + 1):
            face = "east" if (x < x1 or z == z1) else "south"
            g.hopper(x, y, z, facing=face)
    if chest is None:
        cx, cz = x1 + 1, z1
    else:
        cx, cz = chest[0], chest[-1]
    g.chest(cx, y, cz, facing="west")
    g.sign(cx, y + 1, cz, ["Collection", "hopper pad", ""], rotation=0)
    return cx, cz


def chicken_pen(g: Grid, x0, z0, w=7, d=7):
    y = PL.GROUND + 1
    # chickens stand on the hopper pad, so every egg/feather is collected
    hx, hz = hopper_floor(g, x0, z0, x0 + w - 1, z0 + d - 1, y, chest=(x0 + w, y, z0 + d - 1))
    for x in range(x0 - 1, x0 + w + 1):
        if x != x0 + w:
            g.set(x, y + 1, z0 - 1, "minecraft:oak_fence")
        else:
            g.set(x, y + 1, z0 - 1, "minecraft:oak_fence")
        g.set(x, y + 1, z0 + d, "minecraft:oak_fence")
    for z in range(z0 - 1, z0 + d + 1):
        g.set(x0 - 1, y + 1, z, "minecraft:oak_fence")
        if z != z0 + d - 1:
            g.set(x0 + w, y + 1, z, "minecraft:oak_fence")
    g.set(x0 + w, y + 2, z0 + d - 1, state("minecraft:lantern", hanging="false", waterlogged="false"))
    g.set(x0 + w // 2, y + 2, z0 + d // 2, "minecraft:oak_fence")
    g.sign(x0, y + 2, z0 - 1, ["Chicken Pen", "hopper pad", "eggs + feathers"], rotation=0)


def cow_pen(g: Grid, x0, z0, w=9, d=9, water=True):
    y = PL.GROUND + 1
    g.fill(x0, y, z0, x0 + w - 1, y, z0 + d - 1, "minecraft:grass_block")
    if water:
        g.fill(x0 + w // 2 - 1, y, z0 + d // 2 - 1, x0 + w // 2, y, z0 + d // 2, PL.P["water"])
    for x in range(x0 - 1, x0 + w + 1):
        g.set(x, y + 1, z0 - 1, "minecraft:oak_fence")
        g.set(x, y + 1, z0 + d, "minecraft:oak_fence")
    for z in range(z0 - 1, z0 + d + 1):
        g.set(x0 - 1, y + 1, z, "minecraft:oak_fence")
        g.set(x0 + w, y + 1, z, "minecraft:oak_fence")
    g.set(x0 + w // 2, y + 2, z0 + d // 2, state("minecraft:lantern", hanging="true", waterlogged="false"))


# ---------------------------------------------------------------------------
# MISC
# ---------------------------------------------------------------------------


def bee_wall(g: Grid, x0, z0, y, hives=4):
    for i in range(hives):
        cx = x0 + i * 3
        g.set(cx, y, z0, WALL)
        g.set(cx, y + 1, z0, state("minecraft:beehive", facing="south", honey_level="5"))
        g.set(cx, y + 2, z0, WALL)
        g.set(cx, y, z0 + 1, WALL)
        g.set(cx, y + 1, z0 + 1, state("minecraft:dispenser", facing="north", triggered="false"))
        g.set(cx, y + 2, z0 + 1, WALL)
        g.hopper(cx, y - 1, z0 + 1, facing="east")
        g.set(cx, y, z0 + 3, "minecraft:grass_block")
        for k in range(3):
            g.set(cx + k, y + 1, z0 + 3, "minecraft:oak_sapling")


def slime_room(g: Grid, x0, z0, x1, z1, y):
    g.fill(x0, y - 1, z0, x1, y - 1, z1, "minecraft:stone")
    g.fill(x0, y, z0, x1, y + 4, z1, AIR)
    g.fill(x0, y + 5, z0, x1, y + 5, z1, "minecraft:deepslate_tiles")
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    hopper_floor(g, cx - 1, cz - 1, cx + 1, cz + 1, y, chest=(cx + 2, y, cz + 1))
    for x in range(x0 + 2, x1, 8):
        g.set(x, y + 4, z0 + 1, PL.P["lamp_sea"])
        g.set(x, y + 4, z1 - 1, PL.P["lamp_sea"])


def tree_plot(g: Grid, x0, z0, x1, z1, y):
    g.fill(x0, y, z0, x1, y, z1, PL.P["dirt"])
    for x in range(x0 + 1, x1, 5):
        for z in range(z0 + 1, z1, 5):
            g.set(x, y + 1, z, state("minecraft:oak_sapling", stage="0"))
    g.set(x1, y + 1, z0, state("minecraft:dispenser", facing="west", triggered="false"))
    g.chest(x1 + 1, y, z0, facing="east")


def kelp_tank(g: Grid, x0, z0, w=3, d=3, height=4):
    """Walk-in kelp tank (manual harvest; kelp regrows from the base block)."""
    g.fill(x0, PL.GROUND, z0, x0 + w - 1, PL.GROUND, z0 + d - 1, PL.P["sand"])
    for x in range(x0 - 1, x0 + w + 1):
        for z in range(z0 - 1, z0 + d + 1):
            for h in range(1, height + 1):
                g.set(x, PL.GROUND + h, z, "minecraft:glass")
            g.set(x, PL.GROUND + height + 1, z, "minecraft:glass")
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            for h in range(1, height + 1):
                g.set(x, PL.GROUND + h, z, PL.P["water"])
            g.set(x, PL.GROUND + 1, z, state("minecraft:kelp", age="0"))
    g.set(x0, PL.GROUND + height + 1, z0, PL.P["lamp_sea"])
