# Space Snaps Short 16: This Is the Real Sound of Two Black Holes Colliding  (based on Short 15 build.py)
# usage: python3 build.py voice.mp3
# needs clips/: ligo20160211v2.m4v (real signal + chirp), ligo20160211v3.m4v (SXS simulation), hanford.jpg, livingston.jpg
import subprocess, os, sys, json
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"
MP3 = sys.argv[1]
SRC = {"plot": f"{C}/ligo20160211v2.m4v", "sim": f"{C}/ligo20160211v3.m4v",
       "hanford": f"{C}/hanford.jpg", "livingston": f"{C}/livingston.jpg"}
FPS = 60; LEAD = 0.7; X = 0.5
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.06:saturation=1.08,vignette=angle=PI/5"
segs = json.load(open("segs.json"))
def CUT(i): return round(segs[i][0] + LEAD - 0.25, 2)
def VT(x): return round(x + LEAD, 2)          # voice time -> video time

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

# chirp windows (video time): the two long pauses in the voice
CH1 = (VT(segs[0][1]), CUT(1)); CH2 = (VT(segs[10][1]), CUT(11))
PLOT_LIVE = 3.1      # in ligo20160211v2 the higher-pitched (audible) signal starts at 3.1 s; the plot redraws in sync
PLOT_FULL = 4.0      # frame where the chirp is fully drawn (used as still)
MERGE_SRC = 24.3     # SXS animation: the two black holes become one at ~24.3 s; credits from ~28.7 s

# shot = (first seg index, kind, params)
SHOTS = [
    (0,  "plot", CH1[0]),                                   # hook: real LIGO signal, goes live at chirp 1
    (1,  "sim", (0.0, 1.00, .47, 1.15, 1.22)),              # 2015, 1.3 billion years (two black holes orbiting)
    (3,  "sim", (7.5, 1.00, .47, 1.30, 1.42)),              # 30x the Sun
    (4,  "merge", None),                                     # merged into one, 3 Suns -> ripples
    (6,  "sim", (12.0, 1.00, .78, 1.00, 1.08)),             # more powerful than all the stars (star field side)
    (8,  "still", ("hanford", .55, .63, 1.00, 1.12)),       # detectors 2.5 miles long, less than a proton
    (9,  "plot", CH2[0]),                                   # turned into sound: chirp 2
    (11, "still", ("livingston", .47, .47, 1.05, 1.15)),    # Nobel Prize
]
V = [0.0] + [CUT(s[0]) for s in SHOTS[1:]] + [CUT(13)]
END = round(segs[-1][1] + LEAD + 0.6, 2)

def plot_geo():   # landscape plot as a band across the middle of the vertical frame
    return "scale=1200:-2:flags=lanczos,crop=1080:ih,pad=1080:1920:0:(oh-ih)/2:black"

