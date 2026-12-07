# Space Snaps Short 27: Voyager 1 went quiet again  (based on Short 26 build.py, 7 Dec 2026)
# usage: python3 build.py voice.flac      (REUSE=1 keeps rendered shots and only redoes the mix)
# needs clips/ (all NASA, public domain):
#   SVS 15120 "How Far Away Is Voyager 1? One Light-Day, Explained" (svs.gsfc.nasa.gov/15120) – ANIMATION:
#     15120_VoyagerBeauty_S0[1-5]_1080.mp4, 15120_VoyagerLightDay_01/02/03_*_1080.mp4, 15120_VoyagerLightDay_Extra_Voyager_360_1080.mp4
#   team.mp4  JPL-20240425-VOYAGEf-0001 "Voyager 1 Team Reacts to Receiving Engineering Data From Spacecraft" (REAL, 20 Apr 2024)
#   PIA21747.jpg Voyager 1 launch, 5 Sep 1977 (REAL PHOTO) · PIA23682.jpg DSS-43, 70 m dish, DSN Canberra (REAL PHOTO)
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"b1": f"{C}/15120_VoyagerBeauty_S01_1080.mp4", "b2": f"{C}/15120_VoyagerBeauty_S02_1080.mp4",
       "b3": f"{C}/15120_VoyagerBeauty_S03_1080.mp4", "b4": f"{C}/15120_VoyagerBeauty_S04_1080.mp4",
       "b5": f"{C}/15120_VoyagerBeauty_S05_1080.mp4",
       "sig": f"{C}/15120_VoyagerLightDay_01_Launch_from_Earth_clean_1080.mp4",
       "orbit": f"{C}/15120_VoyagerLightDay_02_Orbit_Exit_1080.mp4",
       "beam": f"{C}/15120_VoyagerLightDay_03_Earth_to_Moon_to_Neptune_WithVoyager_1080.mp4",
       "v360": f"{C}/15120_VoyagerLightDay_Extra_Voyager_360_1080.mp4",
       "team": f"{C}/team.mp4", "launch": f"{C}/PIA21747.jpg", "dsn": f"{C}/PIA23682.jpg"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.05:saturation=1.06,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)
FULL = None

# still: (seg, src, "crop", cx0, cx1, cy, z0, z1)   video: (seg, src, "vid", source start, rect, cx, cy, z0, z1)
SHOTS = [
    (0,  "b2",    "vid",  12.0, FULL, .50, .50, 1.00, 1.08),   # hook: Voyager silhouette against the Milky Way
    (1,  "b1",    "vid",   7.0, FULL, .52, .55, 1.10, 1.00),   # it just went quiet: tiny Voyager drifting
    (2,  "launch","crop",  .50, .50, .45, 1.00, 1.10),         # launched in 1977 (REAL PHOTO)
    (3,  "orbit", "vid",  24.0, FULL, .30, .50, 1.00, 1.06),   # one light-day away: path out of the solar system
    (4,  "beam",  "vid",  40.0, FULL, .72, .50, 1.00, 1.06),   # 16 billion miles: the light beam reaching Voyager
    (5,  "b4",    "vid",   2.0, FULL, .40, .50, 1.00, 1.08),   # gone quiet before
    (6,  "b3",    "vid",   1.0, FULL, .40, .50, 1.00, 1.10),   # 2023 nonsense: the golden record side of the bus
    (8,  "b2",    "vid",   0.5, FULL, .40, .35, 1.00, 1.10),   # one memory chip had died
    (9,  "b5",    "vid",   9.0, FULL, .45, .60, 1.00, 1.06),   # can't send a repairman: Voyager and the far-away Sun
    (10, "team",  "vid",   0.0, FULL, .35, .50, 1.00, 1.06),   # engineers (REAL, the Voyager team)
    (11, "v360",  "vid",   4.0, FULL, .50, .50, 1.00, 1.04),   # code cut into pieces, moved around the chip
    (12, "sig",   "vid",   4.0, FULL, .40, .40, 1.00, 1.06),   # they sent the fix: signal from Earth
    (13, "dsn",   "crop",  .36, .36, .40, 1.00, 1.10),         # waited two days: DSS-43 Canberra (REAL PHOTO)
    (14, "team",  "vid",  17.5, FULL, .45, .50, 1.00, 1.05),   # April 20, 2024
    (15, "team",  "vid",  25.0, FULL, .55, .50, 1.00, 1.04),   # it answered: arms up (REAL)
    (16, "b1",    "vid",   1.0, FULL, .45, .55, 1.00, 1.08),   # since Nov 14 the data stopped again
    (17, "b4",    "vid",   9.0, FULL, .40, .50, 1.00, 1.06),   # radio still hums
    (18, "b5",    "vid",  17.0, FULL, .45, .60, 1.00, 1.06),   # but no data
    (19, "beam",  "vid",  43.0, FULL, .72, .50, 1.00, 1.06),   # every question takes two days
    (20, "b2",    "vid",   9.0, FULL, .50, .50, 1.00, 1.00),   # outro: back toward the hook frame (loop)
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]]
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
    D = round((V[i + 1] if i + 1 < len(V) else END) - V[i] + (X if i + 1 < len(V) else 0), 3); out = f"s{i:02d}.mp4"
    if not (os.environ.get("REUSE") and os.path.exists(out)):
        if sh[2] == "vid": video(out, sh[1], *sh[3:], D)
        else: still(out, sh[1], *sh[3:], D)
        print("shot", i, sh[1], D, flush=True)
    files.append(out)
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
name = "space-snaps-short-27.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur)
