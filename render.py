#!/usr/bin/env python3
"""Render v3 of \"The World in One Day\" — Thursday 3 December 2026.

Draws a 1024x1024 newspaper front page with PIL: a masthead, three lead
stories with large drawn scenes, a gallery of 17 more drawn scenes (20 in
all), a world map with 10 numbered markers, 50 one-line stories, and an
hour-by-hour timeline. Every story was verified against reporting of
3 December 2026 (see SOURCES.md). No network, no AI image generator:
all pictures are shapes, gradients and text drawn in code.
"""

import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (178, 32, 42)
NAVY = (31, 58, 95)
TEAL = (23, 96, 92)
GOLD = (176, 132, 40)
GREY = (110, 108, 100)
RULE = (60, 58, 52)

F_SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
F_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_SANS_SB = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(c1, c2, t):
    return tuple(round(a + (b - a) * t) for a, b in zip(c1, c2))


def vgrad(im, stops):
    """Paint a vertical gradient over the whole image.

    stops: list of (position 0..1, colour) sorted by position.
    """
    d = ImageDraw.Draw(im)
    w, h = im.size
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]
            p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                f = 0.0 if p1 == p0 else (t - p0) / (p1 - p0)
                col = lerp(c0, c1, f)
                break
        else:
            col = stops[-1][1]
        d.line([(0, y), (w, y)], fill=col)


def sky(im, top, bottom):
    vgrad(im, [(0.0, top), (1.0, bottom)])


def sun(d, cx, cy, r, col=(250, 205, 90)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72],
              fill=(252, 222, 140))


def stars(d, w, h, n, seed=7):
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(2, w - 2)
        y = rnd.uniform(2, h * 0.55)
        r = rnd.choice([1, 1, 1, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))


def cloud(d, x, y, s, col=(245, 245, 245)):
    d.ellipse([x, y, x + 3.4 * s, y + 1.6 * s], fill=col)
    d.ellipse([x + 0.6 * s, y - 0.7 * s, x + 2.6 * s, y + 1.0 * s], fill=col)
    d.ellipse([x + 1.6 * s, y - 0.4 * s, x + 3.2 * s, y + 1.2 * s], fill=col)


def darkcloud(d, x, y, s, col=(58, 62, 72)):
    d.ellipse([x, y, x + 3.6 * s, y + 1.7 * s], fill=col)
    d.ellipse([x + 0.7 * s, y - 0.8 * s, x + 2.7 * s, y + 1.0 * s], fill=col)
    d.ellipse([x + 1.8 * s, y - 0.5 * s, x + 3.4 * s, y + 1.2 * s], fill=col)


def rain(d, x0, y0, x1, y1, n=14, col=(150, 180, 210)):
    import random
    rnd = random.Random(11)
    for _ in range(n):
        x = rnd.uniform(x0, x1)
        y = rnd.uniform(y0, y1)
        d.line([(x, y), (x - 3, y + 9)], fill=col, width=1)


def building(d, x, y, w, h, col, win=(252, 214, 110)):
    d.rectangle([x, y, x + w, y + h], fill=col)
    cols = max(2, int(w // 9))
    rows = max(2, int(h // 11))
    for i in range(cols):
        for j in range(rows):
            if (i * 7 + j * 3) % 4 != 0:
                wx = x + 3 + i * (w - 6) / cols
                wy = y + 4 + j * (h - 8) / rows
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=win)


def waves(d, x0, y0, x1, y1, col, amp=3, step=14):
    x = x0
    while x < x1:
        d.arc([x, y0 - amp, x + step, y0 + amp], 180, 360, fill=col, width=2)
        x += step


def frame(im, col=(70, 66, 58), width=2):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], outline=col, width=width)
    return im


def new_scene(w, h):
    return Image.new("RGB", (w, h), PAPER)


# ---------------------------------------------------------------- scenes

def sc_kim(w, h):
    """Kim heads home: Beijing dusk skyline, armoured train, river."""
    im = new_scene(w, h)
    sky(im, (38, 52, 96), (214, 128, 74))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.78, h * 0.30, h * 0.13)
    cloud(d, w * 0.08, h * 0.12, h * 0.05, (255, 214, 170))
    cloud(d, w * 0.55, h * 0.07, h * 0.04, (255, 200, 160))
    # far skyline
    for i, (bx, bw, bh) in enumerate([(0.02, 0.10, 0.30), (0.13, 0.07, 0.42),
                                      (0.21, 0.09, 0.26), (0.55, 0.08, 0.38),
                                      (0.64, 0.10, 0.30), (0.86, 0.09, 0.44)]):
        building(d, w * bx, h * 0.62 - h * bh, w * bw, h * bh, (52, 58, 92))
    # near skyline with lit windows
    for bx, bw, bh in [(0.30, 0.12, 0.50), (0.44, 0.09, 0.62), (0.74, 0.11, 0.52)]:
        building(d, w * bx, h * 0.66 - h * bh, w * bw, h * bh, (30, 34, 62))
    # red flag on tallest tower
    d.line([(w * 0.485, h * 0.04), (w * 0.485, h * 0.14)], fill=INK, width=2)
    d.polygon([(w * 0.485, h * 0.04), (w * 0.545, h * 0.065), (w * 0.485, h * 0.09)],
              fill=(200, 30, 40))
    # river
    d.rectangle([0, h * 0.66, w, h], fill=(52, 88, 128))
    for i in range(6):
        d.line([(w * (0.05 + 0.15 * i), h * (0.72 + 0.04 * (i % 3))),
                (w * (0.16 + 0.15 * i), h * (0.72 + 0.04 * (i % 3)))],
               fill=(140, 190, 220), width=2)
    # train crossing a bridge
    d.rectangle([0, h * 0.60, w, h * 0.63], fill=(40, 40, 44))
    for i in range(5):
        x = w * (0.06 + i * 0.18)
        d.rectangle([x, h * 0.50, x + w * 0.15, h * 0.60], fill=(34, 120, 70))
        d.rectangle([x + 3, h * 0.52, x + w * 0.15 - 3, h * 0.55],
                    fill=(252, 214, 110))
    d.polygon([(w * 0.02, h * 0.50), (w * 0.06, h * 0.50), (w * 0.06, h * 0.60),
               (w * 0.02, h * 0.60)], fill=(200, 30, 40))
    return frame(im)


def sc_capitol(w, h):
    """Epstein bill to Trump: US Capitol, dome, flag, steps."""
    im = new_scene(w, h)
    sky(im, (168, 205, 235), (232, 240, 244))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.86, h * 0.22, h * 0.11)
    cloud(d, w * 0.06, h * 0.10, h * 0.05)
    cloud(d, w * 0.62, h * 0.06, h * 0.04)
    # wings
    d.rectangle([w * 0.04, h * 0.55, w * 0.30, h * 0.78], fill=(236, 232, 222))
    d.rectangle([w * 0.70, h * 0.55, w * 0.96, h * 0.78], fill=(236, 232, 222))
    for i in range(4):
        d.rectangle([w * (0.09 + i * 0.055), h * 0.60, w * (0.115 + i * 0.055),
                     h * 0.74], fill=(190, 186, 172))
        d.rectangle([w * (0.75 + i * 0.055), h * 0.60, w * (0.775 + i * 0.055),
                     h * 0.74], fill=(190, 186, 172))
    # central block + dome
    d.rectangle([w * 0.30, h * 0.50, w * 0.70, h * 0.78], fill=(244, 240, 230))
    d.rectangle([w * 0.36, h * 0.58, w * 0.64, h * 0.78], fill=(222, 216, 202))
    for i in range(6):
        x = w * (0.375 + i * 0.043)
        d.rectangle([x, h * 0.58, x + w * 0.018, h * 0.78], fill=(250, 246, 236))
    d.pieslice([w * 0.40, h * 0.16, w * 0.60, h * 0.56], 180, 360,
               fill=(250, 246, 236))
    d.rectangle([w * 0.485, h * 0.10, w * 0.515, h * 0.18], fill=(250, 246, 236))
    d.ellipse([w * 0.485, h * 0.07, w * 0.515, h * 0.11], fill=GOLD)
    # flag
    d.line([(w * 0.12, h * 0.30), (w * 0.12, h * 0.55)], fill=INK, width=2)
    d.polygon([(w * 0.12, h * 0.30), (w * 0.19, h * 0.33), (w * 0.12, h * 0.36)],
              fill=(200, 30, 40))
    # steps and lawn
    d.rectangle([0, h * 0.78, w, h * 0.84], fill=(210, 206, 194))
    d.rectangle([0, h * 0.84, w, h], fill=(96, 140, 84))
    for i in range(9):
        d.ellipse([w * (0.06 + i * 0.10), h * 0.88, w * (0.075 + i * 0.10),
                   h * 0.93], fill=(40, 60, 90))
    return frame(im)


