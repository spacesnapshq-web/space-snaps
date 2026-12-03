# Space Snaps Short 17: Real Helmet Cam Footage From a Spacewalk  (based on Short 16 build.py)
# usage: python3 build.py [voice.mp3]     no mp3 = silent preview with estimated timings (segs.json)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
K = f"{W}/../../kit/space-snaps-kit"
C = f"{W}/clips"
MP3 = sys.argv[1] if len(sys.argv) > 1 else None
PREVIEW = MP3 is None
SRC = {"hd": f"{C}/hd.mp4",                                   # NASA JSC "Spacewalks in HD 2020-2021" (720p60 helmet cams)
       "foot": f"{C}/iss061e064798.jpg", "sun": f"{C}/iss063e052528.jpg",
       "tether": f"{C}/iss061e065379.jpg", "selfie": f"{C}/iss064e042327.jpg"}
NATIVE = {"hd"}   # 60 fps sources: no frame interpolation, sd = 0 means real time
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.06:saturation=1.08,vignette=angle=PI/5"
segs = json.load(open("segs.json"))

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# shot = (first seg index, src, start, source seconds, mode, cx0, cx1, z0, z1, extra)
SHOTS = [   # real NASA footage. video "crop": ss = start, sd = source seconds (0 = real time), cx = horizontal centre, z0->z1 push
    (0,  "hd", 19.5, 0, "crop", .62, .60, 1.00, 1.06, ""),         # helmet cam: astronaut on the station, Earth below
    (2,  "foot", .50, 0, "still", .40, .42, 1.00, 1.07, ""),       # Andrew Morgan's boot, Earth 400 km below (photo)
    (4,  "hd", 133.0, 0, "crop", .45, .45, 1.00, 1.05, ""),        # helmet-cam selfie
    (6,  "hd", 89.0, 0, "crop", .55, .50, 1.00, 1.04, ""),         # Earth + solar arrays
    (8,  "sun", .45, 0, "still", .45, .45, 1.00, 1.06, ""),        # sunrise over Earth (Cassidy, photo)
    (10, "hd", 238.0, 0, "crop", .45, .45, 1.00, 1.04, ""),        # bright sunlit Earth
    (12, "hd", 189.0, 0, "crop", .45, .45, 1.00, 1.04, ""),        # darker side
    (13, "tether", .50, 0, "still", .52, .50, 1.00, 1.07, ""),     # Morgan tethered to the ISS (photo)
    (15, "hd", 266.0, 0, "crop", .35, .35, 1.00, 1.05, ""),        # selfie, Earth behind
]
V = [0.0] + [round(segs[s[0]][0] + LEAD - 0.25, 2) for s in SHOTS[1:]]
V.append(round(segs[-1][0] + LEAD - 0.25, 2))                  # end card
END = round(segs[-1][1] + LEAD + 0.6, 2)   # short end card: ~0.6 s after the last word (less swipe-away)

