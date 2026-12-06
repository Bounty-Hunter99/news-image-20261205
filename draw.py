#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — front-page engine v4.

Layout studied from the top of the make.fun daily news-image
leaderboards: navy masthead with a dated-stories box, a red UTC
strip with exact times, a big-number stats row, hero cards with
large drawn scenes + WHY IT MATTERS + verification tags, small
cards, a numbered-pin map with a Middle East zoom, a numbered
also-list, and a DATE CHECK strip naming the earlier-day stories
deliberately left out. All artwork is drawn here in code.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
img = Image.new("RGB", (W, H), (247, 243, 234))
d = ImageDraw.Draw(img)

NAVY = (13, 33, 64)
RED = (185, 28, 28)
INK = (17, 24, 39)
GREY = (90, 100, 115)
CARD = (255, 255, 255)
LINE = (209, 213, 219)
GOLD = (180, 120, 20)
TEAL = (13, 118, 110)
GREEN = (21, 128, 61)
PURPLE = (109, 40, 217)
ORANGE = (194, 65, 12)
SKY = (191, 219, 254)
SAND = (240, 234, 214)


def font(path, size):
    return ImageFont.truetype(path, int(size))


def serif_b(s):
    return font("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", s)


def sans(s):
    return font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)


def sans_b(s):
    return font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, fnt, color, max_w, leading, max_lines=99):
    lines = wrap(text, fnt, max_w)[:max_lines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=fnt, fill=color)
    return y + len(lines) * leading


# ---------------- big scenes (drawn, original) ----------------

def _grad(x, y, w, h, c1, c2, bands=14):
    for i in range(bands):
        t = i / (bands - 1)
        c = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
        d.rectangle([x, y + h * i / bands, x + w, y + h * (i + 1) / bands + 1], fill=c)


def _person(cx, cy, s=1.0, color=(17, 24, 39)):
    d.ellipse([cx - 3 * s, cy - 8 * s, cx + 3 * s, cy - 2 * s], fill=color)
    d.line([cx, cy - 2 * s, cx, cy + 5 * s], fill=color, width=max(1, int(2 * s)))
    d.line([cx, cy + 5 * s, cx - 3 * s, cy + 10 * s], fill=color, width=max(1, int(1.5 * s)))
    d.line([cx, cy + 5 * s, cx + 3 * s, cy + 10 * s], fill=color, width=max(1, int(1.5 * s)))


def _sky(x, y, w, h, top=SKY, bottom=SAND):
    _grad(x, y, w, h * 0.62, top, tuple(min(255, c + 40) for c in top))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=bottom)


def _sun(x, y, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 204, 21), outline=GOLD)


def _flame(cx, cy, s=1.0):
    d.polygon([(cx, cy - 16 * s), (cx + 8 * s, cy + 2 * s), (cx - 8 * s, cy + 2 * s)], fill=RED)
    d.polygon([(cx, cy - 8 * s), (cx + 4 * s, cy + 2 * s), (cx - 4 * s, cy + 2 * s)], fill=(249, 115, 22))
    d.ellipse([cx - 3 * s, cy - 2 * s, cx + 3 * s, cy + 3 * s], fill=(250, 204, 21))


def sc_flame_city(x, y, w, h):
    _grad(x, y, w, h, (10, 15, 40), (70, 45, 60))
    d.ellipse([x + w * 0.84, y + 6, x + w * 0.84 + 13, y + 19], fill=(241, 245, 249))
    d.ellipse([x + w * 0.84 + 4, y + 4, x + w * 0.84 + 15, y + 15], fill=(30, 30, 60))
    for i in range(8):
        bx = x + 2 + i * (w - 4) / 8
        bh = h * (0.36 + 0.14 * ((i * 5) % 3) / 2)
        d.rectangle([bx, y + h - bh - 6, bx + (w - 4) / 8 - 2, y + h], fill=(30, 41, 72))
    for i in range(7):
        bx = x + 4 + i * (w - 8) / 7
        bh = h * (0.28 + 0.16 * ((i * 7) % 3) / 2)
        d.rectangle([bx, y + h - bh, bx + (w - 8) / 7 - 3, y + h], fill=(12, 18, 38))
        for wy in range(5):
            for wx in range(3):
                if (i * 3 + wy * 2 + wx) % 4:
                    d.rectangle([bx + 3 + wx * 6, y + h - bh + 4 + wy * 7, bx + 6 + wx * 6, y + h - bh + 7 + wy * 7], fill=(250, 204, 21))
    tx = x + w * 0.58
    d.rectangle([tx, y + h * 0.3, tx + 16, y + h], fill=(12, 18, 38))
    for wy in range(6):
        d.rectangle([tx + 3, y + h * 0.34 + wy * 8, tx + 6, y + h * 0.34 + 3 + wy * 8], fill=(250, 204, 21))
        d.rectangle([tx + 9, y + h * 0.34 + wy * 8, tx + 12, y + h * 0.34 + 3 + wy * 8], fill=(250, 204, 21))
    for sx, sy, sr in [(0.62, 0.2, 8), (0.68, 0.13, 11), (0.3, 0.3, 7)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr, y + h * sy + sr], fill=(100, 116, 139))
    _flame(tx + 8, y + h * 0.3, 1.7)
    _flame(x + w * 0.3, y + h * 0.55, 1.2)
    _flame(x + w * 0.85, y + h * 0.6, 0.9)
    d.rectangle([x, y + h - 3, x + w, y + h], fill=(5, 8, 20))


def sc_tanker(x, y, w, h):
    _grad(x, y, w, h * 0.55, (254, 215, 170), (249, 168, 120))
    _grad(x, y + h * 0.55, w, h * 0.45, (14, 116, 144), (8, 70, 100))
    _sun(x + w * 0.85, y + 15, 9)
    for i in range(4):
        d.line([x + w * 0.78, y + h * 0.6 + i * 6, x + w * 0.92, y + h * 0.6 + i * 6], fill=(253, 224, 71), width=2)
    for i in range(3):
        bx = x + 8 + i * (w - 16) / 3
        by = y + h * 0.52
        bw = (w - 16) / 3 - 6
        d.polygon([(bx, by), (bx + bw, by), (bx + bw - 6, by + 9), (bx + 5, by + 9)], fill=(23, 32, 48))
        d.rectangle([bx + bw * 0.55, by - 10, bx + bw * 0.8, by], fill=(23, 32, 48))
        d.rectangle([bx + bw * 0.6, by - 8, bx + bw * 0.75, by - 5], fill=(186, 230, 253))
        d.rectangle([bx + bw * 0.15, by - 5, bx + bw * 0.45, by], fill=(51, 65, 85))
        d.ellipse([bx + bw * 0.42, by - 20, bx + bw * 0.42 + 10, by - 10], fill=(100, 116, 139))
        _flame(bx + bw * 0.3, by - 8, 1.0)
        _flame(bx + bw * 0.68, by - 14, 0.8)
    for i in range(4):
        d.arc([x + 4 + i * (w - 8) / 4, y + h - 11, x + (w - 8) / 4 + i * (w - 8) / 4, y + h - 1], 0, 180, fill=(186, 230, 253), width=2)


def sc_parliament(x, y, w, h):
    _grad(x, y, w, h * 0.7, (191, 219, 254), (224, 242, 254))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=SAND)
    _sun(x + w * 0.88, y + 13, 8)
    gy = y + h - 14
    bx = x + w * 0.1
    bw = w * 0.56
    d.rectangle([bx - 4, gy - 3, bx + bw + 4, gy], fill=(203, 213, 225))
    d.rectangle([bx, gy - h * 0.36, bx + bw, gy - 3], fill=(248, 250, 252), outline=(148, 163, 184))
    for i in range(6):
        cx = bx + 8 + i * (bw - 16) / 5
        d.rectangle([cx, gy - h * 0.3, cx + 5, gy - 6], fill=NAVY)
        d.rectangle([cx - 1, gy - h * 0.32, cx + 6, gy - h * 0.3], fill=(148, 163, 184))
    d.polygon([(bx - 6, gy - h * 0.36), (bx + bw / 2, gy - h * 0.6), (bx + bw + 6, gy - h * 0.36)], fill=(248, 250, 252), outline=(148, 163, 184))
    d.ellipse([bx + bw / 2 - 4, gy - h * 0.47, bx + bw / 2 + 4, gy - h * 0.47 + 8], fill=NAVY)
    d.line([bx + bw / 2, gy - h * 0.6, bx + bw / 2, gy - h * 0.74], fill=INK, width=2)
    d.polygon([(bx + bw / 2, gy - h * 0.74), (bx + bw / 2 + 13, gy - h * 0.68), (bx + bw / 2, gy - h * 0.62)], fill=RED)
    cx = x + w * 0.83
    d.ellipse([cx - 13, y + h * 0.26, cx + 13, y + h * 0.26 + 26], outline=RED, width=3, fill=(255, 255, 255))
    d.line([cx, y + h * 0.26 + 13, cx, y + h * 0.26 + 4], fill=RED, width=2)
    d.line([cx, y + h * 0.26 + 13, cx + 7, y + h * 0.26 + 13], fill=INK, width=2)
    for px in (0.2, 0.3, 0.42, 0.55):
        _person(x + w * px, y + h - 10, 0.8)


def sc_knesset(x, y, w, h):
    sc_parliament(x, y, w, h)
    gy = y + h - 14
    d.rectangle([x + w * 0.74, gy - 24, x + w * 0.74 + 9, gy], fill=NAVY)
    d.rectangle([x + w * 0.74 + 12, gy - 24, x + w * 0.74 + 21, gy], fill=RED)
    d.text((x + w * 0.74 + 10, gy - 28), "27-27", font=sans_b(8.5), fill=NAVY, anchor="mm")


