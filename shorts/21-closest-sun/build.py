# Space Snaps Short 21: The Closest Images Ever Taken of the Sun  (based on Short 20 build.py)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# voice.mp3 = takes/voice-take-D-no-outro.mp3 (cut at 34.82 s, after the last sentence) + 0.62 s silence + the outro of Short 19 (its voice.mp3 from 35.47 s). Older takes in v1/ and takes/.
# needs clips/: wispr-sun.mp4 (NASA SVS 14865, Parker WISPR 25 Dec 2024, 4K; only the WISPR panel is used, not the drawn Sun icon),
#               so-camp21.mp4 (ESA "Zooming in on solar campfires"), so-hedge.mov (ESA "Solar Orbiter's space hedgehog"),
#               so-zoom.mov (ESA "Zooming into the Sun at perihelion"), so-camp.mp4 (ESA "Solar Orbiter sees 'campfires' on the Sun", 2020)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"camp20": f"{C}/so-camp.mp4", "parker": f"{C}/wispr-sun.mp4", "camp": f"{C}/so-camp21.mp4", "hedge": f"{C}/so-hedge.mov", "zoom": f"{C}/so-zoom.mov"}
PRE = {"parker": "crop=1770:1886:1036:142,",   # the WISPR panel inside NASA's 4K frame (leaves out the drawn Sun icon and "to scale")
       "camp": "crop=iw:trunc(ih*0.94/2)*2:0:0,"}   # leaves out ESA's timestamp line at the bottom
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# video: (seg, src, "vid"|"fit", source start, cx, cy, z0, z1, slow)  - slow = playback stretch (1 = as released)
#   fit: the whole frame scaled to the 1080 width on black (used for the full solar disc)
SHOTS = [
    (0, "parker", "vid", 0.0, .25, .55, 1.10, 1.20, 1.5),   # closest images ever: bright CME leaving the Sun (Parker WISPR)
    (1, "parker", "vid", 2.5, .45, .55, 1.15, 1.30, 1.75),   # straight through the outer atmosphere (Parker WISPR)
    (2, "zoom",   "vid", 0.5, .33, .50, 1.00, 1.08, 1.0),   # 3.8 million miles from the surface: glowing limb (Solar Orbiter FSI, 4K)
    (3, "camp",   "fit", 0.0, .50, .50, 1.00, 1.06, 1.0),   # football field: the whole Sun on black (Solar Orbiter FSI)
    (6, "hedge",  "vid", 2.0, .55, .45, 1.00, 1.08, 1.0),   # heat shield, 2,600 F: hot corona loops (Solar Orbiter HRIEUV)
    (7, "camp20", "vid", 90.0, .75, .30, 1.00, 1.10, 1.0),  # 430,000 mph: bright active region (ESA 2020 campfires video, 1:30-1:38, after the sensor artefact)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(9)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def video(out, src, mode, ss, cx, cy, z0, z1, slow, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    if mode == "fit":
        geo = (f"scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos,"
               f"pad=w='max(iw,1080)':h=1920:x='(ow-iw)/2':y='(oh-ih)/2':color=black,crop=1080:1920")
    else:
        geo = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))'")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D / slow + 0.5, 3)), "-i", SRC[src], "-vf",
         f"{PRE.get(src, '')}setpts={slow}*PTS,fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, sh in enumerate(SHOTS):
    si, src, mode = sh[:3]
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        video(out, src, mode, *sh[3:], D)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: Solar Orbiter close-up of the corona (campfire region)
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    video("send.mp4", "camp", "vid", 37.0, .50, .50, 1.00, 1.08, 1.0, D)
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
name = "space-snaps-short-21.mp4"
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