def sc_parliament(w, h):
    """Parliament clears delimitation: New Delhi, dome, colonnade, flag."""
    im = new_scene(w, h)
    sky(im, (250, 196, 120), (250, 232, 200))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.84, h * 0.24, h * 0.12)
    cloud(d, w * 0.05, h * 0.08, h * 0.05, (255, 246, 220))
    # main block
    d.rectangle([w * 0.10, h * 0.52, w * 0.90, h * 0.80], fill=(214, 178, 132))
    d.rectangle([w * 0.10, h * 0.52, w * 0.90, h * 0.56], fill=(188, 148, 104))
    # colonnade
    for i in range(9):
        x = w * (0.14 + i * 0.082)
        d.rectangle([x, h * 0.58, x + w * 0.03, h * 0.80], fill=(244, 228, 196))
        d.rectangle([x - 2, h * 0.56, x + w * 0.03 + 2, h * 0.59],
                    fill=(244, 228, 196))
    # central dome
    d.pieslice([w * 0.40, h * 0.18, w * 0.60, h * 0.58], 180, 360,
               fill=(168, 52, 44))
    d.rectangle([w * 0.485, h * 0.12, w * 0.515, h * 0.20], fill=(168, 52, 44))
    d.ellipse([w * 0.488, h * 0.09, w * 0.512, h * 0.13], fill=GOLD)
    # Indian flag
    d.line([(w * 0.50, h * 0.02), (w * 0.50, h * 0.12)], fill=INK, width=2)
    d.rectangle([w * 0.50, h * 0.02, w * 0.58, h * 0.045], fill=(255, 153, 51))
    d.rectangle([w * 0.50, h * 0.045, w * 0.58, h * 0.07], fill=(255, 255, 255))
    d.rectangle([w * 0.50, h * 0.07, w * 0.58, h * 0.095], fill=(19, 136, 8))
    # lawn, path, trees
    d.rectangle([0, h * 0.80, w, h], fill=(96, 150, 80))
    d.polygon([(w * 0.46, h * 0.80), (w * 0.54, h * 0.80), (w * 0.60, h),
               (w * 0.40, h)], fill=(222, 208, 180))
    for cx in (0.06, 0.94):
        d.ellipse([w * (cx - 0.05), h * 0.68, w * (cx + 0.05), h * 0.82],
                  fill=(46, 110, 52))
        d.rectangle([w * cx - 2, h * 0.80, w * cx + 2, h * 0.92], fill=(90, 60, 30))
    return frame(im)


def sc_rocket(w, h):
    """Space tourism: rocket over Earth, stars, plume."""
    im = new_scene(w, h)
    sky(im, (8, 12, 34), (30, 48, 96))
    d = ImageDraw.Draw(im)
    stars(d, w, h, 26, seed=3)
    # Earth curve
    d.ellipse([-w * 0.25, h * 0.78, w * 1.25, h * 1.55], fill=(46, 110, 190))
    d.ellipse([w * 0.10, h * 0.82, w * 0.42, h * 1.05], fill=(70, 150, 90))
    d.ellipse([w * 0.62, h * 0.88, w * 0.86, h * 1.08], fill=(70, 150, 90))
    d.arc([-w * 0.25, h * 0.78, w * 1.25, h * 1.55], 200, 340,
          fill=(160, 210, 240), width=3)
    # rocket
    cx, cy = w * 0.50, h * 0.38
    d.polygon([(cx - w * 0.055, cy + h * 0.16), (cx - w * 0.055, cy - h * 0.06),
               (cx, cy - h * 0.20), (cx + w * 0.055, cy - h * 0.06),
               (cx + w * 0.055, cy + h * 0.16)], fill=(240, 240, 238))
    d.polygon([(cx - w * 0.055, cy - h * 0.06), (cx, cy - h * 0.20),
               (cx + w * 0.055, cy - h * 0.06)], fill=(200, 40, 44))
    d.ellipse([cx - w * 0.025, cy - h * 0.02, cx + w * 0.025, cy + h * 0.06],
              fill=(120, 190, 230), outline=NAVY, width=2)
    d.polygon([(cx - w * 0.055, cy + h * 0.16), (cx - w * 0.10, cy + h * 0.24),
               (cx - w * 0.03, cy + h * 0.16)], fill=(200, 40, 44))
    d.polygon([(cx + w * 0.055, cy + h * 0.16), (cx + w * 0.10, cy + h * 0.24),
               (cx + w * 0.03, cy + h * 0.16)], fill=(200, 40, 44))
    # plume
    d.polygon([(cx - w * 0.035, cy + h * 0.16), (cx + w * 0.035, cy + h * 0.16),
               (cx, cy + h * 0.42)], fill=(250, 180, 60))
    d.polygon([(cx - w * 0.018, cy + h * 0.16), (cx + w * 0.018, cy + h * 0.16),
               (cx, cy + h * 0.32)], fill=(252, 232, 120))
    # moon
    d.ellipse([w * 0.82, h * 0.10, w * 0.94, h * 0.24], fill=(228, 228, 214))
    d.ellipse([w * 0.85, h * 0.14, w * 0.88, h * 0.18], fill=(200, 200, 186))
    return frame(im)


def sc_cricket(w, h):
    """Cricket: stadium oval, crowd, pitch, stumps, floodlights."""
    im = new_scene(w, h)
    sky(im, (140, 190, 235), (210, 232, 244))
    d = ImageDraw.Draw(im)
    cloud(d, w * 0.08, h * 0.06, h * 0.05)
    cloud(d, w * 0.66, h * 0.04, h * 0.04)
    # stands
    d.ellipse([w * 0.02, h * 0.18, w * 0.98, h * 0.92], fill=(120, 140, 170))
    d.ellipse([w * 0.10, h * 0.30, w * 0.90, h * 0.88], fill=(88, 160, 92))
    # crowd dots
    import random
    rnd = random.Random(5)
    cols = [(220, 60, 60), (60, 90, 200), (240, 200, 60), (240, 240, 240),
            (60, 160, 90)]
    for _ in range(150):
        ang = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0.40, 0.475)
        x = w * 0.5 + math.cos(ang) * w * rr
        y = h * 0.55 + math.sin(ang) * h * rr * 0.85
        if 0.30 < y / h < 0.90:
            c = rnd.choice(cols)
            d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=c)
    # pitch
    d.ellipse([w * 0.38, h * 0.48, w * 0.62, h * 0.72], fill=(214, 190, 140))
    d.rectangle([w * 0.485, h * 0.50, w * 0.515, h * 0.70], fill=(232, 212, 164))
    # stumps
    for sx in (0.485, 0.50, 0.515):
        d.line([(w * sx, h * 0.52), (w * sx, h * 0.56)], fill=(250, 220, 80),
               width=2)
    # batsman + ball
    d.ellipse([w * 0.55, h * 0.60, w * 0.575, h * 0.66], fill=(30, 60, 120))
    d.ellipse([w * 0.60, h * 0.66, w * 0.615, h * 0.68], fill=(200, 40, 40))
    # floodlights
    for fx in (0.08, 0.92):
        d.line([(w * fx, h * 0.18), (w * fx, h * 0.34)], fill=INK, width=2)
        d.rectangle([w * fx - 10, h * 0.12, w * fx + 10, h * 0.18],
                    fill=(250, 240, 180))
    return frame(im)


