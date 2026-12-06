import sys
# "pro" caption style: 1-3 words, clean white Inter Black, thin outline + soft shadow, one accent colour
LEAD = 0.7
import json
segs = [tuple(x) for x in json.load(open(sys.argv[1]))]
OUTF = sys.argv[2]
KEY = {"REAL", "MOON", "ARTEMIS", "II", "2026", "FOUR", "1972", "TWO", "MINUTES", "BOOSTERS", "FAR", "SIDE", "EARTH", "ECLIPSE",
       "252,000", "MILES", "EVER", "39", "SOUND", "4,000", "DEGREES", "THREE", "PARACHUTES", "PACIFIC", "SNAPS"}
def S(i): return segs[i][0]
def E(i): return segs[i][1]
BIG = [  # (voice start, voice end, final text, count-to, unit, small line under it)
    (-0.7, E(0), "ARTEMIS II", None, None, "ON ITS WAY TO THE MOON"),
    (S(1), E(2), "APRIL 2026", None, None, "4 ASTRONAUTS ON BOARD"),
    (S(3), E(3), "FIRST SINCE 1972", None, None, "A CREW HEADING FOR THE MOON"),
    (S(4), E(5), "2 MINUTES", 2, " MINUTES", "THEN THE BOOSTERS DROP"),
    (S(6), E(6), "THE FAR SIDE", None, None, "OF THE MOON"),
    (S(7), E(7), "EARTHSET", None, None, "SEEN FROM BEHIND THE MOON"),
    (S(8), E(9), "SOLAR ECLIPSE", None, None, "SEEN FROM DEEP SPACE"),
    (S(10), E(11), "252,756 MILES", 252756, " MILES", "FARTHEST HUMANS HAVE EVER BEEN"),
    (S(12), E(12), "39×", 39, "×", "THE SPEED OF SOUND"),
    (S(13), E(13), "4,000 °F", 4000, " °F", "OUTSIDE · INSIDE: MID-70s °F"),
    (S(14), E(15), "SPLASHDOWN", None, None, "PACIFIC OCEAN · 10 APRIL 2026"),
]
ACC = "&H00D7FF&"   # yellow (BGR), house style
LEAD = 0.7
def C(i): return round(segs[i][0] + LEAD - 0.25, 2)   # shot cut times (same as build.py)
TAG = ("REAL FOOTAGE · ORION CAMERA · NASA", 0.0, 3.6)
TAGS2 = [("REAL LAUNCH FOOTAGE · NASA · SLOW MOTION", C(1), C(3)),
         ("REAL FOOTAGE · ORION CAMERA · NASA", C(3), C(6)),
         ("REAL ARTEMIS II PHOTOS · NASA", C(6), C(12)),
         ("REAL FOOTAGE · INSIDE ORION · NASA", C(12), C(16)),
         ("REAL SPLASHDOWN FOOTAGE · NASA", C(16), C(16) + 2.6)]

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
