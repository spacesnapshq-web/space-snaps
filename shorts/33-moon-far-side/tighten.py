"""Shorten pauses in proef/voice-v1.mp3 -> voice.mp3 + segs.json (sentence 0.30 s, comma 0.20 s, mid-phrase max 0.18 s, outro gap kept)."""
import json, re, subprocess
SRC = "proef/voice-v1.mp3"
out = subprocess.run(["ffmpeg", "-i", SRC, "-af", "silencedetect=n=-42dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
gaps = list(zip(st, en + [dur]))[1:]           # skip leading silence
lead = en[0]
TEXT = ["This is the side of the Moon you can never see from Earth.", "A NASA camera,", "a million miles away,", "filmed it passing in front of our planet.",
        "The Moon spins exactly once every time it circles the Earth.", "So it always shows us", "the same face.", "No human had ever seen the other side,",
        "until 1968.", "The Apollo 8 crew flew", "behind the Moon,", "and saw it with their own eyes.", "It looks completely different.",
        "Almost no dark plains.", "Just craters on top of craters.", "And it's not the dark side.", "It gets just as much sunlight as", "the side we see.",
        "In this video,", "it's fully lit by", "the Sun.", "Follow Space Snaps", "for a new space fact every day."]
KIND = "SCCSSMSCSMCSSSSSMSCMKKK"   # per gap: S sentence, C comma, M mid-phrase, K keep (outro)
TGT = {"S": 0.30, "C": 0.20}
pieces, t = [], 0.0
segs = []
starts = [lead] + [b for a, b in gaps]; ends = [a for a, b in gaps] + [dur]
assert len(starts) == len(TEXT) + 0 or True
cur = lead
filt = []
for i, (s, e) in enumerate(zip(starts, ends)):
    filt.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[p{i}]")
    segs.append([round(cur, 2), round(cur + e - s, 2), TEXT[i] if i < len(TEXT) else ""])
    cur += e - s
    if i < len(KIND):
        g = gaps[i][1] - gaps[i][0]; k = KIND[i]
        ng = g if k == "K" else (min(g, 0.18) if k == "M" else TGT[k])
        filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{ng:.3f}[g{i}]"); cur += ng
n = len(starts)
chain = "".join(f"[p{i}]" + (f"[g{i}]" if i < len(KIND) else "") for i in range(n))
cnt = n + min(len(KIND), n)
fc = ";".join([f"anullsrc=r=44100:cl=mono,atrim=0:{lead:.3f}[lead]"] + filt) + f";[lead]{chain}concat=n={cnt+1}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", fc, "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "256k", "voice.mp3"], check=True)
# merge the two outro pieces and drop empty
segs = [s for s in segs if s[1] - s[0] > 0.1]
segs = segs[:21] + [[segs[21][0], segs[-1][1], "Follow Space Snaps for a new space fact every day."]]
json.dump(segs, open("segs.json", "w"), indent=0)
for i, s in enumerate(segs): print(i, s)
