#!/usr/bin/env python3
"""Draw v2 kitten: small grey tabby peeking out of a plain cardboard box.
Fresh PIL illustration, 1024x1024. No photo, no copied asset."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

random.seed(20261203)
W = H = 1024
img = Image.new("RGB", (W, H), (247, 232, 208))
d = ImageDraw.Draw(img, "RGBA")

# --- warm background: soft vertical gradient + morning light upper-left ---
for y in range(H):
    t = y / H
    r = int(250 - 18 * t); g = int(238 - 28 * t); b = int(214 - 30 * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# light glow upper left
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-260, -260, 620, 620], fill=(255, 246, 220, 110))
img = Image.alpha_composite(img.convert("RGBA"), glow)
d = ImageDraw.Draw(img, "RGBA")
# faint floor shadow band at bottom
d.ellipse([60, 930, 964, 1010], fill=(190, 150, 105, 60))

# --- cardboard box: front panel, side folds, rim across lower third ---
# box body (behind kitten head, drawn first so head overlaps it)
box_top = 640
d.rounded_rectangle([88, box_top, 936, 1024], radius=18, fill=(198, 154, 102))
d.rounded_rectangle([88, box_top, 936, 1024], radius=18, outline=(150, 108, 66), width=4)
# corrugated vertical hints
for x in range(120, 920, 26):
    d.line([(x, box_top + 90), (x, 1020)], fill=(172, 130, 82, 70), width=2)
# top rim / inner shadow of box opening
d.rounded_rectangle([88, box_top, 936, box_top + 46], radius=14, fill=(168, 124, 76))
d.ellipse([210, box_top - 18, 814, box_top + 26], fill=(120, 84, 50, 55))
# side flaps folded down outside
d.polygon([(88, box_top + 10), (150, box_top + 10), (150, 760), (88, 760)], fill=(182, 138, 90))
d.polygon([(936, box_top + 10), (874, box_top + 10), (874, 760), (936, 760)], fill=(182, 138, 90))
# tape strip centre (plain, subtle)
d.rectangle([486, box_top + 46, 538, 1024], fill=(210, 172, 122, 160))

CX = 512
# --- kitten head: grey tabby, centred upper-center ---
# ears (behind head)
def ear(cx, cy, mirror):
    pts = [(cx - 95 * mirror, cy + 60), (cx - 30 * mirror, cy - 95),
           (cx + 55 * mirror, cy - 55), (cx + 70 * mirror, cy + 70)]
    d.polygon(pts, fill=(138, 138, 148))
    inner = [(cx - 62 * mirror, cy + 38), (cx - 28 * mirror, cy - 58),
             (cx + 32 * mirror, cy - 32), (cx + 42 * mirror, cy + 48)]
    d.polygon(inner, fill=(232, 168, 178))
ear(330, 330, 1)
ear(694, 330, -1)
# ear tufts: short strokes along the top edge of each ear, inside the ear
for ex, ey, s in [(300, 252, 1), (724, 252, -1)]:
    for i in range(4):
        d.line([(ex + i * 8 * s, ey + 6), (ex + i * 8 * s, ey - 14)], fill=(120, 120, 130), width=3)

# head shape: wide round face
d.ellipse([262, 250, 762, 660], fill=(168, 168, 178))
d.ellipse([262, 250, 762, 660], outline=(128, 128, 140), width=3)
# cheek fluff
for sx, sy, r in [(282, 520, 42), (742, 520, 42), (300, 580, 34), (724, 580, 34)]:
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(178, 178, 188))
# forehead tabby stripes (soft dark grey)
for i, (x0, y0, x1, y1) in enumerate([
        (452, 268, 448, 330), (492, 262, 492, 326), (532, 262, 534, 326),
        (572, 268, 578, 330), (400, 300, 430, 352), (620, 300, 592, 352)]):
    d.line([(x0, y0), (x1, y1)], fill=(96, 96, 108), width=13)
    d.line([(x0, y0), (x1, y1)], fill=(112, 112, 124), width=6)
# side stripes on cheeks
for (x0, y0, x1, y1) in [(292, 420, 340, 440), (288, 470, 338, 482),
                         (732, 420, 684, 440), (736, 470, 686, 482)]:
    d.line([(x0, y0), (x1, y1)], fill=(120, 120, 132), width=9)

# --- big round amber eyes, looking straight at viewer ---
def eye(cx, cy):
    # white / amber iris
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(255, 255, 255))
    d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=(232, 158, 52))
    d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=(214, 138, 32))
    # pupil
    d.ellipse([cx - 20, cy - 34, cx + 20, cy + 34], fill=(28, 18, 10))
    # highlights
    d.ellipse([cx - 34, cy - 40, cx - 6, cy - 12], fill=(255, 255, 255))
    d.ellipse([cx + 16, cy + 18, cx + 32, cy + 34], fill=(255, 240, 200))
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], outline=(60, 50, 44), width=4)
eye(408, 452)
eye(616, 452)
# tiny eyelid lines above eyes
d.arc([346, 380, 470, 452], 200, 340, fill=(110, 110, 122), width=4)
d.arc([554, 380, 678, 452], 200, 340, fill=(110, 110, 122), width=4)

# --- pink nose, mouth, whiskers ---
# nose: small rounded triangle
d.polygon([(512, 548), (478, 528), (546, 528)], fill=(228, 130, 150))
d.rounded_rectangle([476, 524, 548, 556], radius=12, fill=(228, 130, 150))
d.ellipse([492, 524, 532, 548], fill=(238, 150, 168))
# philtrum + mouth
d.line([(512, 556), (512, 578)], fill=(120, 90, 90), width=4)
d.arc([462, 566, 512, 606], 0, 180, fill=(120, 90, 90), width=4)
d.arc([512, 566, 562, 606], 0, 180, fill=(120, 90, 90), width=4)
# blush
d.ellipse([330, 540, 396, 572], fill=(240, 170, 170, 90))
d.ellipse([628, 540, 694, 572], fill=(240, 170, 170, 90))
# whiskers
for (x0, y0, x1, y1) in [(330, 520, 180, 486), (332, 548, 186, 540), (334, 574, 196, 596),
                         (694, 520, 844, 486), (692, 548, 838, 540), (690, 574, 828, 596)]:
    d.line([(x0, y0), (x1, y1)], fill=(250, 245, 235), width=4)

# --- fur texture hints: layered soft strokes on head ---
for _ in range(260):
    x = random.randint(280, 744); y = random.randint(270, 620)
    # keep strokes off the eyes
    if (x - 408) ** 2 + (y - 452) ** 2 < 70 ** 2: continue
    if (x - 616) ** 2 + (y - 452) ** 2 < 70 ** 2: continue
    ln = random.randint(6, 16); ang = random.uniform(-0.6, 0.6)
    col = random.choice([(150, 150, 160, 70), (185, 185, 195, 70), (130, 130, 142, 60)])
    d.line([(x, y), (x + ln * math.cos(ang), y + ln * math.sin(ang))], fill=col, width=2)

# --- one little paw hooked over the front rim ---
# paw sits on rim centre-right, overlapping box top
px, py = 640, 640
d.ellipse([px - 78, py - 42, px + 78, py + 78], fill=(168, 168, 178))
d.ellipse([px - 78, py - 42, px + 78, py + 78], outline=(128, 128, 140), width=3)
# toe beans / toe lines
for tx in [-44, 0, 44]:
    d.arc([px + tx - 22, py + 6, px + tx + 22, py + 52], 0, 180, fill=(120, 120, 132), width=4)
# paw fur strokes
for _ in range(40):
    x = random.randint(px - 66, px + 66); y = random.randint(py - 30, py + 60)
    d.line([(x, y), (x + 8, y + 3)], fill=(185, 185, 195, 80), width=2)
# no separate shadow under the paw: the paw outline alone grounds it on the rim

# --- gentle overall softening + warm vignette ---
img = img.convert("RGB")
soft = img.filter(ImageFilter.GaussianBlur(0.6))
img = Image.blend(img, soft, 0.35)
# vignette
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-180, -180, W + 180, H + 180], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(120))
warm = Image.new("RGB", (W, H), (232, 196, 150))
img = Image.composite(img, Image.blend(img, warm, 0.12), vig)

img.save("assets/kitten-v2.jpg", "JPEG", quality=88, optimize=True)
print("saved assets/kitten-v2.jpg", img.size)
