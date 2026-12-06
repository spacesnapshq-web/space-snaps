# cover-short-26.png: real HiRISE photo of Perseverance under its parachute (PIA24270, first frame of the Short) + title text
# usage: python3 cover.py base.png cover-short-26.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/opentype/inter/"
im = Image.open(sys.argv[1]).convert("RGBA")
lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def text(y, s, size, fill, font="Inter-Black.otf"):
    f = ImageFont.truetype(F + font, size); w = d.textlength(s, font=f)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(((im.width - w) / 2, y + 10), s, font=f, fill=(0, 0, 0, 200))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d.text(((im.width - w) / 2, y), s, font=f, fill=fill, stroke_width=6, stroke_fill=(16, 16, 16, 255))
text(2100, "A REAL PHOTO", 190, (255, 215, 0, 255))
text(2340, "OF A ROVER", 220, (255, 255, 255, 255))
text(2610, "FALLING TO MARS", 190, (255, 255, 255, 255))
text(3200, "NASA MARS RECONNAISSANCE ORBITER · HiRISE", 66, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
