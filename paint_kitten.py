#!/usr/bin/env python3
"""Paint the Cutest Kitten entry: a cream-and-ginger kitten sitting among
white daisies in warm golden-hour light, a tiny orange butterfly resting
on its pink nose, looking up with huge amber eyes.

Original artwork, drawn entirely with PIL primitives. No photo, no copied
asset. Renders at 2x then downscales for smooth edges.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 896          # final size
SS = 2           # supersample factor
W = S * SS
random.seed(20261202)

CREAM = (250, 232, 205)
CREAM_D = (238, 210, 175)
GINGER = (226, 148, 84)
GINGER_D = (203, 122, 58)
GINGER_L = (240, 178, 118)
PINK = (244, 158, 168)
PINK_D = (226, 120, 134)
AMBER = (214, 138, 34)
AMBER_L = (240, 176, 72)
DARK = (58, 38, 28)

img = Image.new("RGB", (W, W), (247, 214, 160))


def vgrad(base, top, bottom):
    """Warm vertical gradient, top colour -> bottom colour."""
    g = Image.new("RGB", (1, W))
    px = g.load()
    for y in range(W):
        t = y / (W - 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return g.resize((W, W))


def soft_disc(layer, cx, cy, r, colour, blur):
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    return layer.filter(ImageFilter.GaussianBlur(blur))


# ---------------------------------------------------------------- background
bg = vgrad(img, (253, 224, 178), (238, 176, 104))
bgd = ImageDraw.Draw(bg)
# low sun glow, upper right
glow = Image.new("RGB", (W, W), (0, 0, 0))
glow = soft_disc(glow, int(W * 0.78), int(W * 0.16), 300, (255, 226, 150), 120)
bg = Image.blend(bg, Image.new("RGB", (W, W), (255, 226, 150)),
                  0)  # placeholder keep
bg = Image.composite(
    Image.blend(bg, Image.new("RGB", (W, W), (255, 232, 170)), 0.25),
    bg, Image.new("L", (W, W), 255))
# sun disc
sun = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(sun)
sd.ellipse([W * 0.70, W * 0.06, W * 0.86, W * 0.22],
           fill=(255, 244, 205, 235))
sun = sun.filter(ImageFilter.GaussianBlur(18))
bg = Image.alpha_composite(bg.convert("RGBA"), sun).convert("RGB")

# bokeh orbs, warm and soft
bok = Image.new("RGBA", (W, W), (0, 0, 0, 0))
bd = ImageDraw.Draw(bok)
for (bx, by, br, a) in [
        (0.12, 0.20, 90, 70), (0.30, 0.12, 55, 60), (0.92, 0.34, 70, 55),
        (0.06, 0.48, 60, 50), (0.88, 0.62, 80, 45), (0.18, 0.72, 48, 40),
        (0.55, 0.08, 40, 55), (0.97, 0.10, 45, 50)]:
    bd.ellipse([W * bx - br, W * by - br, W * bx + br, W * by + br],
               fill=(255, 240, 200, a))
bok = bok.filter(ImageFilter.GaussianBlur(26))
bg = Image.alpha_composite(bg.convert("RGBA"), bok).convert("RGB")

# distant soft meadow band
meadow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
md = ImageDraw.Draw(meadow)
md.ellipse([-W * 0.2, W * 0.62, W * 1.2, W * 1.05], fill=(168, 178, 96, 255))
md.ellipse([-W * 0.3, W * 0.72, W * 0.6, W * 1.05], fill=(146, 160, 82, 255))
md.ellipse([W * 0.45, W * 0.70, W * 1.3, W * 1.05], fill=(158, 170, 88, 255))
meadow = meadow.filter(ImageFilter.GaussianBlur(30))
bg = Image.alpha_composite(bg.convert("RGBA"), meadow).convert("RGB")
img = bg

# foreground grass wash at the very bottom
fg = Image.new("RGBA", (W, W), (0, 0, 0, 0))
fd = ImageDraw.Draw(fg)
fd.ellipse([-W * 0.25, W * 0.86, W * 1.25, W * 1.12], fill=(120, 138, 66, 255))
fg = fg.filter(ImageFilter.GaussianBlur(24))
img = Image.alpha_composite(img.convert("RGBA"), fg).convert("RGB")

draw = ImageDraw.Draw(img, "RGBA")


def daisy(cx, cy, r, tilt=0.0, scale_y=1.0, alpha=255):
    """One white daisy with a golden centre, drawn on its own layer."""
    size = int(r * 4)
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    c = size // 2
    for k in range(9):
        a = 2 * math.pi * k / 9
        px = c + math.cos(a) * r * 0.95
        py = c + math.sin(a) * r * 0.95 * scale_y
        ld.ellipse([px - r * 0.42, py - r * 0.62 * scale_y,
                    px + r * 0.42, py + r * 0.62 * scale_y],
                   fill=(255, 255, 252, alpha))
    ld.ellipse([c - r * 0.34, c - r * 0.34 * scale_y,
                c + r * 0.34, c + r * 0.34 * scale_y],
               fill=(250, 196, 66, alpha))
    ld.ellipse([c - r * 0.20, c - r * 0.20 * scale_y,
                c + r * 0.20, c + r * 0.20 * scale_y],
               fill=(236, 168, 40, alpha))
    layer = layer.rotate(math.degrees(tilt), resample=Image.BICUBIC,
                         center=(c, c))
    img.paste(layer, (int(cx - size // 2), int(cy - size // 2)), layer)


# back daisies, peeking around the kitten (drawn before the kitten)
for (x, y, r, t) in [
        (0.10, 0.80, 62, 0.3), (0.20, 0.70, 48, -0.4), (0.84, 0.74, 56, 0.5),
        (0.92, 0.84, 66, -0.2), (0.30, 0.68, 40, 0.8), (0.72, 0.68, 42, -0.7),
        (0.07, 0.72, 44, 0.2), (0.94, 0.70, 40, 0.9)]:
    daisy(W * x, W * y, r, t, scale_y=0.9)

# soft contact shadow under the kitten
sh = Image.new("RGBA", (W, W), (0, 0, 0, 0))
shd = ImageDraw.Draw(sh)
shd.ellipse([W * 0.27, W * 0.86, W * 0.73, W * 0.97], fill=(90, 70, 40, 90))
sh = sh.filter(ImageFilter.GaussianBlur(28))
img = Image.alpha_composite(img.convert("RGBA"), sh).convert("RGB")
draw = ImageDraw.Draw(img, "RGBA")

# ---------------------------------------------------------------- kitten
# tail curling out to the right, behind the body
draw.ellipse([W * 0.60, W * 0.78, W * 0.86, W * 0.92], fill=GINGER)
draw.ellipse([W * 0.63, W * 0.80, W * 0.84, W * 0.90], fill=GINGER_L)
draw.ellipse([W * 0.79, W * 0.79, W * 0.85, W * 0.88], fill=CREAM)

# sitting body: big rounded torso, drawn on its own layer and lightly
# blurred so the ginger patches have soft, furry edges
body_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
bld = ImageDraw.Draw(body_layer)
bld.ellipse([W * 0.245, W * 0.52, W * 0.755, W * 0.94], fill=CREAM + (255,))
bld.pieslice([W * 0.245, W * 0.52, W * 0.755, W * 0.94], 150, 235,
             fill=GINGER + (255,))
bld.pieslice([W * 0.245, W * 0.52, W * 0.755, W * 0.94], 300, 345,
             fill=GINGER + (255,))
bld.ellipse([W * 0.40, W * 0.58, W * 0.60, W * 0.80],
            fill=(252, 240, 220, 255))
body_layer = body_layer.filter(ImageFilter.GaussianBlur(5))
img = Image.alpha_composite(img.convert("RGBA"), body_layer).convert("RGB")
draw = ImageDraw.Draw(img, "RGBA")

# haunches
draw.ellipse([W * 0.24, W * 0.72, W * 0.44, W * 0.93], fill=CREAM)
draw.ellipse([W * 0.56, W * 0.72, W * 0.76, W * 0.93], fill=CREAM)
# front paws, tucked together at the bottom centre
draw.ellipse([W * 0.40, W * 0.82, W * 0.495, W * 0.945], fill=CREAM)
draw.ellipse([W * 0.505, W * 0.82, W * 0.60, W * 0.945], fill=CREAM)
# toe lines
for tx in (0.435, 0.465):
    draw.arc([W * tx - 14, W * 0.86, W * tx + 14, W * 0.94], 300, 60,
             fill=(210, 180, 150, 255), width=4)
for tx in (0.535, 0.565):
    draw.arc([W * tx - 14, W * 0.86, W * tx + 14, W * 0.94], 300, 60,
             fill=(210, 180, 150, 255), width=4)

# ears, behind the head
draw.polygon([(W * 0.285, W * 0.30), (W * 0.345, W * 0.115),
              (W * 0.44, W * 0.235)], fill=GINGER)
draw.polygon([(W * 0.715, W * 0.30), (W * 0.655, W * 0.115),
              (W * 0.56, W * 0.235)], fill=GINGER)
draw.polygon([(W * 0.315, W * 0.265), (W * 0.35, W * 0.155),
              (W * 0.415, W * 0.235)], fill=PINK)
draw.polygon([(W * 0.685, W * 0.265), (W * 0.65, W * 0.155),
              (W * 0.585, W * 0.235)], fill=PINK)

# head: big round face
draw.ellipse([W * 0.27, W * 0.185, W * 0.73, W * 0.60], fill=CREAM)
# ginger cap between the ears and a forehead blaze
draw.pieslice([W * 0.27, W * 0.185, W * 0.73, W * 0.60], 205, 335,
              fill=GINGER)
draw.polygon([(W * 0.475, W * 0.185), (W * 0.525, W * 0.185),
              (W * 0.50, W * 0.30)], fill=CREAM)
# cheek fluff
draw.ellipse([W * 0.255, W * 0.42, W * 0.36, W * 0.56], fill=CREAM)
draw.ellipse([W * 0.64, W * 0.42, W * 0.745, W * 0.56], fill=CREAM)


def eye(cx, cy, r):
    """One huge amber eye, looking up: iris high, big highlights."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 252, 246))
    # amber iris, shifted up so the kitten gazes upward
    ix, iy = cx, cy - r * 0.14
    ir = r * 0.82
    draw.ellipse([ix - ir, iy - ir, ix + ir, iy + ir], fill=AMBER)
    draw.ellipse([ix - ir * 0.72, iy - ir * 0.72, ix + ir * 0.72,
                  iy + ir * 0.72], fill=AMBER_L)
    # radial flecks in the iris
    for k in range(14):
        a = 2 * math.pi * k / 14
        x1 = ix + math.cos(a) * ir * 0.30
        y1 = iy + math.sin(a) * ir * 0.30
        x2 = ix + math.cos(a) * ir * 0.72
        y2 = iy + math.sin(a) * ir * 0.72
        draw.line([x1, y1, x2, y2], fill=(176, 108, 20, 255), width=5)
    # pupil, tall oval
    pr = r * 0.42
    draw.ellipse([ix - pr * 0.62, iy - pr, ix + pr * 0.62, iy + pr],
                 fill=(26, 16, 10))
    # highlights: one big, one small
    draw.ellipse([ix - r * 0.52, iy - r * 0.62, ix - r * 0.02,
                  iy - r * 0.12], fill=(255, 255, 255))
    draw.ellipse([ix + r * 0.28, iy + r * 0.30, ix + r * 0.55,
                  iy + r * 0.57], fill=(255, 255, 255, 220))
    # soft upper lid line
    draw.arc([cx - r, cy - r, cx + r, cy + r], 200, 340,
             fill=(150, 100, 60, 255), width=7)


