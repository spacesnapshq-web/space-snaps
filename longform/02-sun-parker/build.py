# Space Snaps long video 2: "NASA Flew Into the Sun. These Are the Images (Real Footage)"
# usage: python3 build.py            (REUSE=1 keeps rendered shots; ONLY=12,13 renders only those shots; PREVIEW=1 renders 960x540)
# needs: voice/voice.mp3, segs.json, shots.py, clips/ (see dl.sh and footage.md)
import subprocess, os, sys, json
from concurrent.futures import ThreadPoolExecutor
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W); sys.path.insert(0, W)
from shots import SRC, STILL, SHOTS, GAPS, TAIL

PREVIEW = bool(os.environ.get("PREVIEW"))
OW, OH = (960, 540) if PREVIEW else (1920, 1080)
FPS = 30; LEAD = 0.5
SH = "shots_preview" if PREVIEW else "shots"; os.makedirs(SH, exist_ok=True)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-an"]
GRADE = "eq=contrast=1.04:saturation=1.05"
segs = json.load(open("segs.json"))

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(" ".join(cmd)[:400]); print(r.stderr[-1500:]); raise SystemExit(1)

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)

# --- timeline: voice time -> video time (LEAD + inserted gaps) ---
def gap_points():   # (voice time where silence is inserted, seconds)
    return [((segs[i][1] + segs[i + 1][0]) / 2, g) for i, g in sorted(GAPS.items())]
def T(vt):
    return vt + LEAD + sum(g for at, g in gap_points() if at <= vt)
def CUT(i):
    return 0.0 if i == 0 else round(T(segs[i][0]) - 0.15, 3)

# --- voice with the inserted gaps ---
def build_voice(out):
    pts = gap_points(); parts, fc, t0 = [], [], 0.0
    for k, (at, g) in enumerate(pts):
        fc.append(f"[0:a]atrim={t0}:{at},asetpts=PTS-STARTPTS[v{k}];aevalsrc=0:d={g}:s=44100[g{k}]")
        parts += [f"[v{k}]", f"[g{k}]"]; t0 = at
    fc.append(f"[0:a]atrim=start={t0},asetpts=PTS-STARTPTS[v{len(pts)}]"); parts.append(f"[v{len(pts)}]")
    fc.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1,adelay={int(LEAD*1000)}[o]")
    run(["ffmpeg", "-v", "error", "-y", "-i", "voice/voice.mp3", "-filter_complex", ";".join(fc), "-map", "[o]",
         "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", out])

# --- one shot ---
def render(k):
    seg, src, ss, region, mode, cx, cy, z0, z1, slow, label = SHOTS[k]
    t0 = CUT(seg); t1 = CUT(SHOTS[k + 1][0]) if k + 1 < len(SHOTS) else END
    D = round(t1 - t0, 3); out = f"{SH}/s{k:03d}.mp4"
    if os.environ.get("REUSE") and os.path.exists(out) and str(k) not in os.environ.get("ONLY", "").split(","):
        return out
    if os.environ.get("ONLY") and str(k) not in os.environ["ONLY"].split(",") and os.path.exists(out):
        return out
    zz = f"({z0}+({z1}-{z0})*t/{D})"
    pre = f"crop={region[2]}:{region[3]}:{region[0]}:{region[1]}," if region else ""
    if mode == "fit":
        geo = (f"scale=w='trunc(min({OW},{OH}*iw/ih)*{zz}/2)*2':h=-2:eval=frame:flags=bicubic,"
               f"pad=w='max(iw,{OW})':h='max(ih,{OH})':x='(ow-iw)/2':y='(oh-ih)/2':color=black,"
               f"crop={OW}:{OH}:x='(iw-{OW})/2':y='(ih-{OH})/2'")
    else:   # cover: scale so the region covers the frame, then zoom and pan
        geo = (f"scale=w='trunc(max({OW},{OH}*iw/ih)*{zz}/2)*2':h=-2:eval=frame:flags=bicubic,"
               f"crop={OW}:{OH}:x='max(0,min(iw-{OW},iw*{cx}-{OW/2}))':y='max(0,min(ih-{OH},ih*{cy}-{OH/2}))'")
    vf = f"{pre}setpts={slow}*PTS,fps={FPS},{geo},setsar=1,{GRADE}"
    if src in STILL:
        inp = ["-loop", "1", "-framerate", str(FPS), "-t", str(D + 0.5), "-i", SRC[src]]
        vf = f"{pre}fps={FPS},{geo},setsar=1,{GRADE}"
    else:
        need = D / slow + 0.5; L = dur(SRC[src])
        if ss + need > L:   # loop very short clips (ping-pong would look odd: plain loop)
            inp = ["-stream_loop", "-1", "-ss", str(ss), "-i", SRC[src]]
        else:
            inp = ["-ss", str(ss), "-t", str(round(need, 3)), "-i", SRC[src]]
    run(["ffmpeg", "-v", "error", "-y"] + inp + ["-vf", vf, "-t", str(D), "-r", str(FPS)] + ENC + [out])
    print("shot", k, src, D, flush=True)
    return out

voice_w = "voice_full.wav"
build_voice(voice_w)
END = round(T(segs[-1][1]) + TAIL, 3)
print("video length", END)
with ThreadPoolExecutor(int(os.environ.get("JOBS", "3"))) as ex:
    files = list(ex.map(render, range(len(SHOTS))))
open(f"{SH}/list.txt", "w").write("".join(f"file '{os.path.basename(f)}'\n" for f in files))
raw = f"{SH}/video_raw.mp4"
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SH}/list.txt", "-c", "copy", raw])
cuts = [CUT(s[0]) for s in SHOTS]
json.dump({"cuts": cuts, "end": END, "segT": [[T(a), T(b), x] for a, b, x in segs], "lead": LEAD,
           "gaps": {str(i): [T(segs[i][1]), g] for i, g in GAPS.items()}}, open("timeline.json", "w"))
run(["python3", "-I", f"{W}/music.py", str(END), "music.wav", f"{W}/timeline.json"])
run(["python3", f"{W}/subs.py", "timeline.json", "subs.ass", str(OW), str(OH)])
name = "space-snaps-long-02-preview.mp4" if PREVIEW else "space-snaps-long-02.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-i", voice_w, "-i", "music.wav", "-filter_complex",
     "[0:v]subtitles=subs.ass:fontsdir=/usr/share/fonts/opentype/inter,fade=t=in:st=0:d=0.4,"
     f"fade=t=out:st={END-1.5}:d=1.5[v];"
     "[1:a]apad,asplit=2[voice][vkey];[2:a]volume=0.28[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium" if not PREVIEW else "veryfast", "-crf", "18",
     "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", str(END),
     "-movflags", "+faststart", name])
print("built", name, END)
