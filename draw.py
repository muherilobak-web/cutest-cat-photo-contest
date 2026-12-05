#!/usr/bin/env python3
"""Cutest Cat Photo Contest -- illustration generator (v2).

Draws the entry illustration procedurally with Pillow and writes it as
``entry.png`` next to this file. This is the *build-time* program: it is run
here, once, to produce the image. The entrypoint (``main.py``) only copies
that PNG and needs nothing but the Python standard library.

Scene (v2): a chubby orange tabby kitten sitting on a round rug, head
tilted, one front paw raised and reaching up toward a purple butterfly,
big amber eyes looking up at it, a little tongue peeking out of its
smile. Warm peach-to-cream gradient, soft glow, floating hearts and
sparkles, a pink ball of yarn with a single loose strand, and the
kitten's tail raised in a happy curl on the right.

No network, no image files are read, no randomness: the output is fully
deterministic, so running this twice produces byte-identical PNGs.

Usage:
    python3 draw.py
"""

import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "entry.png")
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


def eye(draw, cx, cy, rx, ry, gaze=(0, 0)):
    """One big expressive kitten eye.

    ``gaze`` shifts iris, pupil and highlights so the kitten can look
    somewhere other than straight at the viewer.
    """
    gx, gy = gaze
    # white of the eye
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, 255, 255),
                 outline=OUTLINE, width=4)
    # amber iris
    irx, iry = int(rx * 0.82), int(ry * 0.86)
    draw.ellipse([cx + gx - irx, cy + gy - iry, cx + gx + irx,
                  cy + gy + iry], fill=EYE_AMBER)
    # iris shading ring
    draw.ellipse([cx + gx - irx, cy + gy - iry, cx + gx + irx,
                  cy + gy + iry], outline=EYE_AMBER_DARK, width=6)
    # big round pupil
    prx, pry = int(rx * 0.42), int(ry * 0.48)
    draw.ellipse([cx + gx - prx, cy + gy - pry, cx + gx + prx,
                  cy + gy + pry], fill=PUPIL)
    # sparkle highlights: one large, one small
    draw.ellipse([cx + gx - prx * 0.9, cy + gy - pry * 1.05,
                  cx + gx - prx * 0.9 + int(rx * 0.42),
                  cy + gy - pry * 1.05 + int(ry * 0.42)],
                 fill=(255, 255, 255))
    draw.ellipse([cx + gx + prx * 0.35, cy + gy + pry * 0.45,
                  cx + gx + prx * 0.35 + int(rx * 0.22),
                  cy + gy + pry * 0.45 + int(ry * 0.22)],
                 fill=(255, 255, 255))


def ear(draw, tip, base_left, base_right, inner_tip, inner_left, inner_right):
    """Triangular ear with pink inner ear."""
    draw.polygon([tip, base_left, base_right], fill=FUR, outline=OUTLINE)
    draw.polygon([inner_tip, inner_left, inner_right], fill=PINK)


def capsule(draw, a, b, width, fill):
    """Thick line with round caps from point a to point b."""
    draw.line([a, b], fill=fill, width=width)
    r = width // 2
    draw.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=fill)
    draw.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], fill=fill)


# ---------------------------------------------------------------- drawing


