import sys
# "pro" caption style: 1-3 words, clean white Inter Black, thin outline + soft shadow, one accent colour
LEAD = 0.7
import json
segs = [tuple(x) for x in json.load(open(sys.argv[1]))]
OUTF = sys.argv[2]
KEY = {"REAL", "FOOTAGE", "SURFACE", "SATURN", "2005", "HUYGENS", "TITAN", "700", "MILLION", "MILES", "PARACHUTE", "HOURS",
       "PICTURES", "BIGGER", "MERCURY", "290", "ZERO", "RAIN", "RIVERS", "LAKES", "METHANE", "SAND", "PEBBLES", "ICE",
       "DATA", "HOUR", "FARTHEST", "LANDING", "HISTORY", "SNAPS"}
def S(i): return segs[i][0]
def E(i): return segs[i][1]
BIG = [  # (voice start, voice end, final text, count-to, unit, small line under it)
    (-0.7, E(0), "THE SURFACE OF TITAN", None, None, "SATURN'S BIGGEST MOON"),
    (S(1), E(1), "700 MILLION", 700, " MILLION", "MILES FROM EARTH"),
    (S(2), E(3), "2.5 HOURS", None, None, "UNDER A PARACHUTE"),
    (S(4), E(4), "BIGGER", None, None, "THAN THE PLANET MERCURY"),
    (S(5), E(6), "−290 °F", None, None, "RAIN AND LAKES OF METHANE"),
    (S(7), E(7), "WET SAND", None, None, "AND PEBBLES OF ICE"),
    (S(8), E(8), "70+ MINUTES", None, None, "ON THE SURFACE"),
    (S(9), E(9), "FARTHEST LANDING", None, None, "IN HISTORY"),
]
ACC = "&HFFC864&"   # light blue (BGR)
LEAD = 0.7
def C(i): return round(segs[i][0] + LEAD - 0.25, 2)   # shot cut times (same as build.py)
TAG = ("REAL HUYGENS IMAGE", 0.0, 3.6)
TAGS2 = [("REAL CASSINI IMAGE", C(1), C(2)),
         ("REAL HUYGENS IMAGES", C(2), C(4)),
         ("REAL CASSINI IMAGE", C(4), C(5)),
         ("REAL CASSINI DATA · INFRARED, FALSE COLOUR", C(5), C(7)),
         ("ANIMATION (ESA, BASED ON REAL DATA)", C(7), C(8)),
         ("REAL HUYGENS IMAGE", C(8), C(9)),
         ("ANIMATION (ESA, BASED ON REAL DATA)", C(9), C(10))]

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
