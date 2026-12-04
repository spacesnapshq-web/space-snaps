# Thumbnail long video 2 (1280x720): Betelgeuse -> Crab Nebula -> M87 black hole, all real images.
# usage: python3 make_thumb.py  (needs ../clips/img from fetch_clips.sh)
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.abspath(__file__)); I = f"{D}/../clips/img"
W, H = 1280, 720
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
def disk(f, box, size, bright=1.0):        # crop box (fractions), resize to size x size, soft round mask
    im = Image.open(f"{I}/{f}"); im.draft("RGB", (size * 3, size * 3)); im = im.convert("RGB")
    w, h = im.size; x0, y0, x1, y1 = box
    im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))).resize((size, size), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(bright); im = ImageEnhance.Contrast(im).enhance(1.12)
    # radial mask: full inside 70% of the radius, fading to exactly 0 at the edge (no square corners)
    yy, xx = np.mgrid[0:size, 0:size]; r = np.hypot(xx - size / 2, yy - size / 2) / (size / 2)
    a = np.clip((1.0 - r) / 0.3, 0, 1); a = a * a * (3 - 2 * a)
    return im, Image.fromarray((a * 255).astype(np.uint8), "L")
c = Image.new("RGB", (W, H), (4, 4, 10))
# faint deep-field background
bg = Image.open(f"{I}/weic2209a.jpg"); bg.draft("RGB", (W, W)); bg = bg.convert("RGB").resize((W, int(W * bg.size[1] / bg.size[0])))
bg = ImageEnhance.Brightness(bg.crop((0, 200, W, 200 + H))).enhance(0.35); c.paste(bg)
# three stages
b, bm = disk("eso2003a.jpg", (.18, .18, .82, .82), 360, 1.15)          # Betelgeuse (real, dimming)
k, km = disk("weic2326a.jpg", (.08, .04, .92, .96), 440, 1.05)         # Crab Nebula (Webb)
m, mm = disk("eso1907a.jpg", (.5 - .21, .5 - .36, .5 + .21, .5 + .36), 380, 1.1)  # M87* (EHT)
def screen(im, mask, xy):                 # black = transparent, so no dark squares on the starfield
    lay = Image.new("RGB", (W, H)); lay.paste(Image.composite(im, Image.new("RGB", im.size), mask), xy)
    return ImageChops.screen(c, lay)
c = screen(b, bm, (15, 300)); c = screen(k, km, (420, 255)); c = screen(m, mm, (885, 290))
d = ImageDraw.Draw(c)
# arrows
for x in (370, 850):
    d.polygon([(x, 455), (x + 46, 480), (x, 505)], fill=(255, 210, 0))
# title with heavy outline
def text(xy, s, f, fill, sw, anchor="mm"):
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)
text((W // 2, 120), "HOW STARS DIE", font("Inter-ExtraBold.otf", 138), (255, 255, 255), 10)
# small labels under each stage
lf = font("Inter-ExtraBold.otf", 34)
for x, s in ((195, "DYING STAR"), (640, "SUPERNOVA"), (1075, "BLACK HOLE")):
    text((x, 690), s, lf, (255, 255, 255), 5)
# yellow REAL IMAGES tag
tf = font("Inter-ExtraBold.otf", 36); tag = "REAL IMAGES"
tw = d.textlength(tag, font=tf); x0, y0 = W // 2 - tw / 2 - 18, 205
d.rounded_rectangle((x0, y0, x0 + tw + 36, y0 + 56), 10, fill=(255, 210, 0))
d.text((W // 2, y0 + 28), tag, font=tf, fill=(0, 0, 0), anchor="mm")
c.save(f"{D}/thumbnail-long-02.png"); c.save(f"{D}/thumbnail-long-02.jpg", quality=92)
print("ok")
