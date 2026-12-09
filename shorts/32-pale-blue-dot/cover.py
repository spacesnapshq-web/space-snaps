# cover-short-32.png: the real Pale Blue Dot (NASA/JPL PIA23645, 2020 remaster), zoomed on the Earth pixel + title text
# usage: python3 cover.py clips/PIA23645.jpg cover-short-32.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"
W, H = 2160, 3840; DX, DY, Z = 0.5946, 0.5196, 3.2
src = Image.open(sys.argv[1]).convert("RGB"); sw, sh = src.size
h = sh / Z; w = h * 9 / 16; x0 = DX * sw - w / 2; y0 = DY * sh - h * 0.42      # dot a little above the middle
im = src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
im = ImageEnhance.Contrast(im).enhance(1.12).convert("RGBA")
lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def text(y, s, size, fill, font="Inter-Black.otf"):
    f = ImageFont.truetype(F + font, size); tw = d.textlength(s, font=f)
    shd = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).text(((W - tw) / 2, y + 12), s, font=f, fill=(0, 0, 0, 230))
    lay.alpha_composite(shd.filter(ImageFilter.GaussianBlur(16)))
    d.text(((W - tw) / 2, y), s, font=f, fill=fill, stroke_width=8, stroke_fill=(16, 16, 16, 255))
text(420, "THIS TINY DOT", 230, (255, 255, 255, 255))
text(2750, "IS EARTH", 320, (255, 215, 0, 255))
text(3150, "PHOTOGRAPHED FROM 4 BILLION MILES", 92, (255, 255, 255, 255), "Inter-ExtraBold.otf")
text(3560, "REAL PHOTO · NASA/JPL VOYAGER 1 · 1990", 62, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