def sc_ballot(x, y, w, h):
    _sky(x, y, w, h, top=(254, 249, 195), bottom=SAND)
    cols = [(250, 204, 21), (59, 130, 246), (239, 68, 68)]
    for i, c in enumerate(cols):
        bx = x + 12 + i * (w - 24) / 3
        by = y + h * 0.34
        d.rounded_rectangle([bx, by, bx + (w - 24) / 3 - 6, y + h - 16], 4, fill=c, outline=INK)
        d.ellipse([bx + (w - 24) / 6 - 8, by + 4, bx + (w - 24) / 6 + 8, by + 16], fill=(255, 255, 255), outline=INK)
        d.text((bx + (w - 24) / 6, by + 26), "●", font=sans(9), fill=(255, 255, 255), anchor="mm")
    d.ellipse([x + w * 0.44, y + 6, x + w * 0.44 + 11, y + 17], fill=(255, 255, 255), outline=INK)
    for px in (0.18, 0.3, 0.62, 0.74, 0.86):
        cx = x + w * px
        d.ellipse([cx - 3, y + h - 14, cx + 3, y + h - 8], fill=INK)
        d.line([cx, y + h - 8, cx, y + h - 2], fill=INK, width=2)
    d.text((x + w / 2, y + h - 4), "1 MARBLE = 1 VOTE", font=sans_b(8), fill=INK, anchor="mm")


def sc_dam(x, y, w, h):
    _grad(x, y, w, h * 0.62, (15, 23, 60), (40, 50, 90))
    _grad(x, y + h * 0.62, w, h * 0.38, (14, 116, 144), (8, 70, 100))
    d.ellipse([x + w * 0.1, y + 6, x + w * 0.1 + 11, y + 17], fill=(241, 245, 249))
    gy = y + h - 8
    px = x + w * 0.78
    d.line([px, gy, px + 5, y + h * 0.2], fill=(148, 163, 184), width=2)
    d.line([px + 12, gy, px + 7, y + h * 0.2], fill=(148, 163, 184), width=2)
    d.line([px - 8, y + h * 0.26, px + 20, y + h * 0.26], fill=(148, 163, 184), width=2)
    d.line([px - 6, y + h * 0.4, px + 18, y + h * 0.4], fill=(148, 163, 184), width=2)
    d.line([x + 6, y + h * 0.3, px - 8, y + h * 0.26], fill=(203, 213, 225), width=1)
    d.line([x + 6, y + h * 0.44, px - 6, y + h * 0.4], fill=(203, 213, 225), width=1)
    d.rectangle([x + 6, gy - h * 0.34, x + w * 0.62, gy - h * 0.24], fill=(148, 163, 184))
    for i in range(4):
        gx = x + 12 + i * (w * 0.62 - 16) / 4
        d.rectangle([gx, gy - h * 0.24, gx + 8, gy - h * 0.1], fill=(100, 116, 139))
        d.arc([gx - 4, gy - h * 0.12, gx + 12, gy - 2], 0, 180, fill=(186, 230, 253), width=2)
    _flame(x + w * 0.45, y + h * 0.28, 1.2)
    _flame(x + w * 0.2, y + h * 0.2, 1.0)
    d.line([x + w * 0.04, y + 4, x + w * 0.2, y + h * 0.18], fill=(253, 224, 71), width=2)
    d.line([x + w * 0.66, y + 4, x + w * 0.45, y + h * 0.26], fill=(253, 224, 71), width=2)
    d.ellipse([x + w * 0.44, y + h * 0.12, x + w * 0.44 + 9, y + h * 0.12 + 9], fill=(100, 116, 139))


def sc_mine(x, y, w, h):
    _grad(x, y, w, h * 0.6, (254, 215, 170), (253, 186, 116))
    _sun(x + w * 0.86, y + 13, 8)
    d.polygon([(x, y + h), (x + w * 0.34, y + h * 0.3), (x + w * 0.62, y + h)], fill=(146, 100, 52))
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.7, y + h * 0.42), (x + w, y + h)], fill=(110, 72, 36))
    d.polygon([(x + w * 0.34, y + h * 0.3), (x + w * 0.4, y + h * 0.42), (x + w * 0.3, y + h * 0.44)], fill=(180, 130, 70))
    d.rectangle([x + w * 0.3, y + h - 24, x + w * 0.44, y + h - 4], fill=(30, 20, 10))
    d.rectangle([x + w * 0.3, y + h - 26, x + w * 0.44, y + h - 22], fill=(90, 60, 30))
    for tx in (0.55, 0.72):
        d.rectangle([x + w * tx, y + h - 14, x + w * tx + 22, y + h - 6], fill=(71, 85, 105))
        d.rectangle([x + w * tx + 15, y + h - 19, x + w * tx + 22, y + h - 14], fill=(71, 85, 105))
        d.ellipse([x + w * tx + 3, y + h - 8, x + w * tx + 9, y + h - 2], fill=INK)
        d.ellipse([x + w * tx + 14, y + h - 8, x + w * tx + 20, y + h - 2], fill=INK)
    d.polygon([(x + w * 0.08, y + h - 4), (x + w * 0.14, y + h - 16), (x + w * 0.2, y + h - 4)], fill=(248, 250, 252))
    d.line([x + w * 0.34, y + h * 0.3, x + w * 0.34, y + h * 0.16], fill=INK, width=2)
    d.polygon([(x + w * 0.34, y + h * 0.16), (x + w * 0.34 + 12, y + h * 0.2), (x + w * 0.34, y + h * 0.24)], fill=RED)
    _person(x + w * 0.5, y + h - 10, 0.8)
    _person(x + w * 0.88, y + h - 10, 0.8)


def sc_gavel(x, y, w, h):
    _grad(x, y, w, h, (226, 232, 240), (203, 213, 225))
    for i in range(4):
        cx = x + 10 + i * (w - 20) / 3
        d.rectangle([cx, y + 8, cx + 7, y + h - 20], fill=(248, 250, 252), outline=(148, 163, 184))
        d.rectangle([cx - 2, y + 6, cx + 9, y + 10], fill=(148, 163, 184))
    fx = x + w * 0.8
    d.rectangle([fx, y + 8, fx + 22, y + 22], fill=(248, 250, 252), outline=INK)
    for i in range(3):
        d.rectangle([fx, y + 8 + i * 5, fx + 22, y + 10 + i * 5], fill=RED)
    d.rectangle([fx, y + 8, fx + 9, y + 15], fill=NAVY)
    gy = y + h - 12
    d.rectangle([x + w * 0.14, gy - 8, x + w * 0.86, gy], fill=(90, 55, 25))
    d.rectangle([x + w * 0.14, gy - 10, x + w * 0.86, gy - 8], fill=(120, 72, 30))
    d.line([x + w * 0.6, y + h * 0.24, x + w * 0.4, gy - 16], fill=(90, 55, 25), width=6)
    d.rounded_rectangle([x + w * 0.54, y + h * 0.12, x + w * 0.74, y + h * 0.3], 3, fill=(120, 72, 30), outline=INK)
    d.line([x + w * 0.58, y + h * 0.16, x + w * 0.7, y + h * 0.16], fill=(180, 120, 60), width=2)
    for px in (0.24, 0.32, 0.4, 0.48):
        _person(x + w * px, gy - 8, 0.9)
    d.text((x + w * 0.32, y + 12), "FORT HOOD · TEXAS", font=sans_b(9), fill=NAVY, anchor="mm")


def sc_f1(x, y, w, h):
    _sky(x, y, w, h, top=(254, 215, 170), bottom=(71, 85, 105))
    gy = y + h - 10
    d.rectangle([x, gy - 4, x + w, gy], fill=(51, 65, 85))
    for i in range(6):
        d.rectangle([x + 6 + i * w / 6, gy - 3, x + 16 + i * w / 6, gy - 1], fill=(255, 255, 255))
    cx, cy = x + w * 0.42, gy - 16
    d.polygon([(cx - 30, cy + 8), (cx + 26, cy + 8), (cx + 18, cy), (cx - 8, cy), (cx - 14, cy - 7), (cx - 26, cy - 2)], fill=RED)
    d.rectangle([cx - 34, cy - 12, cx - 28, cy + 4], fill=INK)
    for wx in (cx - 20, cx + 16):
        d.ellipse([wx - 6, cy + 4, wx + 6, cy + 16], fill=INK)
        d.ellipse([wx - 2, cy + 8, wx + 2, cy + 12], fill=(148, 163, 184))
    for i in range(4):
        for j in range(2):
            if (i + j) % 2 == 0:
                d.rectangle([x + w - 34 + i * 7, y + 6 + j * 7, x + w - 27 + i * 7, y + 13 + j * 7], fill=INK)
    d.text((x + 14, y + 12), "P1", font=sans_b(13), fill=RED)


def sc_flood(x, y, w, h):
    _sky(x, y, w, h, top=(147, 197, 253), bottom=(37, 99, 235))
    for i in range(3):
        bx = x + 10 + i * (w - 20) / 3
        d.rectangle([bx, y + h * 0.3, bx + 26, y + h * 0.55], fill=(255, 255, 255))
        d.polygon([(bx - 3, y + h * 0.3), (bx + 13, y + h * 0.16), (bx + 29, y + h * 0.3)], fill=RED)
    d.rectangle([x + w * 0.36, y + h * 0.62, x + w * 0.36 + 30, y + h * 0.62 + 9], fill=RED)
    d.ellipse([x + w * 0.36 + 4, y + h * 0.62 + 7, x + w * 0.36 + 11, y + h * 0.62 + 14], fill=INK)
    d.ellipse([x + w * 0.36 + 19, y + h * 0.62 + 7, x + w * 0.36 + 26, y + h * 0.62 + 14], fill=INK)
    for i in range(4):
        d.arc([x + 4 + i * (w - 8) / 4, y + h - 12, x + (w - 8) / 4 + i * (w - 8) / 4, y + h - 2], 0, 180, fill=(191, 219, 254), width=2)
    for i in range(8):
        d.line([x + 8 + i * w / 8, y + 4, x + 5 + i * w / 8, y + 12], fill=(37, 99, 235), width=1)


