"""Re-usable structural primitives for the mega-base generator."""

from __future__ import annotations

from .grid import AIR, Grid, state

DIRS = {
    "north": (0, -1),
    "south": (0, 1),
    "east": (1, 0),
    "west": (-1, 0),
}
OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}


def perp(d):
    dx, dz = DIRS[d]
    return dz, -dx


def facing_to(dx, dz) -> str:
    if dz < 0:
        return "north"
    if dz > 0:
        return "south"
    if dx > 0:
        return "east"
    return "west"


# --------------------------------------------------------------------------
# rooms
# --------------------------------------------------------------------------


def room(
    g: Grid,
    x0, z0, x1, z1,
    y0, y1,
    wall="minecraft:deepslate_bricks",
    floor="minecraft:polished_deepslate",
    ceil=None,
    windows=(),
    floor_thickness=1,
):
    """Build a rectangular room. y0 = floor level, y1 = ceiling level.

    The floor is laid at y0, walls run y0..y1, ceiling at y1 (if given).
    Interiors are cleared so rooms can safely overwrite rubble.
    """
    g.fill(x0, y0 - floor_thickness + 1, z0, x1, y0, z1, floor)
    g.fill(x0, y0 + 1, z0, x1, y1 - 1, z1, AIR)
    for x in (x0, x1):
        g.fill(x, y0, z0, x, y1, z1, wall)
    for z in (z0, z1):
        g.fill(x0, y0, z, x1, y0, z, wall)
        g.fill(x0, y0, z, x1, y1, z, wall)
    if ceil:
        g.fill(x0, y1, z0, x1, y1, z1, ceil)
    for (wx, wz) in windows:
        g.fill(wx, y0 + 2, wz, wx, y0 + 4, wz, "minecraft:glass")
    return


def doorway(g: Grid, x, z, y0, facing, width=3, height=4, frame="minecraft:polished_deepslate"):
    """Carve a doorway of `width` cells starting at (x,z) travelling `facing`.

    For a north/south facing door the width extends along x; for east/west along z.
    Returns the list of carved cells.
    """
    cells = []
    if facing in ("north", "south"):
        for i in range(width):
            for h in range(height):
                g.set(x + i, y0 + 1 + h, z, AIR)
                cells.append((x + i, y0 + 1 + h, z))
    else:
        for i in range(width):
            for h in range(height):
                g.set(x, y0 + 1 + h, z + i, AIR)
                cells.append((x, y0 + 1 + h, z + i))
    return cells


def arch(g: Grid, x, z, y0, facing, width=3, height=4, frame="minecraft:chiseled_deepslate"):
    """Decorative arch surround for a doorway."""
    if facing in ("north", "south"):
        for i in (-1, width):
            g.fill(x + i, y0 + 1, z, x + i, y0 + height, z, frame)
        g.fill(x, y0 + height + 1, z, x + width - 1, y0 + height + 1, z, frame)
    else:
        for i in (-1, width):
            g.fill(x, y0 + 1, z + i, x, y0 + height, z + i, frame)
        g.fill(x, y0 + height + 1, z, x, y0 + height + 1, z + width - 1, frame)


def window_strip(g, x0, z0, x1, z1, y, block="minecraft:glass"):
    g.fill(x0, y, z0, x1, y, z1, block)


# --------------------------------------------------------------------------
# circulation
# --------------------------------------------------------------------------


def stairs(
    g: Grid,
    x, z, y, facing, steps, width=3,
    stair_block="minecraft:stone_brick_stairs",
    fill_block="minecraft:stone_bricks",
    descending=True,
):
    """Straight run of stairs. `facing` is the direction of travel.

    Step i sits at y - i (descending) or y + i (ascending), moving one block
    forward each step in `facing`.
    """
    dx, dz = DIRS[facing]
    px, pz = perp(facing)
    st = state(stair_block, facing=facing, half="bottom", shape="straight", waterlogged="false")
    for i in range(steps):
        sy = y - i if descending else y + i
        for w in range(width):
            bx, bz = x + dx * i + px * w, z + dz * i + pz * w
            g.set(bx, sy, bz, st)
            for k in range(1, 4):
                g.set(bx, sy - k, bz, fill_block)
    return y - steps + 1 if descending else y + steps - 1


def ladder_column(g, x, z, y0, y1, facing, backing="minecraft:deepslate_bricks"):
    """Ladder shaft: backing wall + ladders + cleared column."""
    dx, dz = DIRS[facing]
    for y in range(y0, y1 + 1):
        g.set(x, y, z, state("minecraft:ladder", facing=facing, waterlogged="false"))
        g.set(x + dx, y, z + dz, backing)
        g.set(x - dx, y, z - dz, AIR)