files = []
for i, (si, src, ss, sd, mode, cx0, cx1, z0, z1, ex) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3)
    out = f"s{i:02d}.mp4"
    redo = str(i) in os.environ.get("REDO", "").split(",")
    if os.path.exists(out) and not redo:
        files.append(out); continue
    if mode == "still":   # full-resolution real photo, slow push-in (sharper and wider than the pan video)
        zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[src], "-vf",
             f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='max(0,min(ih-1920,ih*{ss}-960))',"
             f"setsar=1,{GRADE},unsharp=5:5:0.25", "-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])
        files.append(out); print("shot", i, src, D, flush=True); continue
    if src.startswith("anim:"):
        sc = src[5:]; fr = round(D * FPS)
        run(["python3", "-I", f"{W}/rain.py", sc, str(fr), f"fr_{sc}", str(FPS)])
        vf = [GRADE]
        if ex == "shake":
            vf.append("pad=1140:1980:30:30,crop=1080:1920:30+20*sin(t*65)*between(t\\,0\\,0.9)*(0.9-t)/0.9:30+16*cos(t*79)*between(t\\,0\\,0.9)*(0.9-t)/0.9")
        vf.append(f"fade=t=in:st=0:d=0.01")
        run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"fr_{sc}/%04d.png", "-frames:v", str(fr),
             "-vf", ",".join(vf), "-r", str(FPS)] + ENC + [out])
    else:
        if sd == 0: sd = D
        k = D / sd
        zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
        if mode == "win":     # vertical 1080x1920 source: keep rows a..b (cx0/cx1 = a/b), push in z0->z1
            ra, rb = cx0, cx1; f = 1 / (rb - ra)
            geo = (f"scale=w=-2:h='trunc(1920*{f}*{zz}/2)*2':eval=frame:flags=lanczos,"
                   f"crop=1080:1920:x='(iw-1080)/2':y='ih*{ra}+(ih*{rb - ra}-1920)/2'")
        elif mode == "crop":
            geo = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
                   f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='(ih-1920)/2'")
        else:
            geo = (f"scale=w='trunc(2160*{zz}/2)*2':h=-2:eval=frame:flags=lanczos,"
                   f"crop=1080:'min(ih,1920)':x='(iw-1080)/2':y='(ih-min(ih,1920))/2',pad=1080:1920:0:(oh-ih)/2:black")
        nat = src in NATIVE and abs(k - 1) < 1e-6
        vf = ([f"fps={FPS}"] if nat else [f"setpts={k:.4f}*PTS", "fps=25"]) + [geo, "setsar=1", GRADE]
        if ex == "deep":      # sinking: darker and colder, small shake as the pressure hits
            vf += [f"eq=brightness='-0.12*t/{D}':saturation=1.15:eval=frame",
                   "pad=1140:1980:30:30,crop=1080:1920:30+18*sin(t*65)*between(t\\,0\\,0.9)*(0.9-t)/0.9:30+14*cos(t*79)*between(t\\,0\\,0.9)*(0.9-t)/0.9"]
        vf += ([] if nat else [f"framerate=fps={FPS}:interp_start=0:interp_end=255:scene=100"]) + ["unsharp=5:5:0.45"]
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(sd + 0.3), "-i", SRC[src], "-vf", ",".join(vf),
             "-t", str(D), "-r", str(FPS)] + ENC + [out])
    files.append(out); print("shot", i, src, D, flush=True)

# end card: real footage (no drawn planet), slow push-in + "Follow Space Snaps"
ENDCARD = ("hd", 310.0, .50, 1.00, 1.05)   # solar array over Earth   # (src, start, cx, z0, z1); None = old drawn planet_v.png
D = round(END - V[-1], 3); fr = round(D * FPS)
if ENDCARD:
    esrc, ess, ecx, ez0, ez1 = ENDCARD
    zz = f"({ez0}+({ez1}-{ez0})*t/{D})"
    geo = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
           f"crop=1080:1920:x='max(0,min(iw-1080,iw*{ecx}-540))':y='(ih-1920)/2'")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ess), "-t", str(D + 0.3), "-i", SRC[esrc], "-vf",
         f"fps={FPS},{geo},setsar=1,{GRADE},unsharp=5:5:0.45",
         "-t", str(D), "-r", str(FPS)] + ENC + ["send.mp4"])
else:
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{K}/assets/planet_v.png", "-vf",
         f"scale=1080:1920,zoompan=z='1.10+0.08*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps={FPS},fade=t=in:st=0:d=0.3,{GRADE}",
         "-t", str(D)] + ENC + ["send.mp4"])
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
name = "space-snaps-short-17-preview.mp4" if PREVIEW else "space-snaps-short-17.mp4"
if PREVIEW:   # 1080p, music only (no voice yet)
    run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", "music.wav", "-filter_complex",
         "[0:v]subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];[1:a]volume=0.6,alimiter=limit=0.95[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-t", str(dur), "-movflags", "+faststart", name])
else:         # final: 4K upscale, captions burned in at 4K, voice + ducked music
    run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
         "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
         "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
         "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
         "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