def sc_heat(x, y, w, h):
    _sky(x, y, w, h, top=(254, 215, 170), bottom=(254, 243, 199))
    _sun(x + w * 0.3, y + h * 0.34, 13)
    tx = x + w * 0.68
    d.rounded_rectangle([tx - 5, y + 8, tx + 5, y + h - 14], 5, outline=INK, fill=(255, 255, 255))
    d.rectangle([tx - 3, y + h * 0.3, tx + 3, y + h - 16], fill=RED)
    d.ellipse([tx - 7, y + h - 18, tx + 7, y + h - 4], fill=RED, outline=INK)
    d.text((x + w * 0.3, y + h - 8), "40°C", font=sans_b(12), fill=RED, anchor="mm")


def sc_stars(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    pts = [(0.15, 0.3), (0.3, 0.55), (0.45, 0.25), (0.6, 0.6), (0.75, 0.35), (0.85, 0.65), (0.5, 0.45), (0.25, 0.75), (0.68, 0.8)]
    for px, py in pts:
        cx, cy = x + w * px, y + h * py
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(250, 204, 21))
    d.line([(x + w * p[0], y + h * p[1]) for p in pts[:5]], fill=(147, 197, 253), width=1)
    d.ellipse([x + w * 0.8, y + 6, x + w * 0.8 + 12, y + 18], fill=(226, 232, 240))


def sc_chart(x, y, w, h):
    _sky(x, y, w, h, top=(254, 226, 226), bottom=(255, 255, 255))
    pts = [(0.08, 0.25), (0.28, 0.35), (0.45, 0.3), (0.62, 0.55), (0.8, 0.7), (0.92, 0.85)]
    d.line([(x + w * p[0], y + h * p[1]) for p in pts], fill=RED, width=3)
    for p in pts:
        d.ellipse([x + w * p[0] - 2, y + h * p[1] - 2, x + w * p[0] + 2, y + h * p[1] + 2], fill=RED)
    d.text((x + w * 0.5, y + 10), "-25.6%", font=sans_b(11), fill=RED, anchor="mm")


def sc_lock(x, y, w, h):
    _sky(x, y, w, h, top=(226, 232, 240), bottom=SAND)
    cx = x + w / 2
    d.arc([cx - 12, y + h * 0.18, cx + 12, y + h * 0.5], 180, 360, fill=INK, width=4)
    d.rounded_rectangle([cx - 17, y + h * 0.42, cx + 17, y + h - 8], 4, fill=NAVY)
    d.ellipse([cx - 4, y + h * 0.55, cx + 4, y + h * 0.55 + 8], fill=(250, 204, 21))
    d.line([cx - 20, y + h * 0.4, cx + 20, y + h * 0.75], fill=RED, width=3)


def sc_rocket(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    cx = x + w * 0.45
    d.polygon([(cx, y + 8), (cx + 9, y + h * 0.45), (cx - 9, y + h * 0.45)], fill=(226, 232, 240))
    d.rectangle([cx - 9, y + h * 0.45, cx + 9, y + h * 0.62], fill=(148, 163, 184))
    d.polygon([(cx - 9, y + h * 0.62), (cx + 9, y + h * 0.62), (cx, y + h * 0.82)], fill=(249, 115, 22))
    d.ellipse([cx - 3, y + h * 0.3, cx + 3, y + h * 0.3 + 6], fill=NAVY)
    ax, ay = x + w * 0.78, y + h * 0.35
    d.ellipse([ax - 10, ay - 8, ax + 10, ay + 8], fill=(120, 90, 60))
    d.ellipse([ax - 4, ay - 3, ax + 1, ay + 2], fill=(90, 65, 40))
    for px, py in [(0.15, 0.2), (0.85, 0.7), (0.2, 0.8)]:
        d.ellipse([x + w * px - 2, y + h * py - 2, x + w * px + 2, y + h * py + 2], fill=(250, 204, 21))


def sc_pill(x, y, w, h):
    _sky(x, y, w, h, top=(209, 250, 229), bottom=(255, 255, 255))
    cx, cy = x + w / 2, y + h / 2
    d.rounded_rectangle([cx - 26, cy - 10, cx + 26, cy + 10], 10, fill=(255, 255, 255), outline=TEAL, width=2)
    d.rectangle([cx, cy - 10, cx + 26, cy + 10], fill=TEAL)
    d.line([cx - 14, cy, cx + 14, cy], fill=INK, width=2)
    d.line([cx, cy - 14, cx, cy + 14], fill=INK, width=2)


def sc_atom(x, y, w, h):
    _sky(x, y, w, h, top=(254, 226, 226), bottom=SAND)
    cx, cy = x + w / 2, y + h / 2
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    for a in (0, 60, 120):
        d.ellipse([cx - 22, cy - 8, cx + 22, cy + 8], outline=NAVY, width=2)
    _flame(cx + 24, cy - 14, 0.9)


def sc_tent(x, y, w, h):
    _sky(x, y, w, h, top=(147, 197, 253), bottom=(37, 99, 235))
    for i in range(3):
        bx = x + 8 + i * (w - 16) / 3
        by = y + h * 0.55
        d.polygon([(bx, by), (bx + 14, by - 16), (bx + 28, by)], fill=(255, 255, 255))
        d.polygon([(bx + 10, by), (bx + 14, by - 8), (bx + 18, by)], fill=NAVY)
    for i in range(4):
        d.arc([x + 4 + i * (w - 8) / 4, y + h - 12, x + (w - 8) / 4 + i * (w - 8) / 4, y + h - 2], 0, 180, fill=(191, 219, 254), width=2)
    d.line([x + w * 0.2, y + 4, x + w * 0.17, y + 12], fill=(37, 99, 235), width=1)
    d.line([x + w * 0.6, y + 4, x + w * 0.57, y + 12], fill=(37, 99, 235), width=1)


def sc_car(x, y, w, h):
    _sky(x, y, w, h, top=(226, 232, 240), bottom=(100, 116, 139))
    gy = y + h - 8
    d.rectangle([x + w * 0.2, gy - 18, x + w * 0.8, gy - 6], fill=(30, 41, 59))
    d.rectangle([x + w * 0.34, gy - 28, x + w * 0.64, gy - 18], fill=(30, 41, 59))
    for wx in (0.3, 0.68):
        d.ellipse([x + w * wx - 6, gy - 10, x + w * wx + 6, gy + 2], fill=INK)
    d.polygon([(x + w * 0.5, y + 6), (x + w * 0.56, y + 16), (x + w * 0.44, y + 16)], fill=RED)


def sc_ball(x, y, w, h):
    _sky(x, y, w, h, top=(187, 247, 208), bottom=(22, 163, 74))
    d.line([x, y + h * 0.7, x + w, y + h * 0.7], fill=(255, 255, 255), width=2)
    d.ellipse([x + w * 0.42, y + h * 0.3, x + w * 0.42 + 18, y + h * 0.3 + 18], fill=(255, 255, 255), outline=INK)
    d.polygon([(x + w * 0.42 + 9, y + h * 0.3 + 6), (x + w * 0.42 + 14, y + h * 0.3 + 11), (x + w * 0.42 + 4, y + h * 0.3 + 11)], fill=INK)


def sc_chess(x, y, w, h):
    _sky(x, y, w, h, top=(254, 249, 195), bottom=SAND)
    bx, by = x + w * 0.22, y + h * 0.3
    sq = (w * 0.56) / 4
    for i in range(4):
        for j in range(3):
            d.rectangle([bx + i * sq, by + j * sq * 0.7, bx + (i + 1) * sq, by + (j + 1) * sq * 0.7], fill=INK if (i + j) % 2 else (255, 255, 255))
    d.text((x + w * 0.3, y + h * 0.42), "♞", font=sans_b(16), fill=RED)
    d.text((x + w * 0.62, y + h * 0.42), "♟", font=sans_b(16), fill=NAVY)
    d.text((x + w / 2, y + 10), "5½–3½", font=sans_b(11), fill=NAVY, anchor="mm")


def sc_plane(x, y, w, h):
    _sky(x, y, w, h, top=(191, 219, 254), bottom=(255, 255, 255))
    cx, cy = x + w * 0.5, y + h * 0.45
    d.polygon([(cx - 26, cy + 4), (cx + 24, cy + 4), (cx + 30, cy - 2), (cx - 14, cy - 2)], fill=(226, 232, 240), outline=INK)
    d.polygon([(cx - 4, cy - 2), (cx + 8, cy - 14), (cx + 14, cy - 2)], fill=RED)
    d.polygon([(cx - 24, cy - 2), (cx - 30, cy - 12), (cx - 18, cy - 2)], fill=NAVY)
    for i in range(4):
        d.ellipse([cx - 12 + i * 8, cy, cx - 9 + i * 8, cy + 3], fill=NAVY)
    d.line([x + 8, y + h - 8, x + w - 8, y + h - 8], fill=GREY, width=2)
    d.text((x + w / 2, y + h - 4), "5–10 DEC", font=sans_b(8), fill=RED, anchor="mm")


SCENES = {
    "flame": sc_flame_city, "tanker": sc_tanker, "parliament": sc_parliament,
    "ballot": sc_ballot, "dam": sc_dam, "mine": sc_mine, "gavel": sc_gavel,
    "f1": sc_f1, "flood": sc_flood, "heat": sc_heat, "stars": sc_stars,
    "chart": sc_chart, "lock": sc_lock, "rocket": sc_rocket, "pill": sc_pill,
    "atom": sc_atom, "tent": sc_tent, "car": sc_car, "ball": sc_ball,
    "chess": sc_chess, "plane": sc_plane, "knesset": sc_knesset,
}

TAG_COLORS = {
    "CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": ORANGE,
    "CLAIM": PURPLE, "SCHEDULED": TEAL, "COUNTING": GOLD,
    "DEADLINE": RED, "TODAY": TEAL,
}


def tag(x, y, text):
    fnt = sans_b(9)
    tw = d.textlength(text, font=fnt) + 10
    d.rounded_rectangle([x, y, x + tw, y + 15], 3, fill=TAG_COLORS.get(text, NAVY))
    d.text((x + 5, y + 2.5), text, font=fnt, fill=(255, 255, 255))
    return tw


def num_badge(x, y, n, color=RED):
    d.ellipse([x, y, x + 20, y + 20], fill=color, outline=(255, 255, 255), width=2)
    d.text((x + 10, y + 10), str(n), font=sans_b(11), fill=(255, 255, 255), anchor="mm")


def hero_card(x, y, w, h, s, n):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=CARD, outline=LINE)
    SCENES[s["scene"]](x + 4, y + 4, w - 8, 96)
    num_badge(x + 8, y + 8, n)
    d.rectangle([x + 4, y + 100, x + w - 4, y + 122], fill=RED)
    d.text((x + w / 2, y + 111), s["banner"], font=sans_b(12.5), fill=(255, 255, 255), anchor="mm")
    cy = y + 128
    d.text((x + 10, cy), s["region"], font=sans_b(11), fill=RED)
    cy = text_block(x + 10, cy + 15, s["headline"], serif_b(19), INK, w - 20, 20, 2)
    text_block(x + 10, cy + 3, s["summary"], sans(12), INK, w - 20, 13.5, 2)
    wy = y + h - 46
    d.line([x + 10, wy, x + 10, wy + 26], fill=RED, width=3)
    text_block(x + 16, wy, "WHY IT MATTERS " + s["why"], sans(11.5), INK, w - 26, 13.5, 2)
    d.text((x + 10, y + h - 18), s["source"], font=sans(10.5), fill=GREY)
    tw = d.textlength(s["tag"], font=sans_b(9)) + 10
    tag(x + w - tw - 8, y + h - 20, s["tag"])


