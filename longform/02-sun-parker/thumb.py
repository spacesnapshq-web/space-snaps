# Thumbnails for long video 2 (1280x720). A: real WISPR frame (wispr.mp4 at 122 s). B: real Solar Orbiter Sun
# (so-camp21.mp4 at 8 s) with the real Apollo 17 Earth at TRUE scale (Earth = 1/109 of the Sun's diameter).
# usage: python3 thumb.py a_src.png b_src.png clips/earth.jpg thumb-a.png thumb-b.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"; W, H = 1280, 720
def cover(im, cx=.5, cy=.5, scale=1.0):
    r = max(W / im.width, H / im.height) * scale; im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = int(min(max(im.width * cx - W / 2, 0), im.width - W)); y = int(min(max(im.height * cy - H / 2, 0), im.height - H))
    return im.crop((x, y, x + W, y + H))
def text(im, xy, s, size, fill, anchor="la", font="Inter-Black.otf"):
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); f = ImageFont.truetype(F + font, size)
    sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).text((xy[0], xy[1] + 6), s, font=f, fill=(0, 0, 0, 210), anchor=anchor)
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=5, stroke_fill=(14, 14, 14, 255)); im.alpha_composite(lay)
Y = (255, 215, 0, 255); WH = (255, 255, 255, 255)
# A: WISPR eruption, warm-tinted? No: keep it grey as NASA released it, only contrast up.
a = cover(Image.open(sys.argv[1]).convert("RGB"), .42, .55, 1.15)
a = ImageEnhance.Contrast(a).enhance(1.25).convert("RGBA")
text(a, (W - 50, 70), "CLOSEST", 150, Y, "ra"); text(a, (W - 50, 225), "EVER", 150, WH, "ra")
text(a, (W - 52, H - 40), "REAL NASA IMAGES", 40, WH, "rs", "Inter-ExtraBold.otf")
a.convert("RGB").save(sys.argv[4])
# B: whole Sun large on the left, Earth at true scale
src = Image.open(sys.argv[2]).convert("RGB")
src = src.crop((0, 0, src.width, int(src.height * 0.86)))   # drop the date stamp at the bottom
g = src.convert("L").point(lambda v: 255 if v > 60 else 0); bb = g.getbbox()
pad = int((bb[3] - bb[1]) * 0.12); disc = src.crop((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad))
r = 700 / disc.height; disc = ImageEnhance.Contrast(disc.resize((round(disc.width * r), 700), Image.LANCZOS)).enhance(1.1)
sun_d = (bb[3] - bb[1]) * r
b = Image.new("RGBA", (W, H), (0, 0, 0, 255)); b.paste(disc, (-150, (H - 700) // 2))
e_d = max(3, round(sun_d / 109)); earth = Image.open(sys.argv[3]).convert("RGBA").resize((e_d, e_d), Image.LANCZOS)
ex, ey = W - 230, H // 2 + 120; b.alpha_composite(earth, (ex - e_d // 2, ey - e_d // 2))
d = ImageDraw.Draw(b); d.line((ex - 8, ey + 10, ex - 50, ey + 60), fill=WH, width=3)
text(b, (ex - 40, ey + 64), "EARTH, TO SCALE", 34, WH, "ra", "Inter-ExtraBold.otf")
text(b, (W - 45, 60), "WE", 140, WH, "ra"); text(b, (W - 45, 200), "TOUCHED IT", 110, Y, "ra")
b.convert("RGB").save(sys.argv[5]); print("sun", sun_d, "earth", e_d)