def sc_gaza_storm(w, h):
    """Gaza storm: dark clouds, rain, lightning, flooded tents."""
    im = new_scene(w, h)
    sky(im, (72, 76, 88), (150, 158, 172))
    d = ImageDraw.Draw(im)
    darkcloud(d, w * 0.02, h * 0.06, h * 0.09)
    darkcloud(d, w * 0.45, h * 0.02, h * 0.10, (44, 48, 58))
    darkcloud(d, w * 0.70, h * 0.10, h * 0.07)
    # lightning
    d.polygon([(w * 0.62, h * 0.16), (w * 0.56, h * 0.34), (w * 0.61, h * 0.34),
               (w * 0.55, h * 0.52), (w * 0.66, h * 0.30), (w * 0.61, h * 0.30)],
              fill=(252, 226, 80))
    rain(d, 0, h * 0.20, w, h * 0.62, n=22)
    # ground + flood water
    d.rectangle([0, h * 0.62, w, h], fill=(120, 108, 84))
    d.rectangle([0, h * 0.74, w, h], fill=(96, 130, 160))
    waves(d, 0, h * 0.80, w, h * 0.82, (190, 220, 240))
    waves(d, 0, h * 0.90, w, h * 0.92, (170, 205, 230))
    # tents, one tilted in the flood
    for i, (tx, tilt) in enumerate([(0.08, 0), (0.36, 0), (0.64, 1)]):
        x = w * tx
        y = h * 0.60 if not tilt else h * 0.66
        d.polygon([(x, y + h * 0.16), (x + w * 0.09, y),
                   (x + w * 0.18, y + h * 0.16)], fill=(232, 224, 200))
        d.polygon([(x + w * 0.09, y), (x + w * 0.13, y + h * 0.16),
                   (x + w * 0.18, y + h * 0.16)], fill=(200, 190, 164))
        d.line([(x + w * 0.09, y), (x + w * 0.09, y - h * 0.04)], fill=INK,
               width=2)
    return frame(im)


def sc_tanker(w, h):
    """Tanker in Hormuz: tanker, mine, fire, sea."""
    im = new_scene(w, h)
    sky(im, (240, 170, 110), (250, 220, 170))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.82, h * 0.26, h * 0.12)
    d.rectangle([0, h * 0.58, w, h], fill=(44, 96, 140))
    waves(d, 0, h * 0.64, w, h * 0.66, (150, 200, 230))
    waves(d, 0, h * 0.86, w, h * 0.88, (120, 180, 215))
    # tanker hull
    d.polygon([(w * 0.06, h * 0.52), (w * 0.86, h * 0.52), (w * 0.78, h * 0.66),
               (w * 0.12, h * 0.66)], fill=(120, 32, 28))
    d.rectangle([w * 0.06, h * 0.44, w * 0.86, h * 0.52], fill=(60, 58, 54))
    for i in range(6):
        d.rectangle([w * (0.10 + i * 0.12), h * 0.46, w * (0.19 + i * 0.12),
                     h * 0.51], fill=(200, 190, 160) if i % 2 else (180, 80, 60))
    # bridge tower
    d.rectangle([w * 0.74, h * 0.30, w * 0.84, h * 0.44], fill=(240, 238, 230))
    d.rectangle([w * 0.75, h * 0.33, w * 0.83, h * 0.36], fill=(60, 120, 160))
    # fire + smoke at the bow
    d.ellipse([w * 0.80, h * 0.36, w * 0.94, h * 0.50], fill=(250, 140, 30))
    d.ellipse([w * 0.84, h * 0.40, w * 0.92, h * 0.50], fill=(252, 220, 80))
    d.ellipse([w * 0.86, h * 0.24, w * 0.96, h * 0.36], fill=(70, 70, 74))
    d.ellipse([w * 0.90, h * 0.14, w * 0.99, h * 0.26], fill=(90, 90, 94))
    # sea mine
    mx, my = w * 0.16, h * 0.74
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 34))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(mx + 6 * math.cos(a), my + 6 * math.sin(a)),
                (mx + 11 * math.cos(a), my + 11 * math.sin(a))],
               fill=(30, 30, 34), width=2)
    return frame(im)


def sc_markets(w, h):
    """Markets slide: candlestick chart, falling red arrow."""
    im = new_scene(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(250, 248, 242))
    # grid
    for i in range(5):
        y = h * (0.14 + i * 0.18)
        d.line([(w * 0.08, y), (w * 0.94, y)], fill=(220, 218, 210), width=1)
    # candles: green up, red down, trend falling
    tops = [0.22, 0.30, 0.26, 0.38, 0.34, 0.48, 0.44, 0.58]
    bots = [0.34, 0.40, 0.42, 0.50, 0.52, 0.62, 0.66, 0.74]
    for i in range(8):
        x = w * (0.12 + i * 0.10)
        up = i % 3 == 0
        col = (34, 140, 80) if up else (200, 40, 44)
        d.line([(x + w * 0.035, h * (tops[i] - 0.05)),
                (x + w * 0.035, h * (bots[i] + 0.05))], fill=INK, width=1)
        d.rectangle([x, h * tops[i], x + w * 0.07, h * bots[i]], fill=col)
    # falling arrow
    d.line([(w * 0.10, h * 0.20), (w * 0.88, h * 0.72)], fill=(178, 32, 42),
           width=3)
    d.polygon([(w * 0.88, h * 0.72), (w * 0.78, h * 0.68), (w * 0.84, h * 0.80)],
              fill=(178, 32, 42))
    d.text((w * 0.10, h * 0.78), "-852", font=font(F_SANS_B, int(h * 0.20)),
           fill=(178, 32, 42))
    return frame(im)


def sc_reactor(w, h):
    """Reactor goes critical: cooling towers, atom, glow."""
    im = new_scene(w, h)
    sky(im, (180, 210, 235), (238, 240, 232))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.82, h * 0.20, h * 0.10)
    cloud(d, w * 0.06, h * 0.08, h * 0.05)
    # glow behind towers
    d.ellipse([w * 0.28, h * 0.30, w * 0.72, h * 0.75], fill=(252, 226, 140))
    # cooling towers
    for tx, tw, th in [(0.30, 0.20, 0.52), (0.58, 0.16, 0.42)]:
        x0, y0 = w * tx, h * 0.82 - h * th
        d.polygon([(x0, y0), (x0 + w * tw, y0),
                   (x0 + w * tw * 0.88, h * 0.82),
                   (x0 + w * tw * 0.12, h * 0.82)], fill=(232, 230, 224))
        d.ellipse([x0 - 2, y0 - 5, x0 + w * tw + 2, y0 + 6], fill=(210, 208, 200))
        d.rectangle([x0 + w * tw * 0.18, h * 0.70, x0 + w * tw * 0.82, h * 0.82],
                    fill=(200, 198, 190))
    # steam
    d.ellipse([w * 0.33, h * 0.14, w * 0.45, h * 0.26], fill=(255, 255, 255))
    d.ellipse([w * 0.40, h * 0.08, w * 0.52, h * 0.20], fill=(250, 250, 248))
    # atom symbol
    ax, ay, ar = w * 0.80, h * 0.62, h * 0.13
    d.ellipse([ax - 4, ay - 4, ax + 4, ay + 4], fill=(178, 32, 42))
    for ang in (0, 60, 120):
        d.arc([ax - ar, ay - ar * 0.55, ax + ar, ay + ar * 0.55], 0, 360,
              fill=NAVY, width=2)
    # ground + pipes
    d.rectangle([0, h * 0.82, w, h], fill=(110, 120, 110))
    d.rectangle([w * 0.05, h * 0.86, w * 0.95, h * 0.90], fill=(90, 90, 88))
    return frame(im)


def sc_jet(w, h):
    """Air India jet: plane in sunset sky, contrail, clouds."""
    im = new_scene(w, h)
    sky(im, (250, 180, 110), (250, 226, 180))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.16, h * 0.26, h * 0.13)
    cloud(d, w * 0.55, h * 0.12, h * 0.05, (255, 240, 210))
    cloud(d, w * 0.30, h * 0.68, h * 0.06, (255, 244, 220))
    cloud(d, w * 0.72, h * 0.74, h * 0.05, (255, 244, 220))
    # contrail
    d.line([(w * 0.02, h * 0.52), (w * 0.42, h * 0.44)], fill=(255, 255, 255),
           width=2)
    # plane
    cx, cy = w * 0.58, h * 0.42
    d.polygon([(cx - w * 0.30, cy), (cx + w * 0.28, cy - h * 0.05),
               (cx + w * 0.36, cy), (cx + w * 0.28, cy + h * 0.05)],
              fill=(245, 245, 242))
    d.polygon([(cx + w * 0.02, cy - h * 0.02), (cx + w * 0.10, cy - h * 0.16),
               (cx + w * 0.16, cy - h * 0.02)], fill=(200, 40, 44))
    d.polygon([(cx - w * 0.02, cy + h * 0.02), (cx - w * 0.08, cy + h * 0.14),
               (cx - w * 0.02, cy + h * 0.05)], fill=(200, 40, 44))
    d.polygon([(cx - w * 0.30, cy - h * 0.01), (cx - w * 0.34, cy - h * 0.10),
               (cx - w * 0.28, cy - h * 0.02)], fill=(200, 40, 44))
    for i in range(5):
        d.ellipse([cx - w * 0.20 + i * w * 0.08, cy - h * 0.025,
                   cx - w * 0.185 + i * w * 0.08, cy + h * 0.005],
                  fill=NAVY)
    d.rectangle([cx - w * 0.30, cy + h * 0.01, cx + w * 0.30, cy + h * 0.03],
                fill=(200, 40, 44))
    return frame(im)


