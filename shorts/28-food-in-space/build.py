# Space Snaps Short 28: Why There's No Bread in Space  (based on Short 26 build.py, 7 Dec 2026)
# usage: python3 build.py voice.flac      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/ (all NASA, public domain, images.nasa.gov):
#   what.mp4   "What Do Astronauts Eat In Space?" (2025, ~large.mp4, real ISS footage)
#   howto.mp4  jsc2025m000036 "How To Eat In Space" (2025, ~orig.mp4; only its ISS shots are used)
#   feast.mp4  jcs2022m000049 "Space to Ground: It's a Feast" (2022, ~orig.mp4; ISS crew meal)
#   s65-24729.jpg Gemini 3 crew insertion, 23 Mar 1965 · S65-18713.jpg Young & Grissom with Gemini 3 on USS Intrepid
#   s65-18733.jpg Grissom & Young in the recovery helicopter (all REAL PHOTOS)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"what": f"{C}/what.mp4", "howto": f"{C}/howto.mp4", "feast": f"{C}/feast.mp4",
       "ins": f"{C}/s65-24729.jpg", "duo": f"{C}/S65-18713.jpg", "heli": f"{C}/s65-18733.jpg"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2) if isinstance(i, int) else round(i + LEAD - 0.25, 2)
FULL = None

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)   video: (seg, src, "vid", source start, rect, cx, cy, z0, z1)
# seg may be a float = a cut inside a sentence (voice time). SLOW = {shot index: slow-motion factor}
SHOTS = [
    (0,  "ins",   "crop", .45, .45, .55, 1.00, 1.12),          # hook: Gemini 3 crew climbing in, 1965 (REAL PHOTO)
    (1,  "duo",   "crop", .36, .36, .40, 1.05, 1.15),          # John Young (left)
    (2,  "heli",  "crop", .30, .30, .45, 1.00, 1.08),          # his crewmate Gus Grissom (left)
    (3,  "what",  "vid",  19.0, FULL, .45, .50, 1.00, 1.06),   # crumbs floating: food drifting past an astronaut
    (4,  "duo",   "crop", .72, .40, .40, 1.00, 1.00),          # Congress grilled NASA: pan across both
    (5,  "what",  "vid",   7.1, FULL, .50, .50, 1.00, 1.06),   # crumbs don't fall: floating fruit
    (6,  "howto", "vid",  37.4, FULL, .45, .50, 1.00, 1.06),   # eyes and electronics: food pouch drifting on ISS
    (7,  "what",  "vid",  34.0, FULL, .55, .50, 1.00, 1.06),   # tortillas instead of bread
    (8,  "howto", "vid",  41.6, FULL, .50, .50, 1.00, 1.06),   # salt and pepper as a liquid: bottle on ISS
    (9,  "what",  "vid",  85.2, FULL, .40, .50, 1.00, 1.06),   # food tastes bland
    (10, "what",  "vid",  65.9, FULL, .45, .50, 1.00, 1.06),   # fluids drift up to your head
    (33.2, "feast", "vid", 28.6, FULL, .55, .50, 1.00, 1.06),  # like a stuffy nose: crew meal
    (11, "what",  "vid",  24.0, FULL, .40, .50, 1.00, 1.06),   # hot sauce on a tortilla
    (12, "what",  "vid",  82.3, FULL, .55, .50, 1.00, 1.05),   # here's the weird part
    (13, "what",  "vid",  73.3, FULL, .50, .50, 1.00, 1.08),   # how do you swallow: eating with a spoon
    (14, "what",  "vid",  78.0, FULL, .50, .50, 1.00, 1.08),   # throat squeezes the food down
    (15, "what",  "vid",  49.0, FULL, .45, .50, 1.00, 1.06),   # works even upside down
    (16, "what",  "vid",  58.2, FULL, .62, .50, 1.00, 1.06),   # gravity was never doing it: floating fruit at the window
    (17, "what",  "vid",  54.0, FULL, .50, .50, 1.00, 1.05),   # outro: crew dinner
]
SLOW = {3: 1.6, 5: 1.8, 6: 1.1, 7: 1.2, 8: 1.4, 15: 1.4, 17: 1.25, 14: 1.3}
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(segs[-1][1] + 0.35)]
END = round(segs[-1][1] + LEAD + 0.6 + 0.35, 2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

def still(out, src, cx0, cx1, cy, z0, z1, D):
    zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
    vf = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
          f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))',setsar=1,{GRADE},unsharp=5:5:0.25")
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src], "-vf", vf,
         "-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])

def video(out, src, ss, rect, cx, cy, z0, z1, D, sl=1.0):
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    pre = f"crop={rect[2]}:{rect[3]}:{rect[0]}:{rect[1]}," if rect else ""
    geo = (f"{pre}scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
           f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{cy}-960))'")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D / sl + 0.5, 3)), "-i", SRC[src], "-vf",
         f"setpts={sl}*PTS,fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.3", "-t", str(D), "-r", str(FPS)] + ENC + [out])

files = []
for i, sh in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if sh[2] == "vid": video(out, sh[1], *sh[3:], D, SLOW.get(i, 1.0))
        else: still(out, sh[1], *sh[3:], D)
        print("shot", i, sh[1], D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card = first frame again (loop): the 1965 crew photo
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    still("send.mp4", "ins", .45, .45, .55, 1.00, 1.00, D)   # static, exactly frame 1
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
name = "space-snaps-short-28.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
