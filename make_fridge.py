#!/usr/bin/env python3
"""Write ONE PNG: the inside of a fridge at 3 a.m.

The leftovers hold a meeting around a plate, the milk stands guard
with a flashlight beam, and the cake (one slice missing, fork hidden
behind it) pretends it was never touched. No text: the food tells it.
"""
from PIL import Image, ImageDraw
import math

W, H = 1200, 900
img = Image.new("RGB", (W, H), (16, 20, 38))          # dark kitchen
d = ImageDraw.Draw(img, "RGBA")
INK = (28, 30, 48)

# ---- fridge body, door swung open to the right ----
d.rounded_rectangle([150, 60, 880, 850], 36, fill=(214, 228, 238), outline=INK, width=10)
d.rounded_rectangle([185, 95, 845, 815], 24, fill=(240, 248, 252), outline=INK, width=6)
# cold glow
for r in range(420, 0, -60):
    d.ellipse([515 - r, 455 - r, 515 + r, 455 + r], fill=(190, 225, 255, 26))
# open door with shelves of jars
d.polygon([(880, 90), (1085, 160), (1085, 800), (880, 850)], fill=(196, 216, 232), outline=INK, width=8)
for i, y in enumerate((300, 500, 690)):
    d.line([(895, y), (1072, y - 18)], fill=INK, width=7)
    for j, c in enumerate([(235, 120, 110), (250, 205, 90), (140, 205, 150)]):
        x = 915 + j * 52
        d.rounded_rectangle([x, y - 78, x + 38, y - 8], 8, fill=c, outline=INK, width=4)
        d.rectangle([x + 4, y - 92, x + 34, y - 78], fill=(90, 100, 120), outline=INK, width=3)

# ---- clock on the wall: 3 a.m. ----
d.ellipse([40, 70, 150, 180], fill=(245, 245, 240), outline=INK, width=7)
d.line([(95, 125), (95, 88)], fill=INK, width=7)      # minute hand up
d.line([(95, 125), (128, 125)], fill=(220, 70, 60), width=8)  # hour hand at 3
d.ellipse([88, 118, 102, 132], fill=INK)

def eyes(cx, cy, gap=26, r=11, look=(0, 0)):
    for s in (-1, 1):
        ex = cx + s * gap
        d.ellipse([ex - r, cy - r, ex + r, cy + r], fill=(255, 255, 255), outline=INK, width=4)
        d.ellipse([ex + look[0] - 5, cy + look[1] - 5, ex + look[0] + 5, cy + look[1] + 5], fill=INK)

def mouth(cx, cy, w=34, smile=True):
    box = [cx - w // 2, cy - 12, cx + w // 2, cy + 16]
    d.arc(box, 15, 165, fill=INK, width=5) if smile else d.arc([box[0], cy - 4, box[2], cy + 24], 195, 345, fill=INK, width=5)

# ---- top shelf: sleeping eggs ----
d.line([(200, 300), (830, 300)], fill=(150, 175, 200), width=10)
for i in range(4):
    x = 285 + i * 95
    d.ellipse([x - 34, 222, x + 34, 300], fill=(252, 244, 224), outline=INK, width=5)
    d.arc([x - 20, 248, x - 2, 264], 0, 180, fill=INK, width=4)   # closed eye
    d.arc([x + 4, 248, x + 22, 264], 0, 180, fill=INK, width=4)
d.rounded_rectangle([660, 205, 800, 300], 14, fill=(150, 200, 235), outline=INK, width=5)  # butter dish
eyes(730, 245, look=(4, 3)); mouth(730, 272, 30)

# ---- the meeting: leftovers around a plate-table ----
d.line([(200, 640), (830, 640)], fill=(150, 175, 200), width=10)
d.ellipse([330, 545, 700, 665], fill=(255, 255, 255), outline=INK, width=7)   # plate = table
d.ellipse([385, 572, 645, 640], fill=(235, 242, 248), outline=(170, 190, 210), width=4)
# pizza slice chairing the meeting (center, on the plate): crust up, tip down
d.polygon([(450, 478), (580, 478), (515, 612)], fill=(250, 205, 105), outline=INK, width=6)
d.arc([444, 438, 586, 512], 180, 360, fill=(215, 140, 70), width=30)
d.arc([444, 438, 586, 512], 180, 360, fill=INK, width=4)
for x, y in ((488, 540), (542, 540), (515, 578)):
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(205, 70, 60), outline=INK, width=3)
eyes(515, 508, gap=22, look=(-4, 2)); mouth(515, 532, 30)
d.line([(472, 522), (424, 482)], fill=INK, width=9)   # raised arm: "order!"
d.ellipse([412, 467, 436, 491], fill=(250, 205, 105), outline=INK, width=4)
# takeout box (left), noodle strands escaping
d.polygon([(225, 505), (330, 505), (312, 640), (243, 640)], fill=(250, 250, 246), outline=INK, width=6)
d.rectangle([218, 478, 337, 508], fill=(225, 80, 70), outline=INK, width=5)
for i in range(3):
    d.arc([238 + i * 30, 440, 272 + i * 30, 500], 180, 360, fill=(245, 200, 110), width=7)
