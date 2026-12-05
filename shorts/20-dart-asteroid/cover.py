# cover-short-20.png: frame of the real DRACO approach (video_raw.mp4 at 3.0 s, upscaled) + title text
# usage: python3 cover.py base.png cover-short-20.png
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
text(560, "NOT CGI", 260, (255, 215, 0, 255))
text(880, "NASA CRASHED INTO", 150, (255, 255, 255, 255))
text(1060, "AN ASTEROID", 150, (255, 255, 255, 255))
text(2900, "REAL NASA FOOTAGE · DART, 2022", 76, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
