"""Master plan: all coordinates of the Ultimate Mega Base live here."""

# ---------------------------------------------------------------------------
# Overall dimensions
# ---------------------------------------------------------------------------
W = 320          # X extent (east)
L = 320          # Z extent (south)
H = 150          # Y extent (build, trimmed on export)

# ---------------------------------------------------------------------------
# Vertical layout  (y = 0 is the bedrock of the build)
# ---------------------------------------------------------------------------
Y_BOTTOM = 0
Y_FOUND_TOP = 3          # solid foundation slab y0..y3

L1_FLOOR = 4             # Deepworks   (mines, rail loop, slime room, lava)
L1_CEIL = 16
L2_FLOOR = 18            # Vault level (storage, nether gate, bunker)
L2_CEIL = 30
L3_FLOOR = 32            # Service level (collection, transport, maintenance)
L3_CEIL = 41

GROUND = 42              # ground floor slab
FLOORS = [42, 50, 58, 66, 74, 82, 90, 98, 106, 114]
ROOF = 114               # roof deck floor
STOREY = 8

# ---------------------------------------------------------------------------
# Plan grid: 3x3 cells of 96 with 16-wide streets between them
# ---------------------------------------------------------------------------
CELL = 96
CELL_ORIGINS = [0, 112, 224]
STREETS = [(96, 111), (208, 223)]
SIDEWALK = 5             # setback between cell edge and building wall

CELLS = {
    "A1": (0, 0),      # NW  Ironworks & Metallurgy
    "A2": (1, 0),      # N   Automated Farm Hall
    "A3": (2, 0),      # NE  Industry & Redstone Laboratory
    "B1": (0, 1),      # W   Research & Enchanting Wing
    "B2": (1, 1),      # C   Central HQ
    "B3": (2, 1),      # E   Villager Commons
    "C1": (0, 2),      # SW  Mining Works
    "C2": (1, 2),      # S   Mob Tower & XP Works
    "C3": (2, 2),      # SE  Gardens, Waterworks & Animals
}


def cell_origin(key):
    i, j = CELLS[key]
    return CELL_ORIGINS[i], CELL_ORIGINS[j]


def cell_box(key, pad=0):
    """(x0, z0, x1, z1) of a cell, optionally inset by `pad`."""
    x0, z0 = cell_origin(key)
    return x0 + pad, z0 + pad, x0 + CELL - 1 - pad, z0 + CELL - 1 - pad


def building_box(key, pad=SIDEWALK):
    return cell_box(key, pad)


# ---------------------------------------------------------------------------
# Vertical cores at the four street intersections
# ---------------------------------------------------------------------------
JUNCTIONS = [(96, 96), (96, 208), (208, 96), (208, 208)]
JUNC_SIZE = 16

# Level access points (x, z) used by stairs and elevators
CORE_CENTRE = [(104, 104), (104, 216), (216, 104), (216, 216)]

# ---------------------------------------------------------------------------
# Underground ring corridors: under the street centre lines
# ---------------------------------------------------------------------------
RING_X = [(98, 109), (210, 221)]     # x bands of the underground corridors
RING_Z = [(98, 109), (210, 221)]
UNDER_CORRIDOR_W = 12

# ---------------------------------------------------------------------------
# Palettes (kept deliberately small so the palette stays tight)
# ---------------------------------------------------------------------------
P = {
    "foundation": "minecraft:deepslate_tiles",
    "foundation_fill": "minecraft:deepslate",
    "street": "minecraft:smooth_stone",
    "street_strip": "minecraft:polished_deepslate",
    "curb": "minecraft:polished_andesite",
    "wall": "minecraft:stone_bricks",
    "wall_trim": "minecraft:deepslate_tiles",
    "wall_light": "minecraft:polished_andesite",
    "floor": "minecraft:smooth_stone",
    "floor_light": "minecraft:polished_andesite",
    "ceiling": "minecraft:deepslate_tiles",
    "glass": "minecraft:glass",
    "lamp": "minecraft:lantern",
    "lamp_sea": "minecraft:sea_lantern",
    "accent": "minecraft:copper_block",
    "accent2": "minecraft:quartz_block",
    "accent3": "minecraft:exposed_copper",
    "wood": "minecraft:dark_oak_planks",
    "wood2": "minecraft:spruce_planks",
    "grass": "minecraft:grass_block",
    "water": "minecraft:water[level=0]",
    "lava": "minecraft:lava[level=0]",
    "dirt": "minecraft:dirt",
    "sand": "minecraft:sand",
    "stone": "minecraft:stone",
    "stonebrick": "minecraft:stone_bricks",
}