def sc_kyiv(w, h):
    """Drones over Kyiv: night city, drones, explosion glow."""
    im = new_scene(w, h)
    sky(im, (10, 14, 34), (40, 52, 92))
    d = ImageDraw.Draw(im)
    stars(d, w, h, 22, seed=9)
    d.ellipse([w * 0.80, h * 0.10, w * 0.90, h * 0.22], fill=(232, 232, 216))
    # city skyline
    for bx, bw, bh in [(0.02, 0.12, 0.34), (0.15, 0.09, 0.46), (0.25, 0.11, 0.30),
                       (0.55, 0.10, 0.40), (0.66, 0.12, 0.28), (0.80, 0.10, 0.44)]:
        building(d, w * bx, h * 0.78 - h * bh, w * bw, h * bh, (24, 28, 48))
    # explosion glow
    d.ellipse([w * 0.36, h * 0.42, w * 0.56, h * 0.70], fill=(250, 150, 40))
    d.ellipse([w * 0.41, h * 0.50, w * 0.52, h * 0.66], fill=(252, 220, 90))
    # drones: small quadcopters with red lights
    for dx, dy in [(0.22, 0.22), (0.68, 0.16), (0.45, 0.12)]:
        x, y = w * dx, h * dy
        d.rectangle([x - 6, y - 3, x + 6, y + 3], fill=(200, 200, 200))
        d.line([(x - 10, y - 5), (x + 10, y - 5)], fill=(180, 180, 180), width=2)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 60, 60))
    # searchlight beams
    d.polygon([(w * 0.30, h * 0.78), (w * 0.20, h * 0.30), (w * 0.26, h * 0.30)],
              fill=(240, 240, 200))
    d.rectangle([0, h * 0.78, w, h], fill=(16, 18, 30))
    return frame(im)


def sc_gavel(w, h):
    """The gavel falls: gavel, sound block, scales, document."""
    im = new_scene(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(238, 228, 204))
    # wall panels
    for i in range(3):
        d.rectangle([w * (0.06 + i * 0.31), h * 0.06, w * (0.33 + i * 0.31),
                     h * 0.42], outline=(200, 186, 150), width=2)
    # desk
    d.rectangle([0, h * 0.62, w, h], fill=(120, 78, 44))
    d.rectangle([0, h * 0.62, w, h * 0.66], fill=(146, 96, 56))
    # scales of justice
    sx, sy = w * 0.20, h * 0.30
    d.line([(sx, sy), (sx, sy + h * 0.28)], fill=(176, 132, 40), width=3)
    d.line([(sx - w * 0.10, sy), (sx + w * 0.10, sy)], fill=(176, 132, 40),
           width=3)
    for sgn in (-1, 1):
        d.line([(sx + sgn * w * 0.10, sy), (sx + sgn * w * 0.07, sy + h * 0.10)],
               fill=(176, 132, 40), width=2)
        d.pieslice([sx + sgn * w * 0.07 - 9, sy + h * 0.10 - 4,
                    sx + sgn * w * 0.07 + 9, sy + h * 0.10 + 12], 0, 180,
                   fill=(200, 160, 60))
    d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(176, 132, 40))
    # document
    d.rectangle([w * 0.62, h * 0.18, w * 0.90, h * 0.58], fill=(255, 255, 252),
                outline=(180, 176, 164))
    for i in range(5):
        d.line([(w * 0.65, h * (0.24 + i * 0.06)), (w * 0.87, h * (0.24 + i * 0.06))],
               fill=(120, 120, 116), width=2)
    d.ellipse([w * 0.82, h * 0.48, w * 0.88, h * 0.55], fill=(178, 32, 42))
    # gavel + sound block
    gx, gy = w * 0.48, h * 0.52
    d.ellipse([gx - w * 0.10, gy + h * 0.10, gx + w * 0.10, gy + h * 0.18],
              fill=(90, 56, 30))
    d.ellipse([gx - w * 0.08, gy + h * 0.09, gx + w * 0.08, gy + h * 0.13],
              fill=(120, 78, 44))
    d.line([(gx - w * 0.12, gy + h * 0.06), (gx + w * 0.14, gy - h * 0.12)],
           fill=(146, 96, 56), width=7)
    d.ellipse([gx - w * 0.14, gy - h * 0.14, gx - w * 0.04, gy - h * 0.04],
              fill=(90, 56, 30))
    d.ellipse([gx + w * 0.10, gy + h * 0.02, gx + w * 0.20, gy + h * 0.12],
              fill=(90, 56, 30))
    # motion lines
    for i in range(3):
        d.arc([gx - w * 0.20 - i * 6, gy - h * 0.20 - i * 6,
               gx + w * 0.24 + i * 6, gy + h * 0.16 + i * 6], 200, 330,
              fill=(150, 140, 120), width=2)
    return frame(im)


def sc_crete(w, h):
    """Boats off Crete: sun, sea, sailboat and small boat."""
    im = new_scene(w, h)
    sky(im, (150, 200, 235), (235, 242, 248))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.80, h * 0.22, h * 0.12)
    cloud(d, w * 0.06, h * 0.10, h * 0.05)
    cloud(d, w * 0.55, h * 0.06, h * 0.04)
    d.rectangle([0, h * 0.55, w, h], fill=(52, 120, 170))
    waves(d, 0, h * 0.62, w, h * 0.64, (170, 215, 240))
    waves(d, 0, h * 0.78, w, h * 0.80, (140, 195, 230))
    waves(d, 0, h * 0.92, w, h * 0.94, (120, 180, 215))
    # sailboat
    bx, by = w * 0.28, h * 0.58
    d.line([(bx, by - h * 0.34), (bx, by)], fill=(90, 60, 30), width=3)
    d.polygon([(bx + 3, by - h * 0.32), (bx + w * 0.16, by - h * 0.06),
               (bx + 3, by - h * 0.06)], fill=(255, 255, 252))
    d.polygon([(bx - 3, by - h * 0.28), (bx - w * 0.11, by - h * 0.06),
               (bx - 3, by - h * 0.06)], fill=(240, 200, 120))
    d.polygon([(bx - w * 0.14, by), (bx + w * 0.20, by),
               (bx + w * 0.16, by + h * 0.08), (bx - w * 0.10, by + h * 0.08)],
              fill=(146, 72, 40))
    # small boat with people
    bx2, by2 = w * 0.66, h * 0.70
    d.polygon([(bx2 - w * 0.12, by2), (bx2 + w * 0.14, by2),
               (bx2 + w * 0.10, by2 + h * 0.07), (bx2 - w * 0.08, by2 + h * 0.07)],
              fill=(60, 60, 66))
    for i, px in enumerate((0.60, 0.66, 0.72)):
        d.ellipse([w * px - 3, by2 - 10, w * px + 3, by2 - 4],
                  fill=(240, 200, 160))
        d.rectangle([w * px - 3, by2 - 4, w * px + 3, by2 + 1],
                    fill=(200, 60, 50) if i % 2 else (40, 90, 160))
    return frame(im)


def sc_chips(w, h):
    """Chips on the Hill: microchip, circuit traces, Capitol dome."""
    im = new_scene(w, h)
    sky(im, (18, 30, 64), (44, 76, 130))
    d = ImageDraw.Draw(im)
    # circuit traces
    for i in range(6):
        y = h * (0.12 + i * 0.14)
        d.line([(0, y), (w * 0.30, y)], fill=(90, 160, 220), width=2)
        d.ellipse([w * 0.30 - 3, y - 3, w * 0.30 + 3, y + 3],
                  fill=(120, 200, 240))
        d.line([(w * 0.70, y), (w, y)], fill=(90, 160, 220), width=2)
        d.ellipse([w * 0.70 - 3, y - 3, w * 0.70 + 3, y + 3],
                  fill=(120, 200, 240))
    # Capitol dome silhouette, small
    d.pieslice([w * 0.44, h * 0.06, w * 0.56, h * 0.22], 180, 360,
               fill=(200, 210, 230))
    d.rectangle([w * 0.44, h * 0.20, w * 0.56, h * 0.26], fill=(200, 210, 230))
    # chip
    cx, cy = w * 0.50, h * 0.58
    cw, ch = w * 0.34, h * 0.34
    for i in range(5):
        x = cx - cw / 2 + i * cw / 4
        d.line([(x, cy - ch / 2 - 8), (x, cy - ch / 2)], fill=(200, 200, 200),
               width=3)
        d.line([(x, cy + ch / 2), (x, cy + ch / 2 + 8)], fill=(200, 200, 200),
               width=3)
        y = cy - ch / 2 + i * ch / 4
        d.line([(cx - cw / 2 - 8, y), (cx - cw / 2, y)], fill=(200, 200, 200),
               width=3)
        d.line([(cx + cw / 2, y), (cx + cw / 2 + 8, y)], fill=(200, 200, 200),
               width=3)
    d.rectangle([cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2],
                fill=(20, 24, 32), outline=(150, 160, 170), width=2)
    d.rectangle([cx - cw * 0.26, cy - ch * 0.26, cx + cw * 0.26, cy + ch * 0.26],
                fill=(30, 140, 110), outline=(120, 220, 180), width=2)
    d.text((cx - w * 0.055, cy - h * 0.035), "AI",
           font=font(F_SANS_B, int(h * 0.14)), fill=(255, 255, 255))
    return frame(im)


