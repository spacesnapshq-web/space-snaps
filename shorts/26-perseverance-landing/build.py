# Space Snaps Short 26: How NASA Landed a Car on Mars  (based on Short 25 build.py; story version, 7 Dec 2026)
# usage: python3 build.py voice.flac      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: landing.mp4 (NASA/JPL "Perseverance Rover's Descent and Touchdown on Mars: Onboard Camera Views",
#   JPL-20210222-M2020f-0001, 3840x2160, images.nasa.gov ~orig.mp4), edl_anim.mp4 (NASA/JPL "Mars 2020 Perseverance Rover
#   Landing Animations", JPL-20201221-M2020f-0002 – ANIMATION), PIA24270.jpg (HiRISE photo of Perseverance under its parachute)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"land": f"{C}/landing.mp4", "anim": f"{C}/edl_anim.mp4", "hirise": f"{C}/PIA24270.jpg"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

# panels inside landing.mp4 (3840x2160; the NASA video shows several camera views side by side)
FULL = None
LEFT30 = (0, 279, 1911, 1536)       # "30% speed" panel (parachute deploy)
RIGHTRT = (1920, 279, 1920, 1536)   # "real time" panel (parachute open)
GROUND = (840, 0, 2266, 1807)       # down-look camera (descent stage) during the descent
COLUMN = (279, 0, 1392, 2151)       # left column during sky crane: up-look at descent stage + down-look at rover
DUST = (1834, 295, 1784, 1430)      # right panel during sky crane: rover down-look camera, dust

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)   video: (seg, src, "vid", source start, rect, cx, cy, z0, z1)
SHOTS = [
    (0,  "hirise", "crop", .82, .82, .26, 1.35, 1.50),           # hook: real HiRISE photo, the parachute inset
    (1,  "hirise", "crop", .78, .55, .28, 1.00, 1.00),           # no one on Earth could help: pan out to the wide photo
    (2,  "anim",   "vid",  27.0, FULL, .50, .50, 1.00, 1.08),    # radio takes 11 minutes: spacecraft approaching Mars (ANIMATION)
    (3,  "anim",   "vid",  33.0, FULL, .45, .50, 1.00, 1.08),    # when NASA heard… already on the ground / or in pieces (ANIMATION)
    (5,  "anim",   "vid",  47.0, FULL, .50, .50, 1.00, 1.06),    # 12,000 mph: streak in the Martian sky (ANIMATION)
    (6,  "anim",   "vid",  50.0, FULL, .60, .50, 1.00, 1.08),    # heat shield glowing (ANIMATION)
    (7,  "land",   "vid",  14.5, LEFT30, .55, .50, 1.00, 1.06),  # parachute bursts open (30% speed panel)
    (8,  "land",   "vid",  80.0, GROUND, .72, .50, 1.00, 1.08),  # crater full of cliffs
    (9,  "land",   "vid",  33.0, GROUND, .50, .50, 1.00, 1.06),  # the rover looked down: heat shield falls away, first look
    (10, "land",   "vid", 140.0, GROUND, .50, .50, 1.00, 1.12),  # matched the ground to a map
    (11, "land",   "vid", 156.0, GROUND, .50, .50, 1.00, 1.10),  # steered itself to a safe spot
    (12, "land",   "vid", 171.0, COLUMN, .50, .50, 1.00, 1.04),  # rockets fired
    (13, "land",   "vid", 174.0, COLUMN, .50, .50, 1.00, 1.05),  # sky crane lowers the rover on cables
    (14, "land",   "vid", 182.0, COLUMN, .50, .55, 1.00, 1.04),  # touchdown
    (15, "land",   "vid", 193.0, FULL,   .50, .50, 1.00, 1.05),  # 11 minutes later: the room exploded (JPL mission control)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(16)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

def still(out, src, cx0, cx1, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
    vf = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
          f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))',setsar=1,{GRADE},unsharp=5:5:0.25")
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src], "-vf", vf,
         "-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])

def video(out, src, ss, rect, cx, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    pre = f"crop={rect[2]}:{rect[3]}:{rect[0]}:{rect[1]}," if rect else ""
    geo = (f"{pre}scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
           f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))'")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-vf",
         f"fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, sh in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if sh[2] == "vid": video(out, sh[1], *sh[3:], D)
        else: still(out, sh[1], *sh[3:], D)
        print("shot", i, sh[1], D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card = first frame again (loop): the HiRISE parachute inset
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    still("send.mp4", "hirise", .82, .82, .26, 1.35, 1.35, D)   # static, exactly frame 1 (a zoom here shifted the crop)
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
name = "space-snaps-short-26.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
