"""Procedural diamond-rain animation for the Neptune Short (1080x1920 PNG frames).
usage: python3 rain.py <scene> <frames> <outdir> [fps]
scenes: hook, close, deep, core, lab
"""
import sys, os, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter

SCENE, N, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
FPS = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0
W, H = 1080, 1920
SS = 2                      # supersampling for the diamond layer
rng = np.random.default_rng({"hook": 1, "close": 2, "deep": 3, "core": 4, "lab": 5}[SCENE])
os.makedirs(OUT, exist_ok=True)

# ---------- haze texture (tall, scrolls upward = we sink down) ----------
HW, HH = 270, 1440          # quarter resolution, 3 screens tall
def noise(s): return gaussian_filter(rng.standard_normal((HH, HW)), s, mode="wrap")
hz = noise(30) * 3 + noise(12) * 1.4 + noise(4) * 0.5
hz = (hz - hz.min()) / (hz.max() - hz.min())
band = 0.5 + 0.5 * np.sin(np.linspace(0, 14 * np.pi, HH))[:, None] * 0.6   # layered cloud decks
hz = np.clip(hz * 0.75 + band * 0.25, 0, 1)

# palette per scene: (top colour, bottom colour, haze colour, haze strength)
PAL = {
    "hook":  ((0.02, 0.10, 0.30), (0.01, 0.03, 0.12), (0.20, 0.45, 0.95), 0.55),
    "close": ((0.02, 0.08, 0.26), (0.00, 0.02, 0.09), (0.18, 0.40, 0.90), 0.45),
    "deep":  ((0.03, 0.12, 0.34), (0.00, 0.01, 0.05), (0.15, 0.35, 0.85), 0.75),
    "core":  ((0.01, 0.04, 0.14), (0.10, 0.10, 0.22), (0.14, 0.30, 0.80), 0.40),
    "lab":   ((0.00, 0.01, 0.03), (0.00, 0.00, 0.01), (0.05, 0.10, 0.25), 0.10),
}[SCENE]
SPEED = {"hook": 0.10, "close": 0.06, "deep": 0.55, "core": 0.12, "lab": 0.0}[SCENE]   # screens/s of haze scroll

yy = np.linspace(0, 1, H)[:, None, None]
GRAD = np.array(PAL[0]) * (1 - yy) + np.array(PAL[1]) * yy

# ---------- star sprite for glints ----------
g = np.mgrid[-120:121, -120:121].astype(np.float32); gy, gx = g; gr = np.hypot(gx, gy)
SPR = (np.exp(-np.abs(gy) / 1.6) * np.exp(-np.abs(gx) / 45) + np.exp(-np.abs(gx) / 1.6) * np.exp(-np.abs(gy) / 38)
       + 0.35 * (np.exp(-np.abs(gx - gy) / 1.4) + np.exp(-np.abs(gx + gy) / 1.4)) * np.exp(-gr / 18)
       + np.exp(-(gr / 5) ** 2) * 1.2 + np.exp(-gr / 22) * 0.25)
SPR = np.clip(SPR, 0, 1.6)

# ---------- diamonds ----------
COUNT = {"hook": 70, "close": 26, "deep": 30, "core": 80, "lab": 0}[SCENE]
z = rng.uniform(0.25, 1.0, COUNT) ** 1.3                          # depth: 1 = close
if SCENE == "close": z = rng.uniform(0.55, 1.0, COUNT)
size = (18 + 46 * z) * {"hook": 1.0, "close": 1.9, "deep": 0.8, "core": 0.9, "lab": 1}[SCENE]
x0 = rng.uniform(-0.05, 1.05, COUNT) * W
y0 = rng.uniform(0, 1, COUNT)
vfall = (0.10 + 0.22 * z) * {"hook": 1.0, "close": 0.55, "deep": 1.8, "core": 1.0, "lab": 1}[SCENE]  # screens/s
rot0 = rng.uniform(0, 2 * np.pi, COUNT); vrot = rng.uniform(-1.2, 1.2, COUNT)
ph = rng.uniform(0, 2 * np.pi, COUNT); vflash = rng.uniform(1.5, 3.5, COUNT)
order = np.argsort(z)                                             # far ones first

