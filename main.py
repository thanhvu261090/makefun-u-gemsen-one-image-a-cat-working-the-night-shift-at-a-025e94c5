#!/usr/bin/env python3
"""The 3 A.M. Shift - hand-drawn raster, stdlib only.

A veteran orange tabby works the night shift at a convenience store:
half-asleep behind the counter, coffee in one paw, scanning a fish can
for a tiny mouse customer paying with a coin and a cheese wedge.
Renders a deterministic 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png.
"""
import math
import os
import struct
import zlib

S = 2
W = H = 1024 * S
OUT = 1024
buf = bytearray(W * H * 3)

INK = (38, 32, 48); WALL = (35, 54, 82); WALL2 = (27, 42, 66)
FLOOR = (24, 30, 48); SHELF = (90, 62, 44); SHELF2 = (70, 46, 32)
ORANGE = (238, 140, 52); ORANGE_D = (196, 96, 30); CREAM = (255, 232, 196)
PINK = (244, 150, 150); TEAL = (20, 138, 140); TEAL_D = (14, 102, 108)
COUNTER = (214, 196, 168); COUNTER_F = (156, 118, 86); RED = (214, 48, 52)
WHITE = (250, 248, 240); GREY = (150, 152, 164); GREY_D = (104, 106, 120)
GOLD = (250, 196, 64); CHEESE = (250, 190, 60); MOON = (250, 240, 200)
NIGHT = (16, 24, 54); SCREEN = (150, 240, 210); BROWN = (96, 58, 36)


def rect(x0, y0, x1, y1, c):
    x0, y0, x1, y1 = int(x0 * S), int(y0 * S), int(x1 * S), int(y1 * S)
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    row = bytes(c) * max(0, x1 - x0)
    for y in range(y0, y1):
        i = (y * W + x0) * 3
        buf[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, c):
    cx, cy, rx, ry = cx * S, cy * S, rx * S, ry * S
    for y in range(int(cy - ry), int(cy + ry) + 1):
        if not 0 <= y < H:
            continue
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        x0, x1 = max(0, int(cx - dx)), min(W, int(cx + dx) + 1)
        row = bytes(c) * max(0, x1 - x0)
        i = (y * W + x0) * 3
        buf[i:i + len(row)] = row


def poly(points, c):
    pts = [(x * S, y * S) for x, y in points]
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H, int(max(ys)) + 1)):
        nodes = []
        for i in range(len(pts)):
            x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % len(pts)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) / (y1 - y0) * (x1 - x0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            x0, x1 = max(0, int(nodes[i])), min(W, int(nodes[i + 1]) + 1)
            row = bytes(c) * max(0, x1 - x0)
            j = (y * W + x0) * 3
            buf[j:j + len(row)] = row


def line(x0, y0, x1, y1, c, w=5):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * S))
    for i in range(steps + 1):
        t = i / steps
        ellipse(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w / 2, w / 2, c)


def oellipse(cx, cy, rx, ry, fill, w=6):
    ellipse(cx, cy, rx, ry, INK)
    ellipse(cx, cy, rx - w / 2, ry - w / 2, fill)


def box(x0, y0, x1, y1, c, w=6):
    rect(x0, y0, x1, y1, INK)
    rect(x0 + w / 2, y0 + w / 2, x1 - w / 2, y1 - w / 2, c)


def packet(x, y, w, h, c, accent):
    box(x, y, x + w, y + h, c, 5)
    rect(x + 6, y + h * 0.34, x + w - 6, y + h * 0.58, accent)
    ellipse(x + w / 2, y + h * 0.46, w * 0.16, h * 0.09, WHITE)


