"""Deterministic, dependency-free pixel-art PNG assets authored for Core Wars."""
from pathlib import Path
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]
ASSET = ROOT / "Resource-Pack/assets/corewars/textures/item"
ASSET.mkdir(parents=True, exist_ok=True)

def png(path, width, height, pixels):
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xffffffff)
    raw = b"".join(b"\0" + b"".join(bytes(pixels[y * width + x]) for x in range(width)) for y in range(height))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">2I5B", width, height, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))

def canvas(w, h, color=(0, 0, 0, 0)):
    return [color] * (w * h)
def put(px, w, h, x, y, color):
    if 0 <= x < w and 0 <= y < h:
        px[y * w + x] = color

# Cyan-edged iron blade on a dark grip, authored at vanilla's native 16x16 resolution.
p = canvas(16, 16)
blade = [(12,1),(13,1),(11,2),(12,2),(13,2),(10,3),(11,3),(12,3),(9,4),(10,4),(11,4),(8,5),(9,5),(10,5),(7,6),(8,6),(9,6),(6,7),(7,7),(8,7),(5,8),(6,8),(7,8),(4,9),(5,9),(6,9)]
for x, y in blade:
    put(p,16,16,x,y,(75,240,236,255) if (x+y)%3==0 else (190,250,255,255))
for x,y in [(13,1),(12,2),(11,3),(10,4),(9,5),(8,6),(7,7),(6,8),(5,9)]: put(p,16,16,x,y,(28,120,160,255))
for x,y,c in [(4,8,(255,201,73,255)),(5,10,(255,201,73,255)),(6,10,(255,201,73,255)),(4,11,(100,63,50,255)),(3,12,(120,80,55,255)),(2,13,(82,50,42,255)),(1,14,(255,201,73,255))]: put(p,16,16,x,y,c)
png(ASSET / "ironblade.png",16,16,p)

# Handheld 3D model materials: icy steel blade, gilt crossguard, and wrapped grip.
blade_tex = canvas(16,16)
for y in range(16):
    for x in range(16):
        edge = x in (0,15)
        shade = (25,126,156,255) if edge else ((218,250,255,255) if x < 4 else (106,208,224,255) if x < 8 else (45,143,177,255) if x < 12 else (18,87,125,255))
        if (x+y) % 7 == 0 and not edge:
            shade = (242,255,255,255)
        put(blade_tex,16,16,x,y,shade)
png(ASSET / "ironblade_steel.png",16,16,blade_tex)

guard_tex = canvas(16,16)
for y in range(16):
    for x in range(16):
        shade = (112,67,22,255) if x in (0,15) or y in (0,15) else ((255,226,115,255) if (x+y)%4 else (210,151,49,255))
        put(guard_tex,16,16,x,y,shade)
png(ASSET / "ironblade_guard.png",16,16,guard_tex)

grip_tex = canvas(16,16)
for y in range(16):
    for x in range(16):
        shade = (86,47,38,255) if (x+y)%4 else (151,94,58,255)
        if (x-y)%6 == 0:
            shade = (234,180,75,255)
        put(grip_tex,16,16,x,y,shade)
png(ASSET / "ironblade_grip.png",16,16,grip_tex)

p = canvas(16,16)
for y in range(2,14):
    for x in range(2,14):
        if (x-7.5)**2+(y-7.5)**2 <= 32:
            put(p,16,16,x,y,(42,17,78,255) if x in (2,13) or y in (2,13) else (30,230,255,255))
for x,y in [(8,3),(7,4),(9,4),(6,5),(10,5),(6,6),(10,6),(7,7),(9,7),(8,8),(8,9),(7,10),(9,10),(8,11)]: put(p,16,16,x,y,(161,89,255,255))
put(p,16,16,8,7,(255,255,255,255))
png(ASSET / "core_icon.png",16,16,p)

p = canvas(64,64,(13,19,38,255))
for i in range(5,59):
    put(p,64,64,i,5,(34,211,238,255)); put(p,64,64,i,58,(34,211,238,255))
    put(p,64,64,5,i,(34,211,238,255)); put(p,64,64,58,i,(34,211,238,255))
for y in range(10,55):
    half = int((y-10)*0.35)+1
    for x in range(31-half,32+half):
        if 15 <= y <= 49: put(p,64,64,x,y,(118,64,220,255))
for y in range(26,37):
    for x in range(26,37):
        if (x-31)**2+(y-31)**2 <= 25: put(p,64,64,x,y,(230,255,255,255))
png(ROOT / "Resource-Pack/pack.png",64,64,p)
