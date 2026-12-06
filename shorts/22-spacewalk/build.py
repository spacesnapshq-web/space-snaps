# Space Snaps Short 22: This Is What a Spacewalk Really Looks Like  (based on Short 19 build.py)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: spacewalker.mp4 (ESA "Spacewalker's view", Pesquet's chest camera, 2017),
#               timelapse1.mp4 + timelapse2.mp4 (ESA "Spacewalk season timelapse" ep. 1 + 2, 2021, photos by Aki Hoshide)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"sw": f"{C}/spacewalker.mp4", "tl1": f"{C}/timelapse1.mp4", "tl2": f"{C}/timelapse2.mp4"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# video: (seg, src, "vid", source start, cx, cy, z0, z1)  - vertical crop with slow push-in; SPEED[i] > 1 plays a time-lapse faster
SHOTS = [
    (0,  "sw",  "vid",  5.6, .45, .50, 1.00, 1.08),   # hook: Kimbrough in his suit, Earth behind (Pesquet's chest camera)
    (1,  "sw",  "vid", 23.0, .45, .50, 1.00, 1.06),   # five miles per second (Earth below)
    (2,  "tl2", "vid",  0.0, .40, .50, 1.00, 1.05),   # around the Earth every 90 minutes (time-lapse: day -> night -> day)
    (3,  "tl1", "vid", 30.0, .45, .50, 1.00, 1.06),   # sunlight, 250 degrees (sunrise glare)
    (4,  "tl1", "vid",  8.0, .45, .50, 1.00, 1.06),   # shade, minus 250 (night side)
    (5,  "sw",  "vid", 29.2, .50, .50, 1.00, 1.08),   # pure oxygen, nitrogen (spacewalker close)
    (7,  "sw",  "vid", 47.5, .50, .50, 1.00, 1.06),   # five to eight hours (Earth, solar arrays)
    (8,  "sw",  "vid", 59.5, .45, .50, 1.00, 1.06),   # tethers, jetpack (spacewalker on the truss)
    (10, "sw",  "vid", 37.6, .45, .45, 1.10, 1.22),   # nose itch, foam block in the helmet (helmet close-up)
]
SPEED = {2: 4.0, 4: 1.5}
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(12)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def video(out, src, mode, ss, cx, cy, z0, z1, D, sp=1.0):
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    pre = "transpose=1," if mode == "rot" else ""
    geo = (f"{pre}scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
           f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))'")
    if mode == "rot":   # rotated 720p is narrower than 9:16 at height 1920: scale on width instead
        geo = (f"{pre}scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='(iw-1080)/2':y='max(0,min(ih-1920,ih*{cy}-960))'")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D * sp + 0.5, 3)), "-i", SRC[src], "-vf",
         f"setpts=PTS/{sp},fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, (si, src, mode, a, b, c, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        video(out, src, mode, a, b, c, z0, z1, D, SPEED.get(i, 1.0))
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: solar arrays and the Earth (Pesquet's chest camera)
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    video("send.mp4", "sw", "vid", 53.8, .45, .50, 1.00, 1.06, D)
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
name = "space-snaps-short-22.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