eye(W * 0.385, W * 0.385, W * 0.062)
eye(W * 0.615, W * 0.385, W * 0.062)

# blush
draw.ellipse([W * 0.30, W * 0.475, W * 0.375, W * 0.515],
             fill=(248, 170, 160, 110))
draw.ellipse([W * 0.625, W * 0.475, W * 0.70, W * 0.515],
             fill=(248, 170, 160, 110))

# pink nose: small rounded triangle
draw.polygon([(W * 0.478, W * 0.475), (W * 0.522, W * 0.475),
              (W * 0.50, W * 0.505)], fill=PINK_D)
draw.ellipse([W * 0.482, W * 0.472, W * 0.518, W * 0.495], fill=PINK)
# mouth: tiny "w" under the nose
draw.arc([W * 0.465, W * 0.50, W * 0.50, W * 0.535], 10, 170,
         fill=(140, 90, 80, 255), width=5)
draw.arc([W * 0.50, W * 0.50, W * 0.535, W * 0.535], 10, 170,
         fill=(140, 90, 80, 255), width=5)

# whiskers: short, pale, slightly angled
for (sx, sy, ex, ey) in [
        (0.315, 0.465, 0.20, 0.435), (0.315, 0.49, 0.195, 0.49),
        (0.315, 0.515, 0.205, 0.545), (0.685, 0.465, 0.80, 0.435),
        (0.685, 0.49, 0.805, 0.49), (0.685, 0.515, 0.795, 0.545)]:
    draw.line([W * sx, W * sy, W * ex, W * ey],
              fill=(255, 250, 240, 160), width=3)

