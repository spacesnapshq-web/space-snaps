import sys
# "pro" caption style: 1-3 words, clean white Inter Black, thin outline + soft shadow, one accent colour
LEAD = 0.7
import json
segs = [tuple(x) for x in json.load(open(sys.argv[1]))]
OUTF = sys.argv[2]
KEY = {"MOON", "NEVER", "NASA", "MILLION", "MILES", "ONCE", "SAME", "FACE", "1968.", "1968", "APOLLO", "8", "OWN", "EYES.", "DIFFERENT.",
       "DARK", "CRATERS", "CRATERS.", "NOT", "SUNLIGHT", "FULL", "SUNLIGHT.", "SNAPS"}
def S(i): return segs[i][0]
def E(i): return segs[i][1]
BIG = [  # (voice start, voice end, final text, count-to, unit, small line under it)
    (-0.7, E(1), "THE FAR SIDE", None, None, "OF THE MOON"),
    (S(2), E(3), "1,000,000 MILES", None, None, "NASA'S DSCOVR CAMERA"),
    (S(4), E(4), "1 SPIN = 1 ORBIT", None, None, "ONCE EVERY 27 DAYS"),
    (S(5), E(6), "SAME FACE", None, None, "THE ONLY SIDE WE SEE"),
    (S(7), E(8), "1968", None, None, "APOLLO 8"),
    (S(9), E(11), "THEIR OWN EYES", None, None, "BORMAN · LOVELL · ANDERS"),
    (S(12), E(12), "A DIFFERENT WORLD", None, None, "THE FAR SIDE"),
    (S(13), E(13), "NO DARK PLAINS", None, None, "OUR SIDE VS THE FAR SIDE"),
    (S(14), E(14), "CRATERS ON CRATERS", None, None, "APOLLO 8 · FAR SIDE"),
    (S(15), E(15), "NOT DARK", None, None, "\"THE DARK SIDE\" IS A MYTH"),
    (S(16), E(17), "SAME SUNLIGHT", None, None, "AS THE SIDE WE SEE"),
    (S(18), E(19), "FULLY LIT", None, None, "DSCOVR · 5 JULY 2016"),
]
ACC = "&H00D7FF&"   # yellow (BGR), house style
LEAD = 0.7
def C(i): return round(segs[i][0] + LEAD - 0.25, 2)   # shot cut times (same as build.py)
TAG = None
EPIC = "REAL FOOTAGE · NASA DSCOVR EPIC"; A8 = "REAL PHOTO · NASA APOLLO 8 · 1968"; A2 = "REAL PHOTO · NASA ARTEMIS II · 2026"
TAGS2 = [(EPIC + " · 2016", 0.0, C(2)), (EPIC + " · 2015", C(2), C(4)), ("VISUALIZATION · NASA", C(4), C(5)), ("NASA LRO DATA · NEAR SIDE", C(5), C(7)),
         (A8, C(7), C(12)), ("NASA LRO DATA · FAR SIDE", C(12), C(13)), ("NASA LRO DATA · NEAR AND FAR SIDE", C(13), C(14)), (A8, C(14), C(15)),
         (A2, C(15), C(18)), (EPIC + " · 2016", C(18), C(20) + 4.5)]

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
for a, b, final, num, unit, small in BIG:
    a += LEAD; b += LEAD
    if small:
        out.append(f"Dialogue: 2,{ts(a)},{ts(b)},BigSub,,0,0,0,,{{\\pos(540,430)\\fad(150,150)\\blur0.6}}{small}")
    pop = "{" + BPOS + "\\fscx80\\fscy80\\t(0,90,\\fscx104\\fscy104)\\t(90,170,\\fscx100\\fscy100)\\blur0.6}"
    if num is not None:
        steps = 16; dur = 0.6
        for k in range(steps):
            v = max(1, round(num * ((k + 1) / steps) ** 2))
            txt = ("+" if final.startswith("+") else "") + "{\\c" + ACC + "}" + f"{v:,}" + "{\\c&HFFFFFF&}" + unit
            t0 = a + dur * k / steps; t1 = a + dur * (k + 1) / steps
            out.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},Big,,0,0,0,,{{{BPOS}\\blur0.6}}{txt}")
        a += dur
        pop = "{" + BPOS + "\\t(0,80,\\fscx106\\fscy106)\\t(80,160,\\fscx100\\fscy100)\\blur0.6}"
        num_s = final.split(unit)[0] if unit else final
        final = "{\\c" + ACC + "}" + num_s + "{\\c&HFFFFFF&}" + unit
    out.append(f"Dialogue: 2,{ts(a)},{ts(b)},Big,,0,0,0,,{pop}{final}")
if TAG:
    out.append(f"Dialogue: 3,{ts(TAG[1])},{ts(TAG[2])},Tag,,0,0,0,,{{\\pos(540,525)\\fad(200,300)}}"
               + TAG[0])
for txt, a, b in TAGS2:
    out.append(f"Dialogue: 3,{ts(a)},{ts(b)},Tag,,0,0,0,,{{\\pos(540,1735)\\fad(200,300)}}" + txt)
open(OUTF, "w").write("\n".join(out) + "\n")
print("ok")
