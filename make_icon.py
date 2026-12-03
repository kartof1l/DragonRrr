import os, struct, zlib, math
BASE = os.path.dirname(os.path.abspath(__file__))

def render(n):
    px = bytearray(n * n * 4)
    R = n * 0.22
    for y in range(n):
        for x in range(n):
            u = (x + 0.5) / n; v = (y + 0.5) / n
            # rounded square background
            cx = min(max(u * n, R), n - R); cy = min(max(v * n, R), n - R)
            inside = (u * n - cx) ** 2 + (v * n - cy) ** 2 <= R * R
            if not inside: continue
            r, g, b, a = 10, 20, 42, 255
            # outer flame (amber -> ember)
            fx = (u - 0.50) / 0.30; fy = (v - 0.62) / 0.34
            if fx * fx + fy * fy <= 1.0:
                t = max(0.0, min(1.0, (v - 0.28) / 0.62))
                r = int(255); g = int(90 + 90 * t); b = int(30 + 20 * t)
            # flame tip
            if v < 0.42 and abs(u - 0.5) < (0.42 - v) * 0.62:
                r, g, b = 255, 138, 31
            # inner core (gold)
            gx = (u - 0.50) / 0.155; gy = (v - 0.70) / 0.195
            if gx * gx + gy * gy <= 1.0:
                r, g, b = 255, 214, 70
            # hot white heart
            hx = (u - 0.50) / 0.075; hy = (v - 0.755) / 0.095
            if hx * hx + hy * hy <= 1.0:
                r, g, b = 255, 246, 226
            # cyan spark
            sx = (u - 0.755) / 0.062; sy = (v - 0.315) / 0.062
            if sx * sx + sy * sy <= 1.0:
                r, g, b = 63, 224, 255
            i = (y * n + x) * 4
            px[i] = r; px[i+1] = g; px[i+2] = b; px[i+3] = a
    return px

def png(n, px):
    raw = bytearray()
    for y in range(n):
        raw.append(0); raw += px[y*n*4:(y+1)*n*4]
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))

sizes = [16, 24, 32, 48, 64, 128, 256]
imgs = [(s, png(s, render(s))) for s in sizes]
out = struct.pack("<HHH", 0, 1, len(imgs))
off = 6 + 16 * len(imgs)
body = b""
for s, data in imgs:
    out += struct.pack("<BBBBHHII", 0 if s >= 256 else s, 0 if s >= 256 else s,
                       0, 0, 1, 32, len(data), off)
    body += data; off += len(data)
p = os.path.join(BASE, "icon.ico")
with open(p, "wb") as f: f.write(out + body)
print("[OK] icon.ico (%d bytes, %d sizes)" % (os.path.getsize(p), len(imgs)))