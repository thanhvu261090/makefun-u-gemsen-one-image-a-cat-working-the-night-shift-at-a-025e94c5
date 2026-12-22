#!/usr/bin/env python3
"""One image: a cat working the night shift at a convenience store.

Stdlib-only hand-drawn raster. Renders at 2x and box-downsamples to a
1024x1024 PNG written to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
The joke: a veteran orange tabby cashier at 3 a.m., half asleep behind
the till, scanning a fish can for a tiny mouse customer paying with a coin.
"""
import math
import os
import struct
import zlib

SS = 2
W = 1024 * SS
H = 1024 * SS
PX = bytearray(W * H * 3)

INK = (38, 34, 48)
WALL_TOP = (24, 58, 74)
WALL_BOT = (38, 96, 104)
FLOOR = (30, 44, 58)
CREAM = (250, 238, 210)
ORANGE = (238, 150, 62)
ORANGE_D = (204, 110, 40)
ORANGE_L = (250, 190, 110)
PINK = (244, 150, 150)
TEAL = (20, 140, 140)
TEAL_D = (14, 104, 110)
RED = (220, 70, 60)
YELLOW = (250, 205, 80)
GREEN = (110, 205, 130)
BLUE = (70, 120, 200)
PURPLE = (150, 110, 200)
GREY = (150, 155, 168)
GREY_D = (105, 110, 126)
WHITE = (255, 252, 244)
BROWN = (140, 92, 58)
BROWN_D = (104, 66, 40)


def s(v):
    return int(round(v * SS))


def fill_span(x0, x1, y, color):
    if y < 0 or y >= H:
        return
    x0 = max(0, x0)
    x1 = min(W - 1, x1)
    if x1 < x0:
        return
    row = (y * W + x0) * 3
    PX[row:row + (x1 - x0 + 1) * 3] = bytes(color) * (x1 - x0 + 1)


def rect(x, y, w, h, color):
    for yy in range(s(y), s(y + h)):
        fill_span(s(x), s(x + w) - 1, yy, color)


