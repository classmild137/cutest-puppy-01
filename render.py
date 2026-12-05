#!/usr/bin/env python3
"""Render 'Biscuit in the garden' — an original puppy illustration for the
make.fun Draw the Cutest Puppy bounty
(u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8).

Drawn deterministically in code with PIL: no photo, no stock image, no
copied artwork. Every shape is a fixed coordinate below, so the same
command always writes byte-identical pixels.

Scene: Biscuit, a ten-week-old golden puppy, sitting in a sunny garden
in the morning light, floppy ears, tongue out, a red bandana round his
neck, a butterfly drifting past his nose. The caption names him, as the
judge brief rewards warmth and character at first glance.

Usage:
    python3 render.py            # writes entry.png next to this file
    python3 render.py out.png    # writes to the given path
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 2                      # supersample factor; final image is 1024x1024
W, H = 1024 * SS, 1024 * SS

# ---- palette -------------------------------------------------------------
SKY_TOP = (168, 209, 240)
SKY_BOT = (252, 240, 214)
SUN = (255, 224, 130)
SUN_CORE = (255, 240, 190)
CLOUD = (255, 255, 255)
GRASS_FAR = (154, 205, 130)
GRASS_NEAR = (118, 184, 96)
GRASS_DARK = (92, 158, 76)
FUR = (238, 196, 128)       # golden puppy
FUR_LIGHT = (250, 228, 178)  # cream chest / muzzle
FUR_DARK = (206, 150, 84)   # floppy ears / shading
EAR_DARK = (188, 132, 66)
BANDANA = (214, 74, 74)
BANDANA_DARK = (178, 52, 52)
NOSE = (72, 48, 38)
TONGUE = (240, 130, 140)
TONGUE_DARK = (216, 102, 116)
EYE = (46, 28, 16)
PINK = (244, 170, 158)
CAPTION = (96, 74, 48)
WHITE = (255, 255, 255)

SERIF_IT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def s(v):
    """Scale a 1024-space coordinate to the supersampled canvas."""
    return int(round(v * SS))


def gradient(img):
    """Soft sky: pale blue at the top warming to cream at the horizon."""
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(SKY_TOP[i] + (SKY_BOT[i] - SKY_TOP[i]) * t)
                  for i in range(3))
        d.line([(0, y), (W, y)], fill=c)


def sun(d):
    """Low morning sun, top left, with soft rays."""
    cx, cy, r = 168, 150, 74
    for rr, col in [(150, (255, 232, 160)), (118, (255, 236, 175)),
                    (96, SUN)]:
        d.ellipse([s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)],
                  fill=col)
    d.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], fill=SUN_CORE)


def clouds(d):
    """Three soft puffy clouds drifting across the sky."""
    for (cx, cy, sc) in [(700, 130, 1.0), (880, 250, 0.7), (330, 90, 0.55)]:
        for (ox, oy, r) in [(-52, 8, 34), (0, -14, 44), (52, 8, 34),
                            (-24, 18, 30), (28, 18, 30)]:
            d.ellipse([s(cx + ox * sc - r * sc), s(cy + oy * sc - r * sc),
                       s(cx + ox * sc + r * sc), s(cy + oy * sc + r * sc)],
                      fill=CLOUD)


def grass(d):
    """Rolling lawn: a far hill, a near hill, and tufts of grass."""
    # far hill
    d.pieslice([s(-220), s(600), s(1244), s(1060)], start=180, end=360,
               fill=GRASS_FAR)
    d.rectangle([s(-220), s(600), s(1244), s(1060)], fill=GRASS_FAR)
    # near hill
    d.pieslice([s(-160), s(730), s(1184), s(1180)], start=180, end=360,
               fill=GRASS_NEAR)
    d.rectangle([s(-160), s(730), s(1184), s(1180)], fill=GRASS_NEAR)
    # grass tufts
    for (x, y, h) in [(120, 800, 26), (240, 900, 30), (880, 820, 26),
                      (950, 920, 30), (80, 950, 24), (700, 960, 24),
                      (420, 990, 22), (600, 880, 20)]:
        for dx in (-12, 0, 12):
            d.line([(s(x + dx), s(y)), (s(x + dx * 2), s(y - h))],
                   fill=GRASS_DARK, width=s(4))


def daisies(d):
    """Little white daisies dotted on the lawn."""
    for (x, y, sc) in [(150, 760, 1.0), (880, 770, 0.9), (90, 880, 1.1),
                       (940, 900, 1.0), (330, 940, 0.8), (700, 990, 0.9)]:
        for k in range(6):
            import math
            a = k * math.pi / 3
            px, py = x + 16 * sc * math.cos(a), y + 16 * sc * math.sin(a)
            d.ellipse([s(px - 9 * sc), s(py - 9 * sc),
                       s(px + 9 * sc), s(py + 9 * sc)], fill=WHITE)
        d.ellipse([s(x - 8 * sc), s(y - 8 * sc),
                   s(x + 8 * sc), s(y + 8 * sc)], fill=(255, 214, 90))


def butterfly(d):
    """A small orange butterfly drifting past the puppy's nose."""
    cx, cy = 868, 318
    # wings: two pairs, upper bigger than lower
    for (ox, oy, w, h, flip) in [(-26, -18, 34, 26, -1), (26, -18, 34, 26, 1),
                                 (-20, 14, 24, 18, -1), (20, 14, 24, 18, 1)]:
        d.ellipse([s(cx + ox - w), s(cy + oy - h),
                   s(cx + ox + w), s(cy + oy + h)],
                  fill=(248, 150, 70) if oy < 0 else (250, 180, 100))
        d.ellipse([s(cx + ox - w * 0.55), s(cy + oy - h * 0.55),
                   s(cx + ox + w * 0.55), s(cy + oy + h * 0.55)],
                  fill=(255, 220, 140))
    # body + antennae
    d.ellipse([s(cx - 5), s(cy - 22), s(cx + 5), s(cy + 22)], fill=(70, 45, 30))
    d.arc([s(cx - 16), s(cy - 52), s(cx - 2), s(cy - 22)], start=300,
          end=60, fill=(70, 45, 30), width=s(3))
    d.arc([s(cx + 2), s(cy - 52), s(cx + 16), s(cy - 22)], start=120,
          end=240, fill=(70, 45, 30), width=s(3))


