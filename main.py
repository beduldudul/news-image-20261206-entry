#!/usr/bin/env python3
"""news-image-20261206: one image summing up the world news of Sunday 6 December 2026.

Code-drawn newspaper front page (Pillow, no network, deterministic):
masthead + dateline, lead story on the Fort Hood firing squad (first US
military execution since 1961), then the China tunnel blaze, the Houthi
threat to Riyadh, the Pakistan mine attack, the Ukraine toll, and an
"also today" strip. Writes /output/entry.png (1024x1024 PNG).
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png"

PAPER = (246, 241, 227)
INK = (24, 22, 18)
RULE = (24, 22, 18)
RED = (139, 26, 26)
GREY = (90, 86, 76)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centered(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def rule(draw, y, x0=16, x1=1008, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def draw_lead_scene(draw):
    """Firing squad at dawn: wall, flag, post with a lone seated figure,
    a row of five riflemen. Silhouettes only, no gore."""
    x0, y0, x1, y1 = 16, 166, 1008, 452
    # dawn sky in horizontal bands
    top = (232, 214, 168)
    bot = (214, 178, 122)
    bands = 24
    for i in range(bands):
        t = i / (bands - 1)
        col = tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3))
        ya = y0 + (y1 - y0 - 120) * i // bands
        yb = y0 + (y1 - y0 - 120) * (i + 1) // bands
        draw.rectangle([x0, ya, x1, yb], fill=col)
    # pale sun low on the horizon
    draw.ellipse([688, 218, 744, 274], fill=(245, 230, 184))
    # distant hills
    draw.polygon([(x0, 330), (220, 296), (430, 326), (640, 300),
                  (840, 328), (x1, 306), (x1, 340), (x0, 340)], fill=(150, 122, 88))
    # back wall
    draw.rectangle([x0, 340, x1, y1], fill=(125, 114, 99))
    draw.rectangle([x0, 340, x1, 348], fill=(146, 135, 119))
    for sx in range(140, 1000, 124):
        draw.line([(sx, 348), (sx, y1)], fill=(105, 95, 82), width=2)
    # flag on a pole, left
    draw.line([(120, 252), (120, y1)], fill=(40, 36, 30), width=5)
    fx, fy = 120, 256
    for i in range(7):
        col = (178, 34, 34) if i % 2 == 0 else (240, 236, 224)
        draw.rectangle([fx, fy + i * 6, fx + 74, fy + i * 6 + 6], fill=col)
    draw.rectangle([fx, fy, fx + 30, fy + 24], fill=(38, 58, 110))
    for r in range(3):
        for c in range(4):
            draw.ellipse([fx + 4 + c * 7, fy + 4 + r * 7,
                          fx + 7 + c * 7, fy + 7 + r * 7], fill=(240, 236, 224))
    # ground
    draw.rectangle([x0, 420, x1, y1], fill=(168, 141, 104))
    # wall sign
    draw.text((880, 356), "FORT HOOD", font=font(SANS_B, 17), fill=(52, 46, 38))
    # post + lone seated figure, left of centre
    px = 300
    draw.rectangle([px - 5, 356, px + 5, 440], fill=(42, 38, 32))
    draw.ellipse([px - 13, 362, px + 13, 388], fill=(33, 29, 24))          # head
    draw.polygon([(px - 18, 388), (px + 18, 388), (px + 14, 424),
                  (px - 14, 424)], fill=(33, 29, 24))                      # torso
    draw.polygon([(px - 14, 420), (px + 6, 420), (px + 34, 440),
                  (px + 28, 446)], fill=(33, 29, 24))                      # legs
    # five riflemen in a row, facing the post
    for i, rx in enumerate((560, 628, 696, 764, 832)):
        draw.ellipse([rx - 11, 366, rx + 11, 388], fill=(33, 29, 24))      # head
        draw.rectangle([rx - 14, 388, rx + 14, 424], fill=(33, 29, 24))    # torso
        draw.rectangle([rx - 13, 424, rx - 3, 446], fill=(33, 29, 24))     # legs
        draw.rectangle([rx + 3, 424, rx + 13, 446], fill=(33, 29, 24))
        draw.line([(rx - 8, 396), (rx - 52, 372)], fill=(33, 29, 24), width=5)  # rifle


def draw_tunnel(draw, x0, y0, w, h):
    """Expressway tunnel blaze: dark arch, truck, flames, smoke."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(20, 16, 14))
    # tunnel arch
    draw.pieslice([x0 + 40, y0 + 6, x0 + w - 40, y0 + h + 60], 180, 360,
                  fill=(74, 70, 64))
    draw.rectangle([x0 + 40, y0 + h // 2, x0 + w - 40, y0 + h], fill=(74, 70, 64))
    draw.pieslice([x0 + 78, y0 + 26, x0 + w - 78, y0 + h + 40], 180, 360,
                  fill=(28, 24, 22))
    draw.rectangle([x0 + 78, y0 + h // 2 + 8, x0 + w - 78, y0 + h], fill=(28, 24, 22))
    # road
    draw.rectangle([x0, y0 + h - 22, x0 + w, y0 + h], fill=(46, 44, 42))
    for lx in range(x0 + 12, x0 + w - 12, 44):
        draw.rectangle([lx, y0 + h - 12, lx + 24, y0 + h - 8], fill=(220, 210, 180))
    # truck silhouette under the flames
    tx, ty = x0 + w // 2 - 90, y0 + h - 62
    draw.rectangle([tx, ty, tx + 150, ty + 34], fill=(12, 10, 9))
    draw.rectangle([tx + 150, ty + 8, tx + 180, ty + 34], fill=(12, 10, 9))
    draw.ellipse([tx + 22, ty + 30, tx + 42, ty + 44], fill=(8, 7, 6))
    draw.ellipse([tx + 118, ty + 30, tx + 138, ty + 44], fill=(8, 7, 6))
    draw.ellipse([tx + 156, ty + 30, tx + 172, ty + 44], fill=(8, 7, 6))
    # flames above the truck
    cx = x0 + w // 2
    draw.polygon([(cx - 95, ty + 6), (cx - 70, ty - 46), (cx - 38, ty - 10),
                  (cx - 12, ty - 58), (cx + 18, ty - 14), (cx + 44, ty - 50),
                  (cx + 70, ty - 8), (cx + 95, ty + 6)], fill=(255, 122, 26))
    draw.polygon([(cx - 58, ty + 6), (cx - 40, ty - 30), (cx - 14, ty - 4),
                  (cx + 6, ty - 38), (cx + 30, ty - 6), (cx + 58, ty + 6)],
                 fill=(255, 194, 26))
    # smoke
    for sx, sy, sr in ((cx - 60, y0 + 18, 14), (cx - 20, y0 + 8, 18),
                       (cx + 30, y0 + 14, 15), (cx + 70, y0 + 22, 11)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 116, 110))


def draw_riyadh(draw, x0, y0, w, h):
    """Night skyline, missile arc, interception burst over Riyadh."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(16, 29, 51))
    for sx, sy in ((30, 14), (90, 30), (150, 10), (230, 26), (300, 12),
                   (380, 28), (440, 14), (60, 48), (200, 44), (340, 46)):
        draw.ellipse([x0 + sx - 2, y0 + sy - 2, x0 + sx + 2, y0 + sy + 2],
                     fill=(235, 230, 210))
    # skyline
    base = y0 + h
    heights = [46, 70, 38, 88, 56, 42, 76, 34, 64, 48]
    bx = x0
    for hh in heights:
        bw = w // len(heights)
        draw.rectangle([bx + 2, base - hh, bx + bw - 2, base], fill=(8, 12, 22))
        for wy in range(base - hh + 8, base - 6, 14):
            draw.rectangle([bx + 6, wy, bx + 12, wy + 6], fill=(255, 200, 90))
        bx += bw
    # tall tower with an arch opening (Kingdom Centre style)
    tx = x0 + w - 118
    draw.polygon([(tx, base), (tx + 10, base - 104), (tx + 52, base - 104),
                  (tx + 62, base)], fill=(8, 12, 22))
    draw.pieslice([tx + 16, base - 104, tx + 46, base - 58], 180, 360,
                  fill=(16, 29, 51))
    # missile arc + interception burst
    draw.arc([x0 + 150, y0 - 30, x0 + 430, y0 + 130], 200, 330,
             fill=(240, 236, 220), width=3)
    bx2, by2 = x0 + 330, y0 + 34
    for r, col in ((30, (255, 122, 26)), (20, (255, 194, 26)), (10, (255, 240, 180))):
        draw.polygon([(bx2 - r, by2), (bx2 - r // 2, by2 - r // 2),
                      (bx2, by2 - r), (bx2 + r // 2, by2 - r // 2),
                      (bx2 + r, by2), (bx2 + r // 2, by2 + r // 2),
                      (bx2, by2 + r), (bx2 - r // 2, by2 + r // 2)], fill=col)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=5)

    # ---- masthead ----
    centered(d, W // 2, 22, "THE WORLD TODAY", font(SERIF_B, 88))
    rule(d, 118)
    rule(d, 122, width=1)
    centered(d, W // 2, 130, "SUNDAY  6  DECEMBER  2026", font(SERIF_B, 30))
    rule(d, 164)

    # ---- lead story: Fort Hood firing squad ----
    draw_lead_scene(d)
    centered(d, W // 2, 460, "U N I T E D   S T A T E S  ·  J U S T I C E",
             font(SANS_B, 16), fill=RED)
    centered(d, W // 2, 482, "FIRING SQUAD AT FORT HOOD", font(SERIF_B, 40))
    sub = ("First U.S. military execution since 1961 — Army Maj. Nidal Hasan, "
           "the 2009 gunman who killed 13, put to death on Saturday at the "
           "Texas base where he opened fire.")
    y = 526
    for line in wrap(d, sub, font(SERIF, 19), 960):
        centered(d, W // 2, y, line, font(SERIF, 19))
        y += 24
    rule(d, 572)

    # ---- middle row: two stories ----
    panels = [
        (16, "TUNNEL BLAZE KILLS 26",
         "A truck fire traps drivers in a Fujian expressway tunnel; "
         "26 people die in eastern China.", draw_tunnel),
        (520, "RIYADH UNDER THREAT",
         "Saudi coalition answers Houthi attacks on Riyadh; "
         "a missile is intercepted.", draw_riyadh),
    ]
    for x0, head, sub, scene in panels:
        scene(d, x0, 580, 488, 112)
        centered(d, x0 + 244, 698, head, font(SERIF_B, 30))
        y = 734
        for line in wrap(d, sub, font(SERIF, 18), 470):
            centered(d, x0 + 244, y, line, font(SERIF, 18))
            y += 23
    rule(d, 788)

    # ---- bottom row: Ukraine toll + Pakistan mine ----
    d.text((32, 800), "UK SPY CHIEF SAYS", font=font(SANS_B, 16), fill=RED)
    d.text((32, 818), "600,000", font=font(SERIF_B, 48), fill=RED)
    d.text((32, 872), "RUSSIAN TROOPS KILLED IN UKRAINE",
           font=font(SERIF_B, 20), fill=INK)
    y = 902
    for line in wrap(d, "More than 600,000 Russian troops killed since the "
                        "invasion began, the head of MI6 says.",
                     font(SERIF, 16), 460):
        d.text((32, y), line, font=font(SERIF, 16), fill=INK)
        y += 20
    d.line([(508, 796), (508, 940)], fill=RULE, width=2)
    d.text((528, 800), "PAKISTAN", font=font(SANS_B, 16), fill=RED)
    d.text((528, 822), "8 KILLED AT PAKISTAN MINE", font=font(SERIF_B, 27),
           fill=INK)
    y = 868
    for line in wrap(d, "Gunmen storm Barrick's Reko Diq gold mine; eight "
                        "hostages die and all seven attackers are killed.",
                     font(SERIF, 16), 460):
        d.text((528, y), line, font=font(SERIF, 16), fill=INK)
        y += 20
    rule(d, 946)

    # ---- also-today strip + footer ----
    ticker = ("ALSO TODAY:  Israel approves Gaza peacekeepers  ·  TSMC breaks "
              "ground on a 5th Arizona fab  ·  Nvidia delays its filing as "
              "Huang is investigated  ·  China tested a satellite missile "
              "interception  ·  Mangione tells the judge: \u2018not a hero\u2019")
    y = 952
    for line in wrap(d, ticker, font(SERIF, 16), 976):
        centered(d, W // 2, y, line, font(SERIF, 16))
        y += 20
    centered(d, W // 2, 998, "— THE DAY'S NEWS IN ONE IMAGE —",
             font(SANS, 13), fill=GREY)
    return img


def main():
    os.makedirs("/output", exist_ok=True)
    build().save(OUT, format="PNG")


if __name__ == "__main__":
    main()
