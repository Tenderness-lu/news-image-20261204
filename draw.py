#!/usr/bin/env python3
"""Draw the Friday 4 December 2026 front page (1024x1024) with PIL only."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(f"{FD}/{name}", size)
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

INK = (23, 32, 42); PAPER = (247, 242, 231); NAVY = (18, 42, 74)
RED = (190, 44, 38); TEAL = (0, 112, 112); AMBER = (217, 144, 20)
GREEN = (27, 128, 72); GREY = (92, 102, 112); WHITE = (255, 255, 255)
SKY = (196, 222, 235); SAND = (238, 220, 182)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la", spacing=4):
    d.multiline_text((x, y), s, font=font, fill=fill, anchor=anchor, spacing=spacing)

def panel(x, y, w, h, fill=WHITE, outline=(205, 198, 182)):
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=fill, outline=outline, width=2)

def kicker(x, y, s, color):
    d.rectangle([x, y + 2, x + 10, y + 24], fill=color)
    text(x + 18, y, s, F(SANS_B, 20), color)

# ---------- masthead ----------
d.rectangle([0, 0, W, 122], fill=NAVY)
d.rectangle([0, 122, W, 130], fill=RED)
text(W // 2, 14, "FRIDAY  •  4 DECEMBER 2026", F(SERIF_B, 54), WHITE, "ma")
text(W // 2, 80, "WORLD NEWS IN ONE PAGE", F(SANS_B, 27), (255, 209, 102), "ma")

# ---------- lead: Sarov ----------
x, y, w, h = 24, 146, 612, 442
panel(x, y, w, h)
kicker(x + 22, y + 16, "RUSSIA  •  LEAD STORY", RED)
text(x + 22, y + 48, "BLAST AT RUSSIA'S\nNUCLEAR CENTRE\nKILLS FIVE", F(SERIF_B, 47), INK, spacing=2)
text(x + 22, y + 212, "Sarov, reported Friday — officials:\nno radiation leak", F(SANS_B, 24), GREY, spacing=3)
# illustration strip
ix, iy, iw, ih = x + 22, y + 282, w - 44, 138
d.rounded_rectangle([ix, iy, ix + iw, iy + ih], 10, fill=(52, 64, 84))
# ground + factory buildings
d.rectangle([ix, iy + ih - 26, ix + iw, iy + ih], fill=(34, 44, 60))
for bx, bw, bh, col in [(30, 120, 74, (140, 152, 168)), (160, 90, 96, (112, 126, 144)),
                         (380, 130, 66, (140, 152, 168))]:
    d.rectangle([ix + bx, iy + ih - 26 - bh, ix + bx + bw, iy + ih - 26], fill=col)
    for wy in range(iy + ih - 26 - bh + 12, iy + ih - 38, 22):
        for wx in range(ix + bx + 12, ix + bx + bw - 14, 26):
            d.rectangle([wx, wy, wx + 12, wy + 12], fill=(255, 220, 130))
# dome (reactor hall silhouette) left
d.pieslice([ix + 18, iy + 34, ix + 150, iy + 150], 180, 360, fill=(170, 182, 198))
d.rectangle([ix + 18, iy + 92, ix + 150, iy + ih - 26], fill=(170, 182, 198))
# chimney + smoke
d.rectangle([ix + 262, iy + 30, ix + 284, iy + ih - 26], fill=(96, 108, 124))
for cx, cy, r in [(300, 34, 16), (330, 24, 21), (366, 18, 15)]:
    d.ellipse([ix + cx - r, iy + cy - r, ix + cx + r, iy + cy + r], fill=(205, 212, 220))
# explosion starburst centre-right
cx, cy = ix + 330, iy + 82
pts = []
for i in range(24):
    ang = i * math.pi / 12
    r = 52 if i % 2 == 0 else 24
    pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.82))
d.polygon(pts, fill=(214, 69, 32))
pts2 = [(cx + (px - cx) * 0.62, cy + (py - cy) * 0.62) for px, py in pts]
d.polygon(pts2, fill=(245, 166, 35))
d.ellipse([cx - 20, cy - 17, cx + 20, cy + 17], fill=(255, 224, 130))
# NO LEAK badge
bx, by = ix + iw - 128, iy + 14
d.rounded_rectangle([bx, by, bx + 112, by + 40], 20, fill=GREEN)
text(bx + 56, by + 7, "NO LEAK", F(SANS_B, 22), WHITE, "ma")

# ---------- right column ----------
# Kim
x, y, w, h = 652, 146, 348, 214
panel(x, y, w, h)
kicker(x + 20, y + 14, "NORTH KOREA • CHINA", TEAL)
text(x + 20, y + 44, "KIM COMES HOME\nFROM CHINA", F(SERIF_B, 29), INK, spacing=2)
text(x + 20, y + 122, "First state visit\nends at dawn", F(SANS, 21), GREY, spacing=2)
# train icon bottom-right
tx, ty = x + 222, y + 132
d.rounded_rectangle([tx, ty, tx + 108, ty + 42], 10, fill=TEAL)
d.rectangle([tx + 80, ty - 12, tx + 108, ty + 10], fill=(0, 84, 84))
for i in range(3):
    d.rectangle([tx + 10 + i * 27, ty + 9, tx + 27 + i * 27, ty + 26], fill=(255, 240, 190))
for wx in (tx + 22, tx + 56, tx + 90):
    d.ellipse([wx - 10, ty + 40, wx + 10, ty + 60], fill=INK)
d.line([tx - 8, ty + 62, tx + 118, ty + 62], fill=GREY, width=4)

# RBI
x, y, w, h = 652, 374, 348, 214
panel(x, y, w, h)
kicker(x + 20, y + 14, "INDIA  •  ECONOMY", AMBER)
text(x + 20, y + 44, "INDIA RAISES\nRATES TO 6.00%", F(SERIF_B, 33), INK, spacing=2)
text(x + 20, y + 126, "RBI +50 bps vs\ninflation over 6%", F(SANS, 21), GREY, spacing=2)
# rising chart icon
cx0, cy0 = x + 226, y + 190
d.line([cx0, cy0, cx0, cy0 - 66], fill=GREY, width=3)
d.line([cx0, cy0, cx0 + 112, cy0], fill=GREY, width=3)
pts = [(cx0 + 8, cy0 - 10), (cx0 + 42, cy0 - 26), (cx0 + 70, cy0 - 18), (cx0 + 104, cy0 - 58)]
d.line(pts, fill=RED, width=7)
d.polygon([(cx0 + 104, cy0 - 70), (cx0 + 88, cy0 - 52), (cx0 + 112, cy0 - 44)], fill=RED)
for px, py in pts:
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=AMBER, outline=WHITE, width=2)

# ---------- bottom row ----------
# Lebanon
x, y, w, h = 24, 604, 488, 252
panel(x, y, w, h)
kicker(x + 20, y + 14, "LEBANON  •  CONFLICT", RED)
text(x + 20, y + 44, "HEZBOLLAH'S\n'FRIDAY OF RAGE'", F(SERIF_B, 36), INK, spacing=2)
text(x + 20, y + 140, "Nationwide protests;\n3 soldiers wounded", F(SANS, 22), GREY, spacing=2)
# placards + crowd icon right
for i, (px, col) in enumerate([(322, RED), (388, NAVY)]):
    top = y + 138 - i * 16
    d.rectangle([x + px + 22, top + 44, x + px + 28, y + 206], fill=(120, 90, 60))
    d.rounded_rectangle([x + px, top, x + px + 52, top + 44], 6, fill=col)
    d.rectangle([x + px + 9, top + 11, x + px + 43, top + 19], fill=WHITE)
    d.rectangle([x + px + 9, top + 25, x + px + 36, top + 33], fill=WHITE)
for i in range(5):
    hx = x + 314 + i * 32
    d.ellipse([hx, y + 198, hx + 24, y + 222], fill=(214, 170, 140))
    d.pieslice([hx - 4, y + 216, hx + 28, y + 250], 180, 360, fill=[NAVY, RED, TEAL][i % 3])

# Chess
x, y, w, h = 528, 604, 472, 252
panel(x, y, w, h)
kicker(x + 20, y + 14, "SPORT  •  GENEVA", NAVY)
text(x + 20, y + 44, "CHESS: GAME 9\nENDS LEVEL", F(SERIF_B, 36), INK, spacing=2)
text(x + 20, y + 140, "Game 9 draw: Sindarov\nleads Gukesh 5.5-3.5", F(SANS, 22), GREY, spacing=2)
# chessboard icon right
bx, by, cell = x + 330, y + 118, 14
for r in range(8):
    for c in range(8):
        col = (240, 217, 181) if (r + c) % 2 == 0 else (150, 105, 70)
        d.rectangle([bx + c * cell, by + r * cell, bx + (c + 1) * cell, by + (r + 1) * cell], fill=col)
d.rectangle([bx, by, bx + 8 * cell, by + 8 * cell], outline=INK, width=3)
# pawn + king glyphs as text (DejaVu has chess glyphs)
text(bx + 26, by + 10, "♞", F(SANS, 46), INK, "ma")
text(bx + 78, by + 48, "♟", F(SANS, 42), WHITE, "ma")

# ---------- ticker ----------
x, y, w, h = 24, 872, 976, 128
d.rounded_rectangle([x, y, x + w, y + h], 14, fill=INK)
text(x + 22, y + 12, "ALSO FRIDAY", F(SANS_B, 22), (255, 209, 102))
lines = [
    "PAPUA  toll put at 62 dead, 11,111 displaced",
    "GAZA  stabilisation force could enter in 30-60 days",
    "USA  payrolls fall 6,000; jobless rate 4.0%",
]
for i, s in enumerate(lines):
    ty = y + 44 + i * 27
    d.ellipse([x + 24, ty + 7, x + 36, ty + 19], fill=RED)
    text(x + 48, ty, s, F(SANS_B, 23), WHITE)

out = Path(__file__).with_name("entry.png")
img.save(out, optimize=True)
print(out, img.size, out.stat().st_size)
