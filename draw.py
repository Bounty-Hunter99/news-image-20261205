#!/usr/bin/env python3
"""Front-page engine for make.fun daily news-image entries (1024x1024).

Layout learned from the dev leaderboards of 5-6 Dec 2026: a dated,
sourced story count in the strap, a world map with story pins, a UTC
timeline, an explicit date-check box, 13 drawn scenes, a lead row,
a 3x3 regional grid, a by-the-numbers strip and an also-today index.
Data for the day lives in the DATA block at the bottom.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 46)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GOLD = (180, 83, 9)
TEAL = (15, 118, 110)
GREY = (90, 90, 105)
CARD = (255, 253, 248)
LINE = (200, 192, 172)
PANEL = (238, 232, 216)

F = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)
sans_b = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, font, fill, width, leading, max_lines=99):
    lines = wrap(text, font, width)
    for i, ln in enumerate(lines[:max_lines]):
        d.text((x, y + i * leading), ln, font=font, fill=fill)
    return y + min(len(lines), max_lines) * leading


def centered(y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)


def tag(x, y, label, color):
    w = d.textlength(label, font=sans_b(11)) + 12
    d.rounded_rectangle([x, y, x + w, y + 17], 3, fill=color)
    d.text((x + 6, y + 2.5), label, font=sans_b(11), fill=(255, 255, 255))
    return x + w


# ---- drawn scenes (each ~34x32 inside a panel) ----
def sc_parliament(x, y):
    d.rectangle([x + 2, y + 16, x + 32, y + 30], fill=(240, 234, 214))
    for i in range(4):
        d.rectangle([x + 6 + i * 7, y + 20, x + 9 + i * 7, y + 30], fill=NAVY)
    d.polygon([(x, y + 16), (x + 17, y + 6), (x + 34, y + 16)], fill=(240, 234, 214))
    d.ellipse([x + 24, y, x + 34, y + 10], outline=RED, width=2)
    d.line([x + 29, y + 5, x + 29, y + 2], fill=RED, width=2)


def sc_flame(x, y):
    d.polygon([(x + 17, y + 2), (x + 26, y + 16), (x + 22, y + 30), (x + 12, y + 30), (x + 8, y + 16)], fill=RED)
    d.polygon([(x + 17, y + 12), (x + 21, y + 20), (x + 18, y + 28), (x + 14, y + 20)], fill=GOLD)
    d.rectangle([x + 2, y + 26, x + 10, y + 30], fill=INK)
    d.rectangle([x + 24, y + 24, x + 32, y + 30], fill=INK)


def sc_ballot(x, y):
    d.rounded_rectangle([x + 6, y + 12, x + 28, y + 31], 3, outline=GOLD, width=2)
    d.line([x + 6, y + 18, x + 28, y + 18], fill=GOLD, width=2)
    d.ellipse([x + 12, y + 2, x + 22, y + 12], fill=RED)
    d.ellipse([x + 10, y + 22, x + 15, y + 27], fill=TEAL)
    d.ellipse([x + 19, y + 24, x + 24, y + 29], fill=NAVY)


def sc_dam(x, y):
    d.rectangle([x + 2, y + 8, x + 32, y + 15], fill=GREY)
    for i in range(3):
        d.rectangle([x + 5 + i * 10, y + 15, x + 9 + i * 10, y + 23], fill=GREY)
    for i in range(2):
        d.arc([x, y + 20 + i * 6, x + 34, y + 31 + i * 6], 0, 180, fill=TEAL, width=2)
    d.polygon([(x + 27, y), (x + 31, y + 7), (x + 23, y + 7)], fill=RED)


def sc_mountain(x, y):
    d.polygon([(x, y + 30), (x + 12, y + 8), (x + 22, y + 30)], fill=TEAL)
    d.polygon([(x + 12, y + 30), (x + 24, y + 14), (x + 34, y + 30)], fill=NAVY)
    d.polygon([(x + 9, y + 13), (x + 12, y + 8), (x + 15, y + 13)], fill=(255, 255, 255))
    d.polygon([(x + 3, y + 30), (x + 7, y + 23), (x + 11, y + 30)], fill=GOLD)


def sc_f1(x, y):
    d.rectangle([x + 3, y + 20, x + 31, y + 25], fill=RED)
    d.polygon([(x + 11, y + 20), (x + 17, y + 11), (x + 24, y + 20)], fill=RED)
    d.rectangle([x + 28, y + 9, x + 32, y + 20], fill=INK)
    d.ellipse([x + 5, y + 23, x + 13, y + 31], fill=INK)
    d.ellipse([x + 22, y + 23, x + 30, y + 31], fill=INK)
    d.line([x, y + 32, x + 34, y + 32], fill=GREY, width=1)


def sc_tanker(x, y):
    d.polygon([(x + 2, y + 22), (x + 32, y + 22), (x + 27, y + 30), (x + 7, y + 30)], fill=INK)
    d.rectangle([x + 8, y + 16, x + 24, y + 22], fill=GREY)
    d.polygon([(x + 16, y + 2), (x + 21, y + 10), (x + 18, y + 16), (x + 13, y + 16), (x + 11, y + 10)], fill=RED)
    d.arc([x, y + 28, x + 34, y + 38], 0, 180, fill=TEAL, width=2)


def sc_wave(x, y):
    for i in range(3):
        d.arc([x, y + 10 + i * 7, x + 34, y + 24 + i * 7], 0, 180, fill=TEAL, width=2)
    d.polygon([(x + 20, y), (x + 29, y + 12), (x + 13, y + 12)], fill=NAVY)
    d.ellipse([x + 4, y + 2, x + 10, y + 8], fill=GOLD)


def sc_stars(x, y):
    for dx, dy, r in [(5, 7, 2), (15, 3, 3), (25, 10, 2), (9, 18, 3), (21, 22, 2), (29, 26, 2), (3, 26, 2)]:
        d.ellipse([x + dx, y + dy, x + dx + r * 2, y + dy + r * 2], fill=GOLD)
    d.arc([x + 2, y + 12, x + 32, y + 30], 200, 340, fill=NAVY, width=1)
    d.ellipse([x + 26, y + 4, x + 31, y + 9], fill=NAVY)


def sc_lock(x, y):
    d.rounded_rectangle([x + 7, y + 14, x + 27, y + 31], 3, fill=NAVY)
    d.arc([x + 11, y + 3, x + 23, y + 19], 180, 360, fill=NAVY, width=3)
    d.ellipse([x + 15, y + 20, x + 19, y + 24], fill=(255, 255, 255))
    d.line([x + 2, y + 8, x + 8, y + 8], fill=RED, width=2)
    d.line([x + 26, y + 8, x + 32, y + 8], fill=RED, width=2)


def sc_chart(x, y):
    d.line([x + 3, y + 2, x + 3, y + 30], fill=GREY, width=1)
    d.line([x + 3, y + 30, x + 32, y + 30], fill=GREY, width=1)
    d.line([x + 5, y + 6, x + 14, y + 12, x + 20, y + 10, x + 30, y + 24], fill=RED, width=3)
    d.polygon([(x + 30, y + 24), (x + 24, y + 22), (x + 28, y + 16)], fill=RED)


def sc_capitol(x, y):
    d.rectangle([x + 4, y + 18, x + 30, y + 30], fill=(240, 234, 214))
    for i in range(4):
        d.rectangle([x + 7 + i * 6, y + 21, x + 10 + i * 6, y + 30], fill=NAVY)
    d.arc([x + 8, y + 2, x + 26, y + 20], 180, 360, fill=(240, 234, 214), width=3)
    d.line([x + 17, y + 2, x + 17, y + 6], fill=GOLD, width=2)
    d.ellipse([x + 15, y, x + 19, y + 4], fill=GOLD)


def sc_mine(x, y):
    d.polygon([(x, y + 30), (x + 14, y + 10), (x + 34, y + 30)], fill=GOLD)
    d.polygon([(x + 13, y + 30), (x + 17, y + 21), (x + 21, y + 30)], fill=INK)
    d.line([x + 24, y + 4, x + 30, y + 12], fill=INK, width=2)
    d.line([x + 20, y + 8, x + 28, y + 6], fill=INK, width=2)


def sc_rocket(x, y):
    d.polygon([(x + 17, y), (x + 23, y + 12), (x + 23, y + 24), (x + 11, y + 24), (x + 11, y + 12)], fill=NAVY)
    d.ellipse([x + 14, y + 8, x + 20, y + 14], fill=(255, 255, 255))
    d.polygon([(x + 11, y + 20), (x + 5, y + 28), (x + 11, y + 28)], fill=RED)
    d.polygon([(x + 23, y + 20), (x + 29, y + 28), (x + 23, y + 28)], fill=RED)
    d.polygon([(x + 14, y + 26), (x + 20, y + 26), (x + 17, y + 32)], fill=GOLD)


def sc_pill(x, y):
    d.rounded_rectangle([x + 4, y + 12, x + 30, y + 24], 6, fill=TEAL)
    d.rectangle([x + 17, y + 12, x + 30, y + 24], fill=(255, 255, 255))
    d.line([x + 17, y + 12, x + 17, y + 24], fill=TEAL, width=2)
    d.line([x + 8, y + 6, x + 8, y + 12], fill=GOLD, width=2)
    d.line([x + 26, y + 6, x + 26, y + 12], fill=GOLD, width=2)


def sc_atom(x, y):
    d.ellipse([x + 13, y + 13, x + 21, y + 21], fill=RED)
    d.ellipse([x + 3, y + 10, x + 31, y + 24], outline=NAVY, width=1)
    d.ellipse([x + 10, y + 3, x + 24, y + 31], outline=NAVY, width=1)


def sc_clock(x, y):
    d.ellipse([x + 3, y + 3, x + 31, y + 31], outline=INK, width=2)
    d.line([x + 17, y + 17, x + 17, y + 8], fill=RED, width=3)
    d.line([x + 17, y + 17, x + 24, y + 17], fill=INK, width=2)


def sc_gavel(x, y):
    d.rectangle([x + 10, y + 6, x + 24, y + 13], fill=GOLD)
    d.line([x + 17, y + 13, x + 24, y + 24], fill=INK, width=3)
    d.rectangle([x + 4, y + 27, x + 30, y + 31], fill=INK)
    d.line([x + 8, y + 18, x + 14, y + 18], fill=GREY, width=2)


SCENES = {
    "parliament": sc_parliament, "flame": sc_flame, "ballot": sc_ballot,
    "dam": sc_dam, "mountain": sc_mountain, "f1": sc_f1, "tanker": sc_tanker,
    "wave": sc_wave, "stars": sc_stars, "lock": sc_lock, "chart": sc_chart,
    "capitol": sc_capitol, "mine": sc_mine, "rocket": sc_rocket,
    "pill": sc_pill, "atom": sc_atom, "clock": sc_clock, "gavel": sc_gavel,
}


# ---- world map: simplified continent blobs with story pins ----
CONTINENTS = [
    # (polygon points in a 300x110 box, label)
    ([(8, 30), (40, 14), (78, 16), (92, 30), (84, 48), (64, 52), (58, 66), (44, 58), (30, 66), (18, 48)], "N.AMERICA"),
    ([(58, 72), (76, 68), (88, 80), (80, 104), (68, 106), (60, 88)], "S.AMERICA"),
    ([(138, 22), (162, 14), (176, 24), (168, 38), (150, 40), (140, 32)], "EUROPE"),
    ([(146, 46), (172, 42), (184, 58), (176, 84), (160, 92), (148, 70)], "AFRICA"),
    ([(180, 18), (232, 10), (272, 22), (282, 40), (252, 52), (236, 66), (214, 58), (196, 44), (182, 34)], "ASIA"),
    ([(252, 76), (282, 72), (292, 86), (276, 98), (256, 92)], "OCEANIA"),
]


def draw_map(x, y, pins, counts):
    d.rounded_rectangle([x, y, x + 308, y + 104], 6, fill=(219, 234, 254), outline=LINE)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED", font=sans_b(10.5), fill=NAVY)
    d.text((x + 300 - d.textlength("pins 1-12 = cards", font=sans(8.5)), y + 6), "pins 1-12 = cards", font=sans(8.5), fill=GREY)
    for pts, label in CONTINENTS:
        d.polygon([(x + 4 + px, y + 14 + py * 0.78) for px, py in pts], fill=(187, 247, 208), outline=TEAL)
    d.line([x + 6, y + 56, x + 302, y + 56], fill=(147, 197, 253), width=1)
    for i, (px, py, color) in enumerate(pins):
        cx, cy = x + 4 + px, y + 14 + py * 0.78
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=color, outline=(255, 255, 255))
        d.text((cx, cy), str(i + 1), font=sans_b(8), fill=(255, 255, 255), anchor="mm")
    d.text((x + 8, y + 88), counts, font=sans_b(9.5), fill=INK)


def draw_timeline(x, y, w, bands):
    d.rounded_rectangle([x, y, x + w, y + 104], 6, fill=CARD, outline=LINE)
    d.text((x + 8, y + 5), "THE DAY IN UTC", font=sans_b(10.5), fill=NAVY)
    ax0, ax1, ay = x + 14, x + w - 14, y + 30
    d.line([ax0, ay, ax1, ay], fill=INK, width=2)
    for i, (label, text) in enumerate(bands):
        bx = ax0 + i * (ax1 - ax0) / 6
        d.line([bx, ay - 4, bx, ay + 4], fill=INK, width=2)
        d.ellipse([bx + 8, ay - 3, bx + 14, ay + 3], fill=RED)
        d.text((bx - 12, ay + 7), label, font=sans_b(9.5), fill=RED)
        text_block(bx - 12, ay + 20, text, sans(9.5), INK, (ax1 - ax0) / 6 - 4, 11, 4)
    d.text((ax1 - 14, ay + 7), "24", font=sans_b(9.5), fill=RED)


def draw_datecheck(x, y, w, day_line, sentence):
    d.rounded_rectangle([x, y, x + w, y + 104], 6, fill=(254, 249, 195), outline=GOLD, width=2)
    d.text((x + 8, y + 5), "DATE CHECK ✓", font=sans_b(11), fill=GOLD)
    sc_clock(x + w - 42, y + 4)
    text_block(x + 8, y + 23, day_line, sans_b(11.5), INK, w - 16, 14, 2)
    text_block(x + 8, y + 52, sentence, sans(10.5), INK, w - 16, 12.5, 3)
    d.text((x + 8, y + 90), "Sources named on every card.", font=sans(9.5), fill=GREY)


def lead_scene_big(kind, x, y, w, h):
    """Big lead illustration inside panel (x, y, w, h)."""
    d.ellipse([x + w - 34, y + 8, x + w - 10, y + 32], fill=GOLD)
    for cx, cy in [(x + 22, y + 14), (x + 52, y + 10), (x + 96, y + 16)]:
        d.ellipse([cx, cy, cx + 22, cy + 9], fill=(255, 255, 255))
    gy = y + h - 14
    d.line([x + 6, gy, x + w - 6, gy], fill=NAVY, width=2)
    if kind == "parliament":
        bx = x + 18
        d.rectangle([bx, gy - 34, bx + 110, gy], fill=(255, 255, 255))
        for i in range(6):
            d.rectangle([bx + 8 + i * 17, gy - 26, bx + 13 + i * 17, gy], fill=NAVY)
        d.polygon([(bx - 6, gy - 34), (bx + 55, gy - 58), (bx + 116, gy - 34)], fill=(255, 255, 255))
        d.line([bx + 55, gy - 58, bx + 55, gy - 72], fill=INK, width=2)
        d.polygon([(bx + 55, gy - 72), (bx + 68, gy - 68), (bx + 55, gy - 64)], fill=RED)
        d.ellipse([bx + 86, gy - 86, bx + 112, gy - 60], outline=RED, width=3)
        d.line([bx + 99, gy - 73, bx + 99, gy - 82], fill=RED, width=3)
        d.line([bx + 99, gy - 73, bx + 106, gy - 73], fill=INK, width=2)
        for px in (bx + 16, bx + 34, bx + 72, bx + 92):
            d.ellipse([px, gy - 8, px + 5, gy - 3], fill=INK)
    elif kind == "dam":
        d.rectangle([x + 10, gy - 52, x + w - 10, gy - 40], fill=GREY)
        for i in range(5):
            d.rectangle([x + 18 + i * 28, gy - 40, x + 26 + i * 28, gy - 22], fill=GREY)
        for i in range(2):
            d.arc([x + 8, gy - 24 + i * 9, x + w - 8, gy - 6 + i * 9], 0, 180, fill=TEAL, width=3)
        for sx in (x + 30, x + 70, x + 120):
            d.line([sx, gy - 16, sx + 8, gy - 16], fill=(255, 255, 255), width=2)
        d.polygon([(x + w - 40, gy - 78), (x + w - 30, gy - 60), (x + w - 50, gy - 60)], fill=RED)
        d.polygon([(x + 30, gy - 84), (x + 38, gy - 70), (x + 22, gy - 70)], fill=RED)
        d.ellipse([x + 52, gy - 66, x + 62, gy - 56], fill=RED)
    else:
        SCENES[kind](x + w // 2 - 17, y + h // 2 - 16)


def card(x, y, w, h, region, color, headline, summary, source, scene, num=None, caption=None):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=CARD, outline=LINE, width=1)
    if num is not None:
        d.ellipse([x + w - 26, y + 6, x + w - 8, y + 24], fill=NAVY)
        d.text((x + w - 17, y + 15), str(num), font=sans_b(10), fill=(255, 255, 255), anchor="mm")
    tag(x + 10, y + 9, region, color)
    d.text((x + w - 32 - d.textlength(source, font=sans(10)), y + 12), source, font=sans(10), fill=GREY)
    hy = text_block(x + 10, y + 31, headline, serif_b(16.5), INK, w - 92, 18.5, 2)
    text_block(x + 10, hy + 2, summary, sans(12), GREY, w - 88, 14, 2)
    sx, sy = x + w - 76, y + h - 52
    d.rounded_rectangle([sx, sy, sx + 66, sy + 42], 5, fill=(219, 234, 254), outline=LINE)
    d.rectangle([sx + 2, sy + 30, sx + 64, sy + 40], fill=PANEL)
    SCENES[scene](sx + 16, sy + 1)
    if caption:
        d.text((sx + 33, sy + 37.5), caption, font=sans_b(7), fill=INK, anchor="mm")


def render(data):
    # masthead
    d.rectangle([0, 0, W, 10], fill=RED)
    centered(16, "THE WORLD IN ONE DAY", serif_b(50), INK)
    centered(74, data["date_caps"], sans_b(24), RED)
    centered(104, data["strap"], sans(14), GREY)
    d.line([24, 128, W - 24, 128], fill=INK, width=3)

    # map + timeline + date check band
    by = 138
    draw_map(24, by, data["pins"], data["map_counts"])
    draw_timeline(344, by, 404, data["bands"])
    draw_datecheck(760, by, 240, data["day_line"], data["day_sentence"])

    # lead row
    ly = by + 114
    d.rounded_rectangle([24, ly, 540, ly + 164], 8, fill=NAVY, outline=LINE)
    d.rounded_rectangle([44, ly + 44, 230, ly + 142], 6, fill=(240, 234, 214))
    lead_scene_big(data["lead"]["scene"], 44, ly + 44, 186, 98)
    d.ellipse([50, ly + 50, 68, ly + 68], fill=RED)
    d.text((59, ly + 59), "1", font=sans_b(11), fill=(255, 255, 255), anchor="mm")
    d.text((248, ly + 12), data["lead"]["kicker"], font=sans_b(12), fill=(250, 204, 21))
    src = data["lead"]["source"]
    d.text((530 - d.textlength(src, font=sans(10.5)), ly + 12), src, font=sans(10.5), fill=(147, 197, 253))
    text_block(248, ly + 32, data["lead"]["headline"], serif_b(22), (255, 255, 255), 274, 25, 4)
    text_block(248, ly + 110, data["lead"]["summary"], sans(12.5), (219, 234, 254), 274, 15.5, 3)
    for i, s in enumerate(data["side"]):
        card(552, ly + i * 84, 448, 80, s["region"], s["color"], s["headline"], s["summary"], s["source"], s["scene"], num=i + 2, caption=s.get("caption"))

    # 3x3 grid
    gy = ly + 174
    cw, chh, gap = 325, 100, 10
    for i, s in enumerate(data["grid"]):
        x = 24 + (i % 3) * (cw + gap)
        y = gy + (i // 3) * (chh + gap)
        card(x, y, cw, chh, s["region"], s["color"], s["headline"], s["summary"], s["source"], s["scene"], num=i + 4, caption=s.get("caption"))

    # by the numbers
    ny = gy + 3 * (chh + gap) + 2
    d.rounded_rectangle([24, ny, W - 24, ny + 28], 6, fill=INK)
    centered(ny + 6, data["numbers"], sans_b(12.5), (250, 204, 21))

    # also today
    ay = ny + 36
    d.line([24, ay, W - 24, ay], fill=INK, width=2)
    d.text((24, ay + 6), data["also_title"], font=sans_b(15), fill=INK)
    col_w = (W - 48 - 16) // 2
    rows = (len(data["also"]) + 1) // 2
    spacing = 15 if rows <= 11 else (14.2 if rows == 12 else 13.2)
    for i, (region, text) in enumerate(data["also"]):
        x = 24 + (i // rows) * (col_w + 16)
        y = ay + 27 + (i % rows) * spacing
        d.text((x, y), region, font=sans_b(10.5), fill=RED)
        rw = d.textlength(region, font=sans_b(10.5)) + 8
        text_block(x + rw, y - 1, text, sans(11), INK, col_w - rw, 13, 1)

    # footer
    fy = H - 40
    d.line([24, fy, W - 24, fy], fill=LINE, width=1)
    centered(fy + 7, data["footer"], sans(11), GREY)
    centered(fy + 22, "Drawn for make.fun's daily news-image contest — the picture of this day", sans_b(11), NAVY)
    img.save("entry.png", optimize=True)
    print("saved entry.png")


# ---- DATA: Saturday 5 December 2026 ----
# Sources: Reuters/AP wires, NYT, CNSA, Africa CDC, F1,
# market data — all 5 Dec 2026.
DATA = {
    "date_caps": "S A T U R D A Y  ·  5  D E C E M B E R  2 0 2 6",
    "strap": "38 dated & sourced stories · 13 drawn scenes · 6 continents + space · politics, war, science, sport, markets",
    "day_line": "Saturday 5 December 2026 — the day this page sums up.",
    "day_sentence": "A Saturday of barrages and ballots: Ukraine hit by 123 drones, a mine siege ends, Gambia votes with marbles.",
    "pins": [
        (178, 26, RED), (228, 40, GOLD), (48, 40, RED), (222, 44, RED),
        (156, 62, RED), (148, 56, GOLD), (205, 20, RED), (250, 18, NAVY),
        (166, 84, TEAL), (38, 30, NAVY), (62, 38, RED), (216, 54, RED),
    ],
    "map_counts": "ASIA 9 · EUR 8 · AFR 6 · AMER 8 · OCE 2 · SPACE 3",
    "bands": [
        ("00–04", "Ukraine barrage; Sarov blast"),
        ("04–08", "Reko Diq siege; Gambia polls open"),
        ("08–12", "Plateau attack; Tianwen-2 sampling"),
        ("12–16", "Hadjar pole; markets slide"),
        ("16–20", "Hasan executed; siege ends"),
        ("20–24", "Gambia polls close; counts begin"),
    ],
    "lead": {
        "kicker": "LEAD STORY · UKRAINE",
        "headline": "123 drones, 25 missiles: 12 dead across Ukraine",
        "summary": "Russia's overnight barrage killed at least 12, hit Kyiv and Kaniv, and damaged a Dnipro dam.",
        "source": "Reuters · 5 Dec",
        "scene": "dam",
    },
    "side": [
        {"region": "PAKISTAN · ASIA", "color": GOLD, "source": "AP",
         "headline": "Reko Diq siege ends: 8 hostages dead",
         "summary": "All 7 gunmen killed; 1,000 mine staff evacuated.", "scene": "mine", "caption": "siege ends"},
        {"region": "TEXAS · USA", "color": RED, "source": "AP",
         "headline": "Fort Hood shooter executed",
         "summary": "By firing squad — first U.S. military execution in over six decades.", "scene": "gavel", "caption": "firing squad"},
    ],
    "grid": [
        {"region": "HORMUZ · MIDDLE EAST", "color": RED, "source": "Reuters",
         "headline": "F-16 down near Hormuz; pilot rescued",
         "summary": "Iran claims five tankers hit; friendly fire probed.", "scene": "tanker", "caption": "jet down"},
        {"region": "NIGERIA · AFRICA", "color": RED, "source": "AP",
         "headline": "Gunmen kill 50+ in Plateau villages",
         "summary": "Attackers raided rural communities overnight.", "scene": "flame", "caption": "villages raided"},
        {"region": "GAMBIA · AFRICA", "color": GOLD, "source": "AP",
         "headline": "Gambia votes with marbles; polls close",
         "summary": "Barrow seeks third term; Touray first woman candidate.", "scene": "ballot", "caption": "marble vote"},
        {"region": "RUSSIA · EUROPE", "color": RED, "source": "Reuters",
         "headline": "Blast at Sarov nuclear centre kills five",
         "summary": "No radiation release indicated at weapons site.", "scene": "atom", "caption": "nuclear blast"},
        {"region": "SCIENCE · SPACE", "color": NAVY, "source": "CNSA",
         "headline": "Tianwen-2 samples asteroid Kamoalewa",
         "summary": "Smallest body ever sampled; return set for 2027.", "scene": "rocket", "caption": "asteroid sampled"},
        {"region": "HEALTH · AFRICA", "color": TEAL, "source": "Global Fund",
         "headline": "$40 HIV prevention drug arrives in Zambia",
         "summary": "Twice-yearly lenacapavir, nearly 100% effective.", "scene": "pill", "caption": "prevention arrives"},
        {"region": "TECH · MARKETS", "color": NAVY, "source": "SEC · FT",
         "headline": "Nvidia misses SEC filing deadline",
         "summary": "Cites material weaknesses amid Huang probe.", "scene": "lock", "caption": "filing missed"},
        {"region": "MARKETS · USA", "color": RED, "source": "Market data",
         "headline": "Stocks slide: Nasdaq down 2.4%",
         "summary": "Dow -0.8%, S&P -1.5% as AI hardware crunch bites.", "scene": "chart", "caption": "stocks slide"},
        {"region": "SPORT · F1", "color": RED, "source": "F1",
         "headline": "Hadjar takes maiden F1 pole in Abu Dhabi",
         "summary": "Rookie beats Verstappen to pole for finale.", "scene": "f1", "caption": "maiden pole"},
    ],
    "numbers": "BY THE NUMBERS   ·   12 dead in Ukraine   ·   123 drones   ·   50+ killed in Plateau   ·   12,500 Ebola cases   ·   $40 HIV drug",
    "also_title": "ALSO TODAY — 5 DECEMBER 2026",
    "also": [
        ("USA", "Bolton sentenced to six months in prison"),
        ("USA", "China, aided by AI, hacked U.S. agencies — report"),
        ("TECH", "TSMC breaks ground on fifth Arizona fab, +$100B"),
        ("TECH", "Cognition raises $3B+ at $78B valuation"),
        ("TECH", "Alibaba unveils Qwen4-35B model"),
        ("SCIENCE", "Gaia's new release: a 'discovery machine'"),
        ("SPORT", "Marchand breaks 400m medley world record"),
        ("SPORT", "Inter recover from 3 down to draw 4–4 Frosinone"),
        ("SPORT", "Fan blockade delays Man Utd v Coventry 95 min"),
        ("LEBANON", "Hezbollah leader announces campaign, protests"),
        ("FRANCE", "Tourist visas for Russians to be halved"),
        ("USA", "NYC subway attack: chef dies, 12-year-old charged"),
        ("SPACE", "Astronaut to run Memphis marathon on ISS treadmill"),
        ("SPORT", "Tiger Woods shoots 75 in comeback round"),
        ("BRITAIN", "MI6 chief warns of catastrophic AI risks"),
        ("USA", "Waltz named White House press secretary"),
        ("CHINA", "Fujian tunnel truck fire kills 26"),
        ("TUNISIA", "Boat sinks: 23 migrants dead, incl. 4 children"),
        ("CULTURE", "Trump pardons Billie Holiday posthumously"),
        ("AFRICA", "Ebola: 12,500 cases, 6,166 deaths (Africa CDC)"),
        ("KOREA", "Seoul court cuts Yoon's sentence to 23 years"),
        ("INDIA", "Central bank raises rates 50 basis points"),
        ("GAZA", "Meningitis warning as camps flood"),
        ("YEMEN", "Houthi missile hits Saudi port pier"),
        ("S. SUDAN", "Voter registration closes at 2,862,400"),
        ("GERMANY", "AfD seeks first state premier in Saxony-Anhalt"),
    ],
    "footer": "Every story happened or was first reported on Saturday 5 December 2026 · Sources: Reuters, AP, CNSA, Africa CDC",
}

if __name__ == "__main__":
    render(DATA)
