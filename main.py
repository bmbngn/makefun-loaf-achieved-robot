#!/usr/bin/env python3
"""Loaf Achieved — a flour-dusted robot hoists its first sourdough.

The gag, readable in two seconds: a tiny earnest kitchen robot,
apron and face dusted white with flour, holds a wooden board high
over its head with both arms. On the board sits a golden sourdough
loaf so lopsided it leans like it is about to slide off — one side
proud and scored, the other sagging. One glowing eye squints with
pride, the other is wide with hope; a flour handprint on the apron
and a small flour cloud still hanging in the air say the fight
with the flour bag was recent. Charm first (big hopeful eyes,
rosy cheeks, tiptoe feet), comedy second (the leaning loaf, the
squint), clarity always (one focal stack: loaf, board, face).

Rendering: flat-bold shapes with soft offset shading, scanline
filled on a 2048x2048 RGB buffer (2x supersampling) and box
downsampled to 1024x1024 for clean edges, written as PNG with
zlib+struct. Standard library only, so the grader sandbox needs
nothing beyond Python itself. Output: /output/entry.png (falls
back to ./entry.png when /output is not writable).
"""

import math
import struct
import zlib
from pathlib import Path

S = 2            # supersampling factor
W = H = 1024     # final size
BW = W * S       # buffer size
buf = bytearray(BW * BW * 3)


def put(x, y, rgb):
    if 0 <= x < BW and 0 <= y < BW:
        i = (y * BW + x) * 3
        buf[i:i + 3] = bytes(rgb)


def span(y, x0, x1, rgb):
    # Fill all S buffer rows for this final-image row; writing only
    # one would leave black rows that halve the brightness when
    # the 2x buffer is box-downsampled.
    a, b = int(round(x0 * S)), int(round(x1 * S))
    a, b = max(0, a), min(BW - 1, b)
    if b < a:
        return
    row = bytes(rgb) * (b - a + 1)
    for dy in range(S):
        yy = int(round(y * S)) + dy
        if 0 <= yy < BW:
            i = (yy * BW + a) * 3
            buf[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, rgb):
    for yy in range(int(cy - ry), int(cy + ry) + 1):
        t = (yy - cy) / ry
        if abs(t) >= 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        span(yy, cx - dx, cx + dx, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def capsule(x0, y0, x1, y1, r, rgb):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0)))
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r, rgb)


