# Space Snaps Short 18: This Is Real Footage From the Surface of Titan  (based on Short 17 build.py)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: pia07232.png (Huygens colour surface), pia14602.png + pia06230.png (Cassini), pia17470.png (Cassini VIMS lakes),
#               disr_movie.mp4 (ESA DISR movie, real), huygens_experience.mov (ESA animation based on real data)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"surface": f"{C}/surface_crop.png", "haze": f"{C}/pia14602.png", "titan": f"{C}/pia06230.png", "lakes": f"{C}/pia17470.png",
       "disr": f"{C}/disr_movie.mp4", "anim": f"{C}/huygens_experience.mov"}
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
SHOTS = [   # still: (seg, src, crop|fit, cx0, cx1, cy, z0, z1)   video: (seg, src, "vid"|"disr", source start, source seconds, cx, z0, z1)
    (0, "surface", "crop", .50, .50, .55, 1.15, 1.25),     # hook: real colour photo of the landing site
    (1, "haze",    "crop", .50, .50, .50, 1.00, 1.10),     # 2005, orange haze, 700 million miles
    (2, "disr",    "disr", 96.0, 110.0, 0, 1.00, 1.06),    # under a parachute, taking pictures (real DISR time-lapse)
    (4, "titan",   "crop", .50, .50, .50, 1.00, 1.08),     # bigger than Mercury
    (5, "lakes",   "crop", .52, .52, .30, 1.20, 1.35),     # -290 F, rain, rivers, lakes of methane (northern lakes)
    (7, "anim",    "vid",  31.0, 25.0, .55, 1.00, 1.05),   # touchdown on wet sand and ice pebbles (ESA animation)
    (8, "surface", "crop", .50, .50, .80, 1.35, 1.50),     # data for more than an hour (the pebbles)
    (9, "anim",    "vid",   2.0, 16.0, .50, 1.00, 1.06),   # farthest landing in history (ESA animation, wide)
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

def video(out, src, mode, ss, sd, cx, z0, z1, D):
    k = D / sd; zz = f"({z0}+({z1}-{z0})*t/{D})"
    if mode == "disr":   # only the round camera view (no instrument panels): crop the 410 px circle, mask the corners, centre on black
        geo = ("crop=410:410:232:65,geq=lum='if(gt(hypot(X-205,Y-205),202),0,lum(X,Y))':cb='if(gt(hypot(X-205,Y-205),202),128,cb(X,Y))':cr='if(gt(hypot(X-205,Y-205),202),128,cr(X,Y))',"
               f"scale=w='trunc(1040*{zz}/2)*2':h=-2:eval=frame:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black")
        fr = 30
    else:                # landscape animation: vertical crop with slow push-in
        geo = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='(ih-1920)/2'")
        fr = 25
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(sd + 0.5, 3)), "-i", SRC[src], "-vf",
         f"setpts={k:.4f}*PTS,fps={fr},{geo},setsar=1,{GRADE},framerate=fps={FPS}:interp_start=0:interp_end=255:scene=100,unsharp=5:5:0.3",
         "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, (si, src, mode, cx0, cx1, cy, z0, z1) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if mode in ("vid", "disr"): video(out, src, mode, cx0, cx1, cy, z0, z1, D)
        else: still(out, src, mode, cx0, cx1, cy, z0, z1, D)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: Cassini view of Titan, slow push-in
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    still("send.mp4", "haze", "crop", .50, .50, .50, 1.10, 1.18, D)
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
name = "space-snaps-short-18.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