def sc_shield(w, h):
    """Space shield: satellite, shield over Earth, stars."""
    im = new_scene(w, h)
    sky(im, (8, 14, 36), (28, 52, 100))
    d = ImageDraw.Draw(im)
    stars(d, w, h, 26, seed=13)
    # Earth arc
    d.ellipse([-w * 0.30, h * 0.72, w * 1.30, h * 1.60], fill=(46, 110, 190))
    d.ellipse([w * 0.20, h * 0.78, w * 0.50, h * 1.02], fill=(70, 150, 90))
    # shield: bright outline, lighter fill so it reads against the sky
    sx, sy = w * 0.50, h * 0.46
    shield = [(sx - w * 0.20, sy - h * 0.16), (sx + w * 0.20, sy - h * 0.16),
              (sx + w * 0.20, sy + h * 0.06), (sx, sy + h * 0.28),
              (sx - w * 0.20, sy + h * 0.06)]
    d.polygon(shield, fill=(58, 120, 195))
    d.polygon(shield, outline=(150, 215, 250), width=4)
    d.line([(sx, sy - h * 0.10), (sx, sy + h * 0.14)], fill=(220, 235, 250),
           width=3)
    d.line([(sx - w * 0.08, sy - h * 0.02), (sx + w * 0.08, sy - h * 0.02)],
           fill=(220, 235, 250), width=3)
    # satellite, larger
    satx, saty = w * 0.74, h * 0.22
    d.rectangle([satx - w * 0.13, saty - 6, satx - w * 0.04, saty + 6],
                fill=(40, 90, 180), outline=(150, 200, 240))
    d.rectangle([satx + w * 0.04, saty - 6, satx + w * 0.13, saty + 6],
                fill=(40, 90, 180), outline=(150, 200, 240))
    d.rectangle([satx - w * 0.04, saty - 8, satx + w * 0.04, saty + 8],
                fill=(230, 230, 220))
    d.line([(satx, saty + 8), (satx + 10, saty + 18)], fill=(230, 230, 220),
           width=2)
    d.ellipse([satx + 8, saty + 16, satx + 14, saty + 22], fill=(250, 220, 90))
    return frame(im)


def sc_chess(w, h):
    """Chess Game 7 drawn: board, pieces, clock."""
    im = new_scene(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(238, 226, 200))
    # board
    bx, by, bs = w * 0.06, h * 0.10, min(w * 0.60, h * 0.78)
    sq = bs / 8
    d.rectangle([bx - 3, by - 3, bx + bs + 3, by + bs + 3], fill=(90, 60, 30))
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([bx + c * sq, by + r * sq, bx + (c + 1) * sq,
                             by + (r + 1) * sq], fill=(244, 236, 214))
            else:
                d.rectangle([bx + c * sq, by + r * sq, bx + (c + 1) * sq,
                             by + (r + 1) * sq], fill=(120, 84, 52))
    # pieces: white king e1-ish, black queen, pawns
    def piece(col, row, white, kind):
        cx = bx + (col + 0.5) * sq
        cy = by + (row + 0.5) * sq
        r = sq * 0.32
        fill = (250, 250, 246) if white else (28, 24, 22)
        out = (28, 24, 22) if white else (240, 236, 224)
        d.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=fill,
                  outline=out, width=1)
        d.rectangle([cx - r * 0.7, cy, cx + r * 0.7, cy + r * 0.8], fill=fill,
                    outline=out, width=1)
        if kind == "K":
            d.line([(cx, cy - r * 1.3), (cx, cy - r * 0.5)], fill=fill, width=3)
            d.line([(cx - r * 0.4, cy - r * 0.9), (cx + r * 0.4, cy - r * 0.9)],
                   fill=fill, width=3)
        elif kind == "Q":
            d.ellipse([cx - r * 0.5, cy - r * 1.2, cx + r * 0.5, cy - r * 0.6],
                      fill=fill, outline=out, width=1)
    piece(4, 7, True, "K")
    piece(3, 0, False, "Q")
    piece(4, 6, True, "P")
    piece(3, 1, False, "P")
    piece(1, 7, True, "P")
    piece(6, 0, False, "P")
    # clock
    cx0, cy0 = w * 0.82, h * 0.30
    d.rectangle([cx0 - w * 0.13, cy0 - h * 0.14, cx0 + w * 0.13, cy0 + h * 0.14],
                fill=(60, 52, 44))
    d.ellipse([cx0 - w * 0.09, cy0 - h * 0.11, cx0 + w * 0.01, cy0 + h * 0.11],
              fill=(250, 250, 246))
    d.ellipse([cx0 + w * 0.01, cy0 - h * 0.11, cx0 + w * 0.09, cy0 + h * 0.11],
              fill=(230, 226, 218))
    d.line([(cx0 - w * 0.04, cy0), (cx0 - w * 0.04, cy0 - h * 0.07)],
           fill=INK, width=2)
    d.line([(cx0 + w * 0.05, cy0), (cx0 + w * 0.05, cy0 - h * 0.07)],
           fill=INK, width=2)
    # captured pieces row
    for i in range(4):
        d.ellipse([w * (0.72 + i * 0.07), h * 0.62, w * (0.745 + i * 0.07),
                   h * 0.68], fill=(28, 24, 22))
    return frame(im)


def sc_la_storm(w, h):
    """LA flood alert: storm cloud, rain, flooded street, palm."""
    im = new_scene(w, h)
    sky(im, (96, 104, 122), (168, 176, 190))
    d = ImageDraw.Draw(im)
    darkcloud(d, w * 0.04, h * 0.04, h * 0.10, (52, 56, 66))
    darkcloud(d, w * 0.50, h * 0.02, h * 0.09, (44, 48, 58))
    rain(d, 0, h * 0.24, w, h * 0.60, n=26)
    # palm tree, bent: trunk + fronds as sweeping lines
    tx, ty = w * 0.84, h * 0.40
    d.line([(w * 0.80, h * 0.78), (tx, ty)], fill=(90, 60, 30), width=5)
    for dx, dy, ln in [(-0.16, -0.02, 1.0), (-0.12, -0.10, 1.0),
                       (-0.02, -0.14, 1.0), (0.10, -0.10, 1.0),
                       (0.15, -0.01, 1.0)]:
        d.line([(tx, ty), (tx + w * dx * ln, ty + h * dy * ln)],
               fill=(40, 120, 58), width=4)
        d.line([(tx + w * dx * ln, ty + h * dy * ln),
                (tx + w * dx * ln * 1.15, ty + h * dy * ln + 8)],
               fill=(40, 120, 58), width=3)
    # street + flood water
    d.rectangle([0, h * 0.66, w, h * 0.78], fill=(90, 88, 84))
    d.rectangle([0, h * 0.78, w, h], fill=(80, 120, 150))
    waves(d, 0, h * 0.84, w, h * 0.86, (180, 215, 235))
    waves(d, 0, h * 0.94, w, h * 0.96, (160, 200, 225))
    # half-submerged car
    d.rectangle([w * 0.12, h * 0.72, w * 0.38, h * 0.80], fill=(178, 32, 42))
    d.polygon([(w * 0.16, h * 0.72), (w * 0.20, h * 0.64), (w * 0.32, h * 0.64),
               (w * 0.36, h * 0.72)], fill=(200, 60, 60))
    # warning triangle
    d.polygon([(w * 0.55, h * 0.58), (w * 0.47, h * 0.72), (w * 0.63, h * 0.72)],
              fill=(250, 200, 40), outline=INK, width=2)
    d.text((w * 0.535, h * 0.63), "!", font=font(F_SANS_B, int(h * 0.12)),
           fill=INK)
    return frame(im)