# brilliant-cut side profile (unit size), facets as polygons
CROWN_L = [(-0.50, -0.12), (-0.28, -0.34), (-0.08, -0.34), (-0.18, -0.12)]
CROWN_M = [(-0.18, -0.12), (-0.08, -0.34), (0.08, -0.34), (0.18, -0.12)]
CROWN_R = [(0.18, -0.12), (0.08, -0.34), (0.28, -0.34), (0.50, -0.12)]
PAV_L = [(-0.50, -0.12), (-0.18, -0.12), (0.0, 0.55)]
PAV_M = [(-0.18, -0.12), (0.18, -0.12), (0.0, 0.55)]
PAV_R = [(0.18, -0.12), (0.50, -0.12), (0.0, 0.55)]
FACETS = [CROWN_L, CROWN_M, CROWN_R, PAV_L, PAV_M, PAV_R]
FBASE = np.array([0.80, 0.95, 0.70, 0.45, 0.65, 0.85])

def tf(poly, cx, cy, s, a, squash):
    ca, sa = np.cos(a), np.sin(a)
    out = []
    for px, py in poly:
        px *= squash
        out.append(((cx + (px * ca - py * sa) * s) * SS, (cy + (px * sa + py * ca) * s) * SS))
    return out

def render(i):
    t = i / FPS
    T = N / FPS
    # background + haze
    off = (t * SPEED * (HH / 3)) % HH
    rows = (np.arange(H // 4 * 3 // 3) + 0)  # placeholder to keep shapes simple
    yidx = ((np.arange(480) * (HH / 3) / 480 + off) % HH).astype(int)
    hzc = hz[yidx]                                                  # 480 x 270
    hzimg = Image.fromarray((hzc * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    hzf = np.asarray(hzimg).astype(np.float32)[..., None] / 255
    a = GRAD + np.array(PAL[2]) * (hzf ** 1.6) * PAL[3]
    if SCENE == "deep":       # gets darker as we sink
        a *= 1.0 - 0.55 * (t / T)
    if SCENE == "core":       # glowing core below
        cy = H * 1.05; r = np.hypot(np.arange(W)[None, :] - W / 2, np.arange(H)[:, None] - cy)
        glow = np.exp(-(r / 520) ** 2)[..., None] * np.array([1.0, 0.85, 0.65]) * (0.85 + 0.15 * np.sin(t * 2))
        a = a + glow * 0.9 + np.exp(-(r / 1100) ** 2)[..., None] * np.array([0.25, 0.35, 0.75]) * 0.5
    if SCENE == "lab":
        a = a + np.exp(-((np.arange(H)[:, None, None] - H * 0.5) / 900) ** 2) * np.array([0.02, 0.04, 0.08])

    # diamonds on a supersampled layer
    lay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    glints = []
    for k in order:
        y = ((y0[k] + vfall[k] * t) % 1.15 - 0.075) * H
        x = x0[k] + 18 * np.sin(t * 0.7 + ph[k]) * z[k]
        if SCENE == "core":   # drift toward the core
            x = x + (W / 2 - x) * 0.25 * ((y / H) ** 2)
        s = size[k]
        rot = rot0[k] + vrot[k] * t * 0.6
        squash = 0.55 + 0.45 * abs(np.cos(rot * 1.3 + ph[k]))   # turning in 3-D
        fog = 0.35 + 0.65 * z[k]
        flash = max(0.0, np.sin(t * vflash[k] + ph[k])) ** 6
        # motion streak
        streak = vfall[k] * H / FPS * 6
        d.line([(x * SS, (y - streak) * SS), (x * SS, y * SS)], fill=(150, 190, 255, int(40 * fog)), width=max(1, int(s * 0.18 * SS)))
        for fi, poly in enumerate(FACETS):
            lv = FBASE[fi] * (0.75 + 0.25 * np.sin(rot * 2 + fi * 1.7 + ph[k])) + flash * 0.4
            lv = min(lv, 1.0)
            col = (lv * 0.82 + 0.18) * np.array([0.78, 0.90, 1.0]) * fog + (1 - fog) * np.array([0.10, 0.22, 0.55]) * lv
            d.polygon(tf(poly, x, y, s, rot * 0.25, squash), fill=tuple(int(c * 255) for c in np.clip(col, 0, 1)) + (int(235 * (0.55 + 0.45 * fog)),))
        if flash > 0.12 and z[k] > 0.40:
            glints.append((x + s * 0.05, y - s * 0.2, min(1.0, flash * fog * 1.3), s))
    lay = lay.resize((W, H), Image.LANCZOS)
    la = np.asarray(lay).astype(np.float32) / 255
    a = a * (1 - la[..., 3:4]) + la[..., :3] * la[..., 3:4]

    if SCENE == "lab":
        p = min(1.0, t / (T * 0.35))                      # beams reach the target
        cx, cy = W / 2, H * 0.52
        beam = Image.new("L", (W, H), 0); bd = ImageDraw.Draw(beam)
        for sx, sy in ((-80, -100), (W + 80, -100), (-80, H * 0.9), (W + 80, H * 0.9)):
            ex, ey = sx + (cx - sx) * p, sy + (cy - sy) * p
            bd.line([(sx, sy), (ex, ey)], fill=255, width=6)
        bl = np.asarray(beam.filter(ImageFilter.GaussianBlur(3))).astype(np.float32)[..., None] / 255
        bw = np.asarray(beam.filter(ImageFilter.GaussianBlur(22))).astype(np.float32)[..., None] / 255
        a = a + (bl * 1.2 + bw * 1.5) * np.array([0.35, 1.0, 0.65])
        if p >= 1.0:          # hit: a bright point, then tiny diamonds sparkle into existence
            q = (t - T * 0.35) / (T * 0.65)
            r = np.hypot(np.arange(W)[None, :] - cx, np.arange(H)[:, None] - cy)
            a = a + np.exp(-(r / (60 + 40 * q)) ** 2)[..., None] * np.array([0.9, 1.0, 1.0]) * (1.2 - 0.6 * q)
            lr = np.random.default_rng(77)
            for j in range(26):
                ang = lr.uniform(0, 2 * np.pi); dist = lr.uniform(20, 260) * min(1, q * 1.6)
                appear = lr.uniform(0, 0.7)
                if q > appear:
                    glints.append((cx + np.cos(ang) * dist, cy + np.sin(ang) * dist * 0.8,
                                   min(1.0, (q - appear) * 4) * (0.6 + 0.4 * np.sin(t * 7 + j)), 26))
    # glints
    for gx_, gy_, b, s in glints:
        sz = int(np.clip(s * 4.2, 40, 241)) | 1
        sp = np.asarray(Image.fromarray((SPR / 1.6 * 255).astype(np.uint8)).resize((sz, sz), Image.BILINEAR)).astype(np.float32) / 255 * 1.6
        xa, ya = int(gx_) - sz // 2, int(gy_) - sz // 2
        x1, y1, x2, y2 = max(xa, 0), max(ya, 0), min(xa + sz, W), min(ya + sz, H)
        if x2 > x1 and y2 > y1:
            a[y1:y2, x1:x2] += sp[y1 - ya:y2 - ya, x1 - xa:x2 - xa, None] * np.array([0.92, 0.97, 1.0]) * b
    # bloom + soft tonemap
    hi = np.clip(a - 0.7, 0, None)
    bl = Image.fromarray((np.clip(hi, 0, 1) * 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    a = a + np.asarray(bl).astype(np.float32) / 255 * 0.6
    a = (1 - np.exp(-a * 1.5)) / (1 - np.exp(-1.5))
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f"{OUT}/{i:04d}.png", compress_level=1)
    return i

if __name__ == "__main__":
    with Pool(4) as p:
        for _ in p.imap_unordered(render, range(N), chunksize=4): pass
    print(SCENE, N, "frames")
