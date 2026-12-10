# Space Snaps Short 33: The Side of the Moon You Never See  (based on Short 32 build.py, original formula)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: DSCOVR EPIC lunar transits (epic.gsfc.nasa.gov galleries 2015 + 2016; epic2016_smooth.mp4 (smooth_epic.py) = the real 2016 frames,
#               Moon moved smoothly between its real positions), NASA SVS 4709 "The Moon's Rotation", LRO near side (GSFC e001861) and far side (e001939),
#               compare.png (made from those two), Apollo 8 AS08-14-2383 / AS08-12-2209 / AS08-17-2670, Artemis II art002e012632 / art002e012216
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"epic16": f"{C}/epic2016_smooth.mp4", "epic15": f"{C}/epic2015.mp4", "spin": f"{C}/svs4709_orbit.mp4",
       "near": f"{C}/GSFC_20171208_Archive_e001861.jpg", "far": f"{C}/GSFC_20171208_Archive_e001939.jpg", "cmp": f"{C}/compare.png",
       "rise": f"{C}/as08-14-2383.jpg", "a8far": f"{C}/as08-12-2209.jpg", "craters": f"{C}/as08-17-2670.jpg",
       "cres": f"{C}/art002e012632.jpg", "sunlit": f"{C}/art002e012216.jpg"}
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
    ( 0,  "epic16",  "vfit", 0.6, None, 1.0, 1.06, 1.06),  # hook: the far side crossing in front of Earth (DSCOVR 2016)
    ( 2,  "epic15",  "vid",  8.0, .50, .50, 1.00, 1.08),   # a million miles away (DSCOVR 2015)
    ( 4,  "spin",    "vfit", 2.0, None, 1.0, 1.55, 1.65),  # spins once per orbit (NASA visualization)
    ( 5,  "near",    "fit",  .50, .50, .50, 0.88, 0.95),   # always the same face (LRO near side)
    ( 7,  "rise",    "crop", .53, .53, .60, 1.28, 1.38),   # until 1968 (Apollo 8 Earthrise)
    ( 9,  "a8far",   "crop", .40, .60, .50, 1.00, 1.04),   # Apollo 8 behind the Moon (far side photo)
    (12,  "far",     "fit",  .50, .50, .50, 0.88, 0.94),   # completely different (LRO far side)
    (13,  "cmp",     "crop", .50, .50, .50, 1.00, 1.04),   # almost no dark plains (near vs far)
    (14,  "craters", "crop", .50, .50, .45, 1.00, 1.15),   # craters on craters (Apollo 8)
    (15,  "cres",    "fit",  .50, .50, .50, 1.30, 1.42),   # not the dark side (Artemis II)
    (16,  "sunlit",  "crop", .45, .55, .50, 1.00, 1.06),   # same sunlight (Artemis II)
    (18,  "epic16",  "vid",  4.0, (.335, .84), .77, 1.75, 1.75),  # fully lit (zoom on the Moon, DSCOVR 2016)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(20)]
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
D = round(END - V[-1], 3)   # end card: Earth and the far side, wide
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    video("send.mp4", "epic16", "vfit", 3.2, None, 1.0, 1.03, 1.03, D)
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
name = "space-snaps-short-33.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
