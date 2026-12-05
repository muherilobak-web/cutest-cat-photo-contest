#!/usr/bin/env python3
"""Cutest Cat Photo Contest -- entry generator.

Draws an original kitten illustration procedurally with Pillow and writes
it as a single PNG to /output/entry.png.

No network, no image files are read, no randomness: the output is fully
deterministic, so running this twice produces byte-identical PNGs.

Usage:
    python3 main.py
"""

import os
from PIL import Image, ImageDraw

OUT_PATH = "/output/entry.png"
SIZE = 1024          # final canvas, pixels
SS = 2               # supersampling factor (draw at 2048, downscale)
W = SIZE * SS

# ---------------------------------------------------------------- palette
CREAM_TOP = (255, 243, 226)
PEACH_BOT = (255, 214, 188)
SUN_GLOW = (255, 205, 140)
RUG = (232, 164, 120)
RUG_RING = (214, 138, 92)
FUR = (245, 165, 92)        # warm orange tabby
FUR_DARK = (224, 130, 55)
FUR_LIGHT = (255, 205, 150)
BELLY = (255, 228, 196)
PINK = (255, 150, 170)
PINK_DARK = (238, 110, 140)
NOSE = (240, 110, 130)
EYE_AMBER = (214, 138, 40)
EYE_AMBER_DARK = (170, 100, 20)
PUPIL = (40, 26, 18)
YARN = (226, 92, 110)
YARN_DARK = (190, 60, 80)
STRING = (226, 92, 110)
HEART = (244, 120, 150)
OUTLINE = (120, 66, 32)

# ---------------------------------------------------------------- helpers


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def heart(draw, cx, cy, s, fill):
    """Small heart centred at (cx, cy), size s (radius-ish)."""
    r = s * 0.55
    draw.ellipse([cx - s, cy - s * 0.7, cx - s + 2 * r, cy - s * 0.7 + 2 * r],
                 fill=fill)
    draw.ellipse([cx + s - 2 * r, cy - s * 0.7, cx + s, cy - s * 0.7 + 2 * r],
                 fill=fill)
    draw.polygon([(cx - s, cy - s * 0.15), (cx + s, cy - s * 0.15),
                  (cx, cy + s)], fill=fill)


def sparkle(draw, cx, cy, s, fill):
    """Four-point star sparkle."""
    draw.polygon([(cx, cy - s), (cx + s * 0.28, cy - s * 0.28),
                  (cx + s, cy), (cx + s * 0.28, cy + s * 0.28),
                  (cx, cy + s), (cx - s * 0.28, cy + s * 0.28),
                  (cx - s, cy), (cx - s * 0.28, cy - s * 0.28)],
                 fill=fill)


def eye(draw, cx, cy, rx, ry):
    """One big expressive kitten eye."""
    # white of the eye
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, 255, 255),
                 outline=OUTLINE, width=4)
    # amber iris
    irx, iry = int(rx * 0.82), int(ry * 0.86)
    draw.ellipse([cx - irx, cy - iry, cx + irx, cy + iry], fill=EYE_AMBER)
    # iris shading ring
    draw.ellipse([cx - irx, cy - iry, cx + irx, cy + iry],
                 outline=EYE_AMBER_DARK, width=6)
    # big round pupil
    prx, pry = int(rx * 0.42), int(ry * 0.48)
    draw.ellipse([cx - prx, cy - pry, cx + prx, cy + pry], fill=PUPIL)
    # sparkle highlights: one large, one small
    draw.ellipse([cx - prx * 0.9, cy - pry * 1.05,
                  cx - prx * 0.9 + int(rx * 0.42), cy - pry * 1.05 + int(ry * 0.42)],
                 fill=(255, 255, 255))
    draw.ellipse([cx + prx * 0.35, cy + pry * 0.45,
                  cx + prx * 0.35 + int(rx * 0.22), cy + pry * 0.45 + int(ry * 0.22)],
                 fill=(255, 255, 255))


def ear(draw, tip, base_left, base_right, inner_tip, inner_left, inner_right):
    """Triangular ear with pink inner ear."""
    draw.polygon([tip, base_left, base_right], fill=FUR, outline=OUTLINE)
    draw.polygon([inner_tip, inner_left, inner_right], fill=PINK)


# ---------------------------------------------------------------- drawing


