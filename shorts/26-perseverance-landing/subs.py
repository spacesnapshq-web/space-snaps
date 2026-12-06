import sys
# "pro" caption style: 1-3 words, clean white Inter Black, thin outline + soft shadow, one accent colour
LEAD = 0.7
import json
segs = [tuple(x) for x in json.load(open(sys.argv[1]))]
OUTF = sys.argv[2]
KEY = {"REAL", "MARS", "ORBIT", "TWELVE", "THOUSAND", "HEAT", "HEAT.", "THIRTEEN", "HUNDRED", "SUPERSONIC", "PARACHUTE", "SEVENTY",
       "CLIFFS", "BOULDERS", "CAMERAS", "MAP", "SAFE", "THIN", "ROCKETS", "SKY", "CRANE", "CABLES", "TOUCHDOWN", "ELEVEN", "MINUTES", "SNAPS"}
def S(i): return segs[i][0]
def E(i): return segs[i][1]
RED, GREEN = "&H4848FF&", "&H5ADC5A&"   # problem = red, fix = green (BGR); yellow stays the house accent
BIG = [  # (voice start, voice end, final text, count-to, unit, small line under it, colour of the number/text)
    (-0.7, E(1), "A REAL PHOTO", None, None, "A ROVER FALLING TO MARS", None),
    (S(2), E(2), "12,100 MPH", 12100, " MPH", "19,500 KM/H ↑", RED),
    (S(3), E(4), "1,300 °C", 1300, " °C", "2,370 °F ↑ · THE HEAT SHIELD", RED),
    (S(5), E(5), "SUPERSONIC ✗", None, None, "PROBLEM 2 · STILL TOO FAST", RED),
    (S(6), E(6), "✓ PARACHUTE", None, None, "70 FT · 21.5 M WIDE", GREEN),
    (S(7), E(7), "CLIFFS ✗", None, None, "PROBLEM 3 · AND BOULDERS", RED),
    (S(8), E(8), "✓ CAMERAS + MAP", None, None, "IT PICKS A SAFE SPOT", GREEN),
    (S(9), E(9), "AIR TOO THIN ✗", None, None, "PROBLEM 4 · CAN'T STOP IT", RED),
    (S(10), E(10), "✓ ROCKETS", None, None, "190 → 1.7 MPH · 306 → 2.7 KM/H", GREEN),
    (S(11), E(11), "FLYING ROCKS ✗", None, None, "PROBLEM 5", RED),
    (S(12), E(12), "✓ SKY CRANE", None, None, "ROVER 25 FT · 7.6 M BELOW", GREEN),
    (S(13), E(13), "TOUCHDOWN ✓", None, None, None, GREEN),
    (S(14), E(14), "▶▶ 11 MIN LATER", None, None, "EARTH FINDS OUT", None),
]
ACC = "&H00D7FF&"   # yellow (BGR), house style
LEAD = 0.7
def C(i): return round(segs[i][0] + LEAD - 0.25, 2)   # shot cut times (same as build.py)
TAG = ("REAL PHOTO · NASA MRO (HiRISE)", 0.0, 3.6)
END = round(segs[-1][1] + LEAD + 0.6, 2)
TAGS2 = [("ANIMATION · NASA/JPL", C(2), C(5)),
         ("REAL FOOTAGE · NASA/JPL", C(5), C(7)),
         ("REAL FOOTAGE · NASA/JPL", C(7), C(10)),
         ("REAL FOOTAGE · NASA/JPL", C(10), C(14)),
         ("REAL FOOTAGE · NASA/JPL MISSION CONTROL", C(14), C(15)),
         ("REAL PHOTO · NASA MRO (HiRISE)", C(15), END)]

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
