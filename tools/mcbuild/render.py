"""Preview renderer: isometric block renders and top-down cut plans (PIL)."""

from __future__ import annotations

import colorsys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from .grid import Grid, base_name

# A hand-tuned palette for the blocks used by the generator.
COLOURS = {
    "minecraft:air": (0, 0, 0),
    "minecraft:stone": (125, 125, 125),
    "minecraft:smooth_stone": (158, 158, 158),
    "minecraft:stone_bricks": (122, 122, 122),
    "minecraft:mossy_stone_bricks": (110, 118, 100),
    "minecraft:cracked_stone_bricks": (116, 116, 112),
    "minecraft:chiseled_stone_bricks": (118, 118, 118),
    "minecraft:deepslate": (80, 80, 84),
    "minecraft:cobbled_deepslate": (77, 77, 80),
    "minecraft:polished_deepslate": (72, 72, 75),
    "minecraft:deepslate_bricks": (70, 70, 73),
    "minecraft:deepslate_tiles": (55, 55, 58),
    "minecraft:chiseled_deepslate": (60, 60, 63),
    "minecraft:bedrock": (40, 40, 40),
    "minecraft:andesite": (132, 134, 133),
    "minecraft:polished_andesite": (132, 135, 134),
    "minecraft:tuff": (108, 109, 102),
    "minecraft:gravel": (130, 126, 123),
    "minecraft:dirt": (134, 96, 67),
    "minecraft:coarse_dirt": (119, 85, 59),
    "minecraft:grass_block": (95, 159, 53),
    "minecraft:podzol": (91, 63, 24),
    "minecraft:farmland": (92, 62, 34),
    "minecraft:sand": (219, 207, 163),
    "minecraft:red_sand": (169, 88, 33),
    "minecraft:clay": (160, 166, 179),
    "minecraft:water": (52, 96, 200),
    "minecraft:bubble_column": (60, 110, 210),
    "minecraft:lava": (207, 92, 20),
    "minecraft:magma_block": (142, 63, 31),
    "minecraft:glass": (190, 220, 235),
    "minecraft:tinted_glass": (70, 70, 80),
    "minecraft:oak_planks": (162, 130, 78),
    "minecraft:spruce_planks": (114, 84, 48),
    "minecraft:birch_planks": (196, 179, 123),
    "minecraft:dark_oak_planks": (66, 43, 20),
    "minecraft:jungle_planks": (160, 115, 80),
    "minecraft:oak_log": (110, 88, 52),
    "minecraft:dark_oak_log": (52, 36, 19),
    "minecraft:spruce_log": (60, 42, 24),
    "minecraft:stripped_oak_log": (177, 143, 90),
    "minecraft:stripped_dark_oak_log": (76, 51, 25),
    "minecraft:stripped_spruce_log": (110, 82, 49),
    "minecraft:bookshelf": (150, 120, 74),
    "minecraft:crafting_table": (124, 92, 58),
    "minecraft:chest": (150, 108, 56),
    "minecraft:barrel": (140, 100, 54),
    "minecraft:ender_chest": (30, 60, 62),
    "minecraft:furnace": (110, 110, 110),
    "minecraft:blast_furnace": (96, 96, 100),
    "minecraft:smoker": (100, 100, 100),
    "minecraft:hopper": (60, 60, 64),
    "minecraft:cauldron": (70, 70, 74),
    "minecraft:brewing_stand": (150, 140, 110),
    "minecraft:enchanting_table": (140, 60, 60),
    "minecraft:anvil": (70, 70, 74),
    "minecraft:smithing_table": (60, 60, 70),
    "minecraft:grindstone": (140, 140, 140),
    "minecraft:lectern": (150, 115, 65),
    "minecraft:cartography_table": (120, 100, 70),
    "minecraft:fletching_table": (190, 175, 120),
    "minecraft:loom": (150, 120, 90),
    "minecraft:stonecutter": (130, 130, 130),
    "minecraft:smithing": (60, 60, 70),
    "minecraft:lantern": (240, 190, 90),
    "minecraft:soul_lantern": (90, 190, 200),
    "minecraft:sea_lantern": (200, 220, 210),
    "minecraft:glowstone": (250, 215, 130),
    "minecraft:shroomlight": (240, 150, 80),
    "minecraft:beacon": (120, 220, 210),
    "minecraft:redstone_lamp": (170, 110, 80),
    "minecraft:torch": (240, 200, 100),
    "minecraft:end_rod": (230, 225, 210),
    "minecraft:iron_block": (216, 216, 216),
    "minecraft:gold_block": (246, 208, 61),
    "minecraft:copper_block": (196, 120, 84),
    "minecraft:exposed_copper": (160, 128, 100),
    "minecraft:oxidized_copper": (86, 160, 128),
    "minecraft:cut_copper": (190, 116, 80),
    "minecraft:diamond_block": (100, 220, 210),
    "minecraft:emerald_block": (60, 200, 100),
    "minecraft:netherite_block": (60, 55, 58),
    "minecraft:lapis_block": (40, 70, 170),
    "minecraft:redstone_block": (170, 25, 15),
    "minecraft:quartz_block": (235, 230, 222),
    "minecraft:smooth_quartz": (238, 232, 222),
    "minecraft:quartz_bricks": (232, 226, 216),
    "minecraft:quartz_pillar": (230, 224, 214),
    "minecraft:white_concrete": (207, 213, 214),
    "minecraft:light_gray_concrete": (125, 125, 115),
    "minecraft:gray_concrete": (54, 57, 61),
    "minecraft:black_concrete": (8, 10, 15),
    "minecraft:cyan_concrete": (21, 119, 136),
    "minecraft:blue_concrete": (44, 46, 143),
    "minecraft:brown_concrete": (96, 59, 31),
    "minecraft:green_concrete": (73, 91, 36),
    "minecraft:lime_concrete": (94, 169, 24),
    "minecraft:yellow_concrete": (241, 175, 21),
    "minecraft:orange_concrete": (224, 97, 0),
    "minecraft:red_concrete": (142, 33, 33),
    "minecraft:purple_concrete": (100, 32, 156),
    "minecraft:magenta_concrete": (169, 48, 159),
    "minecraft:pink_concrete": (214, 101, 143),
    "minecraft:white_wool": (233, 236, 236),
    "minecraft:red_wool": (160, 39, 34),
    "minecraft:blue_wool": (53, 57, 157),
    "minecraft:bookshelf_top": (150, 120, 74),
    "minecraft:nether_portal": (130, 40, 190),
    "minecraft:obsidian": (30, 24, 44),
    "minecraft:crying_obsidian": (60, 26, 90),
    "minecraft:netherrack": (110, 54, 51),
    "minecraft:blackstone": (42, 36, 40),
    "minecraft:polished_blackstone": (53, 47, 53),
    "minecraft:soul_sand": (81, 62, 50),
    "minecraft:soul_soil": (76, 58, 46),
    "minecraft:nether_bricks": (44, 22, 26),
    "minecraft:red_nether':": (80, 20, 20),
    "minecraft:basalt": (80, 80, 86),
    "minecraft:hay_block": (180, 155, 45),
    "minecraft:honey_block": (230, 160, 40),
    "minecraft:slime_block": (120, 190, 100),
    "minecraft:melon": (110, 155, 45),
    "minecraft:pumpkin": (200, 130, 40),
    "minecraft:carved_pumpkin": (200, 130, 40),
    "minecraft:cactus": (60, 120, 50),
    "minecraft:bamboo": (140, 180, 70),
    "minecraft:sugar_cane": (150, 190, 100),
    "minecraft:kelp": (70, 140, 60),
    "minecraft:kelp_plant": (70, 140, 60),
    "minecraft:wheat": (190, 175, 90),
    "minecraft:carrots": (60, 140, 40),
    "minecraft:potatoes": (70, 150, 50),
    "minecraft:beetroots": (90, 140, 50),
    "minecraft:oak_fence": (140, 108, 62),
    "minecraft:oak_stairs": (162, 130, 78),
    "minecraft:stone_brick_stairs": (122, 122, 122),
    "minecraft:deepslate_tile_stairs": (55, 55, 58),
    "minecraft:polished_deepslate_stairs": (72, 72, 75),
    "minecraft:quartz_stairs": (235, 230, 222),
    "minecraft:oak_slab": (162, 130, 78),
    "minecraft:stone_brick_slab": (122, 122, 122),
    "minecraft:smooth_stone_slab": (158, 158, 158),
    "minecraft:polished_deepslate_slab": (72, 72, 75),
    "minecraft:deepslate_tile_slab": (55, 55, 58),
    "minecraft:oak_sign": (150, 120, 70),
    "minecraft:oak_wall_sign": (150, 120, 70),
    "minecraft:oak_door": (150, 115, 65),
    "minecraft:iron_door": (190, 190, 190),
    "minecraft:iron_bars": (170, 170, 175),
    "minecraft:ladder": (140, 108, 62),
    "minecraft:oak_trapdoor": (140, 105, 60),
    "minecraft:crimson_fence_gate": (110, 40, 60),
    "minecraft:observer": (110, 100, 90),
    "minecraft:piston": (150, 140, 120),
    "minecraft:sticky_piston": (140, 160, 90),
    "minecraft:dispenser": (100, 100, 105),
    "minecraft:dropper": (100, 100, 105),
    "minecraft:repeater": (170, 160, 150),
    "minecraft:comparator": (170, 160, 150),
    "minecraft:redstone_wire": (170, 20, 20),
    "minecraft:lever": (140, 120, 90),
    "minecraft:stone_button": (120, 120, 120),
    "minecraft:rail": (150, 140, 120),
    "minecraft:powered_rail": (190, 160, 90),
    "minecraft:detector_rail": (170, 150, 110),
    "minecraft:red_bed": (170, 40, 40),
    "minecraft:white_bed": (200, 200, 200),
    "minecraft:blue_bed": (60, 70, 170),
    "minecraft:beehive": (190, 160, 90),
    "minecraft:bee_nest": (180, 150, 90),
    "minecraft:flower_pot": (150, 110, 80),
    "minecraft:azalea_leaves": (95, 140, 60),
    "minecraft:oak_leaves": (70, 130, 45),
    "minecraft:oak_sapling": (80, 140, 50),
    "minecraft:sweet_berry_bush": (70, 120, 50),
    "minecraft:cobweb": (220, 220, 220),
    "minecraft:moss_block": (90, 130, 55),
    "minecraft:flowering_azalea": (150, 130, 110),
    "minecraft:nether_wart": (130, 40, 40),
    "minecraft:soul_campfire": (110, 160, 150),
    "minecraft:campfire": (160, 110, 60),
    "minecraft:bell": (220, 180, 70),
    "minecraft:end_stone": (220, 215, 160),
    "minecraft:purpur_block": (170, 130, 170),
    "minecraft:amethyst_block": (140, 110, 190),
    "minecraft:calcite": (220, 220, 218),
    "minecraft:dripstone_block": (134, 107, 92),
    "minecraft:pointed_dripstone": (134, 107, 92),
    "minecraft:scaffolding": (200, 180, 120),
    "minecraft:composter": (120, 90, 60),
    "minecraft:cauldron_water": (70, 90, 140),
    "minecraft:target": (200, 170, 150),
    "minecraft:deepslate_brick_wall": (55, 55, 58),
    "minecraft:deepslate_brick_stairs": (70, 70, 73),
    "minecraft:deepslate_tile_wall": (55, 55, 58),
    "minecraft:dark_oak_fence": (66, 43, 20),
    "minecraft:oak_fence_gate": (140, 108, 62),
    "minecraft:stone_brick_wall": (122, 122, 122),
    "minecraft:polished_andesite_slab": (132, 135, 134),
    "minecraft:redstone_block": (170, 25, 15),
    "minecraft:prismarine": (100, 160, 145),
    "minecraft:oxidized_cut_copper": (82, 162, 132),
    "minecraft:oxidized_cut_copper_stairs": (78, 155, 126),
    "minecraft:weathered_cut_copper": (108, 152, 116),
    "minecraft:copper_block": (192, 107, 79),
    "minecraft:cobbled_deepslate": (77, 77, 80),
    "minecraft:deepslate_tiles": (55, 55, 58),
    "minecraft:chiseled_deepslate": (60, 60, 63),
    "minecraft:smooth_quartz_slab": (238, 232, 222),
    "minecraft:polished_blackstone": (53, 47, 53),
    "minecraft:white_concrete_powder": (225, 228, 228),
    "minecraft:grass_block_top": (95, 159, 53),
    "minecraft:glass_pane": (190, 220, 235),
    "minecraft:campfire": (160, 110, 60),
    "minecraft:end_stone_bricks": (219, 214, 160),
    "minecraft:mossy_cobblestone": (110, 118, 100),
}

