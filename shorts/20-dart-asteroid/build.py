# Space Snaps Short 20: NASA Crashed a Spacecraft Into an Asteroid (DART)  (based on Short 19 build.py)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# voice.mp3 = voice_raw.mp3 with the long MiniMax pauses cut to 0.4 s (trim_pauses.py)
# needs clips/: dart-replay.mp4 (NASA/JHUAPL DRACO impact replay), heic2302a.mp4 (Hubble movie of the debris),
#               draco-penult.png (last complete image), draco-all.png (whole Dimorphos), draco-both.png (Didymos + Dimorphos)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"replay": f"{C}/dart-replay.mp4", "hubble": f"{C}/heic2302a.mp4",
       "last": f"{C}/draco-penult.png", "all": f"{C}/draco-all.png", "both": f"{C}/draco-both.png"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)
# video: (seg, src, "vid"|"rot", source start, cx, cy, z0, z1, slow)  - slow = playback stretch (1 = as released)
#   rot: source turned 90° clockwise (Hubble: the debris tail then runs down the 9:16 frame; timestamps fall outside the crop)
SHOTS = [
    (0, "replay", "vid", 24.0, .48, .50, 1.30, 1.10, 1.25),  # not CGI / final seconds / on purpose: Dimorphos grows, surface (ends before the red partial frame)
    (4, "replay", "vid",  0.0, .45, .55, 1.00, 1.12, 1.0),   # 7 million miles, 14,000 mph: Didymos + tiny Dimorphos
    (6, "last",   "crop", .50, .52, .50, 1.00, 1.15),        # last complete image, 2 s before impact
    (7, "hubble", "rot",  0.0, .50, .42, 1.25, 1.35, 1.0),   # Hubble: debris cone -> tail
    (8, "both",   "crop", .27, .30, .55, 1.00, 1.06),        # result: orbit around the bigger partner, -32 minutes
    (10, "all",   "crop", .55, .53, .52, 1.00, 1.10),        # first time humans changed an asteroid's motion
    (11, "hubble", "rot", 11.0, .50, .42, 1.25, 1.32, 1.0),  # no threat / could save us: the long tail
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(14)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def still(out, src, cx0, cx1, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
    vf = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
          f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))',setsar=1,{GRADE},unsharp=5:5:0.25")
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src], "-vf", vf,
         "-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])

def video(out, src, mode, ss, cx, cy, z0, z1, slow, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    if mode == "rot":   # rotated 1080p is exactly 1080x1920: scale on width, centre on the asteroid
        geo = (f"transpose=1,scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='(iw-1080)/2':y='max(0,min(ih-1920,ih*{cy}-960))'")
    else:
        geo = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))'")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D / slow + 0.5, 3)), "-i", SRC[src], "-vf",
         f"setpts={slow}*PTS,fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, sh in enumerate(SHOTS):
    si, src, mode = sh[:3]
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if mode in ("vid", "rot"): video(out, src, mode, *sh[3:], D)
        else: still(out, src, *sh[3:], D)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: the two asteroids on DART's approach
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    video("send.mp4", "replay", "vid", 8.0, .46, .55, 1.05, 1.15, 1.0, D)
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
name = "space-snaps-short-20.mp4"
if not os.path.exists("topshade.png"):   # soft dark gradient behind the big text (readable on the bright asteroid surface)
    import numpy as np
    from PIL import Image
    a = np.clip(1 - np.arange(3840) / 1250, 0, 1) ** 1.6 * 150
    rgba = np.zeros((3840, 2160, 4), np.uint8); rgba[..., 3] = a[:, None].astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save("topshade.png")
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-loop", "1", "-i", "topshade.png", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos[up];[up][3:v]overlay=shortest=1:format=auto,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
