# Space Snaps Short 37: The 1859 Solar Storm (Carrington Event)  (based on Short 36 build.py; new recipe: voice at 0 s, strongest moving shot first)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/ (NASA): flare4k (SDO M6.7 flare 17 Apr 2016, GSFC_20160426_SDO_m12224_SolarFlare_4K), firework (SDO eruption 2014,
#   GSFC_20140709_SDO_m11605_Firework_Flare), a1948/a2400/c2855 (ISS "Earth in 4K" Exp 67-68, links to ../36-earth-at-night/clips)
import numpy as np
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {k: f"{C}/{k}.mp4" for k in ("flare4k", "firework", "a1948", "a2400", "c2855")}
FPS = 30; LEAD = 0.0; X = 0.4
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)   video: (seg, src, "vid", source start, cx, cy, z0, z1)
SHOTS = [
    ( 0, "flare4k",  "vid", 22.5, .68, .50, 1.00, 1.00),   # hook: SDO flare flashing at the Sun's edge (ultraviolet)
    ( 2, "firework", "vid", 23.2, .49, .50, 1.00, 1.00),   # sparks / fire: plasma erupting from the limb
    ( 3, "a1948",    "vid",  6.0, .50, .55, 1.20, 1.20),   # northern lights so bright (aurora from the ISS)
    ( 5, "a2400",    "vid",  2.0, .50, .55, 1.20, 1.20),   # miners made breakfast at 1 a.m.
    ( 7, "c2855",    "vid",  6.0, .50, .30, 1.45, 1.45),   # today: power grids (city lights from the ISS)
    ( 9, "firework", "vid", 30.3, .30, .50, 1.00, 1.00),   # 2012: one almost hit us (eruption leaving the Sun)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(12)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def still(out, src, cx0, cx1, cy, z0, z1, D, mode="crop"):
    zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
    if mode == "fit":   # whole picture across the width, centred on black (the Earth on black space)
        fc = (f"color=c=black:s=1080x1920:r={FPS}:d={D}[bg];[0:v]scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos[fg];"
              f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2':eval=frame:shortest=1,setsar=1,{GRADE},unsharp=5:5:0.25")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src], "-filter_complex", fc,
             "-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])
        return
    else:
        vf = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
              f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))',setsar=1,{GRADE},unsharp=5:5:0.25")
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src], "-vf", vf,
         "-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])

def pilzoom(out, src, cx, cy, z0, z1, D):
    """exact zoom on a point (cx, cy): window height = image height / z, 9:16, rendered with PIL (no drift)"""
    from PIL import Image
    im = Image.open(SRC[src]).convert("RGB"); W, H = im.size
    n = int(round(D * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                          "-vf", f"setsar=1,{GRADE},unsharp=5:5:0.25", "-t", str(D), "-r", str(FPS),
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", out], stdin=subprocess.PIPE)
    for k in range(n):
        u = k / max(1, n - 1); u = u * u * (3 - 2 * u)            # ease in-out
        z = z0 * (z1 / z0) ** u                                     # smooth exponential zoom
        h = H / z; w = h * 9 / 16
        x0 = min(max(cx * W - w / 2, 0), W - w); y0 = min(max(cy * H - h / 2, 0), H - h)
        p.stdin.write(im.resize((1080, 1920), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).tobytes())
    p.stdin.close(); p.wait()

DEDUP = {"firework", "a1948", "a2400", "c2855"}   # clips that repeat frames (flare4k does not)
def dup_phases(path, ss, dur, cyc=5, ncopy=None):
    """NASA clips repeat frames in a fixed cycle (ISS time-lapses 1 in 5, SDO 2 in 5): find which positions are copies"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", path, "-vf",
                          "scale=160:90,format=gray", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.float32)
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    n = len(d) // cyc * cyc
    med = np.median(d[:n].reshape(-1, cyc), axis=0)
    if ncopy: return sorted(np.argsort(med)[:ncopy].tolist())   # SDO: copies are not exact (noise), take the ncopy lowest
    return [r for r in range(cyc) if med[r] < 0.4 * np.median(d)]   # diff k ~0 -> frame k+1 copies frame k

def video(out, src, mode, ss, cx, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    if isinstance(cx, tuple): cx = f"({cx[0]}+({cx[1]}-{cx[0]})*t/{D})"
    if mode == "vfit":   # keep the top cy of the frame (caption off), across the width at zoom z, centred on black
        fc = (f"color=c=black:s=1080x1920:r={FPS}:d={D}[bg];[0:v]fps={FPS},crop=iw:ih*{cy}:0:0,"
              f"scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos[fg];"
              f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2':eval=frame:shortest=1,setsar=1,{GRADE},unsharp=5:5:0.3")
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-filter_complex", fc,
             "-t", str(D), "-r", str(FPS)] + ENC + [out])
        return
    pre = "transpose=1," if mode == "rot" else ""
    geo = (f"{pre}scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
           f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))'")
    if mode == "rot":   # rotated 720p is narrower than 9:16 at height 1920: scale on width instead
        geo = (f"{pre}scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='(iw-1080)/2':y='max(0,min(ih-1920,ih*{cy}-960))'")
    # NASA clips repeat frames (ISS time-lapses every 4th/5th, SDO irregularly): drop the copies (mpdecimate), re-time the
    # unique frames evenly at their real rate R, then interpolate to FPS -> no hitches
    pre_fps, post = "", f",fps={FPS}"
    if src in DEDUP:
        dup = dup_phases(SRC[src], ss, D + 0.5, ncopy=2 if src == "firework" else None)
        R = 30000 / 1001 * (5 - len(dup)) / 5
        drop = "+".join(f"eq(mod(n+4,5),{r})" for r in dup)   # n+4 = n-1 mod 5, safe for n=0
        pre_fps = f"select='not({drop})',setpts=N/({R:.4f}*TB)," if dup else ""
        post = f",minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
        print(src, ss, "copies at", dup, "unique fps %.2f" % R)
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-vf",
         f"{pre_fps}{geo}{post},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, (si, src, mode, a, b, c, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if mode in ("vid", "rot", "vfit"): video(out, src, mode, a, b, c, z0, z1, D)
        elif mode == "pz": pilzoom(out, src, a, c, z0, z1, D)
        else: still(out, src, a, b, c, z0, z1, D, mode)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: the whole Sun (SDO)
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    video("send.mp4", "flare4k", "vfit", 12.0, .50, 1.0, 1.90, 1.90, D)
files.append("send.mp4")

inp = []
for f in files: inp += ["-i", f]
fc, last = [], "[0:v]"
for k in range(1, len(files)):
    o = f"[x{k}]"; fc.append(f"{last}[{k}:v]xfade=transition=fade:duration={X}:offset={V[k]}{o}"); last = o
run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", last] + ENC + ["video_raw.mp4"])
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "video_raw.mp4"],
                           capture_output=True, text=True).stdout)
run(["python3", "-I", f"{W}/music.py", str(dur), "music.wav", ",".join(f"{c:.2f}" for c in V[1:])])
run(["python3", "-I", f"{W}/subs.py", "segs.json", "subs.ass"])
name = "space-snaps-short-37.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
