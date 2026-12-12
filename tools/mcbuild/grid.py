"""A dense 3-D block grid with a Sponge-style block-state palette.

Coordinate convention (same as Minecraft / Sponge schematic v2):
    x -> east, y -> up, z -> south
    storage order is arr[y, x, z], exported as  x + z*W + y*W*L
"""

from __future__ import annotations

import numpy as np

from . import nbt as _nbt


def _nbt_byte(v: int):
    return _nbt.Byte(int(v))


AIR = "minecraft:air"


def state(name: str, **props) -> str:
    """Build a canonical block-state string: props sorted alphabetically."""
    if props:
        parts = [f"{k}={v}" for k, v in sorted(props.items())]
        return f"{name}[{','.join(parts)}]"
    return name


def base_name(block_state: str) -> str:
    return block_state.split("[", 1)[0]


class Grid:
    def __init__(self, width: int, height: int, length: int):
        self.w = width
        self.h = height
        self.l = length
        self.arr = np.zeros((height, width, length), dtype=np.uint16)
        self.palette: list[str] = [AIR]
        self._index: dict[str, int] = {AIR: 0}
        self.block_entities: dict[tuple[int, int, int], dict] = {}
        self.entities: list[dict] = []
        self._warned = False
        self._canon_cache: dict[str, str] = {}

    # -- palette ---------------------------------------------------------
    @staticmethod
    def canonical(block_state: str) -> str:
        """Normalise property order (Minecraft expects alphabetical)."""
        if "[" not in block_state:
            return block_state
        name, rest = block_state.split("[", 1)
        props = rest.rstrip("]").split(",")
        return f"{name}[{','.join(sorted(props))}]"

    def state_id(self, block_state: str) -> int:
        if "[" in block_state:
            cached = self._canon_cache.get(block_state)
            if cached is None:
                cached = self.canonical(block_state)
                self._canon_cache[block_state] = cached
            block_state = cached
        idx = self._index.get(block_state)
        if idx is None:
            idx = len(self.palette)
            if idx > 65535:
                raise RuntimeError("palette overflow")
            self.palette.append(block_state)
            self._index[block_state] = idx
        return idx

    # -- basic access ----------------------------------------------------
    def inside(self, x, y, z) -> bool:
        return 0 <= x < self.w and 0 <= y < self.h and 0 <= z < self.l

    def set(self, x, y, z, block_state: str):
        if not self.inside(x, y, z):
            if not self._warned:
                print(f"  !! out-of-bounds write at {(x, y, z)} ({block_state})")
                self._warned = True
            return
        self.arr[y, x, z] = self.state_id(block_state)
        # any overwrite invalidates a block entity that used to live here
        self.block_entities.pop((x, y, z), None)

    def get(self, x, y, z) -> str:
        if not self.inside(x, y, z):
            return AIR
        return self.palette[self.arr[y, x, z]]

    # -- bulk operations (inclusive coordinate ranges) -------------------
    def fill(self, x0, y0, z0, x1, y1, z1, block_state: str):
        x0, x1 = sorted((int(x0), int(x1)))
        y0, y1 = sorted((int(y0), int(y1)))
        z0, z1 = sorted((int(z0), int(z1)))
        x0, y0, z0 = max(x0, 0), max(y0, 0), max(z0, 0)
        x1, y1, z1 = min(x1, self.w - 1), min(y1, self.h - 1), min(z1, self.l - 1)
        if x0 > x1 or y0 > y1 or z0 > z1:
            return
        self.arr[y0 : y1 + 1, x0 : x1 + 1, z0 : z1 + 1] = self.state_id(block_state)
        if self.block_entities:
            for key in [k for k in self.block_entities
                        if x0 <= k[0] <= x1 and y0 <= k[1] <= y1 and z0 <= k[2] <= z1]:
                del self.block_entities[key]

    def shell(self, x0, y0, z0, x1, y1, z1, block_state: str):
        """Hollow rectangular box (walls + floor + ceiling)."""
        self.fill(x0, y0, z0, x1, y1, z1, block_state)
        self.fill(x0 + 1, y0 + 1, z0 + 1, x1 - 1, y1 - 1, z1 - 1, AIR)

    def replace(self, x0, y0, z0, x1, y1, z1, block_state: str, only_if=None):
        """Replace all non-air (or matching) blocks in a region."""
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                for z in range(z0, z1 + 1):
                    cur = self.get(x, y, z)
                    if cur == AIR:
                        continue
                    if only_if is not None and not only_if(cur):
                        continue
                    self.set(x, y, z, block_state)

    # -- helpers ---------------------------------------------------------
    def sign(self, x, y, z, lines, rotation=0, hanging=False, wall_facing=None, glowing=False):
        """Place a sign with text. 4 lines, each <= 15 chars recommended."""
        if isinstance(lines, str):
            lines = [lines]
        lines = list(lines)[:4] + [""] * (4 - min(4, len(lines)))
        if hanging:
            self.set(x, y, z, state("minecraft:oak_hanging_sign", attached=True, rotation=rotation, waterlogged="false"))
        elif wall_facing:
            self.set(x, y, z, state("minecraft:oak_wall_sign", facing=wall_facing, waterlogged="false"))
        else:
            self.set(x, y, z, state("minecraft:oak_sign", rotation=rotation, waterlogged="false"))
        be_id = "minecraft:hanging_sign" if hanging else ("minecraft:sign" if True else "minecraft:sign")
        self.block_entities[(x, y, z)] = {
            "__id": be_id,
            "is_waxed": _nbt_byte(1),
            "front_text": {
                "color": "black",
                "has_glowing_text": _nbt_byte(1 if glowing else 0),
                "messages": ['{"text":"%s"}' % ln.replace('"', "'") for ln in lines],
            },
            "back_text": {
                "color": "black",
                "has_glowing_text": _nbt_byte(0),
                "messages": ['{"text":""}'] * 4,
            },
        }

    def chest(self, x, y, z, facing="north", kind="single", loot=None):
        self.set(x, y, z, state("minecraft:chest", facing=facing, type=kind, waterlogged="false"))

    def barrel(self, x, y, z, facing="up"):
        self.set(x, y, z, state("minecraft:barrel", facing=facing, open="false"))

    def hopper(self, x, y, z, facing="down"):
        self.set(x, y, z, state("minecraft:hopper", enabled="true", facing=facing))

    # -- statistics ------------------------------------------------------
    def counts(self) -> dict[str, int]:
        flat = self.arr.reshape(-1)
        vals, cnts = np.unique(flat, return_counts=True)
        out = {}
        for v, c in zip(vals.tolist(), cnts.tolist()):
            out[self.palette[v]] = c
        return out

    def base_counts(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for st, c in self.counts().items():
            b = base_name(st)
            out[b] = out.get(b, 0) + c
        return out

    def non_air(self) -> int:
        return int(np.count_nonzero(self.arr))

    def trim(self):
        """Crop the grid to the bounding box of non-air blocks."""
        mask = self.arr != 0
        if not mask.any():
            raise RuntimeError("empty grid")
        ys, xs, zs = np.nonzero(mask)
        x0, x1 = int(xs.min()), int(xs.max())
        y0, y1 = int(ys.min()), int(ys.max())
        z0, z1 = int(zs.min()), int(zs.max())
        if (x0, y0, z0) == (0, 0, 0) and (x1, y1, z1) == (self.w - 1, self.h - 1, self.l - 1):
            return (0, 0, 0)
        self.arr = self.arr[y0 : y1 + 1, x0 : x1 + 1, z0 : z1 + 1].copy()
        self.h, self.w, self.l = self.arr.shape
        self.block_entities = {
            (x - x0, y - y0, z - z0): v
            for (x, y, z), v in self.block_entities.items()
            if x0 <= x <= x1 and y0 <= y <= y1 and z0 <= z <= z1
        }
        for ent in self.entities:
            ent["Pos"] = [ent["Pos"][0] - x0, ent["Pos"][1] - y0, ent["Pos"][2] - z0]
        return (x0, y0, z0)
