# Space Snaps Short 30: There's a Giant Hexagon on Saturn  (based on Short 29 build.py, original formula)
# usage: python3 build.py voice.mp3      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/: NASA/JPL photojournal PIA17652, PIA18274, PIA14646, PIA21611, PIA21327, PIA14946, PIA17653 (Cassini)
#               and PIA14944.mp4 (NASA/JPL "Saturn's hexagon / hurricane" movie, Cassini images + Hurricane Rita from orbit)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"color": f"{C}/PIA17652.jpg", "pole": f"{C}/PIA18274.jpg", "rings": f"{C}/PIA14646.jpg", "pair": f"{C}/PIA21611.jpg",
       "bw": f"{C}/PIA21327.jpg", "eye": f"{C}/PIA14946.jpg", "ir": f"{C}/PIA17653.jpg", "movie": f"{C}/PIA14944.mp4"}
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
    (0,  "color", "fit",  .50, .50, .50, 1.55, 1.70),   # hook: the hexagon in colour (Cassini, false colour)
    (1,  "movie", "vfit", 14.3, .50, 1.0, 2.70, 2.85),  # six straight sides (Cassini movie of the hexagon)
    (3,  "pole",  "crop", .50, .50, .38, 1.00, 1.08),   # over the north pole (Saturn, hexagon, rings)
    (4,  "movie", "vfit", 18.1, .50, 1.0, 2.70, 2.85),  # two Earths fit inside (NASA scale overlay)
    (7,  "rings", "crop", .40, .45, .55, 1.00, 1.08),   # Voyager, early 1980s (Cassini b/w)
    (8,  "pair",  "crop", .74, .74, .50, 1.00, 1.08),   # still there decades later (Cassini 2016)
    (10, "bw",    "crop", .60, .64, .60, 1.60, 1.75),   # jet stream ~200 mph
    (12, "movie", "vid",  64.0, .50, .50, 1.00, 1.06),  # the hurricane in the middle (Cassini movie, false colour)
    (14, "eye",   "crop", .55, .55, .47, 1.70, 2.00),   # eye 20x wider (push in)
    (16, "movie", "vid",  81.0, .52, .50, 1.00, 1.05),  # a hurricane on Earth (Hurricane Rita from orbit)
    (17, "movie", "vfit", 41.0, .50, 1.0, 2.70, 2.85),  # spinning for decades (Cassini movie of the storm turning)
    (19, "ir",    "fit",  .50, .50, .50, 1.40, 1.55),   # scientists still don't know why (Cassini infrared)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(20)]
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
    if isinstance(cx, tuple): cx = f"({cx[0]}+({cx[1]}-{cx[0]})*t/{D})"
    if mode == "vfit":   # keep the top cy of the frame (caption off), across the width at zoom z, centred on black
        fc = (f"color=c=black:s=1080x1920:r={FPS}:d={D}[bg];[0:v]fps={FPS},crop=iw:ih*{cy}:0:0,"
              f"scale=w='trunc(1080*{zz}/2)*2':h=-2:eval=frame:flags=lanczos[fg];"
              f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2':eval=frame:shortest=1,setsar=1,{GRADE},unsharp=5:5:0.3")
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(round(D + 0.5, 3)), "-i", SRC[src], "-filter_complex", fc,
             "-t", str(D), "-r", str(FPS)] + ENC + [out])
        return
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
        if mode in ("vid", "rot", "vfit"): video(out, src, mode, a, b, c, z0, z1, D)
        else: still(out, src, a, b, c, z0, z1, D, mode)
        print("shot", i, src, D, flush=True)
    files.append(out)
D = round(END - V[-1], 3)   # end card: the hexagon in colour
if not (os.environ.get("REUSE") and os.path.exists("send.mp4")):
    still("send.mp4", "color", .50, .50, .50, 1.00, 1.04, D, "fit")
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
name = "space-snaps-short-30.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