TRANSPARENT = {"minecraft:glass", "minecraft:tinted_glass", "minecraft:iron_bars", "minecraft:oak_fence", "minecraft:oak_trapdoor", "minecraft:ladder", "minecraft:nether_portal", "minecraft:bubble_column", "minecraft:water", "minecraft:oak_sign", "minecraft:oak_wall_sign", "minecraft:lantern", "minecraft:end_rod", "minecraft:rail", "minecraft:powered_rail", "minecraft:detector_rail", "minecraft:oak_sapling", "minecraft:oak_door", "minecraft:wheat", "minecraft:carrots", "minecraft:potatoes", "minecraft:beetroots", "minecraft:kelp", "minecraft:kelp_plant", "minecraft:sugar_cane", "minecraft:bamboo", "minecraft:crimson_fence_gate", "minecraft:redstone_wire", "minecraft:repeater", "minecraft:comparator", "minecraft:lever", "minecraft:stone_button", "minecraft:sweet_berry_bush", "minecraft:torch", "minecraft:flower_pot", "minecraft:pointed_dripstone"}


def colour_for(name: str):
    key = name if name.startswith("minecraft:") else "minecraft:" + name
    if key in COLOURS:
        return COLOURS[key]
    # derive a stable colour from the name
    h = abs(hash(key.replace("minecraft:", "")))
    hue = (h % 360) / 360.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.35, 0.6)
    return (int(r * 255), int(g * 255), int(b * 255))


