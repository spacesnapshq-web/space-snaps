# Space Snaps Short 32: This Tiny Dot Is Earth (Pale Blue Dot)  (based on Short 31 build.py, original formula)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: NASA/JPL PIA23645 (Pale Blue Dot Revisited 2020, 5230 px), PIA00452 (original 1990), PIA00451 (Family Portrait),
#               PIA00013 (Earth and Moon, Voyager 1, 1977), PIA23682 (Deep Space Network, Canberra);
#               NASA SVS 15120 animations: 15120_VoyagerLightDay_02_Orbit_Exit_1080.mp4, 15120_VoyagerBeauty_S01/S03_1080.mp4
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"pbd": f"{C}/PIA23645.jpg", "orig": f"{C}/PIA00452.jpg", "family": f"{C}/PIA00451.jpg", "earthmoon": f"{C}/PIA00013.jpg", "bluemarble": f"{C}/bluemarble_916.jpg",
       "dsn": f"{C}/PIA23682.jpg", "orbit": f"{C}/15120_VoyagerLightDay_02_Orbit_Exit_1080.mp4",
       "far": f"{C}/15120_VoyagerBeauty_S01_1080.mp4", "record": f"{C}/15120_VoyagerBeauty_S03_1080.mp4"}
DX, DY = 0.5946, 0.5196   # the Earth pixel in PIA23645
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)   video: (seg, src, "vid", source start, cx, cy, z0, z1)
SHOTS = [
    ( 0,  "pbd",    "pz",   DX, DX, DY, 1.00, 3.00),     # hook: this tiny dot is Earth (push in)
    ( 2,  "orbit",  "vid",  10.0, .42, .50, 1.00, 1.05), # 1990, 4 billion miles (NASA animation of the path)
    ( 4,  "pbd",    "pz",   DX, DX, DY, 6.00, 14.0),     # smaller than a pixel (deep zoom)
    ( 5,  "pbd",    "crop", .52, .56, .50, 1.00, 1.08),  # the beam = scattered sunlight (wide)
    ( 8,  "family", "crop", .15, .45, .45, 1.00, 1.00),  # Sagan: turn the camera around (Family Portrait pan)
    ( 9, "orig",   "crop", .50, .50, .50, 1.00, 1.08),  # 34 minutes later (original 1990 frame)
    (11, "bluemarble", "pz", .50, .483, .483, 1.20, 1.38), # everyone you know (Blue Marble, Apollo 17, 1972)
    (12, "record", "vid",  0.0, .55, .50, 1.00, 1.06),  # still flying (animation)
    (13, "dsn",    "crop", .42, .45, .50, 1.00, 1.08),  # one light-day (Deep Space Network dish)
    (16, "far",    "vid",  6.0, .50, .50, 1.00, 1.06),  # signal takes a day (animation, tiny probe)
    (17, "pbd",    "pz",   DX, DX, DY, 1.20, 4.00),     # look again at that dot
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(19)]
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
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-vf",
         f"fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, (si, src, mode, a, b, c, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if mode in ("vid", "rot", "vfit"): video(out, src, mode, a, b, c, z0, z1, D)
        elif mode == "pz": pilzoom(out, src, a, c, z0, z1, D)
        else: still(out, src, a, b, c, z0, z1, D, mode)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: the Pale Blue Dot, close
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    pilzoom("send.mp4", "pbd", DX, DY, 4.00, 4.40, D)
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
name = "space-snaps-short-32.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
