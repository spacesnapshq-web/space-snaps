# cover-short-21.png: frame of the real Parker WISPR footage (video_raw.mp4 at 2.6 s, upscaled) + title text
# usage: python3 cover.py base.png cover-short-21.png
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
text(560, "CLOSEST EVER", 230, (255, 215, 0, 255))
text(880, "IMAGES OF", 150, (255, 255, 255, 255))
text(1060, "THE SUN", 150, (255, 255, 255, 255))
text(2900, "REAL NASA FOOTAGE · PARKER SOLAR PROBE", 76, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
