"""Roof and shell helpers shared by the district builders."""

from __future__ import annotations

import math

from . import plan as PL
from .grid import AIR, Grid, state
from .shapes import DIRS, perp


def slab(g, x0, z0, x1, z1, y, block):
    g.fill(x0, y, z0, x1, y, z1, block)


def ring_walls(g: Grid, x0, z0, x1, z1, y0, y1, wall, thickness=1):
    for t in range(thickness):
        g.fill(x0 + t, y0, z0 + t, x1 - t, y1, z0 + t, wall)
        g.fill(x0 + t, y0, z1 - t, x1 - t, y1, z1 - t, wall)
        g.fill(x0 + t, y0, z0 + t, x0 + t, y1, z1 - t, wall)
        g.fill(x1 - t, y0, z0 + t, x1 - t, y1, z1 - t, wall)


def windows(g: Grid, x0, z0, x1, z1, ys, wall_glass="minecraft:glass", every=3, offset=1, frame=None):
    """Punch a glazing band into the four walls at the given y levels."""
    for y in ys:
        for x in range(x0 + offset, x1 - offset + 1, every):
            if g.get(x, y, z0) != AIR:
                g.set(x, y, z0, wall_glass)
            if g.get(x, y, z1) != AIR:
                g.set(x, y, z1, wall_glass)
        for z in range(z0 + offset, z1 - offset + 1, every):
            if g.get(x0, y, z) != AIR:
                g.set(x0, y, z, wall_glass)
            if g.get(x1, y, z) != AIR:
                g.set(x1, y, z, wall_glass)


def wall_band(g: Grid, x0, z0, x1, z1, y, block):
    g.fill(x0, y, z0, x1, y, z0, block)
    g.fill(x0, y, z1, x1, y, z1, block)
    g.fill(x0, y, z0, x0, y, z1, block)
    g.fill(x1, y, z0, x1, y, z1, block)


def flat_roof(g, x0, z0, x1, z1, y, deck="minecraft:polished_deepslate", parapet="minecraft:stone_bricks", ph=1, garden=False):
    g.fill(x0, y, z0, x1, y, z1, deck)
    for h in range(1, ph + 1):
        wall_band(g, x0, z0, x1, z1, y + h, parapet)
    if not garden:
        return
    # green roof: lawn, cross paths, planters, skylights, lanterns
    g.fill(x0 + 2, y, z0 + 2, x1 - 2, y, z1 - 2, "minecraft:grass_block")
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    g.fill(x0 + 2, y, cz - 1, x1 - 2, y, cz + 1, "minecraft:polished_andesite")
    g.fill(cx - 1, y, z0 + 2, cx + 1, y, z1 - 2, "minecraft:polished_andesite")
    # skylights
    for x in range(x0 + 6, x1 - 4, 14):
        for z in (z0 + 5, z1 - 7):
            g.fill(x, y, z, x + 4, y, z + 2, "minecraft:glass")
            g.fill(x, y - 1, z, x + 4, y - 1, z + 2, "minecraft:glass")
    for x in range(x0 + 4, x1 - 3, 6):
        for z in range(z0 + 4, z1 - 3, 6):
            if g.get(x, y, z) == "minecraft:grass_block":
                g.set(x, y, z, "minecraft:moss_block")
                g.set(x, y + 1, z, "minecraft:oak_sapling")
    for x in range(x0 + 4, x1 - 2, 9):
        g.set(x, y + 1, z0 + 2, "minecraft:flower_pot")
        g.set(x, y + 1, z1 - 2, "minecraft:flower_pot")
    for (lx, lz) in ((x0 + 3, z0 + 3), (x1 - 3, z0 + 3), (x0 + 3, z1 - 3), (x1 - 3, z1 - 3)):
        g.fill(lx, y + 1, lz, lx, y + 3, lz, "minecraft:dark_oak_fence")
        g.set(lx, y + 4, lz, state("minecraft:lantern", hanging="false", waterlogged="false"))


