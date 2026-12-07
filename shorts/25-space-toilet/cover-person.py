# cover-short-25-person.png: real ESA video frame – Samantha Cristoforetti with the ISS urine funnel
# (ESA "International Space Station toilet tour", 2015, clips/samantha.mp4 at 29.6 s (b: 37.6 s), crop 405x720 at x=330, ESA Standard Licence) + title text
# usage: ffmpeg -ss 29.6 -i clips/samantha.mp4 -frames:v 1 -vf "crop=405:720:330:0,scale=2160:3840:flags=lanczos,unsharp=7:7:0.6,eq=contrast=1.06:saturation=1.1" base.png
#        python3 cover-person.py base.png cover-short-25-person.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/opentype/inter/"
im = Image.open(sys.argv[1]).convert("RGBA")
grad = Image.new("L", (1, im.height)); [grad.putpixel((0, y), int(max(0, (y - 2500) / 1340) ** 1.3 * 200)) for y in range(im.height)]
shade = Image.new("RGBA", im.size, (0, 0, 0, 255)); shade.putalpha(grad.resize(im.size)); im.alpha_composite(shade)
lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def text(y, s, size, fill, font="Inter-Black.otf"):
    f = ImageFont.truetype(F + font, size); w = d.textlength(s, font=f)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(((im.width - w) / 2, y + 10), s, font=f, fill=(0, 0, 0, 200))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d.text(((im.width - w) / 2, y), s, font=f, fill=fill, stroke_width=6, stroke_fill=(16, 16, 16, 255))
text(2780, "HOW ASTRONAUTS", 190, (255, 215, 0, 255))
text(3000, "POOP IN SPACE", 230, (255, 255, 255, 255))
text(3330, "REAL ISS FOOTAGE · ESA/NASA", 70, (255, 255, 255, 230), "Inter-ExtraBold.otf")
im.alpha_composite(lay); im.convert("RGB").save(sys.argv[2])
