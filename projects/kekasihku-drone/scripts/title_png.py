#!/usr/bin/env python3
"""Jana PNG tajuk gaya bikers: fill gradien api (kuning->oren->merah), outline hitam tebal, bayang.
Guna: python3 scripts/title_png.py <font.ttf> "<teks>" <saiz_px> <out.png> [sub_font sub_teks sub_saiz]"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def render(font, text, size, stroke=None, grad=((255,226,80),(255,128,0),(214,20,20)), shadow=True, track=0):
    f = ImageFont.truetype(font, size); stroke = stroke or max(4, size//12)
    # track = jarak tambahan antara huruf (px) supaya huruf tak bercantum
    xs = [f.getlength(text[:i]) + i * track for i in range(len(text))]
    l, t, r, b = f.getbbox(text, stroke_width=stroke); r += track * (len(text) - 1); w, h = int(r - l + 40), b - t + 40
    mask = Image.new("L", (w, h)); smask = Image.new("L", (w, h)); dm, ds = ImageDraw.Draw(mask), ImageDraw.Draw(smask)
    for x, ch in zip(xs, text):
        dm.text((20 - l + x, 20 - t), ch, font=f, fill=255)
        ds.text((20 - l + x, 20 - t), ch, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
    g = Image.new("RGB", (1, h)); top, mid, bot = grad
    for y in range(h):
        k = y / (h - 1)
        c = [int(top[i] + (mid[i]-top[i]) * k / 0.5) if k < 0.5 else int(mid[i] + (bot[i]-mid[i]) * (k-0.5) / 0.5) for i in range(3)]
        g.putpixel((0, y), tuple(c))
    g = g.resize((w, h))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sh.putalpha(smask.filter(ImageFilter.GaussianBlur(size // 10)).point(lambda v: int(v * 0.8)))
        out.alpha_composite(sh, (size // 25, size // 18))
    blk = Image.new("RGBA", (w, h), (10, 8, 6, 255)); blk.putalpha(smask); out.alpha_composite(blk)
    fill = g.convert("RGBA"); fill.putalpha(mask); out.alpha_composite(fill)
    return out
if __name__ == "__main__":
    a = sys.argv; img = render(a[1], a[2], int(a[3]))
    if len(a) > 5:
        sub = render(a[5], a[6], int(a[7]), grad=((255,255,255),(255,236,200),(255,200,120)))
        W = max(img.width, sub.width); c = Image.new("RGBA", (W, img.height + sub.height - int(a[7]) // 6), (0, 0, 0, 0))
        c.alpha_composite(img, ((W - img.width) // 2, 0)); c.alpha_composite(sub, ((W - sub.width) // 2, img.height - int(a[7]) // 6)); img = c
    img.save(a[4]); print(img.size)
