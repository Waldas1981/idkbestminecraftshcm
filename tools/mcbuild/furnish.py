"""Interior furniture helpers."""

from __future__ import annotations

from .grid import AIR, Grid, state
from .shapes import DIRS, OPPOSITE, perp

LANTERN = state("minecraft:lantern", hanging="true", waterlogged="false")
LANTERN_FLOOR = state("minecraft:lantern", hanging="false", waterlogged="false")


def sign(g: Grid, x, y, z, lines, rotation=0, glowing=False):
    g.sign(x, y, z, lines, rotation=rotation, glowing=glowing)


def storage_wall(g: Grid, x0, z0, x1, z1, y, facing, labels=None, kind="single", barrel=False, step=2):
    """Chests/barrels along a wall with a sign above each, in groups of `step`."""
    horiz = x0 != x1
    n = (x1 - x0) if horiz else (z1 - z0)
    idx = 0
    label_list = list(labels or [])
    for i in range(0, n + 1, step):
        x = x0 + i if horiz else x0
        z = z0 if horiz else z0 + i
        for k in range(min(step, n + 1 - i)):
            xx = x + k if horiz else x
            zz = z if horiz else z + k
            if barrel:
                g.barrel(xx, y, zz, facing="up")
            else:
                g.chest(xx, y, zz, facing=facing, kind=kind)
        if label_list:
            lab = label_list[idx % len(label_list)]
            idx += 1
        else:
            lab = "Storage"
        if horiz:
            g.sign(x + (min(step, n + 1 - i) - 1) // 2, y + 1, z, lab, rotation=_rot_for(facing))
        else:
            g.sign(x, y + 1, z + (min(step, n + 1 - i) - 1) // 2, lab, rotation=_rot_for(facing))


def _rot_for(facing):
    # standing sign rotation: 0 = south, 8 = north, 4 = west, 12 = east
    return {"south": 0, "north": 8, "west": 4, "east": 12}[facing]


def display_case(g: Grid, x, y, z, inside="minecraft:diamond_block", pedestal="minecraft:chiseled_deepslate"):
    g.set(x, y, z, pedestal)
    g.set(x, y + 1, z, inside)
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        g.set(x + dx, y, z + dz, "minecraft:glass")
        g.set(x + dx, y + 1, z + dz, "minecraft:glass")
    g.set(x, y + 2, z, state("minecraft:glass", ))


def potted_plant(g: Grid, x, y, z):
    g.set(x, y, z, "minecraft:flower_pot")
    g.set(x, y + 1, z, "minecraft:oak_sapling")


def crate_stack(g: Grid, x, y, z, n=2):
    for k in range(n):
        g.barrel(x, y + k, z, facing="up")


def bench(g: Grid, x0, z0, x1, z1, y, wood="minecraft:dark_oak_planks"):
    g.fill(x0, y, z0, x1, y, z1, wood)


def table(g: Grid, x0, z0, x1, z1, y, wood="minecraft:dark_oak_planks", leg="minecraft:dark_oak_fence"):
    g.fill(x0, y, z0, x1, y, z1, wood)
    for x in (x0, x1):
        for z in (z0, z1):
            g.set(x, y - 1, z, leg)


def rug(g: Grid, x0, z0, x1, z1, y, block="minecraft:red_wool"):
    g.fill(x0, y, z0, x1, y, z1, block)


def bookshelf_wall(g: Grid, x0, z0, x1, z1, y, height=2, block="minecraft:bookshelf"):
    for h in range(height):
        g.fill(x0, y + h, z0, x1, y + h, z1, block)


def bed_room(g: Grid, x0, z0, x1, z1, y, colour="red", facing="north"):
    """Simple bedroom: bed against the far wall, chest, lantern."""
    cx = (x0 + x1) // 2
    cz = z0 + 1 if facing == "north" else z1 - 1
    g.set(cx, y, cz, state(f"minecraft:{colour}_bed", facing=facing, occupied="false", part="foot"))
    dx, dz = DIRS[facing]
    g.set(cx + dx, y, cz + dz, state(f"minecraft:{colour}_bed", facing=facing, occupied="false", part="head"))
    g.chest(x0, y, z0, facing="east")
    g.set(x1, y, z1, "minecraft:crafting_table")
    g.set(cx, y + 3, cz, LANTERN)


def lantern_row(g: Grid, x0, z0, x1, z1, y, every=8):
    if x0 == x1:
        for z in range(z0, z1 + 1, every):
            g.set(x0, y, z, LANTERN)
    else:
        for x in range(x0, x1 + 1, every):
            g.set(x, y, z0, LANTERN)
