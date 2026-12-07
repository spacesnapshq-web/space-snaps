import sys
# "pro" caption style: 1-3 words, clean white Inter Black, thin outline + soft shadow, one accent colour
LEAD = 0.7
import json
segs = [tuple(x) for x in json.load(open(sys.argv[1]))]
OUTF = sys.argv[2]
KEY = {"FARTHEST", "QUIET", "1977", "LIGHT-DAY", "SIXTEEN", "BILLION", "2023", "NONSENSE", "CHIP", "DIED", "REPAIRMAN",
       "1970S", "PIECES", "BROKEN", "FIX", "TWO", "DAYS", "2024", "ANSWERED", "STOPPED", "HUMS", "DATA", "SNAPS"}
def S(i): return segs[i][0]
def E(i): return segs[i][1]
RED, GREEN = "&H4848FF&", "&H5ADC5A&"   # problem = red, fix = green (BGR); yellow stays the house accent
BIG = [  # (voice start, voice end, final text, count-to, unit, small line under it, colour of the number/text)
    (-0.7, E(0), "THE FARTHEST", None, None, "MACHINE HUMANS EVER BUILT", None),
    (S(1), E(1), "IT WENT QUIET", None, None, None, RED),
    (S(2), E(2), "SEPT 5, 1977", None, None, "LAUNCH DAY · REAL PHOTO", None),
    (S(3), E(3), "1 LIGHT-DAY", None, None, "LIGHT NEEDS 24 HOURS TO GET THERE", None),
    (S(4), E(4), "16.1 BILLION MI", None, None, "25.9 BILLION KM", None),
    (S(6), E(7), "2023", None, None, "IT STARTS SENDING NONSENSE", RED),
    (S(8), E(8), "1 DEAD CHIP ✗", None, None, None, RED),
    (S(10), E(11), "1970s CODE", None, None, "CUT UP · MOVED AROUND THE BAD CHIP", None),
    (S(13), E(13), "2 DAYS", None, None, "FOR ONE ANSWER", None),
    (S(14), E(14), "APRIL 20, 2024", None, None, None, None),
    (S(15), E(15) + 0.5, "IT ANSWERED ✓", None, None, None, GREEN),
    (S(16), E(16), "SILENT AGAIN ✗", None, None, "SINCE NOV 14, 2026", RED),
    (S(17), E(18), "SIGNAL ✓ DATA ✗", None, None, None, None),
    (S(19), E(19), "2 DAYS", None, None, "FOR EVERY QUESTION", None),
]
ACC = "&H00D7FF&"   # yellow (BGR), house style
LEAD = 0.7
def C(i): return round(segs[i][0] + LEAD - 0.25, 2)   # shot cut times (same as build.py)
TAG = ("ANIMATION · NASA", 0.0, 3.6)
END = round(segs[-1][1] + LEAD + 0.6, 2)
TAGS2 = [("REAL PHOTO · NASA, 1977", C(2), C(3)),
         ("ANIMATION · NASA", C(3), C(10)),
         ("REAL FOOTAGE · VOYAGER TEAM, NASA/JPL", C(10), C(11)),
         ("ANIMATION · NASA", C(11), C(13)),
         ("REAL PHOTO · NASA DSN CANBERRA", C(13), C(14)),
         ("REAL FOOTAGE · NASA/JPL · 20 APR 2024", C(14), C(16)),
         ("ANIMATION · NASA", C(16), END)]

def ts(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,92,&H00FFFFFF,&H00FFFFFF,&H00101010,&H8C000000,0,0,0,0,100,100,0,0,1,4.5,3.5,5,60,60,0,1
Style: Big,Inter Black,98,&H00FFFFFF,&H00FFFFFF,&H00101010,&H8C000000,0,0,0,0,100,100,1,0,1,5,4,5,40,40,0,1
Style: BigSub,Inter ExtraBold,46,&H00FFFFFF,&H00FFFFFF,&H00101010,&H8C000000,0,0,0,0,100,100,3,0,1,3,2,5,40,40,0,1
Style: Tag,Inter ExtraBold,38,&H00FFFFFF,&H00FFFFFF,&H64000000,&H64000000,0,0,0,0,100,100,4,0,3,14,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
out = [hdr]
POS = "\\pos(540,1390)"
for a, b, text in segs:
    a += LEAD; b += LEAD
    words = text.split()
    chunks, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > 18:   # keep long word groups inside the frame
            chunks.append(cur); cur = []
        cur.append(w)
        if len(cur) >= 3 or w.endswith((",", ".", "?", "…", ":")) or (len(cur) == 2 and len(" ".join(cur)) > 13):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    weights = [sum(len(w) + 3 for w in c) for c in chunks]
    tot = sum(weights); t = a
    for i, c in enumerate(chunks):
        d = (b - a) * weights[i] / tot
        end = b + 0.2 if i == len(chunks) - 1 else t + d
        parts = []
        for w in c:
            core = w.upper().strip(",?…:").rstrip(".")
            word = w.upper().rstrip(",.?…:").replace("…", "")
            if core in KEY:
                parts.append("{\\c" + ACC + "}" + word + "{\\c&HFFFFFF&}")
            else:
                parts.append(word)
        anim = "{" + POS + "\\fscx88\\fscy88\\t(0,70,\\fscx100\\fscy100)\\blur0.6}"
        out.append(f"Dialogue: 1,{ts(t)},{ts(end)},Cap,,0,0,0,,{anim}" + " ".join(parts))
        t += d

BPOS = "\\pos(540,330)"
for a, b, final, num, unit, small, col in BIG:
    a += LEAD; b += LEAD
    if small:
        out.append(f"Dialogue: 2,{ts(a)},{ts(b)},BigSub,,0,0,0,,{{\\pos(540,430)\\fad(150,150)\\blur0.6}}{small}")
    pop = "{" + BPOS + "\\fscx80\\fscy80\\t(0,90,\\fscx104\\fscy104)\\t(90,170,\\fscx100\\fscy100)\\blur0.6}"
    if num is not None:
        steps = 16; dur = 0.6
        for k in range(steps):
            v = max(1, round(num * ((k + 1) / steps) ** 2))
            txt = "{\\c" + (col or ACC) + "}" + f"{v:,}" + "{\\c&HFFFFFF&}" + unit
            t0 = a + dur * k / steps; t1 = a + dur * (k + 1) / steps
            out.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},Big,,0,0,0,,{{{BPOS}\\blur0.6}}{txt}")
        a += dur
        pop = "{" + BPOS + "\\t(0,80,\\fscx106\\fscy106)\\t(80,160,\\fscx100\\fscy100)\\blur0.6}"
        num_s = final.split(unit)[0] if unit else final
        final = "{\\c" + (col or ACC) + "}" + num_s + "{\\c&HFFFFFF&}" + unit
    elif col:
        final = "{\\c" + col + "}" + final
    out.append(f"Dialogue: 2,{ts(a)},{ts(b)},Big,,0,0,0,,{pop}{final}")
if TAG:
    out.append(f"Dialogue: 3,{ts(TAG[1])},{ts(TAG[2])},Tag,,0,0,0,,{{\\pos(540,525)\\fad(200,300)}}"
               + TAG[0])
for txt, a, b in TAGS2:
    out.append(f"Dialogue: 3,{ts(a)},{ts(b)},Tag,,0,0,0,,{{\\pos(540,1505)\\fad(200,300)}}" + txt)
open(OUTF, "w").write("\n".join(out) + "\n")
print("ok")
