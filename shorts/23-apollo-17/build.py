# Space Snaps Short 23: The Last Time Humans Walked on the Moon (Apollo 17)  (based on Short 19 build.py)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: NASA Hasselblad scans from images.nasa.gov (AS17-134-20384, as17-134-20476, as17-147-22526, as17-140-21496,
#               as17-137-20990, as17-137-20979, as17-148-22727) and two cuts from NASA's "Apollo 17 16mm onboard film" (DVIDS 176371):
#               film_lm.mp4 (1118 s +24 s: LM Challenger in lunar orbit), film_orbit.mp4 (4290 s +40 s: the Moon from orbit)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"flag": f"{C}/AS17-134-20384.jpg", "cernan": f"{C}/as17-134-20476.jpg", "drive": f"{C}/as17-147-22526.jpg",
       "boulder": f"{C}/as17-140-21496.jpg", "orange": f"{C}/as17-137-20990.jpg", "rover": f"{C}/as17-137-20979.jpg",
       "marble": f"{C}/as17-148-22727.jpg", "lm": f"{C}/film_lm.mp4", "orbit": f"{C}/film_orbit.mp4"}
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
    (0,  "flag",    "crop", .36, .38, .48, 1.00, 1.08),   # hook: Schmitt, the flag and the Earth above
    (1,  "lm",      "vid",   2.0, .36, .50, 1.00, 1.06),  # Apollo 17, December 1972: LM Challenger in lunar orbit (16mm film)
    (2,  "cernan",  "crop", .55, .55, .50, 1.00, 1.10),   # Cernan and Schmitt, three days
    (3,  "drive",   "crop", .40, .50, .55, 1.05, 1.12),   # moon-buggy, 22 miles (Cernan driving)
    (4,  "boulder", "crop", .25, .30, .60, 1.00, 1.10),   # Schmitt, the geologist, next to the boulder
    (5,  "orange",  "crop", .48, .48, .80, 1.20, 1.40),   # orange soil (push in)
    (7,  "rover",   "crop", .45, .45, .45, 1.00, 1.08),   # 250 pounds of Moon rocks (rover with sample bags)
    (8,  "marble",  "fit",  .50, .50, .50, 0.95, 1.05),   # the Blue Marble
    (10, "flag",    "crop", .62, .58, .50, 1.20, 1.30),   # Cernan's last words (the flag)
    (12, "orbit",   "vid",   0.0, .50, .50, 1.00, 1.06),  # no one has walked on the Moon since (the Moon from orbit, 16mm film)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(13)]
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
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-vf",
         f"fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, (si, src, mode, a, b, c, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if mode in ("vid", "rot"): video(out, src, mode, a, b, c, z0, z1, D)
        else: still(out, src, a, b, c, z0, z1, D, mode)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: Schmitt, the flag and the Earth (wide)
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    still("send.mp4", "flag", .45, .45, .50, 1.00, 1.05, D)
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
name = "space-snaps-short-23.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