# ---------------------------------------------------------------- butterfly
# tiny orange butterfly resting on the nose bridge: wings spread WIDE,
# wider than tall, so it reads as a butterfly at a glance
bx, by = W * 0.50, W * 0.462
# upper wings: broad, spread sideways
draw.ellipse([bx - 80, by - 54, bx - 6, by - 4], fill=(240, 130, 40))
draw.ellipse([bx + 6, by - 54, bx + 80, by - 4], fill=(240, 130, 40))
# lower wings, smaller and rounder
draw.ellipse([bx - 58, by - 2, bx - 6, by + 28], fill=(232, 110, 30))
draw.ellipse([bx + 6, by - 2, bx + 58, by + 28], fill=(232, 110, 30))
# wing spots
draw.ellipse([bx - 66, by - 44, bx - 42, by - 20], fill=(255, 196, 90))
draw.ellipse([bx + 42, by - 44, bx + 66, by - 20], fill=(255, 196, 90))
draw.ellipse([bx - 44, by + 4, bx - 26, by + 20], fill=(255, 205, 110))
draw.ellipse([bx + 26, by + 4, bx + 44, by + 20], fill=(255, 205, 110))
# dark outer wing edges
draw.arc([bx - 80, by - 54, bx - 6, by - 4], 90, 270,
         fill=(180, 80, 20, 255), width=5)