def build_image():
    img = Image.new("RGB", (W, W), CREAM_TOP)
    draw = ImageDraw.Draw(img)

    # --- warm vertical gradient background ------------------------------
    for y in range(W):
        draw.line([(0, y), (W, y)], fill=lerp(CREAM_TOP, PEACH_BOT, y / (W - 1)))

    # --- soft sun glow, upper right --------------------------------------
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    cx, cy = int(W * 0.78), int(W * 0.20)
    for i in range(60, 0, -1):
        r = i * 9
        alpha = int(6 + (60 - i) * 0.4)
        gd.ellipse([cx - r, cy - r, cx + r, cy + r],
                   fill=SUN_GLOW + (alpha,))
    gd.ellipse([cx - 150, cy - 150, cx + 150, cy + 150],
               fill=(255, 222, 150, 235))
    img = Image.alpha_composite(img.convert("RGBA"), glow)
    draw = ImageDraw.Draw(img)

    # --- floating hearts + sparkles (background, behind kitten) ---------
    heart(draw, int(W * 0.16), int(W * 0.22), 46, HEART)
    heart(draw, int(W * 0.88), int(W * 0.52), 34, HEART)
    heart(draw, int(W * 0.10), int(W * 0.62), 30, (250, 160, 180))
    sparkle(draw, int(W * 0.30), int(W * 0.13), 26, (255, 255, 255))
    sparkle(draw, int(W * 0.66), int(W * 0.10), 20, (255, 255, 255))
    sparkle(draw, int(W * 0.93), int(W * 0.30), 22, (255, 255, 255))
    sparkle(draw, int(W * 0.06), int(W * 0.42), 18, (255, 255, 255))

    # --- rug --------------------------------------------------------------
    draw.ellipse([W // 2 - 760, 1640, W // 2 + 760, 1960], fill=RUG,
                 outline=RUG_RING, width=10)
    draw.ellipse([W // 2 - 620, 1690, W // 2 + 620, 1910], outline=RUG_RING,
                 width=6)

    # --- tail curling around the right side -------------------------------
    draw.arc([W // 2 - 150, 1150, W // 2 + 900, 1980], start=300, end=90,
             fill=FUR, width=110)
    # stripe bands on the tail
    for a0, a1 in ((330, 345), (10, 25), (55, 70)):
        draw.arc([W // 2 - 150, 1150, W // 2 + 900, 1980], start=a0, end=a1,
                 fill=FUR_DARK, width=112)

    # --- body (sitting kitten) --------------------------------------------
    draw.ellipse([W // 2 - 430, 1180, W // 2 + 430, 1920], fill=FUR,
                 outline=OUTLINE, width=6)
    # belly patch
    draw.ellipse([W // 2 - 260, 1380, W // 2 + 260, 1920], fill=BELLY)
    # back stripes
    for x0, y0, x1, y1 in ((760, 1240, 830, 1420), (880, 1210, 950, 1400),
                           (1150, 1210, 1220, 1400), (1270, 1240, 1340, 1420)):
        draw.rounded_rectangle([x0, y0, x1, y1], radius=35, fill=FUR_DARK)

    # --- ears (behind head) -----------------------------------------------
    ear(draw, (700, 330), (640, 640), (940, 620),
        (730, 430), (700, 580), (880, 570))
    ear(draw, (1348, 330), (1408, 640), (1108, 620),
        (1318, 430), (1348, 580), (1168, 570))

    # --- head --------------------------------------------------------------
    draw.ellipse([W // 2 - 400, 560, W // 2 + 400, 1360], fill=FUR,
                 outline=OUTLINE, width=6)
    # forehead stripes
    for x0, y0, x1, y1 in ((930, 600, 985, 730), (1024 - 27, 585, 1024 + 27, 720),
                           (1063, 600, 1118, 730)):
        draw.rounded_rectangle([x0, y0, x1, y1], radius=27, fill=FUR_DARK)
    # cheek fluff tufts
    draw.ellipse([560, 1050, 700, 1200], fill=FUR)
    draw.ellipse([1348, 1050, 1488, 1200], fill=FUR)

    # --- eyes ---------------------------------------------------------------
    eye(draw, 850, 920, 118, 140)
    eye(draw, 1198, 920, 118, 140)
    # happy upper lids: gentle arcs above the eyes
    draw.arc([850 - 130, 920 - 170, 850 + 130, 920 + 60], start=200, end=340,
             fill=OUTLINE, width=8)
    draw.arc([1198 - 130, 920 - 170, 1198 + 130, 920 + 60], start=200, end=340,
             fill=OUTLINE, width=8)

    # --- nose + mouth --------------------------------------------------------
    draw.polygon([(1024 - 62, 1085), (1024 + 62, 1085), (1024, 1150)],
                 fill=NOSE, outline=OUTLINE)
    draw.arc([1024 - 110, 1130, 1024, 1240], start=20, end=160,
             fill=OUTLINE, width=8)
    draw.arc([1024, 1130, 1024 + 110, 1240], start=20, end=160,
             fill=OUTLINE, width=8)
    # tiny tongue peeking out
    draw.rounded_rectangle([1000, 1215, 1048, 1280], radius=24, fill=PINK_DARK)

    # --- whiskers -------------------------------------------------------------
    for dy, tilt in ((-40, -28), (0, 0), (40, 28)):
        draw.line([(560, 1090 + dy), (330, 1040 + dy + tilt)],
                  fill=OUTLINE, width=6)
        draw.line([(1488, 1090 + dy), (1718, 1040 + dy + tilt)],
                  fill=OUTLINE, width=6)

    # --- blush (soft, composited) --------------------------------------------
    blush = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blush)
    bd.ellipse([640, 1080, 800, 1160], fill=(255, 120, 150, 110))
    bd.ellipse([1248, 1080, 1408, 1160], fill=(255, 120, 150, 110))
    img = Image.alpha_composite(img, blush)
    draw = ImageDraw.Draw(img)

    # --- front paws ------------------------------------------------------------
    draw.ellipse([W // 2 - 330, 1700, W // 2 - 40, 1940], fill=FUR,
                 outline=OUTLINE, width=6)
    draw.ellipse([W // 2 + 40, 1700, W // 2 + 330, 1940], fill=FUR,
                 outline=OUTLINE, width=6)
    # toe lines
    for x in (W // 2 - 235, W // 2 - 185):
        draw.line([(x, 1840), (x, 1925)], fill=OUTLINE, width=5)
    for x in (W // 2 + 185, W // 2 + 235):
        draw.line([(x, 1840), (x, 1925)], fill=OUTLINE, width=5)
    # toe beans
    draw.ellipse([W // 2 - 245, 1880, W // 2 - 175, 1930], fill=PINK)
    draw.ellipse([W // 2 + 175, 1880, W // 2 + 245, 1930], fill=PINK)

    # --- yarn ball + loose string ----------------------------------------------
    yx, yy, yr = 1620, 1700, 165
    draw.ellipse([yx - yr, yy - yr, yx + yr, yy + yr], fill=YARN,
                 outline=YARN_DARK, width=6)
    for a0, a1 in ((200, 320), (20, 140), (110, 230)):
        draw.arc([yx - yr + 25, yy - yr + 25, yx + yr - 25, yy + yr - 25],
                 start=a0, end=a1, fill=YARN_DARK, width=10)
    # loose string curling from the ball toward the kitten
    draw.arc([1150, 1750, 1500, 1990], start=300, end=120, fill=STRING,
             width=10)
    draw.arc([1330, 1840, 1560, 1990], start=180, end=360, fill=STRING,
             width=10)

    # --- small butterfly, upper left --------------------------------------------
    bx, by = 330, 330
    draw.ellipse([bx - 70, by - 55, bx - 8, by + 10], fill=(180, 160, 255))
    draw.ellipse([bx + 8, by - 55, bx + 70, by + 10], fill=(180, 160, 255))
    draw.ellipse([bx - 45, by + 5, bx - 8, by + 55], fill=(150, 125, 240))
    draw.ellipse([bx + 8, by + 5, bx + 45, by + 55], fill=(150, 125, 240))
    draw.ellipse([bx - 10, by - 40, bx + 10, by + 55], fill=(90, 70, 160))

    # --- downscale to final size, convert to RGB -------------------------------
    img = img.convert("RGB")
    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    return img


def main():
    img = build_image()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    img.save(OUT_PATH, format="PNG")
    print(f"Wrote {OUT_PATH} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()
