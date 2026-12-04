# Space Snaps Short 19: What Space Does to Your Body  (based on Short 18 build.py)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: waltz.mp4 (ESA "Space waltz", Marcus Wandt), running.mp4 (ESA "Space running workout", Thomas Pesquet),
#               eyeexam.mp4 (ESA "Eye exam in orbit", Matthias Maurer), landing15.mp4 (ESA "Soyuz TMA-15M landing"),
#               heartecho.jpg (NASA, Dan Burbank with the ISS heart ultrasound)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"waltz": f"{C}/waltz.mp4", "run": f"{C}/running.mp4", "eye": f"{C}/eyeexam.mp4", "land": f"{C}/landing15.mp4",
       "heart": f"{C}/heartecho.jpg"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)
# video: (seg, src, "vid"|"rot", source start, cx, cy, z0, z1)  - real-time speed (live action), vertical crop with slow push-in
#   rot: source is turned 90° clockwise first (Pesquet runs on the wall, this stands him upright)
LAND_SS = float(os.environ.get("LAND_SS", "189"))
SHOTS = [
    (0, "waltz", "vid",  0.5, .55, .50, 1.00, 1.08),   # grow up to two inches taller (floating, full body)
    (1, "waltz", "vid", 35.8, .52, .45, 1.05, 1.12),   # spine stretches out
    (2, "waltz", "vid", 39.0, .42, .62, 1.10, 1.28),   # fluid to the head, faces swell (facing the camera, push-in)
    (4, "heart", "crop", .50, .48, .50, 1.00, 1.10),   # heart changes shape (NASA photo, ISS ultrasound)
    (6, "eye",   "vid", 21.0, .55, .38, 1.30, 1.38),   # eyes (zoomed so ESA's burned-in subtitles stay out of frame)
    (7, "run",   "rot",  0.0, .50, .55, 1.20, 1.30),   # bones, two hours of exercise a day
    (9, "land",  "vid", LAND_SS, .50, .50, 1.00, 1.08),  # back on Earth, dizzy (crew helped out of the Soyuz)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(11)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def still(out, src, cx0, cx1, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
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
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-vf",
         f"fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, (si, src, mode, a, b, c, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if mode in ("vid", "rot"): video(out, src, mode, a, b, c, z0, z1, D)
        else: still(out, src, a, b, c, z0, z1, D)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: Marcus Wandt floating with his arms wide
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    video("send.mp4", "waltz", "vid", 50.5, .52, .50, 1.00, 1.06, D)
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
name = "space-snaps-short-19.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