draw.arc([bx + 6, by - 54, bx + 80, by - 4], 270, 90,
         fill=(180, 80, 20, 255), width=5)
# body + antennae
draw.line([bx, by - 48, bx, by + 26], fill=(60, 30, 15, 255), width=7)
draw.arc([bx - 30, by - 86, bx + 3, by - 48], 300, 30,
         fill=(60, 30, 15, 255), width=4)
draw.arc([bx - 3, by - 86, bx + 30, by - 48], 150, 240,
         fill=(60, 30, 15, 255), width=4)

# ---------------------------------------------------------------- fur texture
# short soft strokes hugging the head edge, faint enough to read as fluff
# (not a ring): few, short, low alpha, tucked just inside the outline
for _ in range(320):
    a = random.uniform(0, 2 * math.pi)
    # head outline strokes
    cx, cy, r = W * 0.50, W * 0.3925, W * 0.23
    x = cx + math.cos(a) * r * random.uniform(0.90, 0.985)
    y = cy + math.sin(a) * r * random.uniform(0.90, 0.985)
    ln = random.uniform(6, 13)
    ang = a + math.pi / 2 + random.uniform(-0.5, 0.5)
    col = random.choice([CREAM_D, (252, 240, 220), GINGER_L, (240, 214, 180)])
    draw.line([x, y, x + math.cos(ang) * ln, y + math.sin(ang) * ln],
              fill=col + (85,), width=3)
for _ in range(260):
    a = random.uniform(0, 2 * math.pi)
    cx, cy = W * 0.50, W * 0.73
    rx, ry = W * 0.255, W * 0.21
    x = cx + math.cos(a) * rx * random.uniform(0.9, 0.99)
    y = cy + math.sin(a) * ry * random.uniform(0.9, 0.99)
    if y < W * 0.55:
        continue
    ln = random.uniform(6, 13)
    ang = a + math.pi / 2 + random.uniform(-0.5, 0.5)
    col = random.choice([CREAM_D, (252, 240, 220), GINGER_L])
    draw.line([x, y, x + math.cos(ang) * ln, y + math.sin(ang) * ln],
              fill=col + (80,), width=3)

# front daisies, overlapping the bottom edge, in front of the kitten
for (x, y, r, t) in [
        (0.08, 0.94, 78, 0.4), (0.22, 0.97, 66, -0.5), (0.86, 0.95, 80, -0.3),
        (0.97, 0.90, 58, 0.6), (0.68, 0.985, 60, 0.2), (0.36, 0.99, 54, -0.8)]:
    daisy(W * x, W * y, r, t, scale_y=0.9)

# warm light wash + gentle vignette
wash = Image.new("RGBA", (W, W), (0, 0, 0, 0))
wd = ImageDraw.Draw(wash)
wd.ellipse([W * 0.55, -W * 0.25, W * 1.25, W * 0.45],
           fill=(255, 220, 140, 40))
img = Image.alpha_composite(img.convert("RGBA"), wash).convert("RGB")

vig = Image.new("L", (W, W), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-W * 0.12, -W * 0.12, W * 1.12, W * 1.12], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(140))
dark = Image.new("RGB", (W, W), (120, 70, 30))
img = Image.composite(img, dark, vig.point(lambda p: 255 - int((255 - p) * 0.28)))

img = img.resize((S, S), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
