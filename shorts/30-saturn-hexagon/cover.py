# cover-short-30.png: real Cassini photo of the hexagon (PIA17652, false colour) big + title text
# usage: python3 cover.py clips/PIA17652.jpg cover-short-30.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"
W, H = 2160, 3840
src = Image.open(sys.argv[1]).convert("RGB")
src = ImageEnhance.Contrast(ImageEnhance.Color(src).enhance(1.12)).enhance(1.05)
sz = 2500
hexa = src.resize((sz, sz), Image.LANCZOS)
im = Image.new("RGB", (W, H), (0, 0, 0)); im.paste(hexa, ((W - sz) // 2, 1750 - sz // 2))
im = im.convert("RGBA")
lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def text(y, s, size, fill, font="Inter-Black.otf"):
    f = ImageFont.truetype(F + font, size); w = d.textlength(s, font=f)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(((W - w) / 2, y + 12), s, font=f, fill=(0, 0, 0, 230))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=8, stroke_fill=(16, 16, 16, 255))
text(250, "THERE'S A GIANT", 190, (255, 255, 255, 255))
text(2950, "HEXAGON", 330, (255, 215, 0, 255))
text(3320, "ON SATURN", 200, (255, 255, 255, 255))
text(3640, "REAL PHOTO · NASA CASSINI · FALSE COLOR", 62, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
