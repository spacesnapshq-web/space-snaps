# Space Snaps Short 17: This Volcano Is 2.5 Times Taller Than Everest  (based on Short 15/16 build.py)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: pia00300.png (Viking mosaic), frost.png, se_flank_b.png, caldera_crop.png (red stereo channel of the 2004 HRSC caldera anaglyph = one real camera image), Mars Express, compare.png (graphic)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"viking": f"{C}/pia00300.png", "frost": f"{C}/frost.png", "flank": f"{C}/se_flank_b.png",
       "caldera": f"{C}/caldera_crop.png", "compare": f"{C}/compare.png"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.06:saturation=1.08,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# shot = (first seg index, src, mode, cx0, cx1, cy, z0, z1)
#   crop: fill the 9:16 frame (scale to height 1920*z), pan cx0->cx1, vertical centre cy
#   fit:  whole image across the width on a blurred copy of itself (to show the full volcano)
SHOTS = [
    (0, "viking",  "crop", .53, .53, .55, 1.00, 1.12),   # hook: the real photo, push in on the summit
    (2, "frost",   "fit",  .50, .50, .50, 1.00, 1.06),   # Olympus Mons, on Mars (whole volcano, morning frost)
    (3, "flank",   "crop", .30, .42, .45, 1.06, 1.12),   # 14 miles high: flank and lava flows
    (4, "compare", "crop", .50, .50, .50, 1.00, 1.04),   # 2.5x Everest (to-scale graphic)
    (5, "viking",  "fit",  .50, .50, .50, 1.00, 1.08),   # 370 miles wide, Arizona (whole volcano)
    (7, "flank",   "crop", .55, .60, .55, 1.55, 1.70),   # cliffs nearly 4 miles high (the scarp)
    (8, "caldera", "fit",  .50, .50, .50, 1.00, 1.08),   # crater almost 2 miles deep
    (9, "frost",   "crop", .50, .50, .48, 1.00, 1.15),   # real images from orbit
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(10)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def still(out, src, mode, cx0, cx1, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
    if mode == "crop":
        vf = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
              f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))',setsar=1,{GRADE},unsharp=5:5:0.25")
        inp = ["-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src]]
        cmd = ["-vf", vf]
    else:
        fc = (f"[0:v]split=2[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];"
              f"[b]scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos[fg];"
              f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2':eval=frame,setsar=1,{GRADE},unsharp=5:5:0.25")
        inp = ["-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src]]
        cmd = ["-filter_complex", fc]
    run(["ffmpeg", "-v", "error", "-y"] + inp + cmd + ["-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])

files = []
for i, (si, src, mode, cx0, cx1, cy, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        still(out, src, mode, cx0, cx1, cy, z0, z1, D); print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: the real Viking mosaic again, slow push-in
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    still("send.mp4", "viking", "crop", .53, .53, .55, 1.12, 1.20, D)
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
name = "space-snaps-short-17.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
