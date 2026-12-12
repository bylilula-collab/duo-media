#!/usr/bin/env python3
"""Карточка автора Duo для последних слайдов карусели.
Живое число подписчиков, аватар, рукописная подпись.
usage: profile_card.py <avatar.jpg> <followers> <fonts_ofl_dir> <out.jpg>
"""
import sys, math, random
from PIL import Image, ImageDraw, ImageFont

av_path, followers, fdir, out = sys.argv[1], int(float(sys.argv[2])), sys.argv[3], sys.argv[4]
W, H = 900, 520
S = 2  # рисуем в 2x для гладкости
img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)


def font(name, size, wght):
    f = ImageFont.truetype(f"{fdir}/{name}", size * S)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


golos_b = font("golostext/GolosText[wght].ttf", 46, 700)
golos_r = font("golostext/GolosText[wght].ttf", 30, 400)
cav = font("caveat/Caveat[wght].ttf", 64, 600)
cav_s = font("caveat/Caveat[wght].ttf", 40, 500)

# аватар
av = Image.open(av_path).convert("RGB")
D = 260 * S
side = min(av.size)
av = av.crop(((av.width - side) // 2, (av.height - side) // 2,
              (av.width - side) // 2 + side, (av.height - side) // 2 + side)).resize((D, D), Image.LANCZOS)
mask = Image.new("L", (D, D), 0)
ImageDraw.Draw(mask).ellipse((0, 0, D, D), fill=255)
ax, ay = 50 * S, 70 * S
img.paste(av, (ax, ay), mask)

# рукописное кольцо вокруг аватара (чуть неровное)
rnd = random.Random(followers)
cx, cy, r = ax + D / 2, ay + D / 2, D / 2 + 14 * S
pts = []
for i in range(0, 380, 6):
    a = math.radians(i - 100)
    rr = r + rnd.uniform(-0.8, 0.8) * S + (i / 380) * 5 * S
    pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
d.line(pts, fill="#f2a516", width=5 * S, joint="curve")

# текст
tx = 360 * S
d.text((tx, 78 * S), "Duo", font=golos_b, fill="#111")
d.text((tx, 140 * S), "@duo.phuket", font=golos_r, fill="#777")
d.text((tx, 190 * S), "сам проверяю экскурсии", font=golos_r, fill="#333")
d.text((tx, 230 * S), "на Пхукете", font=golos_r, fill="#333")

num = f"{followers:,}".replace(",", " ")
line = f"нас уже {num}"
d.text((tx, 300 * S), line, font=cav, fill="#111")
# подчёркивание от руки
lw = d.textlength(line, font=cav)
y0 = 385 * S
upts = []
for i in range(0, 41):
    x = tx + lw * i / 40
    upts.append((x, y0 + math.sin(i / 3.0) * 3 * S + rnd.uniform(-1, 1) * S))
d.line(upts, fill="#f2a516", width=6 * S, joint="curve")
d.text((tx, 410 * S), "и каждый день больше)", font=cav_s, fill="#555")

img = img.resize((W, H), Image.LANCZOS)
img.save(out, quality=93)
print(out)