def small_card(x, y, w, h, s, n):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=CARD, outline=LINE)
    SCENES[s["scene"]](x + 3, y + 3, w - 6, 34)
    num_badge(x + 6, y + 6, n)
    if s.get("banner"):
        bf = sans_b(8.5)
        bw = d.textlength(s["banner"], font=bf) + 10
        d.rectangle([x + w - bw - 3, y + 3, x + w - 3, y + 18], fill=RED)
        d.text((x + w - bw + 2, y + 5.5), s["banner"], font=bf, fill=(255, 255, 255))
    cy = y + 41
    d.text((x + 8, cy), s["region"], font=sans_b(9.5), fill=RED)
    cy = text_block(x + 8, cy + 12, s["headline"], serif_b(13.5), INK, w - 16, 14.5, 2)
    text_block(x + 8, cy + 1, s["summary"], sans(10), GREY, w - 16, 11, 1)
    d.text((x + 8, y + h - 14), s["source"], font=sans(9), fill=GREY)
    tw = d.textlength(s["tag"], font=sans_b(9)) + 10
    tag(x + w - tw - 6, y + h - 17, s["tag"])


CONTINENTS = [
    [(22, 26), (52, 14), (84, 22), (90, 44), (66, 58), (40, 52), (26, 40)],
    [(58, 62), (82, 58), (92, 78), (76, 104), (64, 88)],
    [(142, 20), (168, 12), (184, 26), (172, 42), (150, 40), (140, 30)],
    [(146, 46), (180, 42), (190, 66), (172, 96), (154, 84), (144, 62)],
    [(188, 16), (252, 10), (286, 30), (268, 56), (228, 62), (202, 44), (188, 30)],
    [(250, 78), (288, 74), (296, 92), (268, 102), (252, 92)],
]


def draw_map(x, y, w, h, pins, labels=()):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=(219, 234, 254), outline=LINE)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED", font=sans_b(11), fill=NAVY)
    d.text((x + w - 8 - d.textlength("pins = story numbers", font=sans(9)), y + 7), "pins = story numbers", font=sans(9), fill=GREY)
    sx, sy = w / 308, (h - 40) / 110
    for pts in CONTINENTS:
        d.polygon([(x + 4 + px * sx, y + 22 + py * sy) for px, py in pts], fill=(187, 247, 208), outline=TEAL)
    for i, (px, py, color) in enumerate(pins):
        cx, cy = x + 4 + px * sx, y + 22 + py * sy
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color, outline=(255, 255, 255))
        d.text((cx, cy), str(i + 1), font=sans_b(8.5), fill=(255, 255, 255), anchor="mm")
    for px, py, label in labels:
        d.text((x + 4 + px * sx, y + 22 + py * sy), label, font=sans_b(8), fill=NAVY)
    # Middle East zoom inset
    zx, zy, zw, zh = x + w - 118, y + h - 74, 110, 66
    d.rounded_rectangle([zx, zy, zx + zw, zy + zh], 4, fill=(254, 249, 195), outline=GOLD)
    d.text((zx + 5, zy + 3), "LEVANT & GULF", font=sans_b(8), fill=GOLD)
    for i, (px, py, color) in enumerate(pins):
        if 180 <= px <= 235 and 35 <= py <= 60:
            cx = zx + 8 + (px - 180) * (zw - 16) / 55
            cy = zy + 14 + (py - 35) * (zh - 20) / 25
            d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=color, outline=(255, 255, 255))
            d.text((cx, cy), str(i + 1), font=sans_b(8), fill=(255, 255, 255), anchor="mm")