merge_video = None
files = []
for i, (si, kind, p) in enumerate(SHOTS):
    D = round(V[i + 1] - V[i] + X, 3)
    out = f"s{i:02d}.mp4"
    if os.environ.get("REUSE") and os.path.exists(out) and kind != "merge":   # REUSE=1: keep rendered shots, redo the mix
        files.append(out); continue
    if kind == "plot":   # still of the full chirp until the gap, then the live redraw (in sync with the chirp audio)
        hold = round(p - V[i], 3); live = round(D - hold, 3)
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(PLOT_FULL), "-i", SRC["plot"], "-ss", str(PLOT_LIVE), "-t", str(live + 0.2),
             "-i", SRC["plot"], "-filter_complex",
             f"[0:v]trim=end_frame=1,loop=loop=-1:size=1,trim=duration={hold},fps={FPS},setpts=PTS-STARTPTS[a];"
             f"[1:v]fps={FPS},trim=duration={live},setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1[c];"
             f"[c]{plot_geo()},setsar=1,unsharp=5:5:0.3",
             "-t", str(D), "-r", str(FPS)] + ENC + [out])
    elif kind == "still":
        img, cx0, cx1, z0, z1 = p
        zz = f"({z0}+({z1}-{z0})*t/{D})"; cx = f"({cx0}+({cx1}-{cx0})*t/{D})"
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", SRC[img], "-vf",
             f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,crop=1080:1920:x='max(0,min(iw-1080,iw*{cx}-540))':y='(ih-1920)/2',"
             f"setsar=1,{GRADE},unsharp=5:5:0.25", "-t", str(D), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "14", "-pix_fmt", "yuv420p", "-an", out])
    else:                # SXS simulation (1080p landscape): vertical crop with slow push-in
        if kind == "merge":   # place the merger on "merged into one", stop before the credits
            m_at = VT(segs[4][1]) - 0.25 - V[i]; s0 = 22.41; k = (D - m_at) / (28.5 - MERGE_SRC)
            s0 = MERGE_SRC - m_at / k; ss, cx0, z0, z1 = s0, .47, 1.25, 1.45
            merge_video = round(V[i] + m_at, 2)
        else:
            ss, k, cx0, z0, z1 = p
        zz = f"({z0}+({z1}-{z0})*t/{D})"
        geo = (f"scale=w=-2:h='trunc(1920*{zz}/2)*2':eval=frame:flags=lanczos,"
               f"crop=1080:1920:x='max(0,min(iw-1080,iw*{cx0}-540))':y='(ih-1920)/2'")
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(round(ss, 3)), "-t", str(round(D / k + 0.3, 3)), "-i", SRC["sim"], "-vf",
             f"setpts={k:.4f}*PTS,fps=30,{geo},setsar=1,{GRADE},framerate=fps={FPS}:interp_start=0:interp_end=255:scene=100,unsharp=5:5:0.3",
             "-t", str(D), "-r", str(FPS)] + ENC + [out])
    files.append(out); print("shot", i, kind, D, flush=True)

# end card: the real signal again (still), slow push-in
D = round(END - V[-1], 3)
run(["ffmpeg", "-v", "error", "-y", "-ss", str(PLOT_FULL), "-i", SRC["plot"], "-vf",
     f"trim=end_frame=1,loop=loop=-1:size=1,fps={FPS},trim=duration={D},"
     f"scale=w='trunc(1200*(1+0.08*t/{D})/2)*2':h=-2:eval=frame:flags=lanczos,crop=1080:ih,pad=1080:1920:0:(oh-ih)/2:black,setsar=1",
     "-t", str(D), "-r", str(FPS)] + ENC + ["send.mp4"])
files.append("send.mp4")

inp = []
for f in files: inp += ["-i", f]
fc, last = [], "[0:v]"
for k in range(1, len(files)):
    o = f"[x{k}]"; fc.append(f"{last}[{k}:v]xfade=transition=fade:duration={X}:offset={V[k]}{o}"); last = o
run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", last] + ENC + ["video_raw.mp4"])
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "video_raw.mp4"],
                           capture_output=True, text=True).stdout)

env = dict(os.environ, MERGE=str(merge_video), CHIRPS=f"{CH1[0]}:{CH1[1]},{CH2[0]}:{CH2[1]}")
r = subprocess.run(["python3", "-I", f"{W}/music.py", str(dur), "music.wav", ",".join(f"{c:.2f}" for c in V[1:])], env=env)
if r.returncode: sys.exit(1)
run(["python3", "-I", f"{W}/subs.py", "segs.json", "subs.ass"])

# the real LIGO chirp (higher-pitched version), cut to each gap, placed in sync with the live plot
ch = []
for a, b in (CH1, CH2):
    L = round(b - a + 0.45, 3); ms = int(a * 1000)
    ch.append(f"atrim=start={PLOT_LIVE}:duration={L},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={L - 0.25}:d=0.25,"
              f"volume=0.75,adelay={ms}|{ms},apad")
name = "space-snaps-short-16.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", MP3, "-i", "music.wav", "-i", SRC["plot"], "-filter_complex",
     "[0:v]scale=2160:3840:flags=lanczos,subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter[v];"
     "[1:a]afade=t=in:st=0:d=0.04,adelay=700|700,apad,asplit=2[voice][vkey];[2:a]volume=0.6[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=280[duck];"
     "[3:a]asplit=2[c1][c2];"
     f"[c1]{ch[0]}[ch1];[c2]{ch[1]}[ch2];"
     "[duck][voice][ch1][ch2]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", name])
print("built", name, dur, "merge at", merge_video, "chirps", CH1, CH2)
