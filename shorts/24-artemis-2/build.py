# Space Snaps Short 24: Real Footage From the Artemis II Moon Mission  (based on Short 23 build.py)
# usage: python3 build.py voice.flac      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/ (all NASA, images.nasa.gov): liftoff.mp4 (art002m1200912222_Liftoff_1), climb.mp4 (art002m1200912237_SAJ-Jettison),
#   launch.mp4 (KSC-04012026-C4829, from 30 s, 50 s), reentry.mp4 (GP011149, 0-45 s), reentry_chutes.mp4 (GP011149, from 560 s, 110 s),
#   chutes.mp4 ("A2 chutes to splashdown"), splash.mp4 (KSC-20260410-...GSS_Visual_60fps-M19183, from 150 s, 27 s),
#   photos art002e012632, art002e021278, art002e009301, art002e021219, art002e009287 (.jpg); topshade.png (top gradient, see script.md)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"liftoff": f"{C}/liftoff.mp4", "climb": f"{C}/climb.mp4", "launch": f"{C}/launch.mp4", "reentry": f"{C}/reentry.mp4",
       "rchutes": f"{C}/reentry_chutes.mp4", "chutes": f"{C}/chutes.mp4", "splash": f"{C}/splash.mp4",
       "farside": f"{C}/art002e012632.jpg", "earthset": f"{C}/art002e021278.jpg", "eclipse": f"{C}/art002e009301.jpg",
       "earthfar": f"{C}/art002e021219.jpg", "tiny": f"{C}/art002e009287.jpg"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)   video: (seg, src, "vid"|"rot", source start, cx, cy, z0, z1)
#   rot: turned 90 deg clockwise first (the Orion camera looks down the rocket; this puts the ground at the bottom)
SHOTS = [
    (0,  "liftoff",  "rot", 21.0, .50, .62, 1.10, 1.18),  # hook: liftoff seen from Orion's own camera
    (1,  "launch",   "vid", 22.0, .49, .50, 1.00, 1.08),  # April 2026, lifts off (ground camera, slow motion)
    (3,  "liftoff",  "rot", 38.0, .50, .62, 1.05, 1.12),  # first people to the Moon since 1972 (the pad falls away)
    (4,  "climb",    "vid", 21.0, .62, .50, 1.00, 1.06),  # after two minutes the boosters fall away
    (6,  "farside",  "crop", .45, .55, .45, 1.00, 1.10),  # the far side of the Moon
    (7,  "earthset", "crop", .55, .53, .40, 1.15, 1.30),  # Earthset
    (8,  "eclipse",  "crop", .41, .41, .47, 1.00, 1.10),  # solar eclipse
    (10, "earthfar", "crop", .45, .40, .40, 1.00, 1.10),  # 252,756 miles from Earth
    (11, "tiny",     "crop", .30, .28, .30, 1.30, 1.38),  # farther than any humans (a tiny Earth over the Moon's edge)
    (12, "reentry",  "vidt",  0.0, .45, .50, 1.00, 1.08),  # reentry, 39x the speed of sound (plasma glow at the window)
    (13, "reentry",  "vidt", 24.0, .45, .50, 1.05, 1.12),  # over 4,000 F outside
    (14, "rchutes",  "vid", 40.0, .30, .50, 1.00, 1.06),  # three parachutes
    (15, "chutes",   "vid",  7.9, .40, .50, 1.00, 1.05),  # splash in the Pacific
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(16)]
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
D = round(END - V[-1], 3)   # end card: Orion in the Pacific under its parachutes (aerial)
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    video("send.mp4", "splash", "vid", 14.0, .55, .55, 1.25, 1.32, D)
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
name = "space-snaps-short-24.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