# blocks that should not occlude what is behind them (drawn, but see-through)
NON_OCCLUDING = {"minecraft:glass", "minecraft:tinted_glass", "minecraft:iron_bars", "minecraft:oak_fence",
                 "minecraft:ladder", "minecraft:nether_portal", "minecraft:water", "minecraft:bubble_column",
                 "minecraft:oak_trapdoor", "minecraft:crimson_fence_gate", "minecraft:rail", "minecraft:powered_rail",
                 "minecraft:detector_rail", "minecraft:redstone_wire", "minecraft:repeater", "minecraft:comparator",
                 "minecraft:lever", "minecraft:stone_button", "minecraft:lantern", "minecraft:end_rod",
                 "minecraft:torch", "minecraft:oak_sapling", "minecraft:wheat", "minecraft:carrots",
                 "minecraft:potatoes", "minecraft:beetroots", "minecraft:kelp", "minecraft:kelp_plant",
                 "minecraft:sugar_cane", "minecraft:bamboo", "minecraft:sweet_berry_bush", "minecraft:flower_pot",
                 "minecraft:oak_sign", "minecraft:oak_wall_sign", "minecraft:oak_door", "minecraft:iron_door",
                 "minecraft:pointed_dripstone", "minecraft:cobweb", "minecraft:scaffolding"}