def sc_nobel(w, h):
    """Nobel chief out: gold medal, laurel, ribbon, rays."""
    im = new_scene(w, h)
    sky(im, (24, 34, 66), (64, 84, 130))
    d = ImageDraw.Draw(im)
    cx, cy = w * 0.50, h * 0.52
    # rays
    for i in range(12):
        a = math.radians(i * 30)
        d.line([(cx + math.cos(a) * w * 0.30, cy + math.sin(a) * h * 0.30),
                (cx + math.cos(a) * w * 0.40, cy + math.sin(a) * h * 0.40)],
               fill=(250, 210, 110), width=2)
    # ribbon
    d.polygon([(cx - w * 0.10, h * 0.02), (cx + w * 0.10, h * 0.02),
               (cx + w * 0.05, h * 0.24), (cx - w * 0.05, h * 0.24)],
              fill=(30, 70, 160))
    # medal
    d.ellipse([cx - w * 0.24, cy - h * 0.24, cx + w * 0.24, cy + h * 0.24],
              fill=(212, 164, 60), outline=(140, 100, 30), width=3)
    d.ellipse([cx - w * 0.19, cy - h * 0.19, cx + w * 0.19, cy + h * 0.19],
              outline=(240, 205, 110), width=2)
    # five-point star in the centre
    pts = []
    for i in range(10):
        r = w * 0.11 if i % 2 == 0 else w * 0.045
        a = math.radians(-90 + i * 36)
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r * 1.15))
    d.polygon(pts, fill=(250, 225, 140), outline=(140, 100, 30))
    # laurel: two arcs of leaves along the medal's lower edge
    for sgn in (-1, 1):
        for i in range(5):
            a = math.radians(35 + i * 22)
            lx = cx + sgn * math.cos(a) * w * 0.155
            ly = cy + math.sin(a) * h * 0.155
            d.ellipse([lx - 4, ly - 2, lx + 4, ly + 2], fill=(70, 150, 80))
    return frame(im)


def sc_iss_salad(w, h):
    """Space-grown salad: ISS module, greenhouse rows, strawberries."""
    im = new_scene(w, h)
    sky(im, (6, 10, 28), (24, 44, 88))
    d = ImageDraw.Draw(im)
    stars(d, w, h, 22, seed=21)
    # station module
    mx, my = w * 0.50, h * 0.34
    d.rectangle([mx - w * 0.30, my - 6, mx - w * 0.12, my + 6],
                fill=(30, 80, 170))
    d.rectangle([mx + w * 0.12, my - 6, mx + w * 0.30, my + 6],
                fill=(30, 80, 170))
    for i in range(4):
        d.line([(mx - w * 0.30 + i * w * 0.05, my - 6),
                (mx - w * 0.30 + i * w * 0.05, my + 6)], fill=(120, 180, 230),
               width=1)
        d.line([(mx + w * 0.12 + i * w * 0.05, my - 6),
                (mx + w * 0.12 + i * w * 0.05, my + 6)], fill=(120, 180, 230),
               width=1)
    d.rectangle([mx - w * 0.12, my - h * 0.09, mx + w * 0.12, my + h * 0.09],
                fill=(210, 210, 204), outline=(150, 150, 140), width=2)
    d.ellipse([mx - w * 0.05, my - h * 0.05, mx + w * 0.05, my + h * 0.05],
              fill=(140, 200, 235), outline=NAVY, width=2)
    # greenhouse dome below
    d.pieslice([w * 0.14, h * 0.48, w * 0.86, h * 1.05], 180, 360,
               fill=(180, 220, 235))
    d.pieslice([w * 0.14, h * 0.48, w * 0.86, h * 1.05], 180, 360,
               outline=(120, 170, 200), width=2)
    # plant rows
    for r, ry in enumerate((0.62, 0.72, 0.82)):
        for i in range(7):
            px = w * (0.20 + i * 0.10)
            py = h * ry
            d.ellipse([px - 5, py - 8, px + 5, py + 2], fill=(40, 130, 60))
            d.ellipse([px - 3, py - 12, px + 3, py - 4], fill=(70, 170, 90))
            if (i + r) % 2 == 0:
                d.ellipse([px - 3, py + 2, px + 3, py + 8], fill=(220, 60, 70))
    d.rectangle([w * 0.14, h * 0.90, w * 0.86, h * 0.94], fill=(120, 90, 60))
    return frame(im)


def sc_kaak(w, h):
    """Ka'ak al-Quds: sesame bread ring, Jerusalem dome, olive branch."""
    im = new_scene(w, h)
    sky(im, (250, 214, 150), (252, 240, 210))
    d = ImageDraw.Draw(im)
    sun(d, w * 0.82, h * 0.22, h * 0.11)
    # dome of the rock silhouette
    d.rectangle([w * 0.06, h * 0.62, w * 0.30, h * 0.86], fill=(150, 140, 120))
    d.pieslice([w * 0.08, h * 0.44, w * 0.28, h * 0.68], 180, 360,
               fill=(60, 110, 160))
    d.rectangle([w * 0.175, h * 0.38, w * 0.185, h * 0.46], fill=(60, 110, 160))
    d.ellipse([w * 0.165, h * 0.35, w * 0.195, h * 0.39], fill=GOLD)
    # minaret
    d.rectangle([w * 0.33, h * 0.46, w * 0.37, h * 0.86], fill=(170, 160, 140))
    d.polygon([(w * 0.325, h * 0.46), (w * 0.375, h * 0.46), (w * 0.35, h * 0.36)],
              fill=(60, 110, 160))
    # bread ring (ka'ak)
    cx, cy = w * 0.62, h * 0.58
    rx, ry = w * 0.24, h * 0.24
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(196, 138, 66))
    d.ellipse([cx - rx * 0.55, cy - ry * 0.55, cx + rx * 0.55, cy + ry * 0.55],
              fill=(250, 214, 150))
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=(140, 92, 40),
              width=3)
    # sesame seeds
    import random
    rnd = random.Random(31)
    for _ in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0.60, 0.95)
        x = cx + math.cos(a) * rx * rr
        y = cy + math.sin(a) * ry * rr
        d.ellipse([x - 2, y - 1, x + 2, y + 1], fill=(252, 240, 200))
    # olive branch
    d.line([(w * 0.10, h * 0.92), (w * 0.42, h * 0.86)], fill=(60, 110, 60),
           width=2)
    for i in range(4):
        lx = w * (0.14 + i * 0.07)
        d.ellipse([lx - 6, h * 0.90 - 6, lx + 6, h * 0.90 + 6],
                  fill=(70, 130, 70))
    return frame(im)


# ---------------------------------------------------------------- data

LEADS = [
    ("LEAD \u00b7 CHINA", "KIM HEADS HOME",
     "Kim ends his first state visit to China, touring Tianjin before "
     "heading home; Xi pledges \u201cunwavering support\u201d.", sc_kim),
    ("LEAD \u00b7 UNITED STATES", "EPSTEIN BILL TO TRUMP",
     "Senate passes the Epstein Files Transparency Act II unanimously; "
     "House voted 419\u20134. Now to Trump.",
     sc_capitol),
    ("LEAD \u00b7 INDIA", "PARLIAMENT CLEARS DELIMITATION",
     "Rajya Sabha votes 177\u201365 for delimitation; Lok Sabha to grow to "
     "850 seats, a third for women.",
     sc_parliament),
]

GALLERY = [
    ("Rocket over Earth", "China\u2019s space-tourism boom", sc_rocket),
    ("Cricket stadium", "India\u2013NZ Test drawn", sc_cricket),
    ("Storm over Gaza", "20,000+ tents flooded", sc_gaza_storm),
    ("Tanker in Hormuz", "Mine blast, Brent tops $96", sc_tanker),
    ("Markets slide", "Sensex falls 852 points", sc_markets),
    ("Reactor goes critical", "India\u2019s 700 MW reactor", sc_reactor),
    ("Air India jet", "Tata approves Rs 11,500 cr", sc_jet),
    ("Drones over Kyiv", "8 killed, embassy hit", sc_kyiv),
    ("The gavel falls", "Epstein estate settles $35m", sc_gavel),
    ("Boats off Crete", "3,400+ migrants remain", sc_crete),
    ("Chips on the Hill", "Nvidia grilled on China", sc_chips),
    ("Space shield", "Germany\u2019s \u20ac6.7bn plan", sc_shield),
    ("Chess, Game 7 drawn", "Gukesh trails Sindarov", sc_chess),
    ("Storm over LA", "Flash-flood warning", sc_la_storm),
    ("Nobel medal", "Peace body\u2019s chief out", sc_nobel),
    ("Space-grown salad", "NASA grows ISS crops", sc_iss_salad),
    ("Ka\u2019ak al-Quds", "Bread joins UNESCO list", sc_kaak),
]