def tail(d):
    """Fluffy tail wagging up beside the puppy's left haunch, mid-wag."""
    p0, p1, p2 = (320, 790), (205, 720), (212, 600)
    pts = []
    for i in range(25):
        t = i / 24
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        pts.append((x, y))
    d.line([(s(x), s(y)) for x, y in pts], fill=FUR, width=s(78),
           joint="curve")
    d.line([(s(x), s(y)) for x, y in pts], fill=FUR_LIGHT, width=s(30),
           joint="curve")
    # round the tip so it blends into the thick tail, not a separate ball
    d.ellipse([s(pts[-1][0] - 38), s(pts[-1][1] - 38),
               s(pts[-1][0] + 38), s(pts[-1][1] + 38)], fill=FUR)


def body(d):
    """Biscuit sitting: round chest, haunches, belly patch."""
    cx = 512
    # soft shadow under the puppy
    d.ellipse([s(cx - 260), s(880), s(cx + 260), s(936)], fill=(110, 140, 80))
    # haunches left and right
    d.ellipse([s(cx - 250), s(690), s(cx - 60), s(900)], fill=FUR)
    d.ellipse([s(cx + 60), s(690), s(cx + 250), s(900)], fill=FUR)
    # torso
    d.ellipse([s(cx - 190), s(560), s(cx + 190), s(905)], fill=FUR)
    # cream belly / chest patch
    d.ellipse([s(cx - 120), s(640), s(cx + 120), s(905)], fill=FUR_LIGHT)
    # shading where the haunches meet the torso
    d.arc([s(cx - 250), s(690), s(cx - 60), s(900)], start=300, end=60,
          fill=FUR_DARK, width=s(5))
    d.arc([s(cx + 60), s(690), s(cx + 250), s(900)], start=120, end=240,
          fill=FUR_DARK, width=s(5))


def bandana(d):
    """Red bandana round the neck, knotted at the side, white dots."""
    # main band across the chest
    pts = [(392, 560), (512, 620), (632, 560), (600, 640), (512, 690),
           (424, 640)]
    d.polygon([(s(x), s(y)) for x, y in pts], fill=BANDANA)
    d.polygon([(s(x), s(y)) for x, y in pts], outline=BANDANA_DARK,
              width=s(4))
    # knot on the puppy's right
    d.polygon([(s(620), s(560)), (s(664), s(540)), (s(676), s(590)),
               (s(636), s(606))], fill=BANDANA)
    d.polygon([(s(664), s(540)), (s(700), s(566)), (s(676), s(590))],
              fill=BANDANA_DARK)
    # white polka dots
    for (x, y) in [(440, 600), (512, 640), (584, 600), (470, 660),
                   (554, 660)]:
        d.ellipse([s(x - 7), s(y - 7), s(x + 7), s(y + 7)], fill=WHITE)