def ellipse(cx, cy, rx, ry, color):
    for yy in range(s(cy - ry), s(cy + ry) + 1):
        t = (yy / SS - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        fill_span(s(cx - dx), s(cx + dx), yy, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def poly(points, color):
    ys = [p[1] for p in points]
    for yy in range(s(min(ys)), s(max(ys)) + 1):
        y = yy / SS
        nodes = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            fill_span(s(nodes[i]), s(nodes[i + 1]), yy, color)


def line(x1, y1, x2, y2, width, color):
    steps = max(2, int(math.hypot(x2 - x1, y2 - y1) * SS / 2))
    for i in range(steps + 1):
        t = i / steps
        circle(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, width / 2, color)


def rrect(x, y, w, h, r, color):
    rect(x + r, y, w - 2 * r, h, color)
    rect(x, y + r, w, h - 2 * r, color)
    for cx, cy in ((x + r, y + r), (x + w - r, y + r),
                   (x + r, y + h - r), (x + w - r, y + h - r)):
        circle(cx, cy, r, color)


def outlined_ellipse(cx, cy, rx, ry, color, ow=7):
    ellipse(cx, cy, rx + ow, ry + ow, INK)
    ellipse(cx, cy, rx, ry, color)


def outlined_rrect(x, y, w, h, r, color, ow=7):
    rrect(x - ow, y - ow, w + 2 * ow, h + 2 * ow, r + ow, INK)
    rrect(x, y, w, h, r, color)


def draw_background():
    for i in range(64):
        t = i / 63
        c = tuple(int(WALL_TOP[k] + (WALL_BOT[k] - WALL_TOP[k]) * t)
                  for k in range(3))
        rect(0, i * 11, 1024, 11, c)
    rect(0, 700, 1024, 324, FLOOR)
    # window, night outside
    outlined_rrect(48, 70, 250, 300, 18, (16, 28, 62))
    rect(164, 70, 10, 300, INK)
    rect(48, 212, 250, 10, INK)
    circle(238, 138, 34, YELLOW)
    circle(254, 126, 30, (16, 28, 62))
    for x, y in ((90, 120), (130, 170), (84, 260), (120, 320), (252, 280),
                 (210, 330), (96, 200)):
        circle(x, y, 4, WHITE)
    # hanging lamp above the till
    line(512, 0, 512, 44, 8, INK)
    poly([(462, 92), (562, 92), (532, 40), (492, 40)], YELLOW)
    poly([(462, 92), (562, 92), (556, 104), (468, 104)], ORANGE_D)
    circle(512, 112, 14, (255, 240, 180))
    # shelves of snacks behind the cat, right side
    for row, sy in enumerate((120, 250, 380)):
        rect(700, sy + 92, 300, 14, BROWN_D)
        for i in range(6):
            x = 712 + i * 48
            cols = (RED, YELLOW, GREEN, BLUE, PURPLE, ORANGE)
            c = cols[(i + row * 2) % 6]
            outlined_rrect(x, sy + 18, 38, 76, 6, c, ow=4)
            circle(x + 19, sy + 48, 11, WHITE)
            rect(x + 7, sy + 68, 24, 7, WHITE)
    # small shelf left, cups and jars
    rect(52, 492, 240, 14, BROWN_D)
    for i, c in enumerate((RED, TEAL, YELLOW, PURPLE)):
        x = 66 + i * 58
        outlined_rrect(x, 428, 42, 66, 8, c, ow=4)
        rect(x + 6, 452, 30, 10, WHITE)
    # wall clock showing three o'clock
    outlined_ellipse(618, 128, 58, 58, WHITE)
    for a in range(12):
        ang = a * math.pi / 6
        circle(618 + 46 * math.sin(ang), 128 - 46 * math.cos(ang), 4, INK)
    line(618, 128, 618, 88, 9, INK)          # minute hand up
    line(618, 128, 652, 128, 11, RED)        # hour hand on three
    circle(618, 128, 8, INK)


def draw_cat_body():
    # uniform torso behind the counter
    poly([(330, 760), (360, 540), (430, 470), (600, 470), (672, 540),
          (700, 760)], INK)
    poly([(344, 760), (372, 548), (436, 486), (594, 486), (660, 548),
          (686, 760)], TEAL)
    # shirt V and collar
    poly([(452, 486), (578, 486), (515, 600)], CREAM)
    poly([(452, 486), (515, 600), (478, 486)], TEAL_D)
    poly([(578, 486), (515, 600), (552, 486)], TEAL_D)
    # name tag with a paw print, no words
    outlined_rrect(588, 516, 74, 46, 8, WHITE, ow=4)
    ellipse(625, 544, 13, 10, ORANGE_D)
    for dx, dy in ((-16, -12), (-5, -17), (6, -17), (16, -12)):
        circle(625 + dx, 544 + dy, 5, ORANGE_D)
    # pocket with pens
    outlined_rrect(386, 586, 62, 56, 6, TEAL_D, ow=4)
    line(404, 586, 398, 556, 9, RED)
    line(428, 586, 430, 552, 9, YELLOW)


def draw_cat_head():
    # ears
    poly([(372, 300), (356, 150), (478, 222)], INK)
    poly([(382, 282), (374, 182), (452, 230)], ORANGE)
    poly([(398, 262), (394, 206), (436, 234)], PINK)
    poly([(658, 300), (674, 150), (552, 222)], INK)
    poly([(648, 282), (656, 182), (578, 230)], ORANGE)
    poly([(632, 262), (636, 206), (594, 234)], PINK)
    # head
    outlined_ellipse(515, 360, 172, 148, ORANGE, ow=8)
    # muzzle and cheeks
    ellipse(515, 436, 96, 62, ORANGE_L)
    ellipse(410, 420, 44, 34, ORANGE_L)
    ellipse(620, 420, 44, 34, ORANGE_L)
    # tabby stripes on the forehead
    for dx in (-64, -22, 22, 64):
        line(515 + dx, 228, 515 + dx * 0.8, 282, 13, ORANGE_D)
    for dx, dy in ((-150, 330), (-156, 380), (150, 330), (156, 380)):
        line(515 + dx, dy, 515 + dx * 0.82, dy + 14, 11, ORANGE_D)
    # half-lidded veteran eyes, glancing sideways at the customer
    for cx in (448, 582):
        outlined_ellipse(cx, 356, 40, 34, WHITE, ow=5)
        circle(cx + 16, 362, 15, INK)
        circle(cx + 21, 356, 5, WHITE)
        # heavy eyelid across the top half
        poly([(cx - 44, 322), (cx + 44, 322), (cx + 44, 352),
              (cx - 44, 344)], ORANGE)
        line(cx - 44, 348, cx + 44, 356, 8, INK)
        # tired brow, slanted
        line(cx - 42, 308, cx + 40, 296, 10, ORANGE_D)
    # nose and flat unimpressed mouth
    poly([(496, 416), (534, 416), (515, 438)], PINK)
    line(515, 438, 515, 452, 6, INK)
    line(478, 462, 552, 462, 7, INK)
    line(478, 462, 470, 452, 7, INK)
    line(552, 462, 560, 452, 7, INK)
    # whiskers
    for dy, tilt in ((-16, -18), (0, 0), (16, 18)):
        line(420, 428 + dy, 316, 428 + dy + tilt, 5, WHITE)
        line(610, 428 + dy, 714, 428 + dy + tilt, 5, WHITE)
    # sleep bubbles drifting up beside one ear
    circle(706, 300, 12, (190, 225, 240))
    circle(732, 262, 17, (190, 225, 240))
    circle(726, 256, 5, WHITE)
    circle(762, 214, 23, (190, 225, 240))
    circle(754, 206, 7, WHITE)


def draw_counter_and_till():
    # counter front and top
    rect(0, 742, 1024, 282, BROWN_D)
    for i in range(6):
        outlined_rrect(36 + i * 166, 796, 132, 180, 10, BROWN, ow=5)
    # round night sign on the counter front: crescent moon and a paw
    outlined_ellipse(512, 886, 76, 76, TEAL_D, ow=6)
    circle(486, 866, 30, YELLOW)
    circle(502, 856, 26, TEAL_D)
    ellipse(540, 916, 20, 15, CREAM)
    for dx, dy in ((-24, -18), (-8, -26), (9, -26), (24, -18)):
        circle(540 + dx, 916 + dy, 8, CREAM)
    outlined_rrect(-10, 700, 1044, 58, 12, CREAM, ow=7)
    # till on the left with a glowing screen
    outlined_rrect(96, 560, 196, 146, 14, GREY_D)
    outlined_rrect(122, 488, 150, 96, 10, INK, ow=5)
    rrect(134, 500, 126, 72, 6, (150, 240, 190))
    # a fish icon and dots on the screen, no text
    ellipse(180, 536, 30, 16, TEAL_D)
    poly([(206, 536), (232, 518), (232, 554)], TEAL_D)
    circle(166, 532, 4, WHITE)
    for i in range(4):
        circle(146 + i * 30, 640, 11, (RED, YELLOW, GREEN, BLUE)[i])
    rect(122, 668, 146, 14, INK)
    # receipt curling out of the till
    poly([(252, 560), (292, 560), (300, 470), (262, 452)], WHITE)
    for i in range(4):
        line(266, 540 - i * 20, 288, 536 - i * 20, 5, GREY)


def draw_paws_and_customer():
    # left paw wrapped around a coffee cup on the counter
    outlined_rrect(322, 612, 76, 96, 10, WHITE, ow=6)
    rect(322, 646, 76, 34, RED)
    ellipse(360, 612, 38, 12, BROWN)
    outlined_ellipse(318, 676, 34, 42, ORANGE, ow=6)
    for i in range(3):
        line(300 + i * 16, 648, 300 + i * 16, 690, 6, ORANGE_D)
    # steam curls rising from the cup
    for x in (346, 374):
        line(x, 596, x - 8, 574, 6, (200, 230, 235))
        line(x - 8, 574, x + 6, 552, 6, (200, 230, 235))
        line(x + 6, 552, x - 4, 532, 6, (200, 230, 235))
    # right arm reaching to the scanner
    line(660, 600, 768, 668, 62, INK)
    line(660, 600, 768, 668, 48, TEAL)
    # scanner plate with red glow
    outlined_rrect(716, 690, 150, 26, 8, GREY_D, ow=5)
    ellipse(791, 694, 62, 12, RED)
    # fish can under the paw, barcode stripes facing us
    outlined_rrect(748, 606, 92, 88, 10, BLUE, ow=6)
    rect(748, 640, 92, 40, WHITE)
    for i in range(7):
        rect(758 + i * 11, 646, 5 if i % 2 else 8, 28, INK)
    ellipse(794, 622, 26, 13, YELLOW)
    poly([(816, 622), (836, 610), (836, 634)], YELLOW)
    # paw pressing down on the can
    outlined_ellipse(782, 606, 52, 34, ORANGE, ow=6)
    for i in range(4):
        line(748 + i * 22, 588, 748 + i * 22, 616, 6, ORANGE_D)
    ellipse(782, 618, 16, 10, PINK)  # toe bean peeking over the can
    # scan beams
    for dx in (-40, 0, 40):
        line(791 + dx, 690, 791 + dx, 656, 5, RED)
    # tiny mouse customer on the counter, holding up a coin
    ellipse(922, 706, 58, 16, (0, 0, 0))
    line(962, 676, 1010, 640, 8, PINK)       # tail
    outlined_ellipse(918, 648, 52, 58, GREY, ow=6)
    ellipse(918, 668, 30, 36, WHITE)
    outlined_ellipse(884, 584, 24, 24, GREY, ow=5)
    outlined_ellipse(950, 584, 24, 24, GREY, ow=5)
    circle(884, 584, 12, PINK)
    circle(950, 584, 12, PINK)
    outlined_ellipse(918, 606, 40, 34, GREY, ow=6)
    circle(902, 600, 7, INK)
    circle(934, 600, 7, INK)
    circle(918, 620, 8, PINK)
    line(886, 618, 852, 612, 4, WHITE)
    line(950, 618, 984, 612, 4, WHITE)
    # arm up with the coin
    line(876, 646, 838, 612, 16, GREY_D)
    outlined_ellipse(830, 600, 24, 24, YELLOW, ow=5)
    circle(830, 600, 12, ORANGE)
    # cheese wedge the mouse is buying, beside it
    poly([(856, 706), (928, 706), (928, 656)], INK)
    poly([(864, 700), (920, 700), (920, 666)], YELLOW)
    circle(902, 688, 8, ORANGE)
    circle(884, 696, 5, ORANGE)


def downsample():
    out = bytearray(1024 * 1024 * 3)
    for y in range(1024):
        for x in range(1024):
            acc = [0, 0, 0]
            for dy in range(SS):
                base = ((y * SS + dy) * W + x * SS) * 3
                for dx in range(SS):
                    i = base + dx * 3
                    acc[0] += PX[i]
                    acc[1] += PX[i + 1]
                    acc[2] += PX[i + 2]
            o = (y * 1024 + x) * 3
            n = SS * SS
            out[o] = acc[0] // n
            out[o + 1] = acc[1] // n
            out[o + 2] = acc[2] // n
    return bytes(out)


def write_png(path, rgb):
    raw = bytearray()
    stride = 1024 * 3
    for y in range(1024):
        raw.append(0)
        raw.extend(rgb[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", 1024, 1024, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    draw_background()
    draw_cat_body()
    draw_cat_head()
    draw_counter_and_till()
    draw_paws_and_customer()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    size = write_png(path, downsample())
    print(f"wrote {path} 1024x1024 {size} bytes")


if __name__ == "__main__":
    main()
