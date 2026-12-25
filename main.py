import struct, zlib, os, math

W = H = 1024
img = bytearray(W * H * 3)


def px(x, y, c):
    x = int(x); y = int(y)
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        img[i] = c[0]; img[i + 1] = c[1]; img[i + 2] = c[2]


def fill_rect(x0, y0, x1, y1, c):
    for y in range(int(y0), int(y1) + 1):
        for x in range(int(x0), int(x1) + 1):
            px(x, y, c)


def fill_ellipse(cx, cy, rx, ry, c):
    cx = int(cx); cy = int(cy)
    rx2 = rx * rx; ry2 = ry * ry
    for y in range(int(cy - ry), int(cy + ry) + 1):
        dy = y - cy
        for x in range(int(cx - rx), int(cx + rx) + 1):
            dx = x - cx
            if dx * dx / rx2 + dy * dy / ry2 <= 1.0:
                px(x, y, c)


def fill_polygon(pts, c):
    n = len(pts)
    if n < 3:
        return
    miny = int(min(p[1] for p in pts)); maxy = int(max(p[1] for p in pts))
    for y in range(miny, maxy + 1):
        xs = []
        for i in range(n):
            x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            for x in range(int(xs[k]), int(xs[k + 1]) + 1):
                px(x, y, c)


def thick_line(x1, y1, x2, y2, w, c):
    r = w / 2.0
    minx = int(min(x1, x2) - r - 1); maxx = int(max(x1, x2) + r + 1)
    miny = int(min(y1, y2) - r - 1); maxy = int(max(y1, y2) + r + 1)
    dx = x2 - x1; dy = y2 - y1
    L2 = dx * dx + dy * dy
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            if L2 == 0:
                d = ((x - x1) ** 2 + (y - y1) ** 2) ** 0.5
            else:
                t = max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / L2))
                d = ((x - (x1 + t * dx)) ** 2 + (y - (y1 + t * dy)) ** 2) ** 0.5
            if d <= r:
                px(x, y, c)


def ring(cx, cy, r, w, c):
    for y in range(int(cy - r - w), int(cy + r + w) + 1):
        for x in range(int(cx - r - w), int(cx + r + w) + 1):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if r - w / 2 <= d <= r + w / 2:
                px(x, y, c)


def arc_seg(cx, cy, r, w, a0, a1, c):
    steps = max(2, int(r * abs(a1 - a0)))
    for s in range(steps):
        a = a0 + (a1 - a0) * s / steps
        b = a0 + (a1 - a0) * (s + 1) / steps
        thick_line(cx + r * math.cos(a), cy + r * math.sin(a),
                   cx + r * math.cos(b), cy + r * math.sin(b), w, c)


def paw_print(cx, cy, s, c):
    fill_ellipse(cx, cy, 8 * s, 8 * s, c)
    for dx, dy in ((-9 * s, -10 * s), (0, -11 * s), (9 * s, -10 * s)):
        fill_ellipse(cx + dx, cy + dy, 4 * s, 4 * s, c)


# ---- background ----
fill_rect(0, 0, W - 1, 679, (0xee, 0xf3, 0xe4))
fill_rect(0, 680, W - 1, H - 1, (0xa9, 0x74, 0x3f))
fill_rect(0, 680, W - 1, 700, (0xbf, 0x8a, 0x52))

# window
fill_rect(80, 90, 380, 430, (0xcf, 0xe8, 0xf5))
fill_ellipse(150, 160, 40, 40, (0xff, 0xe9, 0x8a))
fill_rect(80, 90, 380, 102, (255, 255, 255))
fill_rect(80, 90, 92, 430, (255, 255, 255))
fill_rect(368, 90, 380, 430, (255, 255, 255))
fill_rect(80, 418, 380, 430, (255, 255, 255))
thick_line(230, 90, 230, 430, 12, (255, 255, 255))
thick_line(80, 260, 380, 260, 12, (255, 255, 255))

# wall clock (replaces hanging plant)
ring(880, 160, 58, 10, (0x6b, 0x44, 0x2c))
fill_ellipse(880, 160, 50, 50, (255, 255, 255))
thick_line(880, 160, 880, 122, 6, (0x5e, 0x62, 0x68))
thick_line(880, 160, 906, 172, 6, (0x5e, 0x62, 0x68))

# shadows
fill_ellipse(700, 990, 170, 40, (0x8a, 0x5c, 0x30))
fill_ellipse(300, 830, 190, 28, (0x8a, 0x5c, 0x30))

# tail
arc_seg(500, 820, 150, 40, math.pi * 0.15, math.pi * 0.75, (0x7a, 0x7f, 0x85))
thick_line(648, 870, 560, 940, 38, (0x7a, 0x7f, 0x85))
for a in (0.2, 0.35, 0.5):
    arc_seg(500, 820, 150, 10, a + 0.12, a + 0.28, (0x5e, 0x62, 0x68))

# cat body
fill_ellipse(700, 750, 200, 235, (0x8d, 0x92, 0x99))
fill_ellipse(700, 830, 110, 140, (0xea, 0xe2, 0xd2))
for dy in (-120, -40, 40, 120):
    arc_seg(700, 760, 185, 16, -0.9, -0.5, (0x6a, 0x6e, 0x74))

# cream chest patch (belly up to chin)
fill_ellipse(700, 660, 82, 96, (0xea, 0xe2, 0xd2))

