"""Smooth version of the real DSCOVR EPIC lunar transit (5 July 2016, 15 frames from epic.gsfc.nasa.gov).
The Moon moves in a straight line at constant speed between the real frames, so its real image (from frame 7) is
placed at the in-between positions; the Earth behind it turns smoothly: each real frame is rotated on the globe
(orthographic projection, about 4.7 degrees of longitude per real frame, measured from the images) towards the in-between moment
and the two neighbouring real frames are blended (moon area filled from the nearest real frame where that spot is uncovered). Output: clips/epic2016_smooth.mp4 (2048x2048, 60 fps)."""
import glob, subprocess, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
fs = sorted(glob.glob("clips/e16/*.png"))
F = [np.asarray(Image.open(f).convert("RGB")).astype(np.float32) for f in fs]
N, S = len(F), 2048
# moon centre: measured on the fully visible frames 4..11 (bbox mid), constant step per frame
X0, Y0, DXF, DYF, R = 364.0, 1486.0, 179.3, 18.0, 272.0
def c(u): return X0 + DXF * (u - 4), Y0 + DYF * (u - 4)
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
def disc(u, r): cx, cy = c(u); return (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r
HAS = range(1, 14)                        # frames 1..13 show (part of) the Moon
M = {i: (disc(i, R + 42) if i in HAS else np.zeros((S, S), bool)) for i in range(N)}
P = []
for i in range(N):                        # clean plates: Earth without the Moon
    p = F[i].copy(); need = M[i].copy()
    for d in (1, -1, 2, -2, 3, -3, 4, -4):
        k = i + d
        if not (0 <= k < N) or not need.any(): continue
        ok = need & ~M[k]; p[ok] = F[k][ok]; need &= ~ok
    P.append(p)
# Earth disc (measured on frames 0 and 14, which have no Moon) and rotation per real frame
ECX, ECY, ER, PHI0, DLON = 1025.4, 1054.2, 784.6, 17.7, 4.72   # fitted on real frame pairs (cost 16.3 -> 7.9)
EX = (xx - ECX) / ER; EY = -(yy - ECY) / ER; RHO = np.sqrt(EX * EX + EY * EY)
EZ = np.sqrt(np.clip(1 - RHO ** 2, 0, 1)); PH = np.radians(PHI0)
LAT = np.arcsin(np.clip(EZ * np.sin(PH) + EY * np.cos(PH), -1, 1)); LON = np.arctan2(EX, EZ * np.cos(PH) - EY * np.sin(PH))
SL, CL = np.sin(LAT), np.cos(LAT)
WIN = np.clip((0.97 - RHO) / 0.05, 0, 1)            # 1 inside the disc, fades to 0 at the limb (glow is not rotated)
def turn(img, dlon):
    """img as it would look dlon degrees of rotation later (features move east = to the right)"""
    ls = LON - np.radians(dlon)
    xs_ = CL * np.sin(ls); ys_ = np.cos(PH) * SL - np.sin(PH) * CL * np.cos(ls)
    vis = (np.sin(PH) * SL + np.cos(PH) * CL * np.cos(ls) > 0.05).astype(np.float32) * WIN
    co = [ECY - ER * ys_, ECX + ER * xs_]
    out = np.stack([map_coordinates(img[..., ch], co, order=1, mode="nearest") for ch in range(3)], -1)
    return out, vis[..., None]
# the real Moon (frame 7), soft circular edge
cx7, cy7 = c(7); r = R + 1
x0, y0 = int(cx7 - r - 4), int(cy7 - r - 4); w = int(2 * r + 8)
spr = F[7][y0:y0 + w, x0:x0 + w].copy()
sy, sx = np.mgrid[0:w, 0:w].astype(np.float32)
dist = np.sqrt((sx - (cx7 - x0)) ** 2 + (sy - (cy7 - y0)) ** 2)
alpha = np.clip(r - dist, 0, 1.5)[..., None] / 1.5
FPS, SEC_PER_FRAME = 30, 10 / 12          # 12 steps (frame 1 -> 13) in 10 s
U0, U1 = 1.0, 13.0
n = int(round((U1 - U0) * SEC_PER_FRAME * FPS))
pp = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{S}x{S}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "clips/epic2016_smooth.mp4"], stdin=subprocess.PIPE)
for k in range(n):
    u = U0 + k / (n - 1) * (U1 - U0); i = min(int(u), N - 2); f = u - i
    plain = P[i] * (1 - f) + P[i + 1] * f
    a, va = turn(P[i], f * DLON); b, vb = turn(P[i + 1], -(1 - f) * DLON)
    wa, wb = va * (1 - f), vb * f; ws = wa + wb
    rot = (a * wa + b * wb) / np.maximum(ws, 1e-6)
    k = np.clip(ws / np.maximum(WIN[..., None] * 1.0, 1e-6), 0, 1) * WIN[..., None]   # where neither is visible: plain blend
    img = rot * k + plain * (1 - k)
    mx, my = c(u); ox, oy = int(round(mx - (cx7 - x0))), int(round(my - (cy7 - y0)))
    fx, fy = (mx - (cx7 - x0)) - ox, (my - (cy7 - y0)) - oy        # sub-pixel shift
    from scipy.ndimage import shift as sh
    s2 = sh(spr, (fy, fx, 0), order=1, mode="nearest"); a2 = sh(alpha, (fy, fx, 0), order=1)
    ax0, ay0 = max(ox, 0), max(oy, 0); ax1, ay1 = min(ox + w, S), min(oy + w, S)
    if ax1 > ax0 and ay1 > ay0:
        sl = (slice(ay0 - oy, ay1 - oy), slice(ax0 - ox, ax1 - ox))
        reg = img[ay0:ay1, ax0:ax1]
        img[ay0:ay1, ax0:ax1] = reg * (1 - a2[sl]) + s2[sl] * a2[sl]
    pp.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
pp.stdin.close(); pp.wait(); print("frames", n)