def draw_head_layer():
    """Head (ears, face, whiskers) on its own layer, tilted toward the
    butterfly. Local coords: head centre (650, 650), layer 1300x1300."""
    L = 1300
    layer = Image.new("RGBA", (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    # --- ears (behind head) -----------------------------------------------
    ear(d, (326, 20), (266, 330), (566, 310),
        (356, 120), (326, 270), (506, 260))
    ear(d, (974, 20), (1034, 330), (734, 310),
        (944, 120), (974, 270), (794, 260))

    # --- head --------------------------------------------------------------
    d.ellipse([250, 250, 1050, 1050], fill=FUR, outline=OUTLINE, width=6)
    # forehead stripes
    for x0, y0, x1, y1 in ((556, 290, 611, 420), (623, 275, 677, 410),
                           (689, 290, 744, 420)):
        d.rounded_rectangle([x0, y0, x1, y1], radius=27, fill=FUR_DARK)
    # cheek fluff tufts
    d.ellipse([186, 740, 326, 890], fill=FUR)
    d.ellipse([974, 740, 1114, 890], fill=FUR)

    # --- eyes, gazing up-left at the butterfly ----------------------------
    gaze = (-16, -18)
    eye(d, 476, 610, 118, 140, gaze)
    eye(d, 824, 610, 118, 140, gaze)
    # happy upper lids: gentle arcs above the eyes
    d.arc([476 - 130, 610 - 170, 476 + 130, 610 + 60], start=200, end=340,
          fill=OUTLINE, width=8)
    d.arc([824 - 130, 610 - 170, 824 + 130, 610 + 60], start=200, end=340,
          fill=OUTLINE, width=8)

    # --- nose + mouth + tongue --------------------------------------------
    # The tongue is drawn FIRST, its top tucked up into the dip where the
    # two mouth arcs meet; the arcs are then drawn over it, so the tongue
    # reads as part of the smile instead of a detached pink tab.
    d.rounded_rectangle([618, 888, 682, 970], radius=30, fill=PINK_DARK)
    d.polygon([(588, 775), (712, 775), (650, 840)], fill=NOSE,
              outline=OUTLINE)
    d.arc([540, 820, 650, 930], start=20, end=160, fill=OUTLINE, width=8)
    d.arc([650, 820, 760, 930], start=20, end=160, fill=OUTLINE, width=8)
    # tongue centre line
    d.line([(650, 905), (650, 952)], fill=(200, 90, 115), width=4)

    # --- whiskers (start inside the cheek fluff) ---------------------------
    for dy, tilt in ((-40, -28), (0, 0), (40, 28)):
        d.line([(330, 780 + dy), (140, 730 + dy + tilt)],
               fill=OUTLINE, width=6)
        d.line([(970, 780 + dy), (1160, 730 + dy + tilt)],
               fill=OUTLINE, width=6)

    # --- blush (soft, on the same layer) ------------------------------------
    d.ellipse([266, 770, 426, 850], fill=(255, 120, 150, 110))
    d.ellipse([874, 770, 1034, 850], fill=(255, 120, 150, 110))

    # Tilt the whole head a little toward the butterfly (counter-clockwise).
    return layer.rotate(8, resample=Image.BICUBIC)


def build_image():
    img = Image.new("RGB", (W, W), CREAM_TOP)
    draw = ImageDraw.Draw(img)

    # --- warm vertical gradient background ------------------------------
    for y in range(W):
        draw.line([(0, y), (W, y)], fill=lerp(CREAM_TOP, PEACH_BOT, y / (W - 1)))

    # --- soft sun glow, upper right (glow only, no flat disc) -------------
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    cx, cy = int(W * 0.78), int(W * 0.20)
    for i in range(60, 0, -1):
        r = i * 9
        alpha = int(4 + (60 - i) * 0.3)
        gd.ellipse([cx - r, cy - r, cx + r, cy + r],
                   fill=SUN_GLOW + (alpha,))
    img = Image.alpha_composite(img.convert("RGBA"), glow)
    draw = ImageDraw.Draw(img)

    # --- floating hearts + sparkles (background, behind kitten) ---------
    heart(draw, int(W * 0.13), int(W * 0.16), 46, HEART)
    heart(draw, int(W * 0.90), int(W * 0.38), 34, HEART)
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

    # --- tail raised in a happy curl on the right -------------------------
    # Base tucks inside the body (drawn before the body); tip floats free
    # in the air, well clear of the yarn ball below it.
    draw.arc([1100, 900, 1850, 1700], start=330, end=110,
             fill=FUR, width=100)
    for a0, a1 in ((350, 10), (25, 45)):
        draw.arc([1100, 900, 1850, 1700], start=a0, end=a1,
                 fill=FUR_DARK, width=102)
    draw.ellipse([1800 - 50, 1100 - 50, 1800 + 50, 1100 + 50], fill=FUR)

    # --- loose string (one clean curve) + yarn ball -----------------------
    # String first so its end tucks under the ball and under the paw.
    pts = []
    for i in range(21):
        t = i / 20
        x = 1510 + (1340 - 1510) * t
        y = 1805 + (1895 - 1805) * t + 40 * 4 * t * (1 - t)
        pts.append((x, y))
    draw.line(pts, fill=STRING, width=8)
    yx, yy, yr = 1650, 1790, 145
    draw.ellipse([yx - yr, yy - yr, yx + yr, yy + yr], fill=YARN,
                 outline=YARN_DARK, width=6)
    for a0, a1 in ((200, 320), (20, 140), (110, 230)):
        draw.arc([yx - yr + 25, yy - yr + 25, yx + yr - 25, yy + yr - 25],
                 start=a0, end=a1, fill=YARN_DARK, width=10)

    # --- body (sitting kitten) --------------------------------------------
    draw.ellipse([W // 2 - 430, 1180, W // 2 + 430, 1920], fill=FUR,
                 outline=OUTLINE, width=6)
    # belly patch
    draw.ellipse([W // 2 - 260, 1380, W // 2 + 260, 1920], fill=BELLY)
    # back stripes
    for x0, y0, x1, y1 in ((760, 1240, 830, 1420), (880, 1210, 950, 1400),
                           (1150, 1210, 1220, 1400), (1270, 1240, 1340, 1420)):
        draw.rounded_rectangle([x0, y0, x1, y1], radius=35, fill=FUR_DARK)

    # --- raised front leg, reaching up toward the butterfly ---------------
    capsule(draw, (860, 1420), (600, 900), 150, OUTLINE)
    capsule(draw, (860, 1420), (600, 900), 134, FUR)
    # reaching paw, toe beans on its upper edge
    draw.ellipse([520, 820, 680, 980], fill=FUR, outline=OUTLINE, width=6)
    draw.ellipse([545, 835, 585, 865], fill=PINK)
    draw.ellipse([595, 825, 635, 855], fill=PINK)
    draw.ellipse([640, 840, 675, 870], fill=PINK)

    # --- head (tilted layer, pasted over the body) ------------------------
    head = draw_head_layer()
    img.paste(head, (374, 310), head)
    draw = ImageDraw.Draw(img)

    # --- resting front paw --------------------------------------------------
    draw.ellipse([W // 2 + 40, 1700, W // 2 + 330, 1940], fill=FUR,
                 outline=OUTLINE, width=6)
    # toe lines
    for x in (W // 2 + 165, W // 2 + 215):
        draw.line([(x, 1840), (x, 1925)], fill=OUTLINE, width=5)
    # toe bean
    draw.ellipse([W // 2 + 155, 1880, W // 2 + 225, 1930], fill=PINK)

    # --- butterfly, upper left (the kitten's whole attention) -------------
    bx, by = 520, 560
    draw.ellipse([bx - 70, by - 55, bx - 8, by + 10], fill=(180, 160, 255))
    draw.ellipse([bx + 8, by - 55, bx + 70, by + 10], fill=(180, 160, 255))
    draw.ellipse([bx - 45, by + 5, bx - 8, by + 55], fill=(150, 125, 240))
    draw.ellipse([bx + 8, by + 5, bx + 45, by + 55], fill=(150, 125, 240))
    draw.ellipse([bx - 10, by - 40, bx + 10, by + 55], fill=(90, 70, 160))
    draw.line([(bx - 4, by - 40), (bx - 26, by - 72)], fill=(90, 70, 160),
              width=4)
    draw.line([(bx + 4, by - 40), (bx + 26, by - 72)], fill=(90, 70, 160),
              width=4)

    # --- downscale to final size, convert to RGB -------------------------------
    img = img.convert("RGB")
    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    return img


def main():
    img = build_image()
    img.save(OUT_PATH, format="PNG")
    print(f"Wrote {OUT_PATH} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()
