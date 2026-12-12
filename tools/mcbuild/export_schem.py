"""Sponge Schematic (version 2) writer / reader for Sponge `.schem` files.

Implements https://github.com/SpongePowered/Schematic-Specification/
blob/master/versions/schematic-2.md

File layout: gzip-compressed NBT, root compound with
    Version (int), DataVersion (int), Width/Height/Length (short),
    Offset (int[3]), PaletteMax (int), Palette (compound),
    BlockData (byte-array of LEB128 varints), BlockEntities (list),
    Entities (list), Metadata (compound)

BlockData index order is  x + z * Width + y * Width * Length  (y-slice major).
"""

from __future__ import annotations

import numpy as np

from . import nbt
from .grid import Grid

DATA_VERSION_1_21_4 = 4189

# --------------------------------------------------------------------------
# varint helpers (LEB128, as used by WorldEdit/Sponge)
# --------------------------------------------------------------------------


def encode_varints(values: np.ndarray) -> bytes:
    v = np.asarray(values).astype(np.uint32).reshape(-1)
    if v.size == 0:
        return b""
    if int(v.max()) < 0x80:
        return v.astype(np.uint8).tobytes()
    lengths = np.where(
        v < 0x80, 1, np.where(v < 0x4000, 2, np.where(v < 0x200000, 3, np.where(v < 0x10000000, 4, 5)))
    ).astype(np.int64)
    starts = np.cumsum(lengths) - lengths
    total = int(starts[-1] + lengths[-1])
    buf = np.zeros(total, dtype=np.uint8)
    for L in (1, 2, 3, 4, 5):
        sel = np.nonzero(lengths == L)[0]
        if sel.size == 0:
            continue
        vv = v[sel]
        s = starts[sel]
        for b in range(L):
            byte = ((vv >> (7 * b)) & 0x7F).astype(np.uint8)
            if b < L - 1:
                byte = byte | 0x80
            buf[s + b] = byte
    return buf.tobytes()


def decode_varints(data: bytes, expected: int | None = None) -> np.ndarray:
    buf = np.frombuffer(data, dtype=np.uint8)
    if buf.size == 0:
        return np.zeros(0, dtype=np.uint32)
    cont = (buf & 0x80) != 0
    starts = np.nonzero(np.concatenate(([True], ~cont[:-1])))[0]
    ends = np.concatenate((starts[1:], [buf.size]))
    lengths = ends - starts
    out = np.zeros(starts.size, dtype=np.uint32)
    for L in (1, 2, 3, 4, 5):
        sel = np.nonzero(lengths == L)[0]
        if sel.size == 0:
            continue
        s = starts[sel]
        val = np.zeros(sel.size, dtype=np.uint32)
        for b in range(L):
            val |= (buf[s + b].astype(np.uint32) & 0x7F) << (7 * b)
        out[sel] = val
    if expected is not None and out.size != expected:
        raise ValueError(f"BlockData length {out.size} != expected {expected}")
    return out


# --------------------------------------------------------------------------
# writer
# --------------------------------------------------------------------------


def _block_entity_tag(pos, data: dict) -> dict:
    tag = {"Pos": nbt.IntArray(list(pos)), "Id": data["__id"]}
    for key, val in data.items():
        if key == "__id":
            continue
        tag[key] = val
    return tag


def build_tree(grid: Grid, name: str, author: str, offset=(0, 0, 0), data_version=DATA_VERSION_1_21_4, date_ms=None):
    import time

    order = np.arange(grid.w * grid.h * grid.l, dtype=np.int64).reshape(grid.h, grid.w, grid.l)
    # x + z*W + y*W*L  ->  this is exactly a C-order flattening of (y, z, x)
    flat = np.transpose(grid.arr, (0, 2, 1)).reshape(-1)
    assert flat.size == grid.w * grid.h * grid.l
    del order
    palette = {st: i for i, st in enumerate(grid.palette)}
    tree = {
        "Version": nbt.Int(2),
        "DataVersion": nbt.Int(data_version),
        "Width": nbt.Short(grid.w),
        "Height": nbt.Short(grid.h),
        "Length": nbt.Short(grid.l),
        "Offset": nbt.IntArray(list(offset)),
        "PaletteMax": nbt.Int(len(palette)),
        "Palette": dict(palette),
        "BlockData": nbt.ByteArray(encode_varints(flat)),
        "BlockEntities": [_block_entity_tag(pos, d) for pos, d in sorted(grid.block_entities.items())],
        "Entities": [dict(e) for e in grid.entities],
        "Metadata": {
            "Name": name,
            "Author": author,
            "Date": nbt.Long(int(date_ms if date_ms is not None else time.time() * 1000)),
            "RequiredMods": [],
        },
    }
    return tree


def write_schem(path, grid: Grid, name: str, author: str, **kwargs) -> dict:
    tree = build_tree(grid, name, author, **kwargs)
    raw = nbt.dump_gzip(path, "", tree)
    return {"bytes_raw": raw, "path": str(path), "palette": len(grid.palette), "non_air": grid.non_air()}


# --------------------------------------------------------------------------
# reader (used by our own integrity checker)
# --------------------------------------------------------------------------


def read_schem(path) -> dict:
    name, root = nbt.load_gzip(path)
    w, h, l = int(root["Width"]), int(root["Height"]), int(root["Length"])
    pal = {int(v): k for k, v in root["Palette"].items()}
    ids = decode_varints(bytes(root["BlockData"]), expected=w * h * l)
    arr = ids.reshape(h, l, w)  # undo (y, z, x)
    arr = np.transpose(arr, (0, 2, 1)).copy()  # -> (y, x, z)
    return {
        "version": int(root["Version"]),
        "data_version": int(root["DataVersion"]),
        "width": w,
        "height": h,
        "length": l,
        "offset": list(root.get("Offset", [0, 0, 0])),
        "palette": pal,
        "arr": arr,
        "block_entities": root.get("BlockEntities", []),
        "entities": root.get("Entities", []),
        "metadata": root.get("Metadata", {}),
        "root_keys": sorted(root.keys()),
    }