def draw():
    for i in range(16):
        t = i / 15
        c = tuple(int(WALL[k] + (WALL2[k] - WALL[k]) * t) for k in range(3))
        rect(0, i * 46, 1024, (i + 1) * 46, c)
    rect(0, 736, 1024, 1024, FLOOR)

    # moonlit window, top right
    box(782, 48, 976, 252, NIGHT, 10)
    line(879, 52, 879, 248, INK, 7); line(786, 150, 972, 150, INK, 7)
    ellipse(918, 102, 30, 30, MOON); ellipse(904, 94, 26, 26, NIGHT)
    for sx, sy in [(820, 84), (848, 196), (826, 222), (940, 204), (956, 70)]:
        ellipse(sx, sy, 4, 4, MOON)

    # wall clock showing 3:00, top left
    oellipse(118, 128, 74, 74, WHITE, 10)
    for a in range(12):
        ang = a * math.pi / 6; r0 = 54 if a % 3 == 0 else 60
        line(118 + r0 * math.sin(ang), 128 - r0 * math.cos(ang),
             118 + 64 * math.sin(ang), 128 - 64 * math.cos(ang), INK, 5)
    line(118, 128, 118, 82, INK, 9)
    line(118, 128, 156, 128, RED, 11)
    ellipse(118, 128, 8, 8, INK)

    # shelves of snack packets behind the cat
    snacks = [(226, 72, 58, 84, (220, 70, 80), GOLD), (296, 62, 52, 94, (70, 170, 90), WHITE),
              (360, 76, 62, 80, (250, 180, 60), RED), (634, 70, 56, 86, (90, 120, 230), WHITE),
              (702, 60, 50, 96, (170, 90, 210), GOLD), (64, 300, 56, 84, (250, 140, 60), TEAL),
              (132, 290, 50, 94, (80, 190, 200), RED), (820, 300, 58, 84, (220, 70, 80), WHITE),
              (890, 292, 52, 92, (250, 200, 70), TEAL)]
    for x, y, w, h, c, a in snacks:
        packet(x, y, w, h, c, a)
    for x0, x1, y in [(210, 452, 156), (606, 768, 156), (40, 220, 384), (796, 976, 384)]:
        rect(x0, y, x1, y + 18, SHELF); rect(x0, y + 14, x1, y + 22, SHELF2)
    for jx, jc in [(76, (200, 90, 90)), (150, (110, 190, 120)),
                   (836, (120, 150, 240)), (902, (240, 160, 80))]:
        box(jx, 436, jx + 44, 500, jc, 5); rect(jx - 3, 424, jx + 47, 438, INK)

    # hanging lamp
    line(512, 0, 512, 46, INK, 7)
    poly([(448, 92), (576, 92), (540, 44), (484, 44)], GOLD)
    poly([(448, 92), (576, 92), (568, 104), (456, 104)], INK)
    ellipse(512, 108, 26, 12, MOON)

    # ---- cat ----
    # tail tip peeking out from behind the uniform, low by the counter
    line(652, 724, 700, 700, ORANGE, 28)
    line(684, 706, 696, 692, ORANGE_D, 9)
    poly([(372, 286), (356, 150), (478, 214)], INK)
    poly([(652, 286), (668, 150), (546, 214)], INK)
    poly([(382, 272), (372, 176), (460, 222)], ORANGE)
    poly([(642, 272), (652, 176), (564, 222)], ORANGE)
    poly([(392, 252), (388, 196), (436, 226)], PINK)
    poly([(632, 252), (636, 196), (588, 226)], PINK)
    # teal uniform
    poly([(356, 756), (384, 540), (640, 540), (668, 756)], INK)
    poly([(368, 756), (394, 552), (630, 552), (656, 756)], TEAL)
    poly([(452, 552), (512, 640), (572, 552), (540, 552), (512, 596), (484, 552)], TEAL_D)
    ellipse(512, 556, 52, 30, CREAM)
    for by in (664, 706):
        ellipse(512, by, 8, 8, GOLD)
    box(566, 612, 640, 660, WHITE, 5)  # paw-print name tag
    ellipse(603, 642, 13, 10, TEAL_D)
    for px, py in [(586, 626), (598, 620), (612, 620), (622, 628)]:
        ellipse(px, py, 5, 6, TEAL_D)
    # head
    oellipse(512, 392, 176, 158, ORANGE, 8)
    for sx, tilt in [(452, -8), (512, 0), (572, 8)]:
        line(sx, 244, sx + tilt, 296, ORANGE_D, 13)
    line(352, 400, 404, 412, ORANGE_D, 11); line(672, 400, 620, 412, ORANGE_D, 11)
    line(360, 452, 406, 452, ORANGE_D, 11); line(664, 452, 618, 452, ORANGE_D, 11)
    ellipse(512, 470, 92, 62, CREAM)
    poly([(488, 438), (536, 438), (512, 462)], PINK)
    line(512, 462, 512, 478, INK, 5)
    line(512, 478, 484, 494, INK, 5); line(512, 478, 540, 494, INK, 5)
    for wy, tilt in [(452, -14), (474, 0), (496, 14)]:
        line(420, wy, 322, wy + tilt, WHITE, 4)
        line(604, wy, 702, wy + tilt, WHITE, 4)
    # half-lidded eyes glancing sideways toward the mouse
    for ex in (438, 586):
        oellipse(ex, 386, 40, 34, WHITE, 6)
        ellipse(ex + 16, 392, 13, 16, INK)
        ellipse(ex + 20, 386, 4, 5, WHITE)
        poly([(ex - 42, 388), (ex + 42, 388), (ex + 34, 348), (ex - 34, 348)], ORANGE)
        line(ex - 42, 388, ex + 42, 388, INK, 7)
        line(ex - 34, 350, ex + 34, 350, ORANGE_D, 6)
    line(408, 432, 468, 432, ORANGE_D, 5); line(556, 432, 616, 432, ORANGE_D, 5)

    # ---- counter ----
    rect(0, 736, 1024, 780, INK); rect(0, 742, 1024, 774, COUNTER)
    rect(0, 780, 1024, 1024, COUNTER_F)
    for px in (128, 384, 640, 896):
        rect(px - 92, 812, px + 92, 972, INK)
        rect(px - 84, 820, px + 84, 964, (176, 138, 100))

    # till with glowing fish screen, left
    poly([(96, 742), (118, 640), (268, 640), (290, 742)], INK)
    poly([(108, 736), (128, 652), (258, 652), (278, 736)], (70, 74, 96))
    box(124, 520, 262, 646, SCREEN, 9)
    ellipse(182, 582, 42, 24, TEAL_D)
    poly([(218, 582), (246, 560), (246, 604)], TEAL_D)
    ellipse(162, 576, 5, 5, WHITE)
    for kx in range(4):
        for ky in range(2):
            rect(140 + kx * 32, 672 + ky * 26, 162 + kx * 32, 690 + ky * 26, GREY)

    # red scanner plate + fish can with barcode
    poly([(596, 742), (632, 700), (792, 700), (828, 742)], INK)
    poly([(608, 736), (640, 706), (784, 706), (816, 736)], RED)
    line(640, 722, 784, 722, (255, 150, 150), 6)
    box(664, 596, 762, 712, (196, 206, 216), 6)
    ellipse(713, 598, 49, 14, INK); ellipse(713, 598, 42, 10, (226, 234, 240))
    rect(670, 630, 756, 684, TEAL)
    ellipse(700, 657, 24, 13, WHITE)
    poly([(720, 657), (738, 644), (738, 670)], WHITE)
    ellipse(690, 653, 3, 3, TEAL_D)
    bx = 668
    for bw in (4, 2, 6, 3, 2, 5, 3, 6, 2, 4):
        rect(bx, 688, bx + bw, 708, INK); bx += bw + 4

    # arms, coffee cup, paws on top
    line(396, 600, 330, 706, TEAL, 52)
    line(628, 600, 700, 612, TEAL, 52)
    poly([(288, 742), (298, 640), (376, 640), (386, 742)], INK)
    poly([(296, 736), (304, 648), (370, 648), (378, 736)], WHITE)
    rect(300, 684, 374, 716, RED); ellipse(337, 700, 11, 9, WHITE)
    rect(292, 628, 382, 646, BROWN)
    for sx in (320, 354):
        line(sx, 610, sx - 8, 588, WHITE, 5); line(sx - 8, 588, sx + 2, 566, WHITE, 5)
    oellipse(337, 640, 40, 24, ORANGE, 6)
    for tx in (317, 337, 357):
        line(tx, 625, tx, 640, ORANGE_D, 5)
    oellipse(713, 592, 46, 28, ORANGE, 6)
    for tx in (688, 713, 738):
        line(tx, 574, tx, 592, ORANGE_D, 5)

    # tiny grey mouse holding up a coin, cheese wedge beside it
    line(918, 722, 954, 692, PINK, 7)
    oellipse(884, 692, 40, 46, GREY, 6)
    ellipse(884, 706, 22, 28, WHITE)
    oellipse(856, 622, 22, 22, GREY, 5); oellipse(906, 618, 22, 22, GREY, 5)
    ellipse(856, 622, 11, 11, PINK); ellipse(906, 618, 11, 11, PINK)
    oellipse(878, 652, 34, 30, GREY, 6)
    poly([(850, 656), (812, 672), (852, 680)], GREY)
    ellipse(814, 671, 6, 5, PINK)
    ellipse(868, 646, 6, 7, INK); ellipse(870, 643, 2, 2, WHITE)
    for wy, tilt in [(664, -8), (674, 4)]:
        line(824, wy, 786, wy + tilt, WHITE, 3)
    line(852, 688, 818, 640, GREY, 14)
    oellipse(812, 614, 27, 27, GOLD, 6)
    ellipse(812, 614, 15, 15, (250, 214, 110))
    poly([(812, 602), (820, 614), (812, 626), (804, 614)], GOLD)
    ellipse(856, 736, 16, 8, GREY_D); ellipse(912, 736, 16, 8, GREY_D)
    poly([(918, 742), (1006, 742), (1006, 676)], INK)
    poly([(927, 736), (999, 736), (999, 687)], CHEESE)
    ellipse(968, 724, 10, 8, (226, 160, 40)); ellipse(988, 708, 7, 6, (226, 160, 40))
    ellipse(986, 728, 5, 4, (226, 160, 40))


def downsample():
    out = bytearray(OUT * OUT * 3)
    for y in range(OUT):
        r0 = (2 * y) * W * 3; r1 = (2 * y + 1) * W * 3; o = y * OUT * 3
        for x in range(OUT):
            a = r0 + 6 * x; b = r1 + 6 * x
            for k in range(3):
                out[o + 3 * x + k] = (buf[a + k] + buf[a + 3 + k] +
                                      buf[b + k] + buf[b + 3 + k] + 2) // 4
    return bytes(out)


def png_bytes(rgb):
    raw = b"".join(b"\x00" + rgb[y * OUT * 3:(y + 1) * OUT * 3] for y in range(OUT))
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))
    ihdr = struct.pack(">IIBBBBB", OUT, OUT, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
            chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(png_bytes(downsample()))
    print(path)


if __name__ == "__main__":
    main()