def gable_roof(g, x0, z0, x1, z1, y, stair="minecraft:deepslate_tile_stairs",
               ridge="minecraft:deepslate_tiles", overhang=1, axis="x", gable="minecraft:stone_bricks",
               max_rise=None):
    """Stepped gable roof; `axis` is the ridge direction."""
    x0, x1 = x0 - overhang, x1 + overhang
    z0, z1 = z0 - overhang, z1 + overhang
    if axis == "x":
        span = (z1 - z0) // 2
        if max_rise is not None:
            span = min(span, max_rise)
        for i in range(span + 1):
            yy = y + i
            face_n = state(stair, facing="south", half="bottom", shape="straight", waterlogged="false")
            face_s = state(stair, facing="north", half="bottom", shape="straight", waterlogged="false")
            g.fill(x0, yy, z0 + i, x1, yy, z0 + i, face_n)
            g.fill(x0, yy, z1 - i, x1, yy, z1 - i, face_s)
            if z1 - i > z0 + i:
                g.fill(x0, yy, z0 + i + 1, x1, yy, z1 - i - 1, ridge)
            # gable ends
            g.fill(x0, yy, z0 + i, x0, yy, z1 - i, gable)
            g.fill(x1, yy, z0 + i, x1, yy, z1 - i, gable)
            if z1 - i - z0 - i <= 1:
                break
        if max_rise is not None:
            mid0, mid1 = z0 + span + 1, z1 - span - 1
            if mid0 <= mid1:
                g.fill(x0, yy, mid0, x1, yy, mid1, ridge)
    else:
        span = (x1 - x0) // 2
        if max_rise is not None:
            span = min(span, max_rise)
        for i in range(span + 1):
            yy = y + i
            face_w = state(stair, facing="west", half="bottom", shape="straight", waterlogged="false")
            face_e = state(stair, facing="east", half="bottom", shape="straight", waterlogged="false")
            g.fill(x0 + i, yy, z0, x0 + i, yy, z1, face_w)
            g.fill(x1 - i, yy, z0, x1 - i, yy, z1, face_e)
            if x1 - i > x0 + i:
                g.fill(x0 + i + 1, yy, z0, x1 - i - 1, yy, z1, ridge)
            g.fill(x0 + i, yy, z0, x1 - i, yy, z0, gable)
            g.fill(x0 + i, yy, z1, x1 - i, yy, z1, gable)
            if x1 - i - x0 - i <= 1:
                break
        if max_rise is not None:
            mid0, mid1 = x0 + span + 1, x1 - span - 1
            if mid0 <= mid1:
                g.fill(mid0, yy, z0, mid1, yy, z1, ridge)


def hip_roof(g, x0, z0, x1, z1, y, stair="minecraft:deepslate_tile_stairs", ridge="minecraft:deepslate_tiles", overhang=1, max_rise=None):
    x0, x1 = x0 - overhang, x1 + overhang
    z0, z1 = z0 - overhang, z1 + overhang
    i = 0
    while x0 + i <= x1 - i and z0 + i <= z1 - i:
        yy = y + i
        g.fill(x0 + i, yy, z0 + i, x1 - i, yy, z0 + i, state(stair, facing="south", half="bottom", shape="straight", waterlogged="false"))
        g.fill(x0 + i, yy, z1 - i, x1 - i, yy, z1 - i, state(stair, facing="north", half="bottom", shape="straight", waterlogged="false"))
        g.fill(x0 + i, yy, z0 + i, x0 + i, yy, z1 - i, state(stair, facing="east", half="bottom", shape="straight", waterlogged="false"))
        g.fill(x1 - i, yy, z0 + i, x1 - i, yy, z1 - i, state(stair, facing="west", half="bottom", shape="straight", waterlogged="false"))
        if x1 - i - 1 > x0 + i + 1 and z1 - i - 1 > z0 + i + 1:
            g.fill(x0 + i + 1, yy, z0 + i + 1, x1 - i - 1, yy, z1 - i - 1, ridge)
        i += 1
        if max_rise is not None and i > max_rise:
            g.fill(x0 + i, yy, z0 + i, x1 - i, yy, z1 - i, ridge)
            break