eyes(278, 555, look=(5, 0)); mouth(278, 585, 30)
# yogurt tub (right of table)
d.polygon([(700, 500), (800, 500), (786, 640), (714, 640)], fill=(245, 160, 190), outline=INK, width=6)
d.ellipse([694, 482, 806, 518], fill=(255, 235, 244), outline=INK, width=5)
eyes(750, 560, look=(-5, 0)); mouth(750, 590, 30)
# pickle jar taking notes (far left, small)
d.rounded_rectangle([205, 360, 285, 480], 16, fill=(120, 195, 130), outline=INK, width=5)
d.rectangle([212, 338, 278, 362], fill=(90, 100, 120), outline=INK, width=4)
eyes(245, 412, gap=20, look=(5, 2)); mouth(245, 440, 26)
d.line([(282, 450), (322, 478)], fill=INK, width=8)
d.polygon([(322, 478), (352, 452), (366, 478), (336, 500)], fill=(255, 255, 255), outline=INK, width=4)  # notepad

# ---- bottom shelf: the cake that was never touched ----
d.line([(200, 800), (830, 800)], fill=(150, 175, 200), width=10)
# fork hidden behind the cake, handle peeking out
d.line([(640, 800), (705, 665)], fill=(170, 180, 195), width=13)
for i in range(3):
    d.line([(700 + i * 9, 668), (712 + i * 9, 628)], fill=(170, 180, 195), width=6)
# cake with one slice gone
d.rounded_rectangle([360, 690, 660, 800], 18, fill=(250, 220, 170), outline=INK, width=6)
d.rectangle([360, 690, 660, 728], fill=(120, 72, 48), outline=INK, width=5)   # chocolate top
d.polygon([(560, 690), (660, 690), (660, 800), (600, 800)], fill=(240, 248, 252), outline=INK, width=5)  # missing slice
for x in (400, 460, 520):
    d.ellipse([x - 14, 668, x + 14, 696], fill=(220, 60, 70), outline=INK, width=4)  # cherries
eyes(455, 752, look=(6, -3), gap=24)
d.ellipse([440, 772, 472, 790], fill=INK)   # whistling, innocent
# crumbs leading away
for x, y, r in ((680, 795, 7), (725, 805, 6), (768, 792, 5)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(200, 150, 90))

# ---- milk on guard duty, flashlight beam sweeping the floor ----
d.polygon([(255, 655), (345, 655), (345, 800), (255, 800)], fill=(255, 255, 255), outline=INK, width=6)
d.polygon([(255, 655), (300, 612), (345, 655)], fill=(90, 150, 220), outline=INK, width=6)
d.rectangle([255, 700, 345, 748], fill=(90, 150, 220), outline=INK, width=4)
eyes(300, 682, gap=22, look=(6, 2))
d.line([(282, 716), (318, 716)], fill=INK, width=6)   # stern mouth
d.line([(345, 735), (392, 712)], fill=INK, width=9)   # arm holding torch
d.polygon([(392, 700), (420, 706), (416, 730), (390, 726)], fill=(250, 200, 70), outline=INK, width=4)
d.polygon([(418, 712), (700, 812), (560, 838), (414, 728)], fill=(255, 240, 160, 80))  # beam, low over the crumbs

img.save("fridge-3am.png")
print("wrote fridge-3am.png", img.size)