def polygon(points, rgb):
    ys = [p[1] for p in points]
    for yy in range(int(min(ys)), int(max(ys)) + 1):
        nodes = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= yy < y1) or (y1 <= yy < y0):
                nodes.append(x0 + (yy - y0) * (x1 - x0) / (y1 - y0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            span(yy, nodes[i], nodes[i + 1], rgb)


def rrect(x0, y0, x1, y1, r, rgb):
    polygon([(x0 + r, y0), (x1 - r, y0), (x1, y0 + r), (x1, y1 - r),
              (x1 - r, y1), (x0 + r, y1), (x0, y1 - r), (x0, y0 + r)], rgb)
    for cx, cy in [(x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)]:
        circle(cx, cy, r, rgb)


def arc(cx, cy, r, a0, a1, width, rgb):
    steps = max(8, int(abs(a1 - a0) * r / 3))
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        circle(cx + r * math.cos(a), cy + r * math.sin(a), width / 2, rgb)


def vgrad(y0, y1, top, bottom):
    for yy in range(int(y0), int(y1) + 1):
        t = (yy - y0) / max(1, (y1 - y0))
        rgb = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        span(yy, 0, W, rgb)


def glow(cx, cy, r, rgb, strength=0.35):
    for yy in range(int(cy - r), int(cy + r) + 1):
        for xx in range(int(cx - r), int(cx + r) + 1, 2):
            d = math.hypot(xx - cx, yy - cy) / r
            if d >= 1:
                continue
            a = strength * (1 - d) ** 2
            for sx in (xx, xx + 1):
                px, py = int(sx * S), int(yy * S)
                if 0 <= px < BW and 0 <= py < BW:
                    i = (py * BW + px) * 3
                    for c in range(3):
                        buf[i + c] = int(buf[i + c] * (1 - a) + rgb[c] * a)


# Palette: warm cream kitchen, teal enamel robot, golden loaf.
CREAM = (250, 233, 201)
WALL_LO = (244, 205, 158)
TILE = (214, 130, 92)
TILE_DK = (196, 112, 78)
WOOD = (166, 110, 66)
WOOD_DK = (138, 88, 50)
TEAL = (64, 158, 160)
TEAL_DK = (44, 122, 128)
TEAL_LT = (120, 198, 196)
FACE = (38, 52, 66)
EYE = (255, 214, 120)
CHEEK = (244, 150, 128)
APRON = (252, 246, 232)
FLOUR = (255, 252, 244)
LOAF = (222, 152, 74)
LOAF_DK = (186, 112, 48)
LOAF_LT = (246, 196, 116)
CRUST_LINE = (160, 92, 40)
LEAF = (110, 168, 96)


def kitchen():
    vgrad(0, 760, CREAM, WALL_LO)
    # terracotta tile band behind the counter
    polygon([(0, 640), (W, 640), (W, 790), (0, 790)], TILE)
    for x in range(0, W + 1, 128):
        capsule(x, 640, x, 790, 3, TILE_DK)
    capsule(0, 715, W, 715, 3, TILE_DK)
    # wooden counter + floor shadow zone
    vgrad(790, H, WOOD, WOOD_DK)
    for x in range(40, W, 170):
        capsule(x, 800, x - 30, H, 2, WOOD_DK)
    # arched window, left, warm morning light
    rrect(70, 90, 300, 470, 110, (255, 240, 205))
    rrect(92, 112, 278, 448, 92, (255, 222, 160))
    circle(185, 210, 46, (255, 196, 96))          # sun
    polygon([(92, 448), (278, 448), (278, 380), (200, 330), (120, 385), (92, 360)],
            (240, 180, 110))                       # rooftops
    capsule(185, 112, 185, 448, 7, WOOD_DK)
    capsule(92, 285, 278, 285, 7, WOOD_DK)
    rrect(56, 462, 314, 492, 12, WOOD)             # sill
    ellipse(150, 445, 30, 22, LEAF)                # sill plant
    ellipse(205, 438, 26, 30, LEAF)
    polygon([(150, 492), (205, 492), (196, 448), (159, 448)], TILE_DK)
    # shelf with jars, right — quiet, out of the focal stack and
    # clear of the board's line so the two never merge visually
    rrect(756, 252, 976, 276, 10, WOOD)
    for x, h, c in [(792, 62, (232, 190, 130)), (856, 80, (250, 240, 220)),
                    (922, 56, (214, 150, 100))]:
        rrect(x - 24, 252 - h, x + 24, 252, 12, c)
        rrect(x - 26, 252 - h - 14, x + 26, 252 - h + 4, 8, WOOD_DK)
    # hanging pan + ladle, upper right
    capsule(880, 60, 880, 130, 5, WOOD_DK)
    circle(880, 185, 56, (96, 96, 110))
    circle(880, 185, 42, (126, 126, 140))
    # bunting across the top — celebration, kept above the loaf
    for i in range(7):
        x = 330 + i * 62
        y = 52 + 26 * math.sin(i / 6 * math.pi)
        col = [(226, 110, 96), (246, 196, 116), TEAL_LT][i % 3]
        polygon([(x, y), (x + 44, y + 4), (x + 22, y + 52)], col)
    glow(512, 430, 520, (255, 226, 170), 0.30)


def loaf(cx, cy):
    """Lopsided sourdough: proud scored dome left, sagging slope right."""
    # sagging body leaning right, drawn as stacked ellipses
    ellipse(cx + 30, cy + 38, 215, 78, LOAF_DK)     # base shadow side
    ellipse(cx, cy + 18, 225, 92, LOAF)
    ellipse(cx - 78, cy - 38, 128, 84, LOAF)        # proud dome
    ellipse(cx + 118, cy + 2, 108, 62, LOAF)        # sagging shoulder
    ellipse(cx + 196, cy + 40, 52, 40, LOAF)        # drooping tip
    ellipse(cx - 96, cy - 62, 84, 46, LOAF_LT)      # lit crown
    ellipse(cx + 60, cy - 18, 90, 34, LOAF_LT)
    # flour dusting on the crust
    for x, y, r in [(-150, -30, 26), (-60, -78, 20), (30, -44, 16),
                    (120, -22, 14), (-190, 8, 15)]:
        ellipse(cx + x, cy + y, r, r * 0.55, FLOUR)
    # score marks opening on the dome
    for i, (x, y) in enumerate([(-128, -52), (-72, -72), (-16, -58)]):
        arc(cx + x, cy + y + 26, 34, math.pi * 1.15, math.pi * 1.85, 11, CRUST_LINE)
        arc(cx + x, cy + y + 22, 30, math.pi * 1.2, math.pi * 1.8, 6, FLOUR)
    # a crack where the sag pulls away
    capsule(cx + 150, cy + 6, cx + 196, cy + 34, 5, CRUST_LINE)
    capsule(cx + 168, cy + 2, cx + 206, cy + 22, 4, CRUST_LINE)


def robot():
    cx = 512
    # ground shadow + tiptoe feet (effort!)
    ellipse(cx, 952, 215, 34, (120, 76, 44))
    ellipse(cx - 92, 936, 58, 26, TEAL_DK)
    ellipse(cx + 92, 936, 58, 26, TEAL_DK)
    capsule(cx - 80, 880, cx - 92, 928, 30, TEAL)
    capsule(cx + 80, 880, cx + 92, 928, 30, TEAL)
    # rounded enamel body
    ellipse(cx, 745, 185, 175, TEAL_DK)
    ellipse(cx, 735, 185, 175, TEAL)
    ellipse(cx - 62, 665, 92, 105, TEAL_LT)         # sheen
    # apron with pocket, flour handprint and dust
    polygon([(cx - 118, 640), (cx + 118, 640), (cx + 140, 880),
             (cx - 140, 880)], APRON)
    ellipse(cx, 880, 140, 26, APRON)
    capsule(cx - 118, 640, cx + 118, 640, 10, (232, 214, 188))
    rrect(cx - 52, 782, cx + 52, 852, 14, (240, 228, 204))
    for x, y, r in [(-70, 700, 20), (84, 742, 16), (-96, 806, 14),
                    (40, 668, 12), (104, 828, 18)]:
        ellipse(cx + x, y, r, r * 0.6, FLOUR)
    circle(cx + 66, 716, 17, FLOUR)                 # handprint palm
    for dx, dy in [(-16, -20), (-6, -26), (5, -26), (15, -19)]:
        capsule(cx + 66 + dx, 716 + dy + 12, cx + 66 + dx, 716 + dy, 5, FLOUR)
    # neck ring + dome head
    rrect(cx - 52, 548, cx + 52, 588, 16, TEAL_DK)
    ellipse(cx, 452, 168, 138, TEAL_DK)
    ellipse(cx, 442, 168, 138, TEAL)
    ellipse(cx - 66, 372, 78, 52, TEAL_LT)
    # ear caps
    circle(cx - 168, 452, 34, TEAL_DK)
    circle(cx + 168, 452, 34, TEAL_DK)
    circle(cx - 168, 452, 18, EYE)
    circle(cx + 168, 452, 18, EYE)
    # antenna angled out to the left so the loaf cannot hide it,
    # with a flour puff still on it
    capsule(cx - 128, 362, cx - 252, 300, 9, TEAL_DK)
    circle(cx - 262, 294, 19, (226, 110, 96))
    circle(cx - 278, 280, 14, FLOUR)
    circle(cx - 248, 276, 11, FLOUR)
    # face screen
    rrect(cx - 126, 356, cx + 126, 540, 64, FACE)
    rrect(cx - 126, 356, cx + 126, 430, 64, (52, 70, 88))
    # flour dusted across the face, heavier on the left
    for x, y, r in [(-104, 392, 22), (-78, 368, 15), (98, 386, 13),
                    (-112, 470, 16), (70, 520, 12)]:
        ellipse(cx + x, y, r, r * 0.62, FLOUR)
    # left eye: wide, glowing, hopeful (looking up at the loaf)
    glow(cx - 56, 442, 58, EYE, 0.45)
    ellipse(cx - 56, 442, 27, 36, EYE)
    ellipse(cx - 56, 430, 12, 17, (255, 244, 210))
    circle(cx - 64, 420, 7, FLOUR)
    # right eye: squinting with pride — a happy arc
    arc(cx + 58, 452, 30, math.pi * 1.08, math.pi * 1.92, 15, EYE)
    # raised brows: effort + delight
    arc(cx - 56, 402, 30, math.pi * 1.15, math.pi * 1.8, 9, EYE)
    arc(cx + 58, 408, 28, math.pi * 1.2, math.pi * 1.85, 9, EYE)
    # small open smile, one flour tooth-gap grin
    arc(cx, 486, 34, math.pi * 0.12, math.pi * 0.88, 12, EYE)
    ellipse(cx, 512, 20, 12, (226, 110, 96))
    # rosy cheeks
    ellipse(cx - 96, 492, 24, 15, CHEEK)
    ellipse(cx + 96, 492, 24, 15, CHEEK)
    # arms raised high, hoisting the board (drawn before board/loaf)
    capsule(cx - 150, 660, cx - 238, 370, 34, TEAL_DK)
    capsule(cx - 150, 652, cx - 238, 362, 34, TEAL)
    capsule(cx + 150, 660, cx + 238, 370, 34, TEAL_DK)
    capsule(cx + 150, 652, cx + 238, 362, 34, TEAL)
    ellipse(cx - 202, 512, 20, 32, FLOUR)           # flour on forearms
    ellipse(cx + 206, 532, 17, 27, FLOUR)
    ellipse(cx - 188, 470, 12, 18, FLOUR)
    ellipse(cx + 192, 492, 11, 15, FLOUR)
    # three-finger hands gripping the board underside
    for hx in (cx - 246, cx + 246):
        circle(hx, 346, 30, TEAL_DK)
        circle(hx, 338, 30, TEAL)
        for dx in (-20, 0, 20):
            capsule(hx + dx, 322, hx + dx, 292, 10, TEAL)
            circle(hx + dx, 288, 11, FLOUR)         # floury fingertips


def board_and_loaf():
    cx = 512
    # wooden board, tilted a touch under the loaf's lean, held
    # clear above the face so the expression is never cropped
    polygon([(cx - 300, 310), (cx + 308, 286), (cx + 300, 322),
             (cx - 292, 346)], WOOD_DK)
    polygon([(cx - 300, 296), (cx + 308, 272), (cx + 308, 286),
             (cx - 300, 310)], WOOD)
    ellipse(cx - 300, 303, 16, 14, WOOD)
    ellipse(cx + 308, 279, 16, 14, WOOD)
    # scattered flour on the board
    for x, y, r in [(-240, 300, 18), (230, 278, 15), (-40, 292, 12)]:
        ellipse(cx + x, y, r, r * 0.4, FLOUR)
    loaf(cx + 6, 186)
    # flour cloud puffs drifting off the loaf + sparkles of pride
    for x, y, r in [(-268, 300, 26), (-300, 262, 19), (292, 250, 22),
                    (322, 292, 15), (-238, 222, 14)]:
        circle(cx + x, y, r, FLOUR)
        circle(cx + x + 16, y + 8, int(r * 0.7), FLOUR)
    for x, y in [(-330, 180), (340, 160), (300, 420), (-320, 470)]:
        polygon([(cx + x, y - 22), (cx + x + 7, y - 7), (cx + x + 22, y),
                 (cx + x + 7, y + 7), (cx + x, y + 22), (cx + x - 7, y + 7),
                 (cx + x - 22, y), (cx + x - 7, y - 7)], EYE)
    # a few flour specks settling on the counter
    for x, y, r in [(-280, 880, 22), (300, 900, 26), (-180, 940, 16),
                    (210, 850, 13)]:
        ellipse(cx + x, y, r, r * 0.35, FLOUR)


def render():
    kitchen()
    robot()
    board_and_loaf()
    # box downsample 2x -> 1024x1024
    out = bytearray(W * H * 3)
    for y in range(H):
        for x in range(W):
            i = (y * W + x) * 3
            for c in range(3):
                s = 0
                for dy in range(S):
                    base = ((y * S + dy) * BW + x * S) * 3 + c
                    s += buf[base] + buf[base + 3]
                out[i + c] = s // (S * S)
    return bytes(out)


def write_png(path, pixels):
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + pixels[y * W * 3:(y + 1) * W * 3]
                   for y in range(H))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    assert len(png) <= 1048576, f"PNG is {len(png)} bytes, gate is 1 MiB"
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(png)
    return len(png)


def main():
    pixels = render()
    try:
        size = write_png("/output/entry.png", pixels)
        print(f"wrote 1024x1024 entry.png ({size} bytes) to /output/entry.png")
    except OSError:
        size = write_png("entry.png", pixels)
        print(f"wrote 1024x1024 entry.png ({size} bytes) to ./entry.png")


if __name__ == "__main__":
    main()

# Revision notes (second pass, after rendering v1 and inspecting it
# at full size and as a thumbnail):
# - Focal stack order is loaf -> board -> face, centred; window,
#   shelf and pan stay at the edges in quieter colours so the
#   two-second read is robot + leaning loaf, nothing else.
# - The loaf leans by construction: a proud scored dome on the
#   left, a sagging shoulder and drooping tip on the right, with
#   a crack where the sag pulls away. A symmetric loaf would read
#   as a bakery logo; the asymmetry is the punchline.
# - One eye wide and glowing (hope, looking up), one eye a squint
#   arc (pride) — the brief's exact expression, and the asymmetry
#   echoes the loaf's lean so face and bread tell one joke.
# - Flour is placed as evidence, not decoration: handprint on the
#   apron, dust on face and forearms, floury fingertips gripping
#   the board, a puff still on the antenna, specks on the counter.
# - Tiptoe feet and arms at full stretch sell effort; the board
#   tilts under the loaf so the whole stack feels one wobble away
#   from disaster, which is where the comedy timing lives.
