# cover-short-35.png: Phobos crossing the Sun, filmed by Perseverance (NASA/JPL-Caltech/ASU/MSSS/SSI, 2 Apr 2022) + title text
# usage: python3 cover.py clips/cover_src.png cover-short-35.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"
W, H = 2160, 3840
src = Image.open(sys.argv[1]).convert("RGB"); sw, sh = src.size
w = sh * 9 / 16; x0 = sw * 0.50 - w / 2
im = src.resize((W, H), Image.LANCZOS, box=(x0, 0, x0 + w, sh))
im = ImageEnhance.Contrast(im).enhance(1.05).convert("RGBA")
lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def text(y, s, size, fill, font="Inter-Black.otf"):
    f = ImageFont.truetype(F + font, size); tw = d.textlength(s, font=f)
    shd = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).text(((W - tw) / 2, y + 12), s, font=f, fill=(0, 0, 0, 230))
    lay.alpha_composite(shd.filter(ImageFilter.GaussianBlur(16)))
    d.text(((W - tw) / 2, y), s, font=f, fill=fill, stroke_width=8, stroke_fill=(16, 16, 16, 255))
text(260, "AN ECLIPSE", 250, (255, 255, 255, 255))
text(550, "ON MARS", 250, (255, 215, 0, 255))
text(3250, "REAL. NOT AI.", 150, (255, 255, 255, 255))
text(3560, "REAL FOOTAGE · NASA PERSEVERANCE · 2022", 62, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