def glass_tube(g, x, z, y0, y1, wall="minecraft:glass"):
    """1x1 enclosed shaft."""
    for y in range(y0, y1 + 1):
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            g.set(x + dx, y, z + dz, wall)


def bubble_shaft(g, x, z, y0, y1, direction="up"):
    """1x1 water column with soul sand (up) or magma (down) at its base."""
    base = "minecraft:soul_sand" if direction == "up" else "minecraft:magma_block"
    g.set(x, y0, z, base)
    for y in range(y0 + 1, y1 + 1):
        g.set(x, y, z, state("minecraft:water", level="0"))
    glass_tube(g, x, z, y0 + 1, y1)


def rail_line(g, x0, z0, x1, z1, y, powered_every=8, kind="minecraft:rail"):
    if x0 == x1:
        step = 1 if z1 >= z0 else -1
        rng = range(z0, z1 + step, step)
        axis = "north_south"
        for i, z in enumerate(rng):
            g.set(x0, y, z, state(kind, shape=axis, waterlogged="false") if kind != "minecraft:rail" else state("minecraft:rail", shape=axis, waterlogged="false"))
    else:
        step = 1 if x1 >= x0 else -1
        rng = range(x0, x1 + step, step)
        axis = "east_west"
        for z in (z0,):
            for i, x in enumerate(rng):
                g.set(x, y, z, state(kind, shape=axis, waterlogged="false") if kind != "minecraft:rail" else state("minecraft:rail", shape=axis, waterlogged="false"))


# --------------------------------------------------------------------------
# lighting and furniture
# --------------------------------------------------------------------------


def lantern_grid(g, x0, z0, x1, z1, y, spacing=6, block="minecraft:lantern", hanging=True, skip_air_check=False):
    """Hang lanterns on a grid from the ceiling at level y."""
    st = state(block, hanging="true" if hanging and block == "minecraft:lantern" else "false", waterlogged="false") if block in (
        "minecraft:lantern",
        "minecraft:soul_lantern",
    ) else block
    xs = list(range(x0 + 2, x1 - 1, spacing)) or [ (x0+x1)//2 ]
    zs = list(range(z0 + 2, z1 - 1, spacing)) or [ (z0+z1)//2 ]
    for x in xs:
        for z in zs:
            if skip_air_check or g.get(x, y - 1, z) == AIR:
                g.set(x, y, z, st)


def floor_lights(g, x0, z0, x1, z1, y, spacing=7):
    for x in range(x0 + 1, x1, spacing):
        for z in range(z0 + 1, z1, spacing):
            if g.get(x, y, z) == AIR:
                g.set(x, y, z, "minecraft:sea_lantern")


def bed(g, x, y, z, facing="north", colour="red"):
    """Two-block bed; foot at (x,z), head one step in `facing`."""
    dx, dz = DIRS[facing]
    g.set(x, y, z, state(f"minecraft:{colour}_bed", facing=facing, occupied="false", part="foot"))
    g.set(x + dx, y, z + dz, state(f"minecraft:{colour}_bed", facing=facing, occupied="false", part="head"))


def table_set(g, x, y, z, facing="north"):
    g.set(x, y, z, state("minecraft:crafting_table"))


def chest_row(g, x0, z0, x1, z1, y, facing, kind="single", every=1):
    if x0 == x1:
        for z in range(z0, z1 + 1, every):
            g.chest(x0, y, z, facing=facing, kind=kind)
    else:
        for x in range(x0, x1 + 1, every):
            g.chest(x, y, z0, facing=facing, kind=kind)


def barrel_wall(g, x0, z0, x1, z1, y, facing="up", levels=1):
    for k in range(levels):
        if x0 == x1:
            for z in range(z0, z1 + 1):
                g.barrel(x0, y + k, z, facing=facing)
        else:
            for x in range(x0, x1 + 1):
                g.barrel(x, y + k, z0, facing=facing)


def fence_line(g, x0, z0, x1, z1, y, kind="minecraft:oak_fence"):
    if x0 == x1:
        for z in range(z0, z1 + 1):
            g.set(x0, y, z, state(kind, east="false", north="false", south="false", waterlogged="false", west="false"))
    else:
        for x in range(x0, x1 + 1):
            g.set(x, y, z0, state(kind, east="false", north="false", south="false", waterlogged="false", west="false"))


def pillar(g, x, z, y0, y1, block="minecraft:chiseled_deepslate"):
    g.fill(x, y0, z, x, y1, z, block)


def sea_lantern_column(g, x, z, y0, y1):
    g.fill(x, y0, z, x, y1, z, "minecraft:sea_lantern")