def render(data):
    # masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((24, 8), data["kicker"], font=sans_b(12.5), fill=(250, 204, 21))
    d.text((24, 26), data["date_title"], font=serif_b(46), fill=(255, 255, 255))
    d.text((24, 84), data["subhead"], font=sans(14.5), fill=(191, 219, 254))
    bx = W - 216
    d.rounded_rectangle([bx, 12, W - 24, 104], 8, fill=RED)
    d.text((bx + 96, 20), data["box_top"], font=sans_b(12), fill=(255, 255, 255), anchor="mm")
    d.text((bx + 96, 46), data["box_big"], font=serif_b(34), fill=(255, 255, 255), anchor="mm")
    d.text((bx + 96, 78), data["box_bottom"], font=sans_b(11), fill=(255, 255, 255), anchor="mm")
    d.text((bx + 96, 93), data["box_note"], font=sans(9.5), fill=(254, 226, 226), anchor="mm")

    # UTC strip
    d.rectangle([0, 118, W, 144], fill=RED)
    d.text((24, 124), data["utc_label"], font=sans_b(11.5), fill=(255, 255, 255))
    ux = 142
    for t, label in data["utc"]:
        d.text((ux, 124), t, font=sans_b(11.5), fill=(254, 226, 226))
        ux += d.textlength(t, font=sans_b(11.5)) + 5
        d.text((ux, 124), label, font=sans(11.5), fill=(255, 255, 255))
        ux += d.textlength(label, font=sans(11.5)) + 14

    # stats row
    sy = 150
    sw = (W - 48 - 5 * 8) / 6
    for i, (big, cap) in enumerate(data["stats"]):
        x = 24 + i * (sw + 8)
        d.rounded_rectangle([x, sy, x + sw, sy + 46], 5, fill=CARD, outline=LINE)
        d.text((x + 8, sy + 3), big, font=serif_b(21), fill=RED)
        text_block(x + 8, sy + 27, cap, sans(9.5), GREY, sw - 14, 10.5, 2)

    # heroes
    hy = 204
    heroes = data["heroes"]
    hw = (W - 48 - (len(heroes) - 1) * 8) / len(heroes)
    for i, s in enumerate(heroes):
        hero_card(24 + i * (hw + 8), hy, hw, 262, s, i + 1)

    # smalls
    smalls = data["smalls"]
    cols = 6 if len(smalls) > 8 else 4
    rows = (len(smalls) + cols - 1) // cols
    sw2 = (W - 48 - (cols - 1) * 8) / cols
    shy = hy + 270
    shh = 112
    for i, s in enumerate(smalls):
        small_card(24 + (i % cols) * (sw2 + 8), shy + (i // cols) * (shh + 8), sw2, shh, s, len(heroes) + i + 1)

    # bottom: map + also
    by = shy + rows * (shh + 8) + 2
    bh = 928 - by
    draw_map(24, by, 372, bh, data["pins"], data.get("labels", ()) )
    ax = 404
    d.rounded_rectangle([ax, by, W - 24, by + bh], 6, fill=NAVY)
    d.text((ax + 10, by + 6), data["also_title"], font=sans_b(13), fill=(250, 204, 21))
    d.text((W - 34 - d.textlength("ALL DATED " + data["date_short"], font=sans_b(9.5)), by + 8), "ALL DATED " + data["date_short"], font=sans_b(9.5), fill=(254, 226, 226))
    also = data["also"]
    arows = (len(also) + 1) // 2
    colw = (W - 24 - ax - 20) / 2
    for i, (region, text, src) in enumerate(also):
        x = ax + 10 + (i // arows) * colw
        y = by + 28 + (i % arows) * ((bh - 34) / arows)
        n = len(heroes) + len(smalls) + i + 1
        d.text((x, y), str(n), font=sans_b(9.5), fill=(250, 204, 21))
        rw = d.textlength(str(n), font=sans_b(9.5)) + 4
        d.text((x + rw, y), region, font=sans_b(9), fill=(147, 197, 253))
        rw += d.textlength(region, font=sans_b(9)) + 4
        text_block(x + rw, y - 1, text + " " + src, sans(9.5), (255, 255, 255), colw - rw - 4, 10, 1)

    # date check
    d.rounded_rectangle([24, 934, W - 24, 976], 5, fill=(254, 249, 195), outline=RED, width=2)
    text_block(34, 939, data["datecheck"], sans(11.5), INK, W - 68, 13.5, 3)

    # footer
    d.text((24, 982), data["footer1"], font=sans(10), fill=GREY)
    d.text((24, 996), data["footer2"], font=sans(10), fill=GREY)

    img.save("entry.png")
    print("saved entry.png")


# ---- DATA: Saturday 5 December 2026 ----
# Sources: Reuters/AP wires, NYT, CNSA, Africa CDC, WHO, F1,
# market data — all 5 Dec 2026.
DATA = {
    "kicker": "THE WORLD IN ONE DAY · EVERY STORY DATED 5 DEC 2026 · TIMES UTC",
    "date_title": "Saturday 5 December 2026",
    "subhead": "Russian strikes kill 12 in Ukraine · Pakistan mine siege ends · Fort Hood gunman executed · Gambia votes",
    "box_top": "DATED STORIES",
    "box_big": "48",
    "box_bottom": "6 CONTINENTS · 13 FIELDS",
    "box_note": "all dated 5 Dec",
    "utc_label": "SATURDAY IN UTC",
    "utc": [
        ("00:29", "Houthi missile down"),
        ("03:59", "Tianwen-2 samples"),
        ("08:00", "Gambia polls"),
        ("12:30", "Chelsea 3-0"),
        ("14:00", "Hadjar pole"),
        ("19:17", "Hasan executed"),
    ],
    "stats": [
        ("12", "killed by Russian strikes (1)"),
        ("8", "hostages killed at Reko Diq (3)"),
        ("1.1M+", "Gambia voters, 7 on ballot (4)"),
        ("28th", "Zaporizhzhia NPP blackout (16)"),
        ("65 yrs", "since last US execution (2)"),
        ("6 days", "SpiceJet flight halt (13)"),
    ],
    "heroes": [
        {"region": "UKRAINE · WAR", "headline": "Russian strikes kill at least 12; power cut all day",
         "summary": "123 drones, 25 missiles; Dnipro dam at Kaniv hit.",
         "why": "Grid strikes leave millions facing winter blackouts.", "source": "5 Dec · Reuters · Al Jazeera", "tag": "CONFIRMED",
         "scene": "dam", "banner": "12 KILLED"},
        {"region": "UNITED STATES · JUSTICE", "headline": "Firing squad executes Fort Hood gunman",
         "summary": "Nidal Hasan killed 13 at Fort Hood in 2009.",
         "why": "First US military execution since 1961.", "source": "5 Dec · AP · BBC", "tag": "CONFIRMED",
         "scene": "gavel", "banner": "1ST SINCE 1961"},
        {"region": "PAKISTAN · SECURITY", "headline": "Reko Diq mine siege ends: 8 hostages dead",
         "summary": "Baloch raid on Barrick camp; 7 gunmen killed.",
         "why": "One of the world's largest untapped copper-gold deposits.", "source": "5 Dec · AP · BBC", "tag": "CONFIRMED",
         "scene": "mine", "banner": "8 HOSTAGES DEAD"},
    ],
    "smalls": [
        {"region": "THE GAMBIA · ELECTION", "headline": "Gambia votes as Barrow seeks third term",
         "summary": "1.1M+ voters, 7 candidates.", "source": "IEC · AP", "tag": "CONFIRMED",
         "scene": "ballot", "banner": "MARBLE VOTE"},
        {"region": "GAZA · HUMANITARIAN", "headline": "Winter storms flood Gaza tent camps",
         "summary": "1.4M in tents; WHO warns.", "source": "WHO · AP", "tag": "REPORTED",
         "scene": "tent", "banner": "TENTS FLOODED"},
        {"region": "SAUDI ARABIA · YEMEN", "headline": "Saudis say Houthi missile downed",
         "summary": "Missile + drone, 00:29.", "source": "Reuters · Al Jazeera", "tag": "REPORTED",
         "scene": "tanker", "banner": "INTERCEPTED"},
        {"region": "QATAR · DIPLOMACY", "headline": "Doha Forum opens with UN's Guterres",
         "summary": "24th forum: 'global trust'.", "source": "QNA · Doha Forum", "tag": "OFFICIAL",
         "scene": "parliament", "banner": "24TH FORUM"},
        {"region": "VENEZUELA · POLITICS", "headline": "Stones thrown at Machado's convoy",
         "summary": "Leader unhurt; Guanare rally.", "source": "Reuters · AFP", "tag": "CONFIRMED",
         "scene": "car", "banner": "LEADER UNHURT"},
        {"region": "IRAN · GULF", "headline": "IRGC says 5 tankers exploded",
         "summary": "Unconfirmed.", "source": "IRGC · AP", "tag": "CLAIM",
         "scene": "tanker", "banner": "IRAN CLAIM"},
        {"region": "UAE · FORMULA 1", "headline": "Hadjar takes first F1 pole",
         "summary": "Beats Antonelli, Russell.", "source": "F1 · Reuters", "tag": "CONFIRMED",
         "scene": "f1", "banner": "MAIDEN POLE"},
        {"region": "ENGLAND · FOOTBALL", "headline": "Chelsea beat 10-man Liverpool 3-0",
         "summary": "Rout at Stamford Bridge.", "source": "Sky · Guardian", "tag": "CONFIRMED",
         "scene": "ball", "banner": "CHE 3-0 LIV"},
        {"region": "AUSTRALIA · WEATHER", "headline": "Fire bans as Sydney nears 40°C",
         "summary": "Extreme NSW fire danger.", "source": "BoM · NSW RFS", "tag": "OFFICIAL",
         "scene": "heat", "banner": "40°C FIRE BAN"},
        {"region": "INDIA · AVIATION", "headline": "SpiceJet halts its scheduled flights",
         "summary": "Suspended 5-10 Dec.", "source": "PTI · SpiceJet", "tag": "OFFICIAL",
         "scene": "plane", "banner": "6-DAY HALT"},
        {"region": "CHINA · SPACE", "headline": "Tianwen-2 collects asteroid samples",
         "summary": "Touched Kamoalewa 03:59.", "source": "CNSA", "tag": "OFFICIAL",
         "scene": "rocket", "banner": "FIRST SAMPLES"},
        {"region": "SUDAN · WAR", "headline": "Drone strikes kill 35 civilians",
         "summary": "Wedding guests dead.", "source": "Reuters", "tag": "CONFIRMED",
         "scene": "flame", "banner": "35 KILLED"},
    ],
    "pins": [
        (178, 26, RED), (48, 40, RED), (228, 40, GOLD), (148, 56, GOLD),
        (196, 52, TEAL), (206, 48, NAVY), (208, 42, TEAL), (66, 84, RED),
        (222, 44, RED), (216, 54, RED), (152, 28, NAVY), (268, 88, TEAL),
        (238, 40, NAVY), (250, 18, NAVY), (162, 62, RED),
    ],
    "labels": [(186, 58, "ISRAEL"), (228, 52, "HORMUZ"), (30, 24, "NEW YORK"), (250, 96, "SYDNEY")],
    "also_title": "ALSO ON SATURDAY 5 DECEMBER",
    "date_short": "5 DEC",
    "also": [
        ("Ukraine", "Zaporizhzhia plant on diesel again", "IAEA"),
        ("Bolivia", "Diesel strike enters day six", "Infobae"),
        ("S. Africa", "Gales and hail hit KwaZulu-Natal", "SAWS"),
        ("Italy", "Meloni speaks at Atreju, Rome", "Guardian"),
        ("Europe", "16 UEFA sides play 2027 WWC deciders", "UEFA"),
        ("Greece", "Cyber-attack downs tax portal", "BBC"),
        ("Markets", "Bitcoin slides toward $42,000", "CoinDesk"),
        ("US · NBA", "NBA Cup quarter-finals played", "NBA"),
        ("Chess", "Sindarov-Gukesh match goes on", "FIDE"),
        ("UAE", "Greek PM Mitsotakis opens Gulf tour", "To Vima"),
        ("India", "Modi at police chiefs' summit", "PIB"),
        ("Nauru", "HIV tests required for Fiji arrivals", "ABC"),
        ("Afghanistan", "Landslide in Kunar kills 3", "AP"),
        ("Migrants", "Boat capsizes off Mauritania", "AFP"),
        ("USA", "Bolton sentenced to six months", "AP"),
        ("USA", "China AI-hacked US agencies", "Report"),
        ("Tech", "TSMC breaks ground on 5th Arizona fab", "AP"),
        ("Tech", "Cognition raises $3B+ at $78B", "FT"),
        ("Tech", "Alibaba unveils Qwen4-35B model", "AP"),
        ("Science", "Gaia's new release: 'discovery machine'", "ESA"),
        ("Sport", "Marchand breaks 400m medley WR", "AP"),
        ("Sport", "Inter recover from 3 down, draw 4-4", "AP"),
        ("Sport", "Fan blockade delays Man Utd v Coventry", "BBC"),
        ("Lebanon", "Hezbollah chief vows campaign", "BBC"),
        ("France", "Tourist visas for Russians halved", "AFP"),
        ("USA", "NYC subway attack: chef dies", "AP"),
        ("Space", "Astronaut to run marathon on ISS", "NASA"),
        ("Britain", "MI6 chief warns of AI risks", "BBC"),
        ("USA", "Waltz named WH press secretary", "AP"),
        ("Tunisia", "Boat sinks: 23 migrants dead", "AP"),
        ("Africa", "Ebola: 12,500 cases, 6,166 deaths", "Africa CDC"),
        ("Korea", "Yoon's sentence cut to 23 years", "AP"),
        ("India", "Central bank raises rates 50bp", "Reuters"),
    ],
    "datecheck": "DATE CHECK — LEFT OUT, NOT 5 DEC: US F-16 down over Hormuz (4 Dec) · Fujian tunnel fire (4 Dec) · Sarov nuclear blast (4 Dec) · Billie Holiday pardon (4 Dec) · Nigeria Plateau (3-4 Dec) · Eisenkot deadline (Sun) · Gambia result (Sun).",
    "footer1": "HOW SURE: CONFIRMED = 2+ outlets · OFFICIAL = gov't / agency · REPORTED = single source · CLAIM = unverified · TODAY = scheduled 5 Dec.",
    "footer2": "All drawings are original vector art made in code, not photographs. Sources named on each card. Compiled 6 Dec from 5 Dec reports.",
}


# ---- V8 layout (Dec 5 only): timeline + numbers row + 5-wide cards, modelled on Dec 5 top entries ----
def render_v8(data):
    d.rectangle([0, 0, W, H], fill=(250, 246, 236))
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((22, 10), data["kicker"], font=sans_b(11), fill=(251, 191, 36))
    d.text((20, 26), data["date_title"], font=serif_b(45), fill=(255, 255, 255))
    d.text((22, 92), data["subhead"], font=sans(13.5), fill=(203, 213, 225))
    d.rounded_rectangle([W - 252, 12, W - 16, 106], 8, outline=(251, 191, 36), width=2)
    d.text((W - 134, 22), "48 stories", font=serif_b(24), fill=(255, 255, 255), anchor="ma")
    d.text((W - 134, 56), "6 continents + space", font=sans_b(11.5), fill=(251, 191, 36), anchor="ma")
    d.text((W - 134, 74), "13 fields · all dated 5 Dec", font=sans(10.5), fill=(203, 213, 225), anchor="ma")
    y = 126
    d.text((22, y), "Saturday\nin numbers", font=sans_b(11), fill=RED)
    stats5 = [("12", "killed by Russian strikes (1)"), ("8", "hostages killed at Reko Diq (3)"), ("1.1M+", "Gambia voters (4)"), ("28th", "Zaporizhzhia blackout (16)"), ("65 yrs", "since last US execution (2)")]
    sx = 130
    for i, (num, lab) in enumerate(stats5):
        d.line([sx - 8, y, sx - 8, y + 30], fill=(203, 213, 225), width=1)
        d.text((sx, y), num, font=serif_b(22), fill=NAVY)
        lx = sx + d.textlength(num, font=serif_b(22)) + 7
        for li, ln in enumerate(wrap(lab, sans(9.5), 100)[:2]):
            d.text((lx, y + 2 + li * 11), ln, font=sans(9.5), fill=GREY)
        sx += 178
    ty = y + 56
    d.text((22, ty - 10), "The day\nin UTC", font=sans_b(11), fill=RED)
    d.line([130, ty, W - 24, ty], fill=NAVY, width=2)
    for i, (t, lab) in enumerate(data["utc"]):
        cx = 160 + i * (W - 210) / max(1, len(data["utc"]) - 1)
        d.ellipse([cx - 4, ty - 4, cx + 4, ty + 4], fill=RED if i % 2 else NAVY)
        anch = "ra" if i == len(data["utc"]) - 1 else "ma"
        if i % 2 == 0:
            d.text((cx, ty - 24), t + " " + lab, font=sans_b(9.5), fill=NAVY, anchor=anch)
        else:
            d.text((cx, ty + 8), t + " " + lab, font=sans_b(9.5), fill=NAVY, anchor=anch)
    hy = ty + 36
    hh = 250
    cw = (W - 44 - 16) / 3
    for i, c in enumerate(data["heroes"]):
        x = 22 + i * (cw + 8)
        d.rounded_rectangle([x, hy, x + cw, hy + hh], 6, fill=(255, 255, 255), outline=(203, 213, 225))
        SCENES[c["scene"]](x + 3, hy + 3, cw - 6, 84)
        d.ellipse([x + 8, hy + 8, x + 30, hy + 30], fill=RED, outline=(255, 255, 255), width=2)
        d.text((x + 19, hy + 19), str(i + 1), font=sans_b(12), fill=(255, 255, 255), anchor="mm")
        btxt = c["banner"]
        tw = d.textlength(btxt, font=sans_b(9.5)) + 12
        d.rounded_rectangle([x + cw - tw - 8, hy + 8, x + cw - 8, hy + 26], 3, fill=RED)
        d.text((x + cw - 8 - tw / 2, hy + 17), btxt, font=sans_b(9.5), fill=(255, 255, 255), anchor="mm")
        yy = hy + 94
        d.text((x + 10, yy), c["region"], font=sans_b(10), fill=RED)
        yy += 15
        for ln in wrap(c["headline"], serif_b(19), cw - 18)[:2]:
            d.text((x + 10, yy), ln, font=serif_b(19), fill=INK)
            yy += 23
        for ln in wrap(c["summary"], sans(11.5), cw - 18)[:3]:
            d.text((x + 10, yy), ln, font=sans(11.5), fill=(51, 65, 85))
            yy += 15
        yy += 2
        d.rectangle([x + 10, yy, x + 13, yy + 26], fill=RED)
        d.text((x + 18, yy), "KEY", font=sans_b(10), fill=NAVY)
        for li, ln in enumerate(wrap(c["why"], sans(10.5), cw - 52)[:2]):
            d.text((x + 44, yy + li * 13), ln, font=sans(10.5), fill=(51, 65, 85))
        d.text((x + 10, hy + hh - 16), c["source"], font=sans(9.5), fill=GREY)
        tag(x + cw - 10 - (d.textlength(c["tag"], font=sans_b(9)) + 10), hy + hh - 18, c["tag"])
    sy = hy + hh + 10
    sh = 138
    sw = (W - 44 - 32) / 5
    smalls10 = [c for c in data["smalls"] if "Sydney" not in c["headline"] and "SpiceJet" not in c["headline"]][:10]
    for i, c in enumerate(smalls10):
        x = 22 + (i % 5) * (sw + 8)
        yy0 = sy + (i // 5) * (sh + 8)
        d.rounded_rectangle([x, yy0, x + sw, yy0 + sh], 6, fill=(255, 255, 255), outline=(203, 213, 225))
        scn = "rocket" if "Houthi" in c["headline"] else c["scene"]
        SCENES[scn](x + 3, yy0 + 3, sw - 6, 52)
        d.ellipse([x + 6, yy0 + 6, x + 22, yy0 + 22], fill=RED, outline=(255, 255, 255), width=1)
        d.text((x + 14, yy0 + 14), str(i + 4), font=sans_b(9), fill=(255, 255, 255), anchor="mm")
        btxt = c["banner"]
        tw = d.textlength(btxt, font=sans_b(7.5)) + 8
        d.rounded_rectangle([x + sw - tw - 6, yy0 + 6, x + sw - 6, yy0 + 20], 3, fill=RED)
        d.text((x + sw - 6 - tw / 2, yy0 + 13), btxt, font=sans_b(7.5), fill=(255, 255, 255), anchor="mm")
        yy = yy0 + 60
        d.text((x + 7, yy), c["region"], font=sans_b(8), fill=RED)
        yy += 12
        for ln in wrap(c["headline"], serif_b(12.5), sw - 14)[:2]:
            d.text((x + 7, yy), ln, font=serif_b(12.5), fill=INK)
            yy += 15
        for ln in wrap(c["summary"], sans(9), sw - 14)[:2]:
            d.text((x + 7, yy), ln, font=sans(9), fill=(51, 65, 85))
            yy += 11
        d.text((x + 7, yy0 + sh - 14), c["source"], font=sans(7.5), fill=GREY)
        tag(x + sw - 7 - (d.textlength(c["tag"], font=sans_b(9)) + 10), yy0 + sh - 18, c["tag"])
    by = sy + 2 * (sh + 8) + 2
    bh = 200
    mw = 430
    pins13 = list(data["pins"][:11]) + [data["pins"][13], data["pins"][14]]
    draw_map(22, by, mw, bh - 18, pins13, data.get("labels", []))
    d.text((30, by + bh - 14), "12 = space (asteroid)", font=sans(9), fill=GREY)
    ax = 22 + mw + 10
    aw = W - 22 - ax
    d.rounded_rectangle([ax, by, ax + aw, by + bh], 6, fill=NAVY)
    d.text((ax + 10, by + 6), data["also_title"], font=sans_b(11), fill=(255, 255, 255))
    d.text((ax + aw - 10, by + 6), "ALL DATED 5 DEC", font=sans_b(8.5), fill=(251, 191, 36), anchor="ra")
    also = [("India", "SpiceJet grounds flights 5-10 Dec", "PTI"), ("Australia", "Sydney fire bans near 40C", "BoM")] + list(data["also"])
    half = (len(also) + 1) // 2
    for ci, chunk in enumerate([also[:half], also[half:]]):
        cx = ax + 10 + ci * (aw / 2)
        yy = by + 24
        for j, (reg, txt, src_) in enumerate(chunk):
            n = 14 + ci * half + j
            d.text((cx, yy), str(n), font=sans_b(8), fill=(251, 191, 36))
            d.text((cx + 20, yy), reg, font=sans_b(8), fill=(147, 197, 253))
            line = txt + " " + src_
            maxw = aw / 2 - 30 - d.textlength(reg + " ", font=sans_b(8))
            while d.textlength(line, font=sans(8)) > maxw and len(line) > 4:
                line = line[:-2]
            d.text((cx + 20 + d.textlength(reg + " ", font=sans_b(8)), yy), line, font=sans(8), fill=(226, 232, 240))
            yy += 9.6
    dy = by + bh + 8
    d.text((22, dy), "Date check - not 5 Dec:", font=sans_b(10), fill=RED)
    d.text((22 + d.textlength("Date check - not 5 Dec: ", font=sans_b(10)), dy), "US F-16 down (4 Dec) · Fujian fire (4 Dec) · Sarov blast (4 Dec) · Billie Holiday pardon (4 Dec) · Nigeria Plateau (3-4 Dec) · Eisenkot deadline (Sun) · Gambia result (Sun)", font=sans(9.5), fill=(51, 65, 85))
    fy = dy + 20
    fx = 22
    for tg, dfn in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "gov't / army"), ("REPORTED", "one outlet"), ("CLAIM", "unverified")]:
        c = TAG_COLORS[tg]
        tw = d.textlength(tg, font=sans_b(8)) + 10
        d.rounded_rectangle([fx, fy, fx + tw, fy + 15], 3, fill=c)
        d.text((fx + tw / 2, fy + 7.5), tg, font=sans_b(8), fill=(255, 255, 255), anchor="mm")
        fx += tw + 4
        d.text((fx, fy + 2), dfn, font=sans(9), fill=GREY)
        fx += d.textlength(dfn, font=sans(9)) + 12
    d.text((fx, fy + 2), "A record, not a forecast: compiled 6 Dec from 5 Dec reports", font=sans(9), fill=GREY)
    img.save("entry.png")
    print("saved entry.png v8")



# ---- V9 layout (Dec 5): r6-style masthead + continent bar + specificity push ----
def render_v9(data):
    d.rectangle([0, 0, W, H], fill=(250, 246, 236))
    d.rectangle([0, 0, W, 28], fill=NAVY)
    d.text((16, 7), "THE WORLD IN ONE DAY", font=sans_b(12), fill=(251, 191, 36))
    d.text((W - 16, 7), "50 STORIES · 6 CONTINENTS + SPACE · ALL FROM SATURDAY 5 DECEMBER 2026", font=sans_b(11), fill=(255, 255, 255), anchor="ra")
    d.text((16, 36), "Saturday ", font=serif_b(52), fill=INK)
    sw1 = d.textlength("Saturday ", font=serif_b(52))
    d.text((16 + sw1, 36), "5", font=serif_b(52), fill=RED)
    d.text((16 + sw1 + d.textlength("5 ", font=serif_b(52)), 36), "December 2026", font=serif_b(52), fill=INK)
    d.text((16, 100), "Russian strikes kill 12 in Ukraine · Fort Hood gunman executed · Reko Diq siege ends · Gaza camps flood · China samples an asteroid", font=sans(13.5), fill=(51, 65, 85))
    d.rounded_rectangle([W - 210, 36, W - 16, 92], 6, fill=NAVY)
    d.text((W - 113, 42), "50 STORIES", font=serif_b(20), fill=(255, 255, 255), anchor="ma")
    d.text((W - 113, 68), "6 CONTINENTS + SPACE", font=sans_b(10), fill=(251, 191, 36), anchor="ma")
    # UTC navy strip, two rows
    uy = 124
    d.rectangle([0, uy, W, uy + 40], fill=NAVY)
    d.text((16, uy + 6), "THE DAY IN UTC", font=sans_b(11), fill=(251, 191, 36))
    utc2 = [("03:59", "Tianwen-2 touches asteroid"), ("12:30", "Chelsea v Liverpool kick-off"), ("16:35", "Man Utd kick-off 95 min late"), ("17:00", "Gambia polls close"), ("19:17", "Hasan pronounced dead"), ("21:00", "Falcon 9 NROL-132 launch")]
    for i, (t, lab) in enumerate(utc2):
        cx = 150 + (i % 3) * 288
        cy = uy + 5 + (i // 3) * 18
        d.text((cx, cy), t, font=sans_b(10.5), fill=(255, 255, 255))
        d.text((cx + 40, cy), lab, font=sans(9.5), fill=(203, 213, 225))
    # stats row
    y = uy + 48
    stats6 = [("12", "killed in Russian strikes on Ukraine"), ("1961", "previous US military execution"), ("8", "hostages killed at Reko Diq"), ("4,000", "Gazans hit as 12 camps flood"), ("37", "dead in Odisha liquor poisoning"), ("3-0", "Chelsea over 10-man Liverpool")]
    sx = 16
    for num, lab in stats6:
        d.text((sx, y), num, font=serif_b(24), fill=RED)
        for li, ln in enumerate(wrap(lab, sans(9.5), 150)[:2]):
            d.text((sx, y + 28 + li * 11), ln, font=sans(9.5), fill=GREY)
        sx += 168
    # continent coverage bar
    by = y + 52
    conts = [("AFRICA 7", 7, (234, 88, 12)), ("ASIA 13", 13, (185, 28, 28)), ("EUROPE 9", 9, (13, 118, 110)), ("N.AM 5", 5, (21, 128, 61)), ("S.AM 3", 3, (109, 40, 217)), ("OCE 2", 2, (180, 120, 20)), ("SPACE 2", 2, (13, 33, 64)), ("GLOBAL 9", 9, (90, 100, 115))]
    tot = sum(c[1] for c in conts)
    cx = 16
    for lab, n, col in conts:
        wseg = (W - 32) * n / tot
        d.rectangle([cx, by, cx + wseg - 1, by + 16], fill=col)
        d.text((cx + wseg / 2, by + 8), lab, font=sans_b(8.5), fill=(255, 255, 255), anchor="mm")
        cx += wseg
    # heroes
    hy = by + 24
    hh = 208
    cw = (W - 32 - 16) / 3
    heroes = [
        {"scene": "dam", "banner": "12 KILLED", "region": "UKRAINE · WAR", "headline": "Russian strikes kill at least 12 across Ukraine", "summary": "Deaths in Kyiv, Zaporizhzhia, Rivne and Izium; Kaniv dam targeted. All 25 cruise missiles downed, 123 drones launched.", "why": "All-day power cuts; Zaporizhzhia plant on diesel for the 28th time.", "source": "Reuters · Al Jazeera", "tag": "OFFICIAL"},
        {"scene": "gavel", "banner": "1:17 PM", "region": "FORT HOOD · JUSTICE", "headline": "Fort Hood gunman executed by firing squad", "summary": "Hasan, who killed 13 at the base in 2009, pronounced dead 1:17 p.m. CST, shot by a 14-soldier squad before 55 victims and kin.", "why": "First US military execution since 1961; first firing squad since 1945.", "source": "US Army · AP · BBC", "tag": "OFFICIAL"},
        {"scene": "mine", "banner": "8 HOSTAGES DEAD", "region": "CHAGAI, PAKISTAN · ATTACK", "headline": "Reko Diq siege ends: 8 hostages and 7 gunmen dead", "summary": "An Australian and two South Africans among the dead at the copper-gold mine camp; ~30 held, 950+ evacuated.", "why": "One of the world's largest untapped copper-gold deposits.", "source": "Pakistan govt via Dawn · AP", "tag": "OFFICIAL"},
    ]
    for i, c in enumerate(heroes):
        x = 16 + i * (cw + 8)
        d.rounded_rectangle([x, hy, x + cw, hy + hh], 6, fill=CARD, outline=LINE)
        SCENES[c["scene"]](x + 3, hy + 3, cw - 6, 70)
        num_badge(x + 8, hy + 8, i + 1)
        bf = sans_b(9.5)
        bw = d.textlength(c["banner"], font=bf) + 12
        d.rounded_rectangle([x + cw - bw - 8, hy + 8, x + cw - 8, hy + 26], 3, fill=RED)
        d.text((x + cw - 8 - bw / 2, hy + 17), c["banner"], font=bf, fill=(255, 255, 255), anchor="mm")
        yy = hy + 80
        d.text((x + 10, yy), c["region"], font=sans_b(10), fill=RED)
        yy = text_block(x + 10, yy + 15, c["headline"], serif_b(18), INK, cw - 20, 21, 2)
        yy = text_block(x + 10, yy + 2, c["summary"], sans(11), (51, 65, 85), cw - 20, 13.5, 3)
        wy = hy + hh - 50
        d.rectangle([x + 8, wy - 2, x + cw - 8, wy + 26], fill=(254, 226, 226))
        d.text((x + 12, wy), "WHY IT MATTERS", font=sans_b(8.5), fill=RED)
        text_block(x + 12, wy + 12, c["why"], sans(10), INK, cw - 24, 11.5, 1)
        d.text((x + 10, hy + hh - 17), c["source"], font=sans(9.5), fill=GREY)
        tw = d.textlength(c["tag"], font=sans_b(9)) + 10
        tag(x + cw - tw - 8, hy + hh - 19, c["tag"])
    # smalls 5x2
    sy = hy + hh + 10
    sh = 140
    sw = (W - 32 - 32) / 5
    smalls = [
        {"scene": "flame", "banner": "62 DEAD", "region": "PLATEAU, NIGERIA", "headline": "Plateau village attacks: toll rises to 62", "summary": "Berom youth group says 58 residents and 4 security officers died Thu-Fri in Barkin Ladi; over 1,000 homes burnt.", "source": "Vanguard · ThisDay · AFP", "tag": "REPORTED"},
        {"scene": "tent", "banner": "12 CAMPS FLOODED", "region": "GAZA · HUMANITARIAN", "headline": "Rain floods 12 Gaza camps; 4,000 people hit", "summary": "Over 1,000 families lose bedding; WHO warned Friday meningitis cases are four times last year's.", "source": "WAFA · Arab News · Al Jazeera", "tag": "CONFIRMED"},
        {"scene": "ballot", "banner": "MARBLE VOTE", "region": "BANJUL, GAMBIA", "headline": "Gambians vote with marbles as Barrow seeks third term", "summary": "About 1.15m voters, seven candidates; results expected Sunday.", "source": "AFP · AP", "tag": "CONFIRMED"},
        {"scene": "rocket", "banner": "INTERCEPTED", "region": "RIYADH · GULF WAR", "headline": "Saudis down Houthi missile aimed at Riyadh", "summary": "Coalition says missile destroyed early Saturday; a Houthi missile also hit a Farasan port pier.", "source": "Reuters · SPA · Arab News", "tag": "OFFICIAL"},
        {"scene": "tanker", "banner": "IRGC CLAIM", "region": "HORMUZ · SHIPPING", "headline": "Iran says five tankers exploded in Hormuz", "summary": "IRGC blames 'unauthorized routes'; AP could not verify the footage.", "source": "IRGC via state TV · AP", "tag": "CLAIM"},
        {"scene": "stars", "banner": "FIRST SAMPLES", "region": "KAMO'OALEWA · SPACE", "headline": "China's Tianwen-2 grabs first asteroid samples", "summary": "Probe touched the asteroid at 11:59 Beijing time; China is the third nation to sample an asteroid.", "source": "CNSA · Xinhua · SpaceNews", "tag": "OFFICIAL"},
        {"scene": "car", "banner": "NO INJURIES", "region": "GUANARE, VENEZUELA", "headline": "Stones thrown at Machado's convoy", "summary": "Pro-government groups hit cars on her way to the Coromoto shrine; no injuries reported.", "source": "Al Jazeera · Anadolu · CNA", "tag": "CONFIRMED"},
        {"scene": "ball", "banner": "10-MAN LIVERPOOL", "region": "LONDON · FOOTBALL", "headline": "Chelsea beat 10-man Liverpool 3-0", "summary": "Caicedo header, then Emegha and Estêvão after Barcola's 60th-minute red card.", "source": "Premier League · BBC · Sky Sports", "tag": "CONFIRMED"},
        {"scene": "f1", "banner": "FIRST POLE", "region": "ABU DHABI · FORMULA 1", "headline": "Hadjar takes first F1 pole in Abu Dhabi", "summary": "Red Bull's Hadjar 0.117 s ahead of Antonelli; Verstappen fourth.", "source": "F1 · FIA · AP", "tag": "OFFICIAL"},
        {"scene": "pill", "banner": "37 DEAD", "region": "ODISHA, INDIA · HEALTH", "headline": "Odisha liquor toll rises to 37", "summary": "Suspected methanol poisoning; 10 arrested, judicial inquiry ordered.", "source": "NDTV · The Hindu", "tag": "CONFIRMED"},
    ]
    for i, c in enumerate(smalls):
        x = 16 + (i % 5) * (sw + 8)
        yy0 = sy + (i // 5) * (sh + 8)
        d.rounded_rectangle([x, yy0, x + sw, yy0 + sh], 6, fill=CARD, outline=LINE)
        SCENES[c["scene"]](x + 3, yy0 + 3, sw - 6, 50)
        num_badge(x + 6, yy0 + 6, i + 4)
        bf = sans_b(7.5)
        bw = d.textlength(c["banner"], font=bf) + 8
        d.rounded_rectangle([x + sw - bw - 6, yy0 + 6, x + sw - 6, yy0 + 20], 3, fill=RED)
        d.text((x + sw - 6 - bw / 2, yy0 + 13), c["banner"], font=bf, fill=(255, 255, 255), anchor="mm")
        yy = yy0 + 58
        d.text((x + 7, yy), c["region"], font=sans_b(8), fill=RED)
        yy = text_block(x + 7, yy + 12, c["headline"], serif_b(12.5), INK, sw - 14, 14.5, 2)
        text_block(x + 7, yy + 1, c["summary"], sans(9), (51, 65, 85), sw - 14, 11, 2)
        d.text((x + 7, yy0 + sh - 14), c["source"], font=sans(7.5), fill=GREY)
        tw = d.textlength(c["tag"], font=sans_b(9)) + 10
        tag(x + sw - tw - 6, yy0 + sh - 17, c["tag"])
    # map + also
    by = sy + 2 * (sh + 8) + 2
    bh = 150
    mw = 420
    pins13 = [(182, 22, RED), (72, 30, NAVY), (192, 42, RED), (154, 62, NAVY), (170, 40, RED), (146, 58, NAVY), (192, 48, RED), (196, 44, NAVY), (262, 40, RED), (58, 66, NAVY), (152, 28, RED), (200, 50, NAVY), (208, 52, RED)]
    draw_map(16, by, mw, bh, pins13, data.get("labels", []))
    d.rounded_rectangle([24, by + bh - 46, 76, by + bh - 10], 4, fill=NAVY)
    d.text((50, by + bh - 42), "SPACE", font=sans_b(8), fill=(251, 191, 36), anchor="ma")
    d.ellipse([42, by + bh - 30, 58, by + bh - 14], fill=RED, outline=(255, 255, 255))
    d.text((50, by + bh - 22), "9", font=sans_b(8.5), fill=(255, 255, 255), anchor="mm")
    ax = 16 + mw + 10
    aw = W - 16 - ax
    d.text((ax, by), "ALSO ON SATURDAY 5 DECEMBER: 37 MORE STORIES", font=sans_b(11), fill=RED)
    also = [
        ("Ukraine", "Kaniv dam hit; traffic on the dam halted", "Reuters"), ("Qatar", "Guterres rejects Houthi attacks on Saudis", "Anadolu"),
        ("Qatar", "MI6: over 600,000 Russian troops killed", "AP"), ("Qatar", "Saudi and Iranian ministers meet in Doha", "Arab News"),
        ("England", "Fans delay Man United kick-off 95 min", "BBC"), ("USA", "Falcon 9 lofts secret NRO satellites", "DVIDS"),
        ("USA", "Mangione tells judge he is 'not a hero'", "AP"), ("USA", "Democrats press Iran-war limits", "AP"),
        ("Greece", "Cyberattack takes tax portal offline", "BBC"), ("Serbia", "Students: next govt would halt Israel arms", "Al Jazeera"),
        ("Italy", "Health workers protest funding cuts", "Arab News"), ("France", "Protesters rally against far-right banquets", "Arab News"),
        ("Brazil", "Court weighs law to cut Bolsonaro term", "Al Jazeera"), ("NZ", "Labour holds Wairarapa by 71 votes", "RNZ"),
        ("Nauru", "HIV tests for arrivals via Fiji", "ABC"), ("Uganda", "Bus-taxi crash kills 10 in Kassanda", "Monitor"),
        ("Afghanistan", "Landslide kills 3 of a family in Kunar", "Xinhua"), ("Somalia", "MPs scuffle with minister over poll law", "DNE Africa"),
        ("Sudan", "Accuses aid groups of a 'campaign'", "DNE Africa"), ("Japan", "Hokkaido town protests missile deployment", "Kyodo"),
        ("Philippines", "Adopts ASEAN extradition treaty", "Manila Times"), ("DR Congo", "Ebola tops 12,500 cases, 6,166 deaths", "Xinhua"),
        ("India", "SpiceJet halts scheduled flights 5-10 Dec", "PTI"), ("Australia", "Sydney fire bans near 40C", "BoM"),
        ("Sudan", "Kordofan drone strikes kill 35 civilians", "Reuters"), ("Bolivia", "Diesel strike day 6", "Reuters"),
        ("Italy", "Meloni Atreju rally in Rome 18:00", "ANSA"), ("Sport", "UEFA 2027 WWC deciders", "UEFA"),
        ("Sport", "Marchand 400m medley world record", "AP"), ("Sport", "Inter 4-4 Frosinone thriller", "Gazzetta"),
        ("India", "Central bank raises rates 50bp", "Reuters"), ("India", "Modi police chiefs' summit", "PIB"),
        ("Markets", "Bitcoin toward $42,000; Dow -0.8%", "CoinDesk"), ("Tech", "TSMC 5th Arizona fab +$100B", "Reuters"),
        ("Health", "Generic lenacapavir ~$40/yr in Zambia", "WHO"), ("Chess", "Sindarov leads Gukesh, Geneva", "FIDE"),
        ("Korea", "Yoon sentence cut to 23 years", "Yonhap"),
    ]
    half = (len(also) + 1) // 2
    for ci, chunk in enumerate([also[:half], also[half:]]):
        cx = ax + ci * (aw / 2)
        yy = by + 18
        for j, (reg, txt, src_) in enumerate(chunk):
            n = 14 + ci * half + j
            d.text((cx, yy), str(n), font=sans_b(8), fill=RED)
            d.text((cx + 20, yy), reg, font=sans_b(8), fill=NAVY)
            line = txt + " " + src_
            maxw = aw / 2 - 30 - d.textlength(reg + " ", font=sans_b(8))
            while d.textlength(line, font=sans(8)) > maxw and len(line) > 4:
                line = line[:-2]
            d.text((cx + 20 + d.textlength(reg + " ", font=sans_b(8)), yy), line, font=sans(8), fill=(51, 65, 85))
            yy += 6.9
    # date check + footer
    dy = by + bh + 8
    d.rounded_rectangle([16, dy, 116, dy + 40], 4, fill=RED)
    d.text((66, dy + 8), "DATE", font=sans_b(11), fill=(255, 255, 255), anchor="ma")
    d.text((66, dy + 22), "CHECK", font=sans_b(11), fill=(255, 255, 255), anchor="ma")
    d.text((128, dy + 2), "Every story here happened, or was first reported, on Saturday 5 December 2026.", font=sans_b(10), fill=INK)
    d.text((128, dy + 18), "Left out as other days' news: US F-16 down (Fri 4) · Fujian tunnel fire (Fri 4) · Bolton six months (Fri 4) · US jobs -6,000 (Fri 4) · Sarov blast (Fri 4)", font=sans(9.5), fill=(51, 65, 85))
    fy = dy + 44
    fx = 16
    for tg, dfn in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "gov't / army"), ("REPORTED", "one outlet"), ("CLAIM", "unverified")]:
        c = TAG_COLORS[tg]
        tw = d.textlength(tg, font=sans_b(8)) + 10
        d.rounded_rectangle([fx, fy, fx + tw, fy + 15], 3, fill=c)
        d.text((fx + tw / 2, fy + 7.5), tg, font=sans_b(8), fill=(255, 255, 255), anchor="mm")
        fx += tw + 4
        d.text((fx, fy + 2), dfn, font=sans(9), fill=GREY)
        fx += d.textlength(dfn, font=sans(9)) + 12
    d.text((fx, fy + 2), "Sources under every story. Drawings are original, made in code; scenes are illustrations, not photographs.", font=sans(9), fill=GREY)
    img.save("entry.png")
    print("saved entry.png v9")


if __name__ == "__main__":
    render_v9(DATA)
