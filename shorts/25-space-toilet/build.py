# Space Snaps Short 25: How Astronauts Poop in Space  (based on Short 24 build.py)
# usage: python3 build.py voice.flac      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: cassidy.mp4 (NASA jsc2020m001389 "How to use the Bathroom in Space", Chris Cassidy), samantha.mp4 (ESA "International
#   Space Station toilet tour", Samantha Cristoforetti), NASA photos iss041e080672 (the toilet), iss018e027490 (Progress full of trash),
#   iss040e098545 (Cygnus burning up, seen from the ISS), iss072e143163 (Suni Williams at the water recovery system)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"cas": f"{C}/cassidy.mp4", "sam": f"{C}/samantha.mp4", "toilet": f"{C}/iss041e080672.jpg", "progress": f"{C}/iss018e027490.jpg",
       "burn": f"{C}/iss040e098545.jpg", "water": f"{C}/iss072e143163.jpg",
       "cupola": f"{C}/cupola.png"}   # cupola.png = cassidy.mp4 frame at 50.0 s (the Earth through the Cupola)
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
    (0,  "toilet",   "crop", .53, .53, .38, 1.00, 1.10),  # hook: the real ISS toilet (NASA photo)
    (1,  "cas",      "vid", 100.0, .55, .50, 1.00, 1.06),  # this is the real toilet (Cassidy next to it)
    (2,  "cas",      "vid",  80.0, .45, .50, 1.00, 1.06),  # without gravity nothing falls down (floating)
    (3,  "cas",      "vid", 252.0, .45, .50, 1.05, 1.12),  # the toilet uses a fan (turning it on)
    (4,  "cas",      "vid", 267.5, .42, .45, 1.00, 1.08),  # airflow pulls the tissue into the funnel
    (5,  "sam",      "vid",  27.0, .58, .50, 1.05, 1.12),  # funnel on a hose (Samantha)
    (6,  "cas",      "vid", 326.0, .45, .50, 1.00, 1.08),  # the seat, 5-6 inches, bag inside
    (9,  "cas",      "vid", 378.0, .45, .50, 1.00, 1.08),  # pushed down into the metal can
    (10, "toilet",   "crop", .52, .52, .78, 1.20, 1.30),  # one can holds about 30 deposits (the can under the seat)
    (11, "progress", "crop", .38, .40, .40, 1.10, 1.18),  # cargo ship full of trash
    (12, "burn",     "fit",  .50, .50, .50, 1.15, 1.30),  # burns up in the atmosphere (Cygnus, seen from the ISS)
    (13, "sam",      "vid", 144.0, .55, .50, 1.05, 1.10),  # and the pee? recycled into drinking water
    (15, "water",    "crop", .50, .50, .50, 1.00, 1.08),  # 98 percent (water recovery system)
    (16, "sam",      "vid", 155.0, .50, .50, 1.05, 1.10),  # cleaner than our water
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(17)]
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

def video(out, src, mode, ss, cx, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    pre = "transpose=1," if mode == "rot" else ""
    geo = (f"{pre}scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
           f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))'")
    if mode == "rot":   # rotated 720p is narrower than 9:16 at height 1920: scale on width instead
        geo = (f"{pre}scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='(iw-1080)/2':y='max(0,min(ih-1920,ih*{cy}-960))'")
    if mode == "vidt":   # dark gradient at the top so the big text stays readable over the bright re-entry glow
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-i", f"{C}/topshade.png",
             "-filter_complex", f"[0:v]fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3[v];[v][1:v]overlay=0:0,format=yuv420p",
             "-t", str(D), "-r", str(FPS)] + ENC + [out])
        return
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-vf",
         f"fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, (si, src, mode, a, b, c, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if mode in ("vid", "vidt", "rot"): video(out, src, mode, a, b, c, z0, z1, D)
        else: still(out, src, a, b, c, z0, z1, D, mode)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: the Earth through the Cupola window (Cassidy video)
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    still("send.mp4", "cupola", .50, .50, .50, 1.00, 1.08, D)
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
name = "space-snaps-short-25.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
