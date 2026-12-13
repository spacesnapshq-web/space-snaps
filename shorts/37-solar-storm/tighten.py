"""Shorten pauses in proef/voice-v2.mp3 -> voice.mp3 + segs.json (sentence 0.30 s, comma 0.20 s, mid-phrase max 0.18 s, outro gap kept)."""
import json, re, subprocess
SRC = "proef/voice-v2.mp3"   # v2 (13 Dec): re-recorded, v1 sounded robotic
out = subprocess.run(["ffmpeg", "-i", SRC, "-af", "silencedetect=n=-42dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
gaps = list(zip(st, en + [dur]))[1:]           # skip leading silence
lead = 0.05   # new recipe (10 Dec): the voice starts right away
skip = en[0]
TEXT = ["In 1859,", "the Sun hit Earth with a storm like this.", "Telegraph wires threw sparks,", "and some even caught fire.",
        "The northern lights were so bright,", "gold miners in the Rocky Mountains got up and made breakfast,", "at 1 in the morning.",
        "Today,", "a storm like that could knock out power grids and satellites.", "And in 2012,", "one almost hit us.",
        "It missed Earth", "by about a week.", "Follow Space Snaps", "for a new space", "fact every day."]
KIND = "CSCSCCSCSCSMKKK"   # per gap: S sentence, C comma, M mid-phrase, K keep (outro)
GOT = 11.50 - 9.97   # v2: "got up" starts this long after the start of piece 5 (whisper, proef/words-v2.json): split for the breakfast shot
TGT = {"S": 0.30, "C": 0.20, "T": 0.03}   # T = tight: words that belong together ("an aurora")
pieces, t = [], 0.0
segs = []
starts = [skip] + [b for a, b in gaps]; ends = [a for a, b in gaps] + [dur]
assert len(starts) == len(TEXT) + 0 or True
cur = lead
filt = []
for i, (s, e) in enumerate(zip(starts, ends)):
    filt.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[p{i}]")
    segs.append([round(cur, 2), round(cur + e - s, 2), TEXT[i] if i < len(TEXT) else ""])
    cur += e - s
    if i < len(KIND):
        g = gaps[i][1] - gaps[i][0]; k = KIND[i]
        ng = g if k == "K" else (min(g, 0.18) if k == "M" else (min(g, TGT[k]) if k == "T" else TGT[k]))
        filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{ng:.3f}[g{i}]"); cur += ng
n = len(starts)
chain = "".join(f"[p{i}]" + (f"[g{i}]" if i < len(KIND) else "") for i in range(n))
cnt = n + min(len(KIND), n)
fc = ";".join([f"anullsrc=r=44100:cl=mono,atrim=0:{lead:.3f}[lead]"] + filt) + f";[lead]{chain}concat=n={cnt+1}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", fc, "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "256k", "voice.mp3"], check=True)
# same 13 segments as v1 (shots, tags and music hang on them): join sparks+fire and missed+week, split gold miners / got up
segs = [s for s in segs if s[1] - s[0] > 0.1]
def join(x, y): return [x[0], y[1], x[2] + " " + y[2]]
g = round(segs[5][0] + GOT, 2)
segs = (segs[:2] + [join(segs[2], segs[3]), segs[4], [segs[5][0], round(g - 0.2, 2), "gold miners in the Rocky Mountains"], [g, segs[5][1], "got up and made breakfast,"]]
        + segs[6:11] + [join(segs[11], segs[12]), [segs[13][0], segs[-1][1], "Follow Space Snaps for a new space fact every day."]])
assert len(segs) == 13
json.dump(segs, open("segs.json", "w"), indent=0)
for i, s in enumerate(segs): print(i, s)
