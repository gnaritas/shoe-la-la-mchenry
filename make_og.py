#!/usr/bin/env python3
"""OG image for Shoe La La — 1200x630, cream/wine/gold identity. PIL only."""
import os
from PIL import Image, ImageDraw, ImageFont

PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
W, H = 1200, 630
PAPER = (250, 246, 237)
INK = (42, 33, 26)
WINE = (124, 45, 58)
WINE2 = (94, 33, 41)
GOLD = (194, 154, 75)
CREAM = (246, 237, 220)

def font(path_list, size):
    for p in path_list:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

F = "/System/Library/Fonts"
L = "/Library/Fonts"
f_brand = font([f"{L}/Georgia.ttf", f"{L}/Georgia Bold.ttf", f"{F}/Helvetica.ttc", f"{F}/Arial.ttf"], 84)
f_sub = font([f"{F}/Helvetica.ttc", f"{F}/Arial.ttf"], 34)
f_small = font([f"{F}/Helvetica.ttc", f"{F}/Arial.ttf"], 27)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# wine panel, left
d.rounded_rectangle([0, 0, 470, H], radius=0, fill=WINE)
d.rectangle([0, 0, 470, H], outline=None)
# gold hairline seam
d.rectangle([466, 0, 470, H], fill=GOLD)

# brand on panel (wrapped)
d.text((56, 150), "Shoe", font=f_brand, fill=CREAM)
d.text((56, 244), "La La", font=f_brand, fill=CREAM)
d.ellipse([56, 372, 76, 392], fill=GOLD)
d.text((92, 366), "McHenry, Maryland", font=f_small, fill=CREAM)

# right side copy
d.text((540, 150), "Men's & women's shoes", font=f_sub, fill=INK)
d.text((540, 198), "Kazakh accessories collection", font=f_sub, fill=INK)
d.text((540, 246), "statement jackets", font=f_sub, fill=INK)
d.rectangle([540, 320, 620, 326], fill=GOLD)
d.text((540, 360), "23789 Garrett Highway (rear)", font=f_small, fill=(90, 76, 63))
d.text((540, 400), "Mon–Sat 10–6", font=f_small, fill=(90, 76, 63))
d.text((540, 470), "shoelaladeepcreek.com", font=f_small, fill=WINE)

out = os.path.join(PUB, "og.png")
img.save(out, "PNG", optimize=True)
print("og.png", os.path.getsize(out), "bytes")