# 50 one-line stories: (bold head, rest). Column order: Europe, Middle
# East, Africa, Americas, South Asia, East Asia & the wider world.
STORIES = [
    ("KYIV toll 8", "Russian drones kill 8; German embassy hit"),
    ("PUTIN talks ~5 hours", "with Trump\u2019s envoys on Ukraine outline"),
    ("WARSAW urges NATO", "to down Russian missiles early"),
    ("KHARKIV bus station", "Russian strike kills at least 6"),
    ("RUSSIA summons envoys", "UK, French envoys over \u2018fake\u2019 call text"),
    ("RUBIO warns", "of war spillover, \u2018unimaginable\u2019 dangers"),
    ("GERMANY plans", "\u20ac6.7bn space-defence package"),
    ("UN: help on Crete", "surge in arrivals; 3,400+ remain"),
    ("GAZA storm", "floods 20,000+ tents; wards swamped"),
    ("TANKER hit in Hormuz", "tanker explodes after hitting a sea mine"),
    ("HOUTHI drones", "shot down near Riyadh, coalition says"),
    ("SYRIA aid cleared", "Trump clears US military assistance"),
    ("UN report:", "Israel committed war crimes in Lebanon"),
    ("LEBANON hardens line", "on Hezbollah; protests, 2nd night"),
    ("SETTLER outposts razed", "troops demolish six in West Bank"),
    ("CHURCHES torched", "settlers set fire to West Bank churches"),
    ("TWO MSF staff killed", "in Israeli strike on a Gaza clinic"),
    ("STARLINK claim", "Iran used Starlink in attacks \u2014 WaPo"),
    ("EISENKOT back on track", "in bid to unseat Netanyahu"),
    ("BRENT tops $96", "on Hormuz shipping fears"),
    ("KA\u2019AK AL-QUDS", "Jerusalem bread joins UNESCO list"),
    ("UAE quits Sudan group", "as peace efforts falter"),
    ("NIGERIA budget", "Senate passes N66.46trn 2026 budget"),
    ("RAMAPHOSA:", "ball in DA\u2019s court on coalition future"),
    ("SENEGAL asks TikTok", "to remove boat content; 224 died"),
    ("VENEZUELA signs", "85 energy deals with 44 firms"),
    ("WAR-POWERS vote", "lawmakers to force vote on Venezuela"),
    ("GONZALEZ returns", "home after 2+ years in exile"),
    ("SHEINBAUM hopeful", "of US tariff relief on autos, metals"),
    ("SCHUMER re-elected", "Democratic leader, 38\u201312"),
    ("CANADA cyberattack", "networks hit by suspected AI attacks"),
    ("PERU candidate shot", "Belaunde survives motorbike gunman"),
    ("PARAGUAY charge", "ex-first lady charged over bank collapse"),
    ("BRAZIL output falls", "0.2% in October, vs forecast +0.5%"),
    ("EPSTEIN settlement", "judge approves $35m deal with accusers"),
    ("KUSHNER sues", "Simon & Schuster over Middle East book"),
    ("LA flood alert", "life-threatening flash floods near"),
    ("INDIA defections", "two more AAP MLAs quit, join BJP"),
    ("GDP up 7.9%", "India grows 7.9% in Q2 2026\u201327"),
    ("NUCLEAR first", "700 MW reactor goes critical"),
    ("AIR INDIA cash", "Tata approves Rs 11,500 crore"),
    ("SENSEX slides", "852 points to 83,630; Nifty 25,670"),
    ("ANTHROPIC India lab", "frontier AI lab to open in early 2027"),
    ("CHESS: Game 7 drawn", "Gukesh still trails Sindarov"),
    ("CRICKET drawn", "India\u2013NZ 2nd Test level; series 0\u20130"),
    ("NVIDIA on the Hill", "Huang back; lawyer grilled on China"),
    ("SPACE tourism", "China: 600+ firms sell zero-gravity trips"),
    ("NOBEL chief out", "Peace body\u2019s chief denied a new term"),
    ("SPACE-GROWN salad", "NASA grows strawberries, melons for ISS"),
    ("TRIBUTES pour in", "for Buffett, 96, and Michael Caine, 93"),
]

TIMELINE = [
    (1.0, "Kyiv toll 8", "~01:00"),
    (5.0, "Gaza storm", "~05:00"),
    (10.0, "Sensex \u2212852", "~10:00"),
    (10.0, "Brent $96+", "~10:00"),
    (12.0, "Rajya Sabha", "~12:00"),
    (12.17, "Anthropic lab", "12:10"),
    (12.83, "Ramaphosa", "12:50"),
    (13.38, "Brazil \u22120.2%", "13:23"),
    (14.0, "Tanker mine", "~14:00"),
    (20.0, "Eisenkot", "~20:00"),
]

REGIONS = [("Middle East", 13), ("Americas", 12), ("Europe", 8),
           ("South Asia", 8), ("Africa", 4), ("East Asia", 2),
           ("Worldwide", 3)]
FIELDS = [("Politics & power", 17), ("War & conflict", 11),
          ("Markets & economy", 6), ("Science & tech", 6),
          ("Sport & culture", 4), ("World & society", 6)]

MARKERS = [
    (1, "Washington", -77, 39), (2, "Caracas", -67, 10),
    (3, "London", 0, 51), (4, "Kyiv", 30, 50),
    (5, "Berlin", 13, 52), (6, "Gaza", 34, 31),
    (7, "Hormuz", 56, 26), (8, "Delhi", 77, 28),
    (9, "Beijing", 116, 40), (10, "Brasilia", -48, -16),
]

CONTINENTS = [
    [(-168, 66), (-150, 70), (-130, 71), (-115, 70), (-100, 69), (-90, 68),
     (-82, 66), (-76, 62), (-65, 60), (-60, 55), (-55, 47), (-60, 44),
     (-70, 42), (-76, 36), (-80, 31), (-81, 26), (-84, 30), (-90, 21),
     (-95, 17), (-100, 16), (-105, 20), (-110, 24), (-117, 32), (-124, 40),
     (-124, 48), (-130, 55), (-140, 60), (-155, 58), (-165, 60)],
    [(-79, 9), (-72, 11), (-64, 10), (-55, 6), (-50, 0), (-44, -3),
     (-35, -8), (-38, -15), (-41, -23), (-48, -28), (-55, -35), (-62, -41),
     (-66, -47), (-68, -52), (-70, -54), (-73, -50), (-73, -40), (-72, -30),
     (-72, -20), (-78, -10), (-81, -4), (-80, 2)],
    [(-17, 15), (-15, 20), (-10, 28), (-5, 35), (0, 36), (8, 37), (12, 34),
     (20, 32), (25, 32), (30, 31), (33, 28), (37, 22), (40, 15), (44, 11),
     (51, 11), (48, 5), (42, -2), (40, -10), (36, -18), (32, -26),
     (28, -33), (20, -35), (17, -32), (14, -25), (12, -17), (10, -8),
     (9, -1), (9, 4), (4, 6), (-8, 4), (-13, 8), (-17, 12)],
    [(-10, 36), (-2, 43), (5, 44), (12, 45), (19, 45), (24, 40), (28, 38),
     (30, 36), (36, 36), (40, 30), (48, 28), (55, 26), (60, 25), (66, 25),
     (72, 20), (78, 15), (80, 10), (82, 14), (88, 22), (92, 16), (97, 12),
     (100, 8), (103, 3), (105, 10), (108, 14), (110, 20), (115, 23),
     (120, 30), (122, 35), (127, 35), (130, 38), (135, 43), (140, 46),
     (142, 50), (148, 55), (155, 60), (162, 58), (170, 60), (178, 65),
     (170, 66), (160, 62), (150, 60), (142, 55), (135, 50), (128, 45),
     (122, 40), (116, 35), (110, 28), (104, 20), (98, 12), (92, 18),
     (86, 20), (80, 18), (76, 12), (72, 20), (66, 25), (60, 25), (54, 26),
     (50, 29), (44, 29), (40, 36), (35, 36), (30, 36), (25, 38), (20, 40),
     (15, 44), (10, 44), (5, 43), (0, 38), (-5, 36)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (137, -35), (142, -38),
     (147, -39), (150, -37), (153, -27), (150, -22), (146, -19), (142, -11),
     (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-1, 57), (0, 58), (-2, 57), (-5, 52)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (144, 44),
     (141, 41), (138, 37), (134, 34), (131, 32)],
]


