"""Site works: foundation, underground mass, streets, perimeter, vertical cores."""

from __future__ import annotations

from . import plan as PL
from .grid import AIR, Grid, state
from .shapes import DIRS, OPPOSITE, perp

LEVELS = ((PL.L1_FLOOR, PL.L1_CEIL), (PL.L2_FLOOR, PL.L2_CEIL), (PL.L3_FLOOR, PL.L3_CEIL))


# ---------------------------------------------------------------------------
# shell
# ---------------------------------------------------------------------------


def foundation(g: Grid):
    g.fill(0, 0, 0, PL.W - 1, PL.Y_FOUND_TOP - 1, PL.L - 1, PL.P["foundation_fill"])
    g.fill(0, PL.Y_FOUND_TOP, 0, PL.W - 1, PL.Y_FOUND_TOP, PL.L - 1, PL.P["foundation"])


def underground_mass(g: Grid):
    """Solid rock between foundation and the ground slab (carved by the rooms)."""
    g.fill(0, PL.Y_FOUND_TOP + 1, 0, PL.W - 1, PL.L3_CEIL - 2, PL.L - 1, "minecraft:deepslate")
    g.fill(0, PL.L3_CEIL, 0, PL.W - 1, PL.L3_CEIL, PL.L - 1, "minecraft:deepslate_tiles")


def ground_deck(g: Grid):
    g.fill(0, PL.GROUND, 0, PL.W - 1, PL.GROUND, PL.L - 1, PL.P["street"])


# ---------------------------------------------------------------------------
# perimeter
# ---------------------------------------------------------------------------


def perimeter(g: Grid):
    t = 2
    top = PL.GROUND + 12
    wall = PL.P["wall"]
    trim = PL.P["wall_trim"]
    g.fill(0, PL.GROUND, 0, PL.W - 1, top, t - 1, wall)
    g.fill(0, PL.GROUND, PL.L - t, PL.W - 1, top, PL.L - 1, wall)
    g.fill(0, PL.GROUND, 0, t - 1, top, PL.L - 1, wall)
    g.fill(PL.W - t, PL.GROUND, 0, PL.W - 1, top, PL.L - 1, wall)
    g.fill(0, top + 1, 0, PL.W - 1, top + 1, t, trim)
    g.fill(0, top + 1, PL.L - t - 1, PL.W - 1, top + 1, PL.L - 1, trim)
    g.fill(0, top + 1, 0, t, top + 1, PL.L - 1, trim)
    g.fill(PL.W - t - 1, top + 1, 0, PL.W - 1, top + 1, PL.L - 1, trim)
    for x in range(0, PL.W, 4):
        for zz in (0, PL.L - 1):
            g.set(x, top + 2, zz, PL.P["wall_light"])
    for z in range(0, PL.L, 4):
        for xx in (0, PL.W - 1):
            g.set(xx, top + 2, z, PL.P["wall_light"])
    for (bx, bz) in ((0, 0), (PL.W - 16, 0), (0, PL.L - 16), (PL.W - 16, PL.L - 16)):
        tower(g, bx, bz, 16)
    lamp = state("minecraft:lantern", hanging="false", waterlogged="false")
    for x in range(6, PL.W - 6, 12):
        g.set(x, top + 1, t, lamp)
        g.set(x, top + 1, PL.L - t - 1, lamp)
    for z in range(6, PL.L - 6, 12):
        g.set(t, top + 1, z, lamp)
        g.set(PL.W - t - 1, top + 1, z, lamp)