def dome(g: Grid, cx, cz, r, y, block="minecraft:oxidized_copper", rib="minecraft:chiseled_deepslate", height_scale=0.75):
    steps = int(r * height_scale) + 1
    for k in range(steps):
        yy = y + k
        rr = r * math.sqrt(max(0.0, 1 - (k / (steps)) ** 2))
        rr = max(0.0, min(r, rr))
        n = int(rr)
        for dx in range(-n, n + 1):
            for dz in range(-n, n + 1):
                if dx * dx + dz * dz <= rr * rr + 0.6:
                    edge = (abs(dx) == n or abs(dz) == n)
                    g.set(cx + dx, yy, cz + dz, rib if edge and k < steps - 2 else block)
    g.set(cx, y + steps, cz, "minecraft:end_rod")


def barrel_vault_roof(g, x0, z0, x1, z1, y, glass="minecraft:glass", frame="minecraft:stripped_dark_oak_log", axis="x"):
    """Gabled glass roof (greenhouse)."""
    gable_roof(g, x0, z0, x1, z1, y, stair=glass, ridge=glass, overhang=0, axis=axis, gable=frame)


def railing(g: Grid, x0, z0, x1, z1, y, block="minecraft:polished_deepslate", kind="slab"):
    if kind == "slab":
        st = state("minecraft:polished_deepslate_slab", type="bottom", waterlogged="false")
    else:
        st = state("minecraft:deepslate_brick_wall", east="low", north="low", south="low", waterlogged="false", west="low", up="true")
    g.fill(x0, y, z0, x1, y, z0, st)
    g.fill(x0, y, z1, x1, y, z1, st)
    g.fill(x0, y, z0, x0, y, z1, st)
    g.fill(x1, y, z0, x1, y, z1, st)


def entrance(g: Grid, x, z, y0, facing, width=5, height=5, frame="minecraft:chiseled_deepslate", door=None):
    """A grand doorway: carved opening + surround + steps."""
    dx, dz = DIRS[facing]
    if facing in ("north", "south"):
        for i in range(width):
            for h in range(height):
                g.set(x + i, y0 + 1 + h, z, AIR)
        # surround
        for i in (-1, width):
            g.fill(x + i, y0 + 1, z, x + i, y0 + height, z, frame)
        g.fill(x, y0 + height + 1, z, x + width - 1, y0 + height + 1, z, frame)
    else:
        for i in range(width):
            for h in range(height):
                g.set(x, y0 + 1 + h, z + i, AIR)
        for i in (-1, width):
            g.fill(x, y0 + 1, z + i, x, y0 + height, z + i, frame)
        g.fill(x, y0 + height + 1, z, x, y0 + height + 1, z + width - 1, frame)


def square_spiral(g: Grid, ox, oz, size, y_top, y_bottom, inset=1, stair="minecraft:stone_brick_stairs",
                  fill="minecraft:stone_bricks", solid_core=None, tread=1):
    """Square spiral staircase. Returns {y: (x, z, facing)} landings."""
    from .site import _ring_cells

    ring = _ring_cells(ox, oz, size, inset=inset)
    n = len(ring)
    landings = {}
    for i in range(n):
        sy = y_top - i
        if sy < y_bottom:
            break
        x, z = ring[i]
        nx, nz = ring[(i + 1) % n]
        dx, dz = nx - x, nz - z
        facing = "east" if dx > 0 else ("west" if dx < 0 else ("south" if dz > 0 else "north"))
        px, pz = perp(facing)
        for k in range(-tread, tread + 1):
            tx, tz = x + px * k, z + pz * k
            if not (ox <= tx < ox + size and oz <= tz < oz + size):
                continue
            if solid_core and solid_core[0] <= tx <= solid_core[1] and solid_core[2] <= tz <= solid_core[3]:
                continue
            g.set(tx, sy, tz, state(stair, facing=facing, half="bottom", shape="straight", waterlogged="false"))
            for d in range(1, 4):
                g.set(tx, sy - d, tz, fill)
        landings.setdefault(sy, (x, z, facing))
    return landings