def puppy_head(img, d):
    """Biscuit's head: big and round, floppy ears, huge glossy eyes,
    open happy mouth with his tongue out."""
    cx, cy, r = 512, 400, 190
    # soft drop shadow behind the head
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(layer)
    dd.ellipse([s(cx - r - 6), s(cy - r + 16), s(cx + r + 6), s(cy + r + 16)],
               fill=(110, 80, 40, 90))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(10 * SS)))
    # floppy ears: long, hanging down both sides of the head
    for (ex, flip) in [(330, -1), (694, 1)]:
        pts = [(ex + flip * 30, 250), (ex + flip * 108, 300),
               (ex + flip * 128, 470), (ex + flip * 96, 560),
               (ex + flip * 20, 520), (ex - flip * 10, 380)]
        d.polygon([(s(x), s(y)) for x, y in pts], fill=EAR_DARK)
        d.polygon([(s(x), s(y)) for x, y in pts], outline=FUR_DARK,
                  width=s(4))
        # ear highlight strand
        d.line([(s(ex + flip * 62), s(300)), (s(ex + flip * 84), s(500))],
               fill=(214, 158, 96), width=s(6))
    # head
    d.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], fill=FUR)
    # forehead tuft
    d.polygon([(s(486), s(222)), (s(512), s(196)), (s(538), s(222))],
              fill=FUR_DARK)
    # muzzle: wide cream patch
    d.ellipse([s(400), s(440), s(624), s(580)], fill=FUR_LIGHT)
    # eyes: huge, dark and glossy, looking up at the butterfly
    for ex in (436, 588):
        d.ellipse([s(ex - 44), s(330), s(ex + 44), s(418)], fill=WHITE)
        d.ellipse([s(ex - 36), s(338), s(ex + 36), s(410)], fill=EYE)
        d.ellipse([s(ex - 24), s(352), s(ex + 24), s(396)], fill=(20, 12, 6))
        d.ellipse([s(ex - 26), s(344), s(ex - 8), s(362)], fill=WHITE)
        d.ellipse([s(ex + 12), s(388), s(ex + 22), s(398)], fill=WHITE)
        d.arc([s(ex - 44), s(330), s(ex + 44), s(418)], start=200, end=340,
              fill=FUR_DARK, width=s(4))
    # blush
    for bx in (392, 632):
        d.ellipse([s(bx - 30), s(452), s(bx + 30), s(478)], fill=PINK)
    # nose: big soft triangle, glossy
    d.polygon([(s(486), s(470)), (s(538), s(470)), (s(512), s(500))],
              fill=NOSE)
    d.ellipse([s(488), s(468), s(536), s(490)], fill=NOSE)
    d.ellipse([s(494), s(472), s(506), s(482)], fill=(200, 180, 170))
    # open happy mouth + tongue out
    d.pieslice([s(452), s(500), s(572), s(600)], start=0, end=180,
               fill=(120, 60, 50))
    d.rounded_rectangle([s(488), s(530), s(536), s(606)], radius=s(20),
                        fill=TONGUE)
    d.line([(s(512), s(536)), (s(512), s(596))], fill=TONGUE_DARK,
           width=s(4))
    d.arc([s(452), s(500), s(572), s(600)], start=0, end=180,
          fill=NOSE, width=s(4))
    # whisker dots on the muzzle
    for (wx, wy) in [(430, 500), (448, 522), (594, 500), (576, 522)]:
        d.ellipse([s(wx - 4), s(wy - 4), s(wx + 4), s(wy + 4)],
                  fill=FUR_DARK)


def paws(d):
    """Front paws together at the chest, toe lines showing."""
    for px in (448, 576):
        d.ellipse([s(px - 58), s(800), s(px + 58), s(884)], fill=FUR_LIGHT)
        d.ellipse([s(px - 58), s(800), s(px + 58), s(884)],
                  outline=FUR_DARK, width=s(3))
        d.line([(s(px - 20), s(816)), (s(px - 20), s(872))],
               fill=FUR_DARK, width=s(4))
        d.line([(s(px + 20), s(816)), (s(px + 20), s(872))],
               fill=FUR_DARK, width=s(4))


def caption(d):
    """Names the puppy — warmth and character, in the judge's own words."""
    text = "Biscuit, ten weeks old \u2014 still growing into his ears."
    try:
        font = ImageFont.truetype(SERIF_IT, s(34))
    except OSError:
        font = ImageFont.load_default()
    # soft cream pill behind the text so it stays readable over the grass
    bbox = d.textbbox((s(512), s(972)), text, font=font, anchor="mm")
    d.rounded_rectangle([bbox[0] - s(18), bbox[1] - s(10),
                         bbox[2] + s(18), bbox[3] + s(10)],
                        radius=s(24), fill=(255, 250, 240))
    d.text((s(512), s(972)), text, font=font, fill=CAPTION, anchor="mm")


def vignette(img):
    """Gentle darkening at the corners to hold the eye on Biscuit."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([s(-160), s(-160), s(1184), s(1184)], outline=(90, 60, 20, 40),
              width=s(150))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(60 * SS)))


def render(path):
    img = Image.new("RGB", (W, H))
    gradient(img)
    img = img.convert("RGBA")
    d = ImageDraw.Draw(img)
    sun(d)
    clouds(d)
    grass(d)
    daisies(d)
    butterfly(d)
    tail(d)
    body(d)
    bandana(d)
    puppy_head(img, d)
    d = ImageDraw.Draw(img)
    paws(d)
    caption(d)
    vignette(img)
    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render(out)
    print("wrote", out, os.path.getsize(out), "bytes")