def _shade(rgb, f):
    return tuple(max(0, min(255, int(c * f))) for c in rgb)


def render_iso(
    grid: Grid,
    path: str,
    scale: float = 1.0,
    y_min: int | None = None,
    y_max: int | None = None,
    x_range=None,
    z_range=None,
    title: str | None = None,
    bg=(250, 250, 252),
):
    w, h_, l = grid.w, grid.h, grid.l
    x0, x1 = x_range or (0, w - 1)
    z0, z1 = z_range or (0, l - 1)
    y0 = 0 if y_min is None else y_min
    y1 = h_ - 1 if y_max is None else y_max

    sub = grid.arr[y0 : y1 + 1, x0 : x1 + 1, z0 : z1 + 1]
    occ = sub != 0
    if not occ.any():
        raise ValueError("nothing to render")
    # solid = not transparent for occlusion purposes
    pal = grid.palette
    solid = np.ones(len(pal), dtype=bool)
    solid[0] = False
    for i, st in enumerate(pal):
        if base_name(st) in NON_OCCLUDING:
            solid[i] = False
    solid_arr = solid[sub]

    # visible if +x, +y or +z neighbour is not solid (or out of bounds -> treat as air)
    vis = np.zeros_like(solid_arr)
    sx = np.zeros_like(solid_arr)
    sx[:, :-1, :] = solid_arr[:, 1:, :]
    sy = np.zeros_like(solid_arr)
    sy[:-1, :, :] = solid_arr[1:, :, :]
    sz = np.zeros_like(solid_arr)
    sz[:, :, :-1] = solid_arr[:, :, 1:]
    visible = solid_arr & ~(sx & sy & sz)
    ys, xs, zs = np.nonzero(visible)
    ids = sub[ys, xs, zs]
    names = [base_name(pal[i]) for i in ids]
    cols = np.array([colour_for(n) for n in names], dtype=np.uint16)

    # 2:1 isometric
    tw = 8.0 * scale
    th = tw / 2.0
    ch = tw / 2.0
    gx = xs + x0
    gy = ys + y0
    gz = zs + z0
    px = (gx - gz) * (tw / 2)
    py = (gx + gz) * (th / 2) - gy * ch
    px = px - px.min() + tw
    py = py - py.min() + ch * 1.5
    W = int(px.max() + tw * 1.5)
    H = int(py.max() + ch * 2.5)
    img = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(img)

    order = np.argsort(gx + gy * 1.0 + gz, kind="stable")
    px, py, cols = px[order], py[order], cols[order]
    for i in range(len(px)):
        cx, cy = float(px[i]), float(py[i])
        r, g, b = (int(v) for v in cols[i])
        top = _shade((r, g, b), 1.06)
        right = _shade((r, g, b), 0.84)
        left = _shade((r, g, b), 0.68)
        hw, hh = tw / 2, th / 2
        # top face
        draw.polygon(
            [(cx, cy - ch), (cx + hw, cy - ch + hh), (cx, cy - ch + th), (cx - hw, cy - ch + hh)],
            fill=top,
        )
        # right (+x) face
        draw.polygon(
            [(cx + hw, cy - ch + hh), (cx + hw, cy + hh), (cx, cy + th), (cx, cy - ch + th)],
            fill=right,
        )
        # left (+z) face
        draw.polygon(
            [(cx - hw, cy - ch + hh), (cx, cy - ch + th), (cx, cy + th), (cx - hw, cy + hh)],
            fill=left,
        )

    if title:
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        except Exception:
            font = ImageFont.load_default()
        draw.rectangle([0, 0, W, 48], fill=(255, 255, 255))
        draw.text((16, 10), title, fill=(30, 30, 40), font=font)
    img.save(path)
    return {"path": path, "size": (W, H), "blocks_drawn": int(len(px))}