# head + ears
fill_ellipse(700, 460, 165, 165, (0x8d, 0x92, 0x99))
fill_polygon([(560, 360), (620, 300), (660, 380)], (0x8d, 0x92, 0x99))
fill_polygon([(840, 360), (780, 300), (740, 380)], (0x8d, 0x92, 0x99))
fill_polygon([(585, 350), (618, 318), (640, 372)], (0xe8, 0xa9, 0xa9))
fill_polygon([(815, 350), (782, 318), (760, 372)], (0xe8, 0xa9, 0xa9))

# 3 short vertical tabby stripes on top of head (thin + light, not brows)
for dx in (-40, 0, 40):
    thick_line(700 + dx, 300, 700 + dx, 348, 9, (0x9a, 0x9e, 0xa4))

# eyes
for ex in (638, 762):
    fill_ellipse(ex, 450, 44, 44, (255, 255, 255))
    fill_ellipse(ex, 452, 25, 27, (0x3d, 0x8b, 0x4a))
    fill_ellipse(ex, 452, 12, 16, (0x1a, 0x1a, 0x1a))
    fill_ellipse(ex - 6, 444, 5, 5, (255, 255, 255))

# nose + mouth
fill_polygon([(690, 512), (710, 512), (700, 528)], (0xe8, 0x9a, 0x9a))
thick_line(700, 528, 700, 540, 5, (0x5e, 0x62, 0x68))
arc_seg(690, 540, 14, 4, 0.4, math.pi - 0.4, (0x5e, 0x62, 0x68))
arc_seg(710, 540, 14, 4, 0.4, math.pi - 0.4, (0x5e, 0x62, 0x68))

# whiskers
for dy in (0, 12, -12):
    thick_line(640, 512 + dy, 500, 500 + dy, 3, (0xd8, 0xdc, 0xe0))
    thick_line(760, 512 + dy, 900, 500 + dy, 3, (0xd8, 0xdc, 0xe0))

# blush
fill_ellipse(610, 500, 22, 14, (0xe8, 0xa9, 0xa9))
fill_ellipse(790, 500, 22, 14, (0xe8, 0xa9, 0xa9))

# front paws
fill_ellipse(610, 975, 52, 32, (0xea, 0xe2, 0xd2))
fill_ellipse(790, 975, 52, 32, (0xea, 0xe2, 0xd2))

# raised paw: grey arm from shoulder up to paw, cream paw + pink pads at end
thick_line(545, 645, 475, 495, 44, (0x8d, 0x92, 0x99))
fill_ellipse(470, 470, 40, 46, (0xea, 0xe2, 0xd2))
fill_ellipse(470, 508, 12, 8, (0xe8, 0x9a, 0x9a))
for i in range(3):
    fill_ellipse(452 + i * 18, 488, 6, 5, (0xe8, 0x9a, 0x9a))

# mug
fill_ellipse(285, 660, 135, 62, (0xc8, 0x40, 0x2e))
fill_rect(150, 600, 420, 725, (0xc8, 0x40, 0x2e))
fill_ellipse(285, 662, 135, 62, (0xc8, 0x40, 0x2e))
arc_seg(300, 615, 85, 26, 0, math.pi, (0xc8, 0x40, 0x2e))
fill_ellipse(150, 662, 36, 62, (0x3d, 0x21, 0x13))
ring(150, 662, 48, 10, (0xc8, 0x40, 0x2e))

# spill (7 same-color + 1 highlight)
spill = (0x5a, 0x34, 0x21)
fill_ellipse(200, 800, 120, 42, spill)
fill_ellipse(320, 790, 90, 34, spill)
fill_ellipse(150, 840, 70, 26, spill)
fill_ellipse(430, 830, 80, 30, spill)
fill_ellipse(260, 855, 100, 30, spill)
fill_ellipse(490, 810, 50, 24, spill)
fill_ellipse(360, 815, 60, 22, spill)
fill_ellipse(230, 780, 55, 18, (0x6d, 0x44, 0x2e))

# paw prints (bigger, on table trailing from spill toward cat feet)
pc = (0x3d, 0x2a, 0x1a)
paw_print(540, 850, 2.0, pc)
paw_print(600, 895, 2.3, pc)
paw_print(660, 940, 2.5, pc)


def write_png():
    rows = []
    for y in range(H):
        start = (y * W) * 3
        row = bytearray(b'\x00')
        row += img[start:start + W * 3]
        rows.append(bytes(row))
    raw = b''.join(rows)

    def chunk(tag, data):
        return (struct.pack('>I', len(data)) + tag + data +
                struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))

    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    idat = zlib.compress(raw, 9)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) +
            chunk(b'IDAT', idat) + chunk(b'IEND', b''))


outdir = '/output'
try:
    os.makedirs(outdir, exist_ok=True)
except Exception:
    outdir = 'output'
    os.makedirs(outdir, exist_ok=True)
path = os.path.join(outdir, 'entry.png')
data = write_png()
with open(path, 'wb') as f:
    f.write(data)

print('wrote', path, len(data), 'bytes')

for (sx, sy, name) in ((10, 10, 'wall'), (700, 460, 'between-eyes'),
                       (512, 1000, 'table'), (150, 662, 'coffee')):
    i = (sy * W + sx) * 3
    print(name, sx, sy, '=', tuple(img[i:i + 3]))
