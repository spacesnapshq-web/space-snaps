"""Pre-render the two small NASA movies as steady 1080x1920 60 fps clips (sub-pixel, no zoom jitter).
eclipse: PIA25179 (Perseverance Mastcam-Z, Phobos crossing the Sun, 2 Apr 2022): the camera drifts, so the Sun is tracked
         with a straight-line fit (measured before and after the eclipse); 2.5x speed = 60 source frames per output second.
moons:   PIA17352 (Curiosity Mastcam, Phobos passing in front of Deimos, 1 Aug 2013), 3x speed.
usage: python3 prerender.py"""
import subprocess, numpy as np
from PIL import Image
def frames(src, size):
    a = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(a, np.uint8).reshape(-1, size[1], size[0], 3)
def writer(out):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "60", "-i", "-",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
def place(im, cx, cy, s, Y=900):
    # output (X, Y) <- source (cx + (X-540)/s, cy + (Ycen)/s)
    return im.transform((1080, 1920), Image.AFFINE, (1 / s, 0, cx - 540 / s, 0, 1 / s, cy - Y / s), Image.BICUBIC, fillcolor=(0, 0, 0))

# eclipse: 24 fps source, 2.5x -> 60 source frames per second of output; source 8.5 s .. 39.0 s
F = frames("clips/eclipse.mp4", (720, 720)); p = writer("clips/eclipse_stab.mp4")
k0, k1 = int(8.5 * 24), int(39.8 * 24)
for k in range(k0, k1):
    t = k / 24; u = (k - k0) / (k1 - k0)
    cx = (0.425 + 0.00294 * t) * 720; cy = (0.633 - 0.0050 * t) * 720
    s = 2.30 * (2.55 / 2.30) ** u
    p.stdin.write(place(Image.fromarray(F[k]), cx, cy, s).tobytes())
p.stdin.close(); p.wait()

# moons: 10 fps gif, 3x speed -> 30 source frames per second, each shown twice at 60 fps
F = frames("clips/moons.gif", (256, 256)); p = writer("clips/moons_stab.mp4")
k0, k1 = 18, min(len(F), 190)
for k in range(k0, k1):
    u = (k - k0) / (k1 - k0); s = 3.9 * (4.2 / 3.9) ** u
    im = place(Image.fromarray(F[k]), 128, 128, s, Y=880)
    p.stdin.write(im.tobytes() * 2)
p.stdin.close(); p.wait()
print("ok")