def render_plan(grid: Grid, path, y: int, title=None, cell=3, x_range=None, z_range=None):
    """Top-down cut plan: topmost block at or below `y` for every column."""
    w, l = grid.w, grid.l
    x0, x1 = x_range or (0, w - 1)
    z0, z1 = z_range or (0, l - 1)
    sub = grid.arr[: y + 1, x0 : x1 + 1, z0 : z1 + 1]
    occ = sub != 0
    idx = np.where(occ.any(axis=0), occ.shape[0] - 1 - np.argmax(occ[::-1], axis=0), -1)
    pal = grid.palette
    W = (x1 - x0 + 1) * cell
    H = (z1 - z0 + 1) * cell
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    colcache = {}
    for zz in range(z1 - z0 + 1):
        for xx in range(x1 - x0 + 1):
            iy = idx[zz, xx]
            if iy < 0:
                continue
            st = pal[sub[iy, xx, zz]]
            bn = base_name(st)
            if bn not in colcache:
                colcache[bn] = colour_for(bn)
            c = colcache[bn]
            draw.rectangle(
                [xx * cell, zz * cell, xx * cell + cell - 1, zz * cell + cell - 1], fill=c
            )
    if title:
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
        except Exception:
            font = ImageFont.load_default()
        draw.rectangle([0, 0, W, 26], fill=(255, 255, 255))
        draw.text((6, 3), title, fill=(20, 20, 30), font=font)
    img.save(path)
    return {"path": path, "size": (W, H)}
