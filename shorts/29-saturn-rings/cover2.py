# cover-short-29-v2.png: real Hubble photo of Saturn (ESA/Hubble heic1917a, 20 June 2019, OPAL) big and tilted + title text
# usage: python3 cover2.py clips/heic1917a.jpg cover-short-29-v2.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"
W, H = 2160, 3840
src = Image.open(sys.argv[1]).convert("RGB")
src = ImageEnhance.Contrast(ImageEnhance.Color(src).enhance(1.15)).enhance(1.06)
s = 2900 / (0.62 * src.width)                     # rings ~2900 px wide: tips run off the frame
sat = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS).rotate(-14, resample=Image.BICUBIC, expand=True)
im = Image.new("RGB", (W, H), (0, 0, 0))
im.paste(sat, ((W - sat.width) // 2, 1700 - sat.height // 2))
im = im.convert("RGBA")
lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def text(y, s, size, fill, font="Inter-Black.otf"):
    f = ImageFont.truetype(F + font, size); w = d.textlength(s, font=f)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(((W - w) / 2, y + 12), s, font=f, fill=(0, 0, 0, 220))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=7, stroke_fill=(16, 16, 16, 255))
text(420, "SATURN'S RINGS ARE", 165, (255, 255, 255, 255))
text(2650, "DISAPPEARING", 255, (255, 215, 0, 255))
text(2960, "RIGHT NOW", 200, (255, 255, 255, 255))
text(3420, "REAL PHOTO · NASA/ESA HUBBLE", 66, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