# ---------------------------------------------------------------- helpers

def wrap(text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_map(d, x0, y0, mw, mh):
    """Schematic world map, equirectangular, lon -170..190, lat 75..-55."""
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(206, 226, 238))
    d.rectangle([x0, y0, x0 + mw, y0 + mh], outline=(150, 160, 170))
    for poly in CONTINENTS:
        pts = [(x0 + (lon + 170) / 360 * mw, y0 + (75 - lat) / 130 * mh)
               for lon, lat in poly]
        d.polygon(pts, fill=(216, 196, 150), outline=(150, 130, 100))
    for num, name, lon, lat in MARKERS:
        x = x0 + (lon + 170) / 360 * mw
        y = y0 + (75 - lat) / 130 * mh
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        tf = font(F_SANS_B, 9)
        tw = tf.getlength(str(num))
        d.text((x - tw / 2, y - 6), str(num), font=tf, fill=(255, 255, 255))


def section_head(d, x, y, text, width):
    f = font(F_SANS_B, 14)
    d.text((x, y), text, font=f, fill=NAVY)
    d.line([(x, y + 20), (x + width, y + 20)], fill=RULE, width=2)
    return y + 26


# ---------------------------------------------------------------- build

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 24
    CW = W - 2 * MX  # 976

    # ---- masthead
    y = 8
    tf = font(F_SERIF, 48)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - tf.getlength(title)) / 2, y), title, font=tf, fill=INK)
    y += 56
    df = font(F_SANS_B, 20)
    date = "THURSDAY \u00b7 3 DECEMBER 2026"
    d.text(((W - df.getlength(date)) / 2, y), date, font=df, fill=RED)
    y += 24
    sf = font(F_SANS, 11)
    sub = "53 verified stories  \u00b7  20 drawn scenes  \u00b7  a world map  \u00b7  the day, hour by hour"
    d.text(((W - sf.getlength(sub)) / 2, y), sub, font=sf, fill=GREY)
    y += 17
    d.line([(MX, y), (W - MX, y)], fill=INK, width=3)
    y += 5
    d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
    y += 7

    # ---- leads: three large scenes + text
    lead_w = (CW - 2 * 14) // 3
    lead_h = 86
    ly = y
    for i, (kick, head, body, fn) in enumerate(LEADS):
        x = MX + i * (lead_w + 14)
        scene = fn(lead_w, lead_h)
        img.paste(scene, (x, ly))
        ty = ly + lead_h + 5
        kf = font(F_SANS_B, 11)
        d.text((x, ty), kick, font=kf, fill=RED)
        ty += 13
        hf = font(F_SANS_B, 15)
        for ln in wrap(head, hf, lead_w)[:2]:
            d.text((x, ty), ln, font=hf, fill=INK)
            ty += 17
        ty += 2
        bf = font(F_SANS, 11)
        for ln in wrap(body, bf, lead_w)[:2]:
            d.text((x, ty), ln, font=bf, fill=(40, 40, 40))
            ty += 13
    y = ly + lead_h + 5 + 13 + 34 + 2 + 26 + 4

    # ---- gallery header
    y = section_head(d, MX, y, "THE DAY IN PICTURES \u2014 20 DRAWN SCENES", CW)

    # ---- gallery: 17 scenes, 6 cols x 3 rows
    cols, gap = 6, 8
    cell_w = (CW - (cols - 1) * gap) // cols
    scene_h, label_h = 58, 24
    row_h = scene_h + label_h
    gy = y
    for idx, (name, detail, fn) in enumerate(GALLERY):
        r, c = divmod(idx, cols)
        x = MX + c * (cell_w + gap)
        yy = gy + r * (row_h + 5)
        img.paste(fn(cell_w, scene_h), (x, yy))
        nf = font(F_SANS_B, 10)
        df2 = font(F_SANS, 9)
        d.text((x, yy + scene_h + 3), name, font=nf, fill=INK)
        d.text((x, yy + scene_h + 14), detail, font=df2, fill=GREY)
    y = gy + 3 * row_h + 2 * 5 + 4

    # ---- map row
    y = section_head(d, MX, y, "THE WORLD \u2014 WHERE IT HAPPENED", CW)
    map_w, map_h = 630, 60
    draw_map(d, MX, y, map_w, map_h)
    lf = font(F_SANS, 9)
    d.text((MX, y + map_h + 4),
           "1 Washington   2 Caracas   3 London   4 Kyiv   5 Berlin",
           font=lf, fill=GREY)
    d.text((MX, y + map_h + 14),
           "6 Gaza   7 Hormuz   8 Delhi   9 Beijing   10 Brasilia",
           font=lf, fill=GREY)
    # right panel: tallies
    px = MX + map_w + 16
    pw = W - MX - px
    pf = font(F_SANS_B, 11)
    d.text((px, y), "BY REGION", font=pf, fill=NAVY)
    d.text((px + pw // 2, y), "BY FIELD", font=pf, fill=NAVY)
    rf = font(F_SANS, 10)
    for i, (name, n) in enumerate(REGIONS):
        d.text((px, y + 16 + i * 12), f"\u25aa {name} \u2014 {n}", font=rf,
               fill=INK)
    for i, (name, n) in enumerate(FIELDS):
        d.text((px + pw // 2, y + 16 + i * 12), f"\u25aa {name} \u2014 {n}",
               font=rf, fill=INK)
    y += map_h + 24

    # ---- story list: 50 items, 3 columns
    y = section_head(d, MX, y, "THE DAY\u2019S NEWS \u2014 50 STORIES", CW)
    col_w = (CW - 2 * 12) // 3
    per_col = [17, 17, 16]
    hf = font(F_SANS_B, 10)
    bf = font(F_SANS, 10)
    line_h = 10
    sy = y
    pos = 0
    for ci, count in enumerate(per_col):
        x = MX + ci * (col_w + 12)
        for j in range(count):
            head, rest = STORIES[pos]
            pos += 1
            yy = sy + j * line_h
            d.text((x, yy), head, font=hf, fill=INK)
            hw = hf.getlength(head)
            d.text((x + hw + 3, yy), rest, font=bf, fill=(48, 48, 48))
    y = sy + 17 * line_h + 5

    # ---- timeline
    y = section_head(d, MX, y, "THE DAY, HOUR BY HOUR  (UTC \u2014 \u201c~\u201d = approximate time)",
                     CW)
    tx0, tx1 = MX + 10, W - MX - 10
    tl_y = y + 60
    d.line([(tx0, tl_y), (tx1, tl_y)], fill=NAVY, width=3)
    lf = font(F_SANS, 9)
    tf2 = font(F_SANS_B, 10)
    # labels on three alternating heights so neighbours never collide
    heights = [tl_y - 24, tl_y - 40, tl_y - 56]
    for i, (hour, label, tstr) in enumerate(TIMELINE):
        x = tx0 + (hour / 24) * (tx1 - tx0)
        d.ellipse([x - 4, tl_y - 4, x + 4, tl_y + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
        lx = x
        if "Brazil" in label:
            lx = x + 8  # nudge clear of the 12:00 label
        lw = lf.getlength(label)
        d.text((min(max(lx - lw / 2, MX), W - MX - lw), heights[i % 3]), label,
               font=lf, fill=INK)
        # leader line from label down to the dot
        d.line([(lx, heights[i % 3] + 11), (x, tl_y - 5)], fill=(150, 150, 144),
               width=1)
        # times alternate at two depths so close times never collide
        ty2 = tl_y + 8 if i % 2 == 0 else tl_y + 20
        tw = tf2.getlength(tstr)
        d.text((min(max(x - tw / 2, MX), W - MX - tw), ty2), tstr,
               font=tf2, fill=RED)
    y = tl_y + 34

    # ---- footer
    ff = font(F_SANS, 9)
    foot = ("Sources: Reuters, CNN, The Times, The Hindu, NPR, USA Today, "
            "wire roundups of 3 Dec 2026 \u2014 see SOURCES.md")
    d.text(((W - ff.getlength(foot)) / 2, y), foot, font=ff, fill=GREY)
    y += 10
    assert y <= H, f"layout overflow: y={y}"
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build().save(out, "PNG", optimize=True)
    print(f"wrote {out}")
