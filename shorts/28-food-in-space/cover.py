# cover-short-28.png: real ISS footage (astronaut with floating fruit, NASA "What Do Astronauts Eat In Space?") + title text
# usage: python3 cover.py base.png cover-short-28.png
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
text(2100, "WHY THERE IS", 190, (255, 255, 255, 255))
text(2340, "NO BREAD", 260, (255, 215, 0, 255))
text(2650, "IN SPACE", 220, (255, 255, 255, 255))
text(3200, "REAL ISS FOOTAGE · NASA", 66, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
