# cover-short-33.png: the real far side of the Moon crossing in front of Earth (NASA DSCOVR EPIC, 5 July 2016) + title text
# usage: python3 cover.py clips/epic2016_frame.png cover-short-33.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"
W, H = 2160, 3840
src = Image.open(sys.argv[1]).convert("RGB")
im = Image.new("RGB", (W, H)); sq = src.resize((2400, 2400), Image.LANCZOS)
im.paste(sq, ((W - 2400) // 2, 1000))
im = ImageEnhance.Contrast(im).enhance(1.10).convert("RGBA")
lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def text(y, s, size, fill, font="Inter-Black.otf"):
    f = ImageFont.truetype(F + font, size); tw = d.textlength(s, font=f)
    shd = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).text(((W - tw) / 2, y + 12), s, font=f, fill=(0, 0, 0, 230))
    lay.alpha_composite(shd.filter(ImageFilter.GaussianBlur(16)))
    d.text(((W - tw) / 2, y), s, font=f, fill=fill, stroke_width=8, stroke_fill=(16, 16, 16, 255))
text(360, "THE SIDE OF THE MOON", 165, (255, 255, 255, 255))
text(600, "YOU NEVER SEE", 250, (255, 215, 0, 255))
text(3330, "FILMED FROM 1 MILLION MILES AWAY", 92, (255, 255, 255, 255), "Inter-ExtraBold.otf")
text(3600, "REAL FOOTAGE · NASA DSCOVR · 2016", 62, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
