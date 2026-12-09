# Captions, big numbers, labels, chapter titles for long video 2 (16:9). House style of the Shorts:
# Inter, white with a thin outline, yellow accent (numbers and key words), labels REAL ... / ANIMATION.
# usage: python3 subs.py timeline.json subs.ass
import sys, json, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS, BIG, CHAPTERS, TITLE
tl = json.load(open(sys.argv[1])); OUT = sys.argv[2]
segT, cuts, END = tl["segT"], tl["cuts"], tl["end"]
ACC = "&H00D7FF&"   # yellow (BGR), house style
WHITE = "&HFFFFFF&"
KEY = {"PARKER", "CORONA", "SWITCHBACKS", "NONSENSE", "WISPR", "CASSINI"}

def ts(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter ExtraBold,52,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,0,0,1,3.2,2.5,2,120,120,64,1
Style: Big,Inter Black,112,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,1,0,1,5,4,5,60,60,0,1
Style: BigSub,Inter ExtraBold,42,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,3,0,1,3,2,5,60,60,0,1
Style: Tag,Inter ExtraBold,24,&H00FFFFFF,&H00FFFFFF,&H78000000,&H78000000,0,0,0,0,100,100,3,0,3,10,0,7,48,48,44,1
Style: Chap,Inter Black,64,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,4,0,1,4,3,4,110,60,0,1
Style: Title,Inter Black,84,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,2,0,1,5,4,5,80,80,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
out = [hdr]

def accent(word):
    core = re.sub(r"[^\w%°.,'’-]", "", word).strip(".,").upper()
    if re.search(r"\d", word) or core in KEY:
        return "{\\c" + ACC + "}" + word + "{\\c" + WHITE + "}"
    return word

# 1. captions: phrases of up to ~40 characters, timed by length within the sentence
for a, b, text in segT:
    words = text.split(); chunks, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > 40:
            chunks.append(cur); cur = []
        cur.append(w)
        if w.endswith((",", ".", "?", ":")) and len(" ".join(cur)) > 14:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    if len(chunks) > 1 and len(" ".join(chunks[-1])) < 8:   # no orphan word at the end
        last = chunks.pop(); chunks[-1] += last
    wts = [len(" ".join(c)) + 4 for c in chunks]; tot = sum(wts); t = a
    for i, c in enumerate(chunks):
        d = (b - a) * wts[i] / tot
        end = b + 0.25 if i == len(chunks) - 1 else t + d
        out.append(f"Dialogue: 1,{ts(t)},{ts(end)},Cap,,0,0,0,,{{\\fad(60,60)}}" + " ".join(accent(w) for w in c))
        t += d

# 2. big text (upper third), short pop like the Shorts, no counters (decision 8 Dec)
for s0, s1, big, small in BIG:
    a = segT[s0][0] - 0.1; b = segT[s1][1] + 0.35
    pop = "{\\pos(960,215)\\fscx82\\fscy82\\t(0,110,\\fscx104\\fscy104)\\t(110,200,\\fscx100\\fscy100)\\fad(0,200)\\blur0.6}"
    big_txt = re.sub(r"([\d][\d,.\s×–°%+]*[\d%°+]?|\d)", lambda m: "{\\c" + ACC + "}" + m.group(0) + "{\\c" + WHITE + "}", big)
    out.append(f"Dialogue: 2,{ts(a)},{ts(b)},Big,,0,0,0,,{pop}{big_txt}")
    if small:
        out.append(f"Dialogue: 2,{ts(a + 0.1)},{ts(b)},BigSub,,0,0,0,,{{\\pos(960,318)\\fad(150,200)\\blur0.5}}{small}")

# 3. labels: top left, for the whole shot (honesty rule)
for k, sh in enumerate(SHOTS):
    a = cuts[k] + 0.2; b = (cuts[k + 1] if k + 1 < len(cuts) else END) - 0.1
    out.append(f"Dialogue: 3,{ts(a)},{ts(b)},Tag,,0,0,0,,{{\\fad(200,150)}}{sh[10]}")

# 4. chapter titles
for seg, num, name in CHAPTERS:
    a = segT[seg][0] - 0.2
    out.append(f"Dialogue: 4,{ts(a)},{ts(a + 3.4)},Chap,,0,0,0,,{{\\pos(110,560)\\fad(250,350)}}"
               "{\\c" + ACC + "}" + num + "  {\\c" + WHITE + "}" + name)

# 5. title card in the gap after the cold open
i, title = TITLE
a = segT[i][1] + 0.15; b = segT[i + 1][0] - 0.1
out.append(f"Dialogue: 5,{ts(a)},{ts(b)},Title,,0,0,0,,{{\\pos(960,500)\\fad(300,300)}}{title}")
out.append(f"Dialogue: 5,{ts(a + 0.2)},{ts(b)},BigSub,,0,0,0,,{{\\pos(960,590)\\fad(300,300)}}"
           "{\\c" + ACC + "}REAL FOOTAGE{\\c" + WHITE + "} · NASA & ESA")

# 6. end screen line
a = segT[-1][1] + 1.0
out.append(f"Dialogue: 5,{ts(a)},{ts(END)},BigSub,,0,0,0,,{{\\pos(960,980)\\fad(400,400)}}"
           "SPACE SNAPS · {\\c" + ACC + "}REAL SPACE. REAL FOOTAGE.")
open(OUT, "w").write("\n".join(out) + "\n")
print("subs ok", len(out))
