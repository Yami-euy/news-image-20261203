#!/usr/bin/env python3
"""Render THE THURSDAY GLOBE — front page summing up Thursday 3 December 2026.
Drawn locally with PIL. All stories sourced from Reuters/AP/BBC/Copernicus/WMO/AFP
reporting of 3 December 2026. Output: entry.png, 1024x1024, under 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

CREAM = (246, 241, 227)
PAPER = (252, 249, 240)
NAVY = (22, 35, 63)
NAVY2 = (38, 56, 92)
RED = (176, 42, 48)
GOLD = (196, 154, 60)
TEAL = (31, 111, 107)
GREY = (90, 90, 88)
DARK = (28, 28, 26)
LIGHT_LINE = (205, 198, 180)
SKY = (168, 196, 214)
SMOKE = (120, 124, 128)


def font(name, size):
    """Load a bundled font, falling back to system fonts, then PIL default."""
    for path in (os.path.join(FONTS, name),
                 "/usr/share/fonts/truetype/dejavu/" + name,
                 "/usr/share/fonts/truetype/liberation/" + name):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default(size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

F_MAST = font(SERIF_B, 62)
F_MAST_SUB = font(SANS, 15)
F_TOPBAR = font(SANS_B, 14)
F_LEAD_H = font(SERIF_B, 24)
F_LEAD_D = font(SANS, 13)
F_STRIP_H = font(SERIF_B, 21)
F_STRIP_D = font(SANS, 13)
F_COL_H = font(SANS_B, 12)
F_TAG = font(SANS_B, 10)
F_HEAD = font(SERIF_B, 13)
F_DEK = font(SANS, 11)
F_TIME_H = font(SANS_B, 13)
F_TIME_T = font(SANS, 11)
F_FOOT = font(SANS, 11)

W, H = 1024, 1024
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

M = 24                      # outer margin
CW = W - 2 * M              # 976 content width


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(x, y, w, color=NAVY, width=2):
    d.line([(x, y), (x + w, y)], fill=color, width=width)


def one_line(text, fnt, max_w):
    """Truncate text to a single line that fits max_w, with ellipsis."""
    if fnt.getlength(text) <= max_w:
        return text
    while text and fnt.getlength(text + "…") > max_w:
        text = text[:-1]
    return text + "…"


# ---------------------------------------------------------------- top bar
d.rectangle([0, 0, W, 34], fill=NAVY)
d.text((M, 9), "WORLD NEWS  •  THURSDAY", font=F_TOPBAR, fill=(255, 255, 255))
rb = "27 STORIES  •  6 CONTINENTS"
d.text((W - M - F_TOPBAR.getlength(rb), 9), rb, font=F_TOPBAR, fill=(255, 214, 130))

# ---------------------------------------------------------------- masthead
y = 52
d.text(((W - F_MAST.getlength("THE THURSDAY GLOBE")) / 2, y),
       "THE THURSDAY GLOBE", font=F_MAST, fill=NAVY)
y += 76
rule(M, y, CW, NAVY, 3)
y += 8
sub = "Thursday, 3 December 2026  —  One day's world news, in one picture"
d.text(((W - F_MAST_SUB.getlength(sub)) / 2, y), sub, font=F_MAST_SUB, fill=GREY)
y += 24
rule(M, y, CW, LIGHT_LINE, 1)
y += 12

# ---------------------------------------------------------------- lead row
lead_h = 196
lx, lw = M, 478
rx = M + 498
# --- left lead: Kyiv, drawn skyline panel
d.rectangle([lx, y, lx + lw, y + lead_h], outline=NAVY, width=2, fill=PAPER)
py = y + 8
# sky panel
d.rectangle([lx + 8, py, lx + lw - 8, py + 74], fill=SKY)
# buildings
bx = lx + 16
for bw, bh in ((46, 52), (34, 66), (58, 40), (40, 58), (52, 46), (36, 62), (48, 44)):
    d.rectangle([bx, py + 78 - bh, bx + bw, py + 78], fill=NAVY2)
    bx += bw + 6
# fire glow + smoke (small flame on a rooftop, smoke rising)
d.ellipse([lx + 308, py + 26, lx + 324, py + 44], fill=(232, 120, 40))
d.ellipse([lx + 312, py + 20, lx + 322, py + 34], fill=(240, 170, 60))
d.ellipse([lx + 296, py + 6, lx + 322, py + 24], fill=SMOKE)
d.ellipse([lx + 308, py - 2, lx + 330, py + 14], fill=(150, 152, 154))
ty = py + 82
d.text((lx + 12, ty), "KYIV  —  WAR IN UKRAINE", font=F_TAG, fill=RED)
ty += 17
ty = text_block(lx + 12, ty, wrap("Russian strike hits Kyiv mall; four killed",
                                   F_LEAD_H, lw - 24), F_LEAD_H, NAVY, 27)
ty += 2
text_block(lx + 12, ty, wrap("A missile hit the Oasis mall in Obolon; 26 hurt. "
                             "Day three of strikes; 33 dead in three days.",
                             F_LEAD_D, lw - 24), F_LEAD_D, DARK, 16)

# --- right lead: climate, drawn globe + thermometer
d.rectangle([rx, y, rx + lw, y + lead_h], outline=NAVY, width=2, fill=PAPER)
py = y + 8
d.rectangle([rx + 8, py, rx + lw - 8, py + 74], fill=(214, 232, 226))
# globe
cx, cy, r = rx + 62, py + 39, 32
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 130, 180),
          outline=NAVY, width=2)
d.ellipse([cx - 12, cy - 20, cx + 8, cy + 2], fill=(90, 170, 110))
d.ellipse([cx - 4, cy + 10, cx + 18, cy + 26], fill=(90, 170, 110))
# thermometer
tx = rx + 330
d.rectangle([tx, py + 6, tx + 22, py + 62], fill=(255, 255, 255), outline=NAVY, width=2)
d.rectangle([tx + 3, py + 26, tx + 19, py + 59], fill=RED)
d.ellipse([tx - 6, py + 52, tx + 28, py + 78], fill=RED, outline=NAVY, width=2)
d.text((tx + 34, py + 30), "+2.05°C", font=F_TAG, fill=RED)
d.text((rx + 130, py + 30), "NOVEMBER", font=F_TAG, fill=TEAL)
d.text((rx + 130, py + 47), "HOTTEST MONTH", font=F_TAG, fill=TEAL)
ty = py + 82
d.text((rx + 12, ty), "CLIMATE  —  A FIRST", font=F_TAG, fill=RED)
ty += 17
ty = text_block(rx + 12, ty, wrap("November: first month past 2°C",
                                   F_LEAD_H, lw - 24), F_LEAD_H, NAVY, 27)
ty += 2
text_block(rx + 12, ty, wrap("November averaged 2.05°C above pre-industrial levels — "
                             "a record. WMO: strongest El Niño since 1950.",
                             F_LEAD_D, lw - 24), F_LEAD_D, DARK, 16)
y += lead_h + 10

# ---------------------------------------------------------------- India strip
strip_h = 62
d.rectangle([M, y, M + CW, y + strip_h], fill=(250, 238, 205), outline=GOLD, width=2)
sy = y + 8
d.text((M + 12, sy), "INDIA  —  PARLIAMENT", font=F_TAG, fill=RED)
sy += 16
text_block(M + 12, sy, wrap("Parliament clears 850-seat house: Rajya Sabha passes the "
                            "delimitation package 177–65; the Lok Sabha grows from 543 to "
                            "850 seats, a third reserved for women.",
                            F_STRIP_D, CW - 24), F_STRIP_D, DARK, 17)
y += strip_h + 10

# ---------------------------------------------------------------- story grid
TAG_COLORS = {"EUROPE": NAVY2, "MIDDLE EAST": (140, 60, 20), "AFRICA": (120, 80, 10),
              "ASIA": TEAL, "AMERICAS": (90, 40, 110), "TECH": (30, 90, 90),
              "SPORT": (40, 100, 40), "WORLD": NAVY2}

COLS = [
    ("EUROPE  •  SPORT", [
        ("EUROPE", "Le Pen and Mélenchon both target Germany",
         "Frontrunners attack Berlin ahead of May's run-off."),
        ("EUROPE", "Merkel warns against AfD premier",
         "Ex-chancellor urges parties to shun AfD's Siegmund."),
        ("EUROPE", "Moscow summons French and British envoys",
         "Kremlin protests a fake Macron–Burnham call."),
        ("EUROPE", "OSCE meets in Lugano to pick 2027 chair",
         "Ministers of 57 states seek a unanimous choice."),
        ("EUROPE", "Hottest summer cost €111.8bn",
         "Heat, drought and floods cost the EU €111.8bn."),
        ("EUROPE", "France plans eight more reactors",
         "Paris unveils new nuclear build, citing AI."),
        ("EUROPE", "Remains of six returned to French Guiana",
         "Six Indigenous ancestors return from Paris."),
        ("SPORT", "World Cup draw on Friday",
         "Federations gather in Washington for the draw."),
    ]),
    ("MIDDLE EAST  •  AFRICA", [
        ("MIDDLE EAST", "500 Gaza troops ‘within 60 days’",
         "Morocco, Kosovo and Albania sign on to force."),
        ("MIDDLE EAST", "Houthi missile debris hits Riyadh tower",
         "Four hurt as debris strikes an office tower."),
        ("MIDDLE EAST", "Houthi strike kills Syria navy chief",
         "Navy commander and three officers killed."),
        ("MIDDLE EAST", "Storm floods 67 Gaza tent camps",
         "Rain swamps shelters for 4,902 families."),
        ("MIDDLE EAST", "US opens military aid to Syria",
         "Kurdish integration talks continue."),
        ("AFRICA", "Boat toll off Mauritania: 224 dead",
         "171 of 395 aboard survive the capsizing."),
        ("AFRICA", "Rebels push 1,700 to flee DR Congo",
         "1,725 cross into Burundi in 72 hours: IRC."),
        ("MIDDLE EAST", "Hormuz fighting at summer high",
         "US turns 163 vessels from Iranian ports."),
    ]),
    ("ASIA  •  AMERICAS  •  TECH", [
        ("ASIA", "Kim ends three-day China visit",
         "Tours Tianjin port, then boards his train home."),
        ("ASIA", "Japan, Philippines, Australia deepen defence ties",
         "Tokyo to supply surveillance kit; Beijing objects."),
        ("ASIA", "New Asia Forum opens in Bali",
         "Prabowo hosts leaders chasing $30bn in deals."),
        ("ASIA", "Nepal lists 3,915 flood missing as dead",
         "3,292 Nepalis and 623 foreigners recorded dead."),
        ("AMERICAS", "$31bn tariff-refund suit filed",
         "Importers seek refunds on illegal Section 122 levies."),
        ("AMERICAS", "Nvidia chief grilled on chips",
         "Huang faces 12 hours of Senate questions."),
        ("TECH", "FCC clears SpaceX's 1m AI satellites",
         "Astronomers warn of collision risk in orbit."),
        ("TECH", "Perplexity stops an AI hacker",
         "Agent built on Cairn harness tried to steal tokens."),
    ]),
]

col_w = 316
gap = 14
grid_top = y
grid_h = 452
for ci, (chead, stories) in enumerate(COLS):
    cx = M + ci * (col_w + gap)
    d.rectangle([cx, grid_top, cx + col_w, grid_top + 20], fill=NAVY)
    d.text((cx + 8, grid_top + 3), chead, font=F_COL_H, fill=(255, 255, 255))
    sy = grid_top + 28
    for tag, head, dek in stories:
        color = TAG_COLORS.get(tag, NAVY2)
        d.text((cx + 2, sy), tag, font=F_TAG, fill=color)
        sy += 13
        hl = wrap(head, F_HEAD, col_w - 4)
        sy = text_block(cx + 2, sy, hl[:2], F_HEAD, NAVY, 15)
        d.text((cx + 2, sy), one_line(dek, F_DEK, col_w - 4), font=F_DEK, fill=DARK)
        sy += 15
        sy += 7
y = grid_top + grid_h + 8

# ---------------------------------------------------------------- timeline
rule(M, y, CW, NAVY, 2)
y += 8
d.text((M, y), "THE DAY IN TIME  —  MORNING TO EVENING", font=F_TIME_H, fill=NAVY)
y += 20
tl = [("WMO warns of", "strongest El Niño"),
      ("Kyiv mall", "struck"),
      ("Rajya Sabha passes", "850-seat bill"),
      ("Gaza force", "briefs press"),
      ("Kim ends", "China visit"),
      ("$31bn tariff", "suit filed")]
seg = CW / 6
d.line([(M + 10, y + 4), (M + CW - 10, y + 4)], fill=GOLD, width=3)
for i, (a, b) in enumerate(tl):
    cx = M + seg * i + seg / 2
    d.ellipse([cx - 6, y - 2, cx + 6, y + 10], fill=RED, outline=NAVY, width=1)
    ta = F_TIME_T.getlength(a)
    d.text((cx - ta / 2, y + 14), a, font=F_TIME_T, fill=DARK)
    tb = F_TIME_T.getlength(b)
    d.text((cx - tb / 2, y + 27), b, font=F_TIME_T, fill=DARK)
y += 46

# ---------------------------------------------------------------- footer
rule(M, y, CW, LIGHT_LINE, 1)
y += 6
foot = "Sources: Reuters  •  AP  •  BBC  •  Copernicus Climate Change Service  •  WMO  •  AFP  —  All stories reported on Thursday 3 December 2026."
d.text((M, y), foot, font=F_FOOT, fill=GREY)
y += 16
d.text((M, y), "THE THURSDAY GLOBE — drawn for 3 December 2026.",
       font=F_FOOT, fill=GREY)

out = os.path.join(HERE, "entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes", img.size)
