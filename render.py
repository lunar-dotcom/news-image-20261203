#!/usr/bin/env python3
"""Render v2 entry image: THE WORLD IN ONE DAY — Thursday 3 December 2026.
Programmatic PIL render: masthead, 3 leads, 14 drawn scene vignettes,
world map with markers, 50 dated stories, day timeline (UTC).
All facts verified against Reuters / wire roundups of 3 Dec 2026 (see SOURCES.md).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu"

def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)

PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GREY = (110, 108, 100)
LINE = (180, 174, 158)
TINTS = [(232, 222, 196), (214, 228, 232), (228, 220, 232), (220, 232, 214),
         (238, 226, 210), (222, 226, 240), (240, 224, 214), (216, 230, 222)]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 16
CW = W - 2 * MX  # 992

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def rule(x0, y, x1, wdt=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

# ---------------------------------------------------------------- masthead
text(W // 2, 10, "THE WORLD IN ONE DAY", SERIF_B(42), anchor="ma")
text(W // 2, 58, "THURSDAY  ·  3  DECEMBER  2026", SANS_B(19), fill=RED, anchor="ma")
text(W // 2, 82, "50 stories  ·  14 drawn scenes  ·  a world map  ·  the day, hour by hour",
     SANS(11), fill=GREY, anchor="ma")
rule(MX, 100, W - MX, 3)

# ---------------------------------------------------------------- leads
leads = [
    ("LEAD  ·  CHINA", "KIM HEADS HOME",
     "Kim Jong Un ends his first state visit to China; Xi pledges “unwavering support”."),
    ("LEAD  ·  UNITED STATES", "EPSTEIN BILL TO TRUMP",
     "Senate passes the Epstein Files Transparency Act unanimously; the House voted 419–4."),
    ("LEAD  ·  INDIA", "PARLIAMENT CLEARS DELIMITATION",
     "Rajya Sabha votes 177–65; Lok Sabha to grow to 850 seats, a third reserved for women."),
]
ly = 108
for i, (kick, head, deck) in enumerate(leads):
    x = MX + i * 334
    text(x, ly, kick, SANS_B(10), fill=RED)
    for j, ln in enumerate(wrap(head, SANS_B(15), 318)):
        text(x, ly + 15 + j * 18, ln, SANS_B(15))
    for j, ln in enumerate(wrap(deck, SANS(11), 318)):
        text(x, ly + 53 + j * 14, ln, SANS(11), fill=(60, 60, 60))
    if i < 2:
        d.line([(x + 322, ly + 2), (x + 322, ly + 76)], fill=LINE, width=1)
rule(MX, 192, W - MX, 2)

# ---------------------------------------------------------------- scenes
text(MX, 198, "THE DAY IN PICTURES — 14 DRAWN SCENES", SANS_B(12), fill=NAVY)
SCENES = [
    ("Parliament, Delhi", "parliament"),
    ("Rocket over Earth", "rocket"),
    ("Cricket stadium", "stadium"),
    ("Chess: Game 7", "chess"),
    ("Storm over Gaza", "storm"),
    ("Tanker in Hormuz", "tanker"),
    ("Markets slide", "chart"),
    ("Reactor goes critical", "reactor"),
    ("Air India jet", "plane"),
    ("Drones over Kyiv", "kyiv"),
    ("The gavel falls", "gavel"),
    ("Boats off Crete", "boat"),
    ("Chips on the Hill", "chip"),
    ("Space shield", "satellite"),
]

def scene(kind, x0, y0, x1, y1):
    """Draw a small pictorial vignette inside (x0,y0,x1,y1)."""
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = x1 - x0, y1 - y0
    sky = (214, 228, 236)
    d.rectangle([x0, y0, x1, y1], fill=sky)
    ground = (196, 188, 160)
    d.rectangle([x0, y1 - 14, x1, y1], fill=ground)
    if kind == "parliament":
        d.rectangle([x0 + 18, y0 + 34, x1 - 18, y1 - 14], fill=(226, 214, 190), outline=INK)
        d.ellipse([cx - 16, y0 + 12, cx + 16, y0 + 40], fill=RED, outline=INK)
        d.rectangle([cx - 2, y0 + 4, cx + 2, y0 + 14], fill=INK)
        for i in range(5):
            px = x0 + 28 + i * 18
            d.rectangle([px, y0 + 44, px + 7, y1 - 14], fill=NAVY)
        d.polygon([(x0 + 10, y0 + 34), (x1 - 10, y0 + 34), (cx, y0 + 22)], fill=NAVY)
    elif kind == "rocket":
        d.ellipse([x0 + 8, y1 - 34, x1 - 8, y1 - 8], fill=(90, 140, 90), outline=INK)
        d.polygon([(cx - 8, y0 + 8), (cx + 8, y0 + 8), (cx, y0 + 28)], fill=RED)
        d.rectangle([cx - 7, y0 + 26, cx + 7, y0 + 48], fill=(240, 240, 240), outline=INK)
        d.polygon([(cx - 14, y0 + 44), (cx - 7, y0 + 34), (cx - 7, y0 + 48)], fill=RED)
        d.polygon([(cx + 14, y0 + 44), (cx + 7, y0 + 34), (cx + 7, y0 + 48)], fill=RED)
        d.polygon([(cx - 5, y0 + 48), (cx + 5, y0 + 48), (cx + 9, y0 + 60), (cx - 9, y0 + 60)], fill=(255, 170, 40))
        for sx, sy in [(x0 + 14, y0 + 10), (x1 - 16, y0 + 22), (x0 + 26, y0 + 30)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    elif kind == "stadium":
        d.ellipse([x0 + 8, y0 + 16, x1 - 8, y1 - 10], outline=NAVY, width=3)
        d.ellipse([x0 + 22, y0 + 30, x1 - 22, y1 - 22], fill=(110, 180, 110), outline=INK)
        d.rectangle([cx - 22, cy - 4, cx + 22, cy + 4], fill=(240, 230, 200), outline=INK)
        d.ellipse([cx - 3, cy - 12, cx + 3, cy - 6], fill=RED, outline=INK)
        for i in range(7):
            px = x0 + 18 + i * 16
            d.rectangle([px, y0 + 18, px + 8, y0 + 26], fill=RED if i % 2 else NAVY)
    elif kind == "chess":
        s = 9
        bx, by = cx - 4 * s, y0 + 8
        for r in range(8):
            for c in range(8):
                col = (250, 250, 250) if (r + c) % 2 == 0 else INK
                d.rectangle([bx + c * s, by + r * s, bx + (c + 1) * s, by + (r + 1) * s], fill=col)
        d.rectangle([bx, by, bx + 8 * s, by + 8 * s], outline=INK, width=2)
        d.ellipse([bx + 2 * s + 1, by + 1 * s + 1, bx + 3 * s - 1, by + 2 * s - 1], fill=RED, outline=INK)
        d.ellipse([bx + 5 * s + 1, by + 6 * s + 1, bx + 6 * s - 1, by + 7 * s - 1], fill=NAVY, outline=(255, 255, 255))
    elif kind == "storm":
        d.polygon([(x0 + 20, y0 + 30), (x0 + 46, y0 + 14), (x0 + 78, y0 + 16),
                   (x0 + 104, y0 + 30), (x0 + 96, y0 + 40), (x0 + 28, y0 + 40)], fill=(90, 95, 110), outline=INK)
        for i, rx in enumerate([x0 + 34, x0 + 58, x0 + 82]):
            d.line([(rx, y0 + 44), (rx - 4, y0 + 54)], fill=NAVY, width=2)
        for tx in [x0 + 22, x0 + 62, x0 + 96]:
            d.polygon([(tx, y1 - 30), (tx + 22, y1 - 30), (tx + 18, y1 - 14), (tx + 4, y1 - 14)], fill=(200, 170, 120), outline=INK)
    elif kind == "tanker":
        d.rectangle([x0 + 14, y0 + 34, x1 - 14, y0 + 52], fill=(150, 60, 50), outline=INK)
        d.rectangle([x0 + 20, y0 + 22, x0 + 44, y0 + 34], fill=(240, 240, 240), outline=INK)
        d.rectangle([x0 + 84, y0 + 26, x0 + 96, y0 + 34], fill=(240, 240, 240), outline=INK)
        d.ellipse([cx - 6, y0 + 8, cx + 6, y0 + 20], fill=INK)
        for i in range(3):
            d.line([(cx - 10 + i * 4, y0 + 8), (cx - 14 + i * 4, y0 + 2)], fill=INK, width=1)
        d.polygon([(cx - 10, y0 + 20), (cx + 10, y0 + 20), (cx, y0 + 30)], fill=(255, 170, 40))
        for wx in range(x0 + 6, x1 - 6, 18):
            d.arc([wx, y1 - 22, wx + 16, y1 - 10], 180, 360, fill=NAVY, width=2)
    elif kind == "chart":
        pts = [(x0 + 10, y0 + 20), (x0 + 30, y0 + 30), (x0 + 50, y0 + 24),
               (x0 + 70, y0 + 42), (x0 + 90, y0 + 38), (x0 + 110, y0 + 56)]
        d.line(pts, fill=RED, width=3)
        d.polygon(pts + [(x0 + 110, y1 - 14), (x0 + 10, y1 - 14)], fill=(240, 180, 180))
        d.line([(x0 + 10, y0 + 14), (x0 + 10, y1 - 14)], fill=INK, width=1)
        d.line([(x0 + 10, y1 - 14), (x1 - 8, y1 - 14)], fill=INK, width=1)
        for bx in [x0 + 26, x0 + 58, x0 + 90]:
            d.rectangle([bx, y0 + 40, bx + 8, y0 + 52], fill=NAVY)
    elif kind == "reactor":
        d.polygon([(cx - 26, y1 - 14), (cx - 16, y0 + 16), (cx + 16, y0 + 16), (cx + 26, y1 - 14)], fill=(235, 235, 235), outline=INK)
        d.ellipse([cx - 16, y0 + 12, cx + 16, y0 + 22], fill=(200, 200, 200), outline=INK)
        d.ellipse([cx - 5, y0 + 34, cx + 5, y0 + 44], fill=(255, 200, 60), outline=INK)
        for sx, sy in [(x0 + 14, y0 + 12), (x1 - 14, y0 + 20), (x0 + 24, y0 + 30)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
        d.rectangle([x1 - 34, y0 + 40, x1 - 14, y1 - 14], fill=(180, 180, 180), outline=INK)
    elif kind == "plane":
        d.polygon([(x0 + 8, cy - 2), (x1 - 30, cy - 6), (x1 - 8, cy), (x1 - 30, cy + 6), (x0 + 8, cy + 4)], fill=(240, 240, 240), outline=INK)
        d.polygon([(cx - 6, cy - 4), (cx + 6, cy - 4), (cx + 2, cy - 18), (cx - 10, cy - 18)], fill=RED)
        d.polygon([(cx + 2, cy + 4), (cx + 12, cy + 4), (cx + 8, cy + 16), (cx - 2, cy + 16)], fill=RED)
        d.polygon([(x0 + 14, cy - 2), (x0 + 26, cy - 2), (x0 + 22, cy - 14), (x0 + 14, cy - 12)], fill=NAVY)
        for i in range(4):
            d.ellipse([x0 + 34 + i * 8, cy - 3, x0 + 38 + i * 8, cy + 1], fill=NAVY)
    elif kind == "kyiv":
        for bx in [x0 + 16, x0 + 52, x0 + 88]:
            d.rectangle([bx, y0 + 30, bx + 26, y1 - 14], fill=(200, 190, 170), outline=INK)
            for wy in [y0 + 36, y0 + 46]:
                d.rectangle([bx + 4, wy, bx + 10, wy + 5], fill=(140, 180, 220))
                d.rectangle([bx + 16, wy, bx + 22, wy + 5], fill=(140, 180, 220))
        d.polygon([(cx - 4, y0 + 8), (cx + 4, y0 + 8), (cx + 2, y0 + 16), (cx - 2, y0 + 16)], fill=INK)
        d.ellipse([cx - 12, y0 + 14, cx + 12, y0 + 22], fill=(120, 120, 120), outline=INK)
        d.polygon([(cx - 14, y0 + 26), (cx + 14, y0 + 26), (cx, y0 + 34)], fill=(255, 170, 40))
        d.ellipse([x1 - 22, y0 + 10, x1 - 12, y0 + 20], fill=(255, 200, 60), outline=INK)
    elif kind == "gavel":
        d.rectangle([cx - 26, y0 + 26, cx + 14, y0 + 38], fill=(150, 100, 50), outline=INK)
        d.rectangle([cx + 10, y0 + 20, cx + 18, y0 + 44], fill=(120, 80, 40), outline=INK)
        d.line([(cx - 30, y0 + 44), (cx + 30, y0 + 44)], fill=INK, width=3)
        d.rectangle([x0 + 12, y1 - 30, x0 + 44, y1 - 16], fill=(250, 250, 250), outline=INK)
        for ln in range(3):
            d.line([(x0 + 16, y1 - 27 + ln * 4), (x0 + 40, y1 - 27 + ln * 4)], fill=GREY, width=1)
        d.text((x1 - 12, y0 + 12), "§", font=SANS_B(16), fill=RED, anchor="ra")
    elif kind == "boat":
        d.polygon([(x0 + 20, y0 + 40), (x1 - 20, y0 + 40), (x1 - 32, y0 + 54), (x0 + 32, y0 + 54)], fill=(120, 80, 50), outline=INK)
        d.line([(cx, y0 + 40), (cx, y0 + 16)], fill=INK, width=2)
        d.polygon([(cx, y0 + 16), (cx, y0 + 38), (cx + 22, y0 + 38)], fill=(255, 255, 255), outline=INK)
        for wx in range(x0 + 8, x1 - 8, 16):
            d.arc([wx, y1 - 20, wx + 14, y1 - 8], 180, 360, fill=NAVY, width=2)
        d.ellipse([x0 + 14, y0 + 12, x0 + 24, y0 + 22], fill=(255, 200, 60), outline=INK)
    elif kind == "chip":
        d.rectangle([cx - 22, y0 + 20, cx + 22, y0 + 58], fill=(40, 40, 60), outline=INK, width=2)
        d.rectangle([cx - 12, y0 + 30, cx + 12, y0 + 48], fill=(90, 200, 160), outline=(255, 255, 255))
        for i in range(4):
            px = cx - 18 + i * 12
            d.line([(px, y0 + 20), (px, y0 + 10)], fill=INK, width=2)
            d.line([(px, y0 + 58), (px, y0 + 68)], fill=INK, width=2)
            py = y0 + 26 + i * 11
            d.line([(cx - 22, py), (cx - 32, py)], fill=INK, width=2)
            d.line([(cx + 22, py), (cx + 32, py)], fill=INK, width=2)
        d.polygon([(x0 + 10, y0 + 8), (x0 + 34, y0 + 8), (x0 + 22, y0 + 20)], fill=RED)
    elif kind == "satellite":
        d.rectangle([cx - 16, y0 + 26, cx + 16, y0 + 46], fill=(200, 200, 210), outline=INK)
        d.rectangle([cx - 44, y0 + 30, cx - 18, y0 + 42], fill=NAVY, outline=INK)
        d.rectangle([cx + 18, y0 + 30, cx + 44, y0 + 42], fill=NAVY, outline=INK)
        d.line([(cx, y0 + 26), (cx + 10, y0 + 12)], fill=INK, width=2)
        d.ellipse([cx + 6, y0 + 6, cx + 16, y0 + 16], fill=RED, outline=INK)
        d.arc([x0 + 6, y0 + 44, x1 - 6, y1 - 2], 200, 340, fill=NAVY, width=2)
        for sx, sy in [(x0 + 12, y0 + 14), (x1 - 12, y0 + 26), (x0 + 30, y0 + 8)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))

sy = 216
for row in range(2):
    for col in range(7):
        i = row * 7 + col
        x0 = MX + col * 142
        x1 = x0 + 138
        y0 = sy + row * 100
        y1 = y0 + 94
        label, kind = SCENES[i]
        d.rectangle([x0, y0, x1, y1], fill=TINTS[i % len(TINTS)], outline=LINE)
        scene(kind, x0 + 3, y0 + 3, x1 - 3, y0 + 66)
        for j, ln in enumerate(wrap(label, SANS_B(9), 130)):
            text(cx if False else x0 + 69, y0 + 70 + j * 11, ln, SANS_B(9), anchor="ma")
rule(MX, 420, W - MX, 2)

# ---------------------------------------------------------------- map
text(MX, 426, "THE WORLD — WHERE IT HAPPENED", SANS_B(12), fill=NAVY)
text(MX + 640, 426, "BY REGION  ·  BY FIELD", SANS_B(12), fill=NAVY)

MAP_X, MAP_Y, MAP_W, MAP_H = MX, 446, 620, 118
d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=(226, 234, 240), outline=LINE)

def project(lon, lat):
    x = MAP_X + (lon + 170) / 360.0 * MAP_W
    y = MAP_Y + (75 - lat) / 130.0 * MAP_H
    return (x, y)

CONTINENTS = {
    "NAm": [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,80),(-75,72),(-60,60),(-55,47),(-70,42),(-75,35),(-80,25),(-90,20),(-97,16),(-105,20),(-117,33),(-125,40),(-125,49),(-140,60),(-155,58),(-165,60)],
    "SAm": [(-80,10),(-75,5),(-60,0),(-50,-5),(-40,-20),(-48,-28),(-58,-38),(-65,-45),(-70,-55),(-73,-40),(-72,-20),(-77,-12),(-80,-5)],
    "Africa": [(-17,15),(-10,30),(0,36),(10,37),(20,32),(32,31),(35,28),(43,12),(51,11),(48,0),(40,-10),(35,-20),(32,-28),(20,-35),(15,-30),(12,-18),(9,-2),(9,4),(-8,5),(-13,8)],
    "Europe": [(-10,36),(-9,43),(-2,48),(0,50),(5,53),(8,57),(10,59),(18,56),(21,55),(24,59),(28,60),(30,62),(30,70),(25,71),(18,69),(12,65),(5,60),(-5,58),(-10,54),(-10,48)],
    "Asia": [(30,70),(40,68),(50,69),(60,70),(70,72),(80,73),(100,76),(120,73),(140,72),(160,70),(170,66),(162,60),(158,52),(142,45),(135,43),(127,40),(122,32),(120,25),(110,20),(105,10),(100,8),(95,15),(90,22),(85,20),(80,8),(77,8),(72,20),(66,25),(60,25),(55,26),(50,29),(48,30),(43,35),(40,36),(36,36),(30,36)],
    "Oceania": [(113,-22),(114,-30),(115,-35),(124,-33),(130,-32),(137,-35),(140,-38),(147,-39),(150,-37),(153,-32),(153,-27),(146,-19),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
}
for pts in CONTINENTS.values():
    d.polygon([project(lo, la) for lo, la in pts], fill=(214, 206, 182), outline=(90, 85, 70))

MARKERS = [
    (1, -77, 39, "Washington"), (2, -67, 10, "Caracas"), (3, 0, 51, "London"),
    (4, 30, 50, "Kyiv"), (5, 13, 52, "Berlin"), (6, 35, 32, "Gaza"),
    (7, 56, 26, "Hormuz"), (8, 77, 28, "Delhi"), (9, 116, 40, "Beijing"),
    (10, -48, -16, "Brasilia"),
]
for n, lon, lat, name in MARKERS:
    x, y = project(lon, lat)
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x, y - 1), str(n), font=SANS_B(9), fill=(255, 255, 255), anchor="mm")
text(MAP_X + 4, MAP_Y + MAP_H - 22, "1 Washington  2 Caracas  3 London  4 Kyiv  5 Berlin",
     SANS(8), fill=(70, 70, 70))
text(MAP_X + 4, MAP_Y + MAP_H - 11, "6 Gaza  7 Hormuz  8 Delhi  9 Beijing  10 Brasilia",
     SANS(8), fill=(70, 70, 70))

# region / field tallies (computed from story tags below)
REGION_LINES = [
    "Middle East — 13 stories", "Americas — 12 stories",
    "Europe — 8 stories", "South Asia — 8 stories",
    "Africa — 4 stories", "East Asia — 2 stories", "Worldwide — 3 stories",
]
FIELD_LINES = [
    "Politics & power — 17", "War & conflict — 11",
    "Markets & economy — 6", "Science & tech — 6",
    "Sport & culture — 4", "World & society — 6",
]
rx = MX + 640
for i, ln in enumerate(REGION_LINES):
    text(rx, 448 + i * 15, "▪ " + ln, SANS(11))
rx2 = MX + 836
for i, ln in enumerate(FIELD_LINES):
    text(rx2, 448 + i * 15, "▪ " + ln, SANS(11))
text(MX + 640, 448 + 7 * 15 + 2, "Every story below is dated 3 Dec 2026 or first reported that day.",
     SANS(10), fill=GREY)
rule(MX, 572, W - MX, 2)

# ---------------------------------------------------------------- stories
text(MX, 578, "THE DAY'S NEWS — 50 STORIES, THURSDAY 3 DECEMBER 2026", SANS_B(12), fill=NAVY)
# (tag, headline) — tag = region
STORIES = [
    ("Europe", "KYIV: Russian drones kill 8; German embassy damaged"),
    ("MidEast", "GAZA STORM floods 20,000+ tents; wards swamped"),
    ("Europe", "PUTIN spends ~5 hours with Trump's envoys on Ukraine"),
    ("Europe", "WARSAW urges NATO to down Russian missiles early"),
    ("Europe", "KHARKIV bus-station strike kills at least 6"),
    ("Europe", "RUSSIA summons UK, French envoys over 'fake' call text"),
    ("MidEast", "TANKER hits sea mine in Strait of Hormuz, Iran says"),
    ("MidEast", "HOUTHI drones shot down near Riyadh, coalition says"),
    ("MidEast", "US clears Syria to receive military assistance"),
    ("MidEast", "UN report: Israel committed war crimes in Lebanon"),
    ("MidEast", "LEBANON hardens line on Hezbollah; protests, 2nd night"),
    ("MidEast", "ISRAELI troops raze six settler outposts in West Bank"),
    ("MidEast", "SETTLERS torch churches in the occupied West Bank"),
    ("MidEast", "TWO MSF staff killed in Israeli strike on Gaza clinic"),
    ("Africa", "UAE quits Sudan peace group as efforts falter"),
    ("Europe", "RUBIO warns of Ukraine war spillover, 'unimaginable' risks"),
    ("Europe", "GERMANY plans €6.7bn space-defence package"),
    ("World", "NOBEL Peace Prize body's chief denied a new term"),
    ("MidEast", "IRAN used Starlink in attacks on US forces, WaPo reports"),
    ("Americas", "VENEZUELA signs 85 energy deals with 44 firms"),
    ("Americas", "US lawmakers to force war-powers vote on Venezuela"),
    ("Americas", "GONZALEZ returns to Venezuela after 2 years in exile"),
    ("Americas", "SHEINBAUM hopeful of US tariff relief on autos, metals"),
    ("Americas", "SCHUMER re-elected Senate Democratic leader, 38–12"),
    ("MidEast", "EISENKOT back on track in bid to oust Netanyahu"),
    ("Americas", "CANADA hit by suspected AI-enabled cyberattacks"),
    ("Americas", "PERU candidate Belaunde shot in his car; survives"),
    ("Americas", "PARAGUAY ex-first lady charged over bank collapse"),
    ("Africa", "NIGERIA Senate passes N66.46trn revised 2026 budget"),
    ("S Asia", "TWO more AAP MLAs quit, join BJP before Punjab polls"),
    ("S Asia", "INDIA GDP grows 7.9% in Q2 2026–27"),
    ("S Asia", "INDIA'S 700 MW reactor at Rawatbhata goes critical"),
    ("S Asia", "TATA SONS approves ₹11,500 cr for Air India"),
    ("S Asia", "SENSEX slides 852 pts to 83,630; Nifty 25,670"),
    ("MidEast", "BRENT crude tops $96 on Hormuz shipping fears"),
    ("Americas", "BRAZIL factory output falls 0.2% in October"),
    ("E Asia", "NVIDIA chief Huang back on Capitol Hill; lawyer grilled"),
    ("S Asia", "ANTHROPIC to open applied AI lab in India in early 2027"),
    ("Africa", "RAMAPHOSA: ball in DA's court on coalition future"),
    ("Europe", "UN urges help for migrants after surge on Crete"),
    ("Africa", "SENEGAL asks TikTok to remove migrant-boat content"),
    ("MidEast", "KA'AK AL-QUDS bread joins UNESCO heritage list"),
    ("Americas", "US judge approves Epstein estate's $35m settlement"),
    ("Americas", "KUSHNER sues Simon & Schuster over Middle East book"),
    ("World", "NASA grows strawberries, cucumbers, melons for ISS life"),
    ("E Asia", "CHINA'S space-tourism boom: 600+ zero-G firms"),
    ("World", "TRIBUTES continue for Buffett, 96, and Caine, 93"),
    ("S Asia", "CHESS: Gukesh draws Game 7, still trails Sindarov"),
    ("S Asia", "CRICKET: India–NZ 2nd Test drawn; series 0–0"),
    ("Americas", "LA warned of life-threatening flash floods"),
]
assert len(STORIES) == 50, len(STORIES)
COLW = 322
sy0 = 600
per_col = (len(STORIES) + 2) // 3
for ci in range(3):
    x = MX + ci * 334
    y = sy0
    for tag, head in STORIES[ci * per_col:(ci + 1) * per_col]:
        lines = wrap(head, SANS(11), COLW - 4)
        for ln in lines:
            text(x, y, ln, SANS(11))
            y += 14
        y += 1
        d.line([(x, y - 1), (x + COLW, y - 1)], fill=(228, 224, 210), width=1)
rule(MX, 886, W - MX, 2)

# ---------------------------------------------------------------- timeline
text(MX, 892, "THE DAY, HOUR BY HOUR  (UTC — “~” = approximate time)", SANS_B(12), fill=NAVY)
TIMELINE = [
    ("~01:00", "Kyiv toll 8 after\n overnight drones"),
    ("~05:00", "Gaza storm\n floods tents"),
    ("~10:00", "Sensex slides\n 852 points"),
    ("~10:00", "Brent tops\n $96 a barrel"),
    ("12:10", "Anthropic AI lab\n for India"),
    ("~12:00", "Rajya Sabha clears\n delimitation 177–65"),
    ("12:50", "Ramaphosa:\n ball in DA's court"),
    ("13:23", "Brazil output\n falls 0.2%"),
    ("~14:00", "Tanker hits mine\n in Hormuz"),
    ("~20:00", "Eisenkot back\n on track"),
]
BAR_Y = 962
d.line([(MX + 10, BAR_Y), (W - MX - 10, BAR_Y)], fill=NAVY, width=3)
for i, (t, label) in enumerate(TIMELINE):
    fx = MX + 42 + i * 95
    d.ellipse([fx - 4, BAR_Y - 4, fx + 4, BAR_Y + 4], fill=RED, outline=(255, 255, 255), width=1)
    text(fx, BAR_Y + 8, t, SANS_B(10), fill=RED, anchor="ma")
    # label above the bar, alternating two rows is unnecessary; stack above
    ls = label.split("\n")
    for j, ln in enumerate(ls):
        text(fx, BAR_Y - 26 + j * 11, ln, SANS(9), anchor="ma")
text(W - MX, 1004, "Sources: Reuters, CNN, The Times, The Hindu, NPR, USA Today, wire roundups of 3 Dec 2026 — see SOURCES.md",
     SANS(9), fill=GREY, anchor="ra")

import pathlib
OUT = pathlib.Path(__file__).resolve().parent / "entry.png"
img.save(OUT, optimize=True)
print("saved", os.path.getsize(OUT), "bytes")
