"""Minimal, dependency-free NBT (Named Binary Tag) writer and reader.

Only the subset needed by Minecraft schematic files is implemented, but the
implementation is complete for all 13 vanilla tag types.

Python value -> tag mapping used by this module:
    Byte(v)          -> TAG_Byte        (plain bools too)
    Short(v)         -> TAG_Short
    int              -> TAG_Int
    Long(v)          -> TAG_Long
    Float(v)         -> TAG_Float
    float            -> TAG_Double
    str              -> TAG_String
    dict             -> TAG_Compound
    list             -> TAG_List        (type inferred from first element)
    EmptyList(tag)   -> TAG_List        (for empty, typed lists)
    ByteArray(b)     -> TAG_Byte_Array
    IntArray([..])   -> TAG_Int_Array
    LongArray([..])  -> TAG_Long_Array
"""

from __future__ import annotations

import gzip
import struct

TAG_END = 0
TAG_BYTE = 1
TAG_SHORT = 2
TAG_INT = 3
TAG_LONG = 4
TAG_FLOAT = 5
TAG_DOUBLE = 6
TAG_BYTE_ARRAY = 7
TAG_STRING = 8
TAG_LIST = 9
TAG_COMPOUND = 10
TAG_INT_ARRAY = 11
TAG_LONG_ARRAY = 12


class _Tag:
    tag_id = 0

    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"{type(self).__name__}({self.value!r})"


class Byte(_Tag):
    tag_id = TAG_BYTE

    def __init__(self, value):
        super().__init__(int(bool(value)) if isinstance(value, bool) else int(value))


class Int(_Tag):
    tag_id = TAG_INT


class Short(_Tag):
    tag_id = TAG_SHORT


class Long(_Tag):
    tag_id = TAG_LONG


class Float(_Tag):
    tag_id = TAG_FLOAT


class ByteArray(_Tag):
    tag_id = TAG_BYTE_ARRAY

    def __init__(self, value):
        super().__init__(bytes(value))


class IntArray(_Tag):
    tag_id = TAG_INT_ARRAY


class LongArray(_Tag):
    tag_id = TAG_LONG_ARRAY


class EmptyList(_Tag):
    """A tagged empty list (Minecraft needs the element type)."""

    tag_id = TAG_LIST

    def __init__(self, element_tag=TAG_COMPOUND):
        super().__init__(None)
        self.element_tag = element_tag


# --------------------------------------------------------------------------
# Encoding
# --------------------------------------------------------------------------


def _encode_string(s: str) -> bytes:
    raw = s.encode("utf-8")  # modified UTF-8 differs only for NUL / astral chars
    return struct.pack(">H", len(raw)) + raw


def _payload(value) -> tuple[int, bytes]:
    """Return (tag_id, payload_bytes) for a python/nbt value."""
    if isinstance(value, _Tag):
        t = type(value)
        v = value.value
        if t is Byte:
            return TAG_BYTE, struct.pack(">b", v if v < 128 else v - 256)
        if t is Int:
            return TAG_INT, struct.pack(">i", v)
        if t is Short:
            return TAG_SHORT, struct.pack(">h", v)
        if t is Long:
            return TAG_LONG, struct.pack(">q", v)
        if t is Float:
            return TAG_FLOAT, struct.pack(">f", v)
        if t is ByteArray:
            return TAG_BYTE_ARRAY, struct.pack(">i", len(v)) + v
        if t is IntArray:
            return TAG_INT_ARRAY, struct.pack(">i", len(v)) + struct.pack(f">{len(v)}i", *v)
        if t is LongArray:
            return TAG_LONG_ARRAY, struct.pack(">i", len(v)) + struct.pack(f">{len(v)}q", *v)
        if t is EmptyList:
            return TAG_LIST, struct.pack(">BI", value.element_tag, 0)
        raise TypeError(f"unsupported tag {t}")
    if isinstance(value, bool):
        return TAG_BYTE, struct.pack(">b", int(value))
    if isinstance(value, int):
        return TAG_INT, struct.pack(">i", value)
    if isinstance(value, float):
        return TAG_DOUBLE, struct.pack(">d", value)
    if isinstance(value, str):
        return TAG_STRING, _encode_string(value)
    if isinstance(value, dict):
        out = bytearray()
        for k, v in value.items():
            tid, payload = _payload(v)
            out.append(tid)
            out += _encode_string(k)
            out += payload
        out.append(TAG_END)
        return TAG_COMPOUND, bytes(out)
    if isinstance(value, (list, tuple)):
        if not value:
            return TAG_LIST, struct.pack(">BI", TAG_COMPOUND, 0)
        first_id, _ = _payload(value[0])
        out = bytearray(struct.pack(">BI", first_id, len(value)))
        for item in value:
            tid, payload = _payload(item)
            if tid != first_id:
                raise TypeError("NBT lists must be homogeneous")
            out += payload
        return TAG_LIST, bytes(out)
    raise TypeError(f"cannot encode {value!r}")


