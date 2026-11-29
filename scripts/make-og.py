# 共有用の画像 public/og.png(1200x630)を作る。python scripts/make-og.py
from PIL import Image, ImageDraw, ImageFont
import random

W, H = 1200, 630
BG, INK, SUB, BRAND = (247, 245, 241), (28, 25, 23), (87, 83, 78), (11, 90, 107)
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# 上の帯: スプールに巻いた糸のような、細い横線の重なり
random.seed(7)
band = 150
shades = [(11, 90, 107), (8, 67, 79), (36, 120, 135), (111, 207, 220), (216, 182, 92), (19, 63, 99)]
y = 0
while y < band:
    h = random.choice([1, 1, 2, 2, 3])
    c = random.choices(shades, weights=[5, 3, 3, 2, 1, 2])[0]
    d.rectangle([0, y, W, y + h - 1], fill=c)
    y += h

serif = ImageFont.truetype("C:/Windows/Fonts/NotoSerifJP-VF.ttf", 96)
try:
    serif.set_variation_by_name("Bold")
except Exception:
    pass
sans = ImageFont.truetype("C:/Windows/Fonts/NotoSansJP-VF.ttf", 38)
small = ImageFont.truetype("C:/Windows/Fonts/NotoSansJP-VF.ttf", 28)
for f in (sans, small):
    try:
        f.set_variation_by_name("Regular")
    except Exception:
        pass

d.text((88, 225), "巻き継ぐ", font=serif, fill=INK)
d.text((88, 380), "シマノ・ダイワの釣りリールを、種類と年式で横断する", font=sans, fill=SUB)
d.text((88, 448), "厳選リールの解説 / 旧モデルまでの全機種名簿 / 特集", font=small, fill=SUB)
d.rectangle([88, 520, 88 + 64, 524], fill=BRAND)
img.save("public/og.png", optimize=True)
print("public/og.png")