def tower(g: Grid, x0, z0, size):
    top = PL.GROUND + 12
    x1, z1 = x0 + size - 1, z0 + size - 1
    g.shell(x0, PL.GROUND, z0, x1, top + 8, z1, PL.P["wall"])
    g.fill(x0 + 1, PL.GROUND + 1, z0 + 1, x1 - 1, top + 7, z1 - 1, AIR)
    for x in range(x0, x1 + 1):
        for z in (z0, z1):
            if (x - x0) % 3 != 2:
                g.set(x, top + 9, z, PL.P["wall_light"])
    for z in range(z0, z1 + 1):
        for x in (x0, x1):
            if (z - z0) % 3 != 2:
                g.set(x, top + 9, z, PL.P["wall_light"])
    g.fill(x0 + 4, top + 6, z0 + 4, x1 - 4, top + 6, z1 - 4, PL.P["floor"])
    g.set(x0 + size // 2, top + 7, z0 + size // 2, "minecraft:beacon")
    g.fill(x0 + 3, top + 8, z0 + 3, x1 - 3, top + 8, z1 - 3, AIR)
    for y in range(PL.GROUND + 3, top + 5, 5):
        g.set(x0 + size // 2, y, z0 + size // 2, PL.P["lamp_sea"])
    bars = state("minecraft:iron_bars", east="false", north="false", south="false", waterlogged="false", west="false")
    for y in (PL.GROUND + 4, PL.GROUND + 9):
        for x in range(x0 + 2, x1 - 1, 4):
            g.set(x, y, z0, bars)
            g.set(x, y, z1, bars)
        for z in range(z0 + 2, z1 - 1, 4):
            g.set(x0, y, z, bars)
            g.set(x1, y, z, bars)


# ---------------------------------------------------------------------------
# streets
# ---------------------------------------------------------------------------


def streets(g: Grid):
    for (a, b) in PL.STREETS:
        g.fill(a, PL.GROUND, 0, b, PL.GROUND, PL.L - 1, PL.P["street"])
        g.fill(a + 7, PL.GROUND, 0, a + 8, PL.GROUND, PL.L - 1, PL.P["street_strip"])
        g.fill(a - 1, PL.GROUND, 0, a - 1, PL.GROUND, PL.L - 1, PL.P["curb"])
        g.fill(b + 1, PL.GROUND, 0, b + 1, PL.GROUND, PL.L - 1, PL.P["curb"])
        for z in range(6, PL.L - 4, 12):
            g.fill(a + 7, PL.GROUND + 1, z, a + 7, PL.GROUND + 4, z, "minecraft:dark_oak_fence")
            g.set(a + 7, PL.GROUND + 5, z, state("minecraft:lantern", hanging="false", waterlogged="false"))
        for z in range(12, PL.L - 8, 24):
            g.set(a + 3, PL.GROUND + 1, z, PL.P["wood"])
            g.set(a + 4, PL.GROUND + 1, z, PL.P["wood"])
            g.set(a + 11, PL.GROUND + 1, z + 12, PL.P["grass"])
            g.set(a + 11, PL.GROUND + 2, z + 12, "minecraft:oak_sapling")
    for (a, b) in PL.STREETS:
        g.fill(0, PL.GROUND, a, PL.W - 1, PL.GROUND, b, PL.P["street"])
        g.fill(0, PL.GROUND, a + 7, PL.W - 1, PL.GROUND, a + 8, PL.P["street_strip"])
        g.fill(0, PL.GROUND, a - 1, PL.W - 1, PL.GROUND, a - 1, PL.P["curb"])
        g.fill(0, PL.GROUND, b + 1, PL.W - 1, PL.GROUND, b + 1, PL.P["curb"])
        for x in range(6, PL.W - 4, 12):
            g.fill(x, PL.GROUND + 1, a + 7, x, PL.GROUND + 4, a + 7, "minecraft:dark_oak_fence")
            g.set(x, PL.GROUND + 5, a + 7, state("minecraft:lantern", hanging="false", waterlogged="false"))
        for x in range(12, PL.W - 8, 24):
            g.set(x, PL.GROUND + 1, a + 3, PL.P["wood"])
            g.set(x, PL.GROUND + 1, a + 4, PL.P["wood"])
            g.set(x + 12, PL.GROUND + 1, a + 11, PL.P["grass"])
            g.set(x + 12, PL.GROUND + 2, a + 11, "minecraft:oak_sapling")
    for (jx, jz) in PL.JUNCTIONS:
        g.fill(jx, PL.GROUND, jz, jx + 15, PL.GROUND, jz + 15, PL.P["street_strip"])


# ---------------------------------------------------------------------------
# underground circulation
# ---------------------------------------------------------------------------


def _corridor(g: Grid, x0, z0, x1, z1, floor, ceil, wall=None):
    wall = wall or PL.P["wall"]
    g.fill(x0, floor - 1, z0, x1, floor - 1, z1, PL.P["floor"])
    g.fill(x0, floor, z0, x1, ceil - 1, z1, AIR)
    g.fill(x0, ceil, z0, x1, ceil, z1, PL.P["ceiling"])
    if (x1 - x0) < (z1 - z0):
        sides = [(x0, z0, x0, z1), (x1, z0, x1, z1)]
        trim_sides = sides
    else:
        sides = [(x0, z0, x1, z0), (x0, z1, x1, z1)]
        trim_sides = sides
    for (ax, az, bx, bz) in sides:
        g.fill(ax, floor, az, bx, ceil - 1, bz, wall)
    # pilasters + lamp niches
    if (x1 - x0) < (z1 - z0):
        for z in range(z0 + 3, z1 - 1, 8):
            g.set(x0, floor + 3, z, PL.P["wall_trim"])
            g.set(x1, floor + 3, z, PL.P["wall_trim"])
    else:
        for x in range(x0 + 3, x1 - 1, 8):
            g.set(x, floor + 3, z0, PL.P["wall_trim"])
            g.set(x, floor + 3, z1, PL.P["wall_trim"])


def _segments(a, b):
    """Split the long axis 0..max at the junction boxes."""
    junis = sorted(set(j for j in (96, 208)))
    segs = []
    start = 0
    for j in junis:
        segs.append((start, j - 1))
        start = j + PL.JUNC_SIZE
    segs.append((start, b if b else a))
    return segs


def underground_ring(g: Grid):
    zsplits = [(0, 95), (112, 207), (224, PL.L - 1)]
    for (floor, ceil) in LEVELS:
        for (a, b) in PL.STREETS:
            for (s, e) in zsplits:
                _corridor(g, a, s, b, e, floor, ceil)         # north-south
                _corridor(g, s, a, e, b, floor, ceil)         # east-west
    # lights
    for (floor, ceil) in LEVELS:
        for (a, b) in PL.STREETS:
            for z in range(6, PL.L - 2, 8):
                if not (96 <= z <= 111 or 208 <= z <= 223):
                    g.set(a + 5, ceil - 1, z, PL.P["lamp_sea"])
            for x in range(6, PL.W - 2, 8):
                if not (96 <= x <= 111 or 208 <= x <= 223):
                    g.set(x, ceil - 1, a + 5, PL.P["lamp_sea"])


# ---------------------------------------------------------------------------
# vertical cores at street intersections
# ---------------------------------------------------------------------------


def _ring_cells(x0, z0, size, inset=1):
    out = []
    x1, z1 = x0 + size - 1, z0 + size - 1
    xa, xb = x0 + inset, x1 - inset
    za, zb = z0 + inset, z1 - inset
    for x in range(xa, xb):
        out.append((x, za))
    for z in range(za, zb):
        out.append((xb, z))
    for x in range(xb, xa, -1):
        out.append((x, zb))
    for z in range(zb, za, -1):
        out.append((xa, z))
    return out


def plaza_monument(g: Grid, jx, jz, name=""):
    """Open plaza at a street crossing: fountain, planters, wayfinding.

    No structure blocks the four promenades - the plaza is a public square.
    """
    g.fill(jx, PL.GROUND, jz, jx + 15, PL.GROUND, jz + 15, "minecraft:polished_deepslate")
    cx, cz = jx + 8, jz + 8
    # fountain basin
    g.fill(cx - 3, PL.GROUND, cz - 3, cx + 3, PL.GROUND, cz + 3, "minecraft:stone_bricks")
    g.fill(cx - 2, PL.GROUND, cz - 2, cx + 2, PL.GROUND, cz + 2, "minecraft:water[level=0]")
    g.fill(cx - 1, PL.GROUND + 1, cz - 1, cx + 1, PL.GROUND + 1, cz + 1, "minecraft:stone_bricks")
    g.fill(cx, PL.GROUND + 2, cz, cx, PL.GROUND + 3, cz, "minecraft:chiseled_deepslate")
    g.set(cx, PL.GROUND + 4, cz, "minecraft:sea_lantern")
    for (dx, dz) in ((-4, -4), (4, -4), (-4, 4), (4, 4)):
        g.set(cx + dx, PL.GROUND + 1, cz + dz, "minecraft:grass_block")
        g.set(cx + dx, PL.GROUND + 2, cz + dz, "minecraft:oak_sapling")
        g.set(cx + dx, PL.GROUND + 1, cz + dz - 1, "minecraft:flower_pot")
    # benches
    for d in (-6, 6):
        g.fill(cx + d, PL.GROUND + 1, cz - 4, cx + d, PL.GROUND + 1, cz + 4, "minecraft:dark_oak_planks")
    # wayfinding signs on the four corners
    g.set(jx + 4, PL.GROUND + 1, jz + 4, "minecraft:polished_deepslate")
    g.sign(jx + 4, PL.GROUND + 2, jz + 4, [name, "Plaza", "All districts"], rotation=0)
    g.set(jx + 11, PL.GROUND + 1, jz + 11, "minecraft:polished_deepslate")
    g.sign(jx + 11, PL.GROUND + 2, jz + 11, ["Under-passage", "see HQ stair", ""], rotation=0)


def junction_halls(g: Grid):
    """Open halls under each plaza so the underground corridors interconnect."""
    for (jx, jz) in PL.JUNCTIONS:
        for (floor, ceil) in LEVELS:
            g.fill(jx, floor - 1, jz, jx + 15, floor - 1, jz + 15, PL.P["floor"])
            g.fill(jx, floor, jz, jx + 15, ceil - 1, jz + 15, AIR)
            g.fill(jx, ceil, jz, jx + 15, ceil, jz + 15, PL.P["ceiling"])
            for h in range(floor, ceil):
                for t in range(4):
                    for c in (jx + t, jx + 15 - t):
                        g.set(c, h, jz + 1 + 0, PL.P["wall"])
            # corner pilasters
            for (px, pz) in ((jx + 1, jz + 1), (jx + 14, jz + 1), (jx + 1, jz + 14), (jx + 14, jz + 14)):
                g.fill(px, floor, pz, px, ceil - 1, pz, PL.P["wall_trim"])
            g.set(jx + 8, ceil - 1, jz + 8, PL.P["lamp_sea"])
            g.set(jx + 8, floor + 1, jz + 7, "minecraft:polished_deepslate")
            g.sign(jx + 8, floor + 2, jz + 7, [f"Depth {floor}", "Crossroads", "N/S/E/W"], rotation=0)


def junctions(g: Grid):
    labels = ["NW", "SW", "NE", "SE"]
    for (jx, jz), lab in zip(PL.JUNCTIONS, labels):
        plaza_monument(g, jx, jz, name=f"{lab} Plaza")
    junction_halls(g)
    # one express bubble lift per plaza (plaza <-> Deepworks) at the corner
    for (jx, jz) in PL.JUNCTIONS:
        express_lift(g, jx + 3, jz + 12, PL.GROUND + 1, PL.L1_FLOOR)


# ---------------------------------------------------------------------------
# express bubble lift (soul-sand up shaft + magma down shaft)
# ---------------------------------------------------------------------------


def express_lift(g: Grid, x, z, y_top=PL.GROUND + 1, y_bottom=PL.L1_FLOOR):
    """Two-column bubble lift with contained splash pools at both ends.

    Mechanics (Java 1.13+): a water column with soul sand below rises; with a
    magma block below it sinks.  Both shafts are sealed in glass; the pools sit
    inside a 1-block curb so leaked water can never escape.
    """
    water = PL.P["water"]
    glass = PL.P["glass"]
    for dx, base in ((0, "minecraft:soul_sand"), (1, "minecraft:magma_block")):
        g.set(x + dx, y_bottom - 1, z, base)
        for y in range(y_bottom, y_top + 1):
            g.set(x + dx, y, z, water)
    for y in range(y_bottom, y_top + 2):
        for (dx, dz) in ((-1, 0), (2, 0), (0, -1), (1, -1), (0, 1), (1, 1)):
            g.set(x + dx, y, z + dz, glass)
    # splash pools + curbs at both ends
    for yy in (y_top, y_bottom):
        for dx in range(-1, 3):
            for dz in range(-1, 2):
                if (dx in (0, 1)) and dz == 0:
                    continue
                g.set(x + dx, yy, z + dz, water)
        for dx in range(-2, 4):
            for dz in range(-2, 3):
                edge = dx in (-2, 3) or dz in (-2, 2)
                if edge:
                    g.set(x + dx, yy + 1, z + dz, PL.P["curb"])
                elif not ((dx in (0, 1)) and dz == 0):
                    if g.get(x + dx, yy + 1, z + dz) == PL.P["curb"]:
                        g.set(x + dx, yy + 1, z + dz, AIR)
    # signage
    g.set(x, y_top + 2, z - 2, "minecraft:polished_deepslate")
    g.sign(x, y_top + 3, z - 2, ["EXPRESS LIFT", "left: up", "right: down"], rotation=0)
    g.set(x, y_bottom + 2, z - 2, "minecraft:polished_deepslate")
    g.sign(x, y_bottom + 3, z - 2, ["Grand Lift", "to Plaza", f"y={y_top}"], rotation=0)