def write(root_name: str, root: dict) -> bytes:
    """Serialise a root compound to raw (uncompressed) NBT bytes."""
    tid, payload = _payload(root)
    assert tid == TAG_COMPOUND
    return bytes([TAG_COMPOUND]) + _encode_string(root_name) + payload


def dumps(root_name: str, root: dict) -> bytes:
    return write(root_name, root)


def dump_gzip(path, root_name: str, root: dict) -> int:
    data = write(root_name, root)
    with open(path, "wb") as fh:
        with gzip.GzipFile(fileobj=fh, mode="wb", compresslevel=9, mtime=0) as gz:
            gz.write(data)
    return len(data)


# --------------------------------------------------------------------------
# Decoding
# --------------------------------------------------------------------------


class _Reader:
    def __init__(self, data: bytes):
        self.data = data
        self.pos = 0

    def take(self, n: int) -> bytes:
        chunk = self.data[self.pos : self.pos + n]
        if len(chunk) != n:
            raise ValueError("unexpected end of NBT data")
        self.pos += n
        return chunk

    def unpack(self, fmt: str):
        size = struct.calcsize(fmt)
        return struct.unpack(fmt, self.take(size))[0]

    def string(self) -> str:
        n = self.unpack(">H")
        return self.take(n).decode("utf-8")

    def payload(self, tag_id: int):
        if tag_id == TAG_BYTE:
            return self.unpack(">b")
        if tag_id == TAG_SHORT:
            return self.unpack(">h")
        if tag_id == TAG_INT:
            return self.unpack(">i")
        if tag_id == TAG_LONG:
            return self.unpack(">q")
        if tag_id == TAG_FLOAT:
            return self.unpack(">f")
        if tag_id == TAG_DOUBLE:
            return self.unpack(">d")
        if tag_id == TAG_BYTE_ARRAY:
            n = self.unpack(">i")
            return self.take(n)
        if tag_id == TAG_STRING:
            return self.string()
        if tag_id == TAG_LIST:
            elem = self.unpack(">B")
            n = self.unpack(">i")
            return [self.payload(elem) for _ in range(n)]
        if tag_id == TAG_COMPOUND:
            out = {}
            while True:
                tid = self.unpack(">B")
                if tid == TAG_END:
                    return out
                key = self.string()
                out[key] = self.payload(tid)
        if tag_id == TAG_INT_ARRAY:
            n = self.unpack(">i")
            return list(struct.unpack(f">{n}i", self.take(4 * n)))
        if tag_id == TAG_LONG_ARRAY:
            n = self.unpack(">i")
            return list(struct.unpack(f">{n}q", self.take(8 * n)))
        raise ValueError(f"unknown tag id {tag_id}")


def loads(data: bytes) -> tuple[str, dict]:
    r = _Reader(data)
    tid = r.unpack(">B")
    if tid != TAG_COMPOUND:
        raise ValueError("root tag must be a compound")
    name = r.string()
    return name, r.payload(TAG_COMPOUND)


def load_gzip(path) -> tuple[str, dict]:
    with open(path, "rb") as fh:
        raw = gzip.decompress(fh.read())
    return loads(raw)
