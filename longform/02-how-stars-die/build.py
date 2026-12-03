# Space Snaps long video 1: Our Solar System's Extremes (16:9)
# usage: python3 build.py            -> 1080p30 preview  (space-snaps-long-01-preview.mp4)
#        python3 build.py final      -> 4K (3840x2160) 30 fps final
# needs: clips/ (see footage.md), voice/part0-4.mp3, segs.json (python3 align.py)
import subprocess, os, sys, json
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
C = f"{W}/clips"; I = f"{C}/img"
FINAL = len(sys.argv) > 1 and sys.argv[1] == "final"
OW, OH = (3840, 2160) if FINAL else (1920, 1080)
FPS = 30
SH = f"{W}/shots_{OH}"; os.makedirs(SH, exist_ok=True)
X = 0.6                      # cross-dissolve
LEAD, GAP, TAIL = 1.2, 3.2, 4.0
GRADE = "eq=contrast=1.04:saturation=1.06"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17" if FINAL else "19", "-pix_fmt", "yuv420p", "-an"]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(" ".join(cmd)[:3000]); print(r.stderr[-3000:]); sys.exit(1)
    return r

def dur(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)

segs = json.load(open("segs.json"))
PD = [dur(f"voice/part{i}.mp3") for i in range(5)]
OFF = [LEAD]
for i in range(1, 5): OFF.append(OFF[-1] + PD[i - 1] + GAP)
TOTAL = OFF[-1] + PD[-1] + TAIL
def T(n, frac=0.0):          # global time of segment n (+ fraction of it)
    s = segs[int(n)]; return OFF[s["part"]] + s["t0"] + frac * (s["t1"] - s["t0"])

# ---------------------------------------------------------------- sources
# video: (file, start, seconds of source to use, cx, cy, w (crop width as fraction, 16:9), pad-square?)
# still: (file, cx, cy, w)  -- w = fraction of image width shown at zoom 1
EUI = "ESA & NASA / Solar Orbiter / EUI"; PHI = "ESA & NASA / Solar Orbiter / PHI"
SDO = "NASA / SDO"; MAG = "NASA / JPL / Magellan"; HUB = "NASA, ESA / Hubble"; JUNO = "NASA / JPL-Caltech / SwRI / MSSS (Juno)"
V = {  # name: (type, file, args..., credit, label)
 "camp0":  ("v", "so_campfires.mp4", 2, 10, .5, .5, 1.0, 0, EUI, ""),
 "camp1":  ("v", "so_campfires.mp4", 20, 10, .5, .5, 1.0, 0, EUI, ""),
 "camp2":  ("v", "so_campfires.mp4", 55, 10, .5, .5, 1.0, 0, EUI, ""),
 "camp3":  ("v", "so_campfires.mp4", 85, 10, .5, .5, 1.0, 0, EUI, ""),
 "camp4":  ("v", "so_campfires.mp4", 120, 10, .5, .5, 1.0, 0, EUI, ""),
 "camp5":  ("v", "so_campfires.mp4", 150, 10, .5, .5, 1.0, 0, EUI, ""),
 "camp6":  ("v", "so_campfires.mp4", 178, 10, .5, .5, 1.0, 0, EUI, ""),
 "fvdisk": ("v", "so_firstviews.mp4", 0.2, 3.2, .5, .5, 1.0, 1, PHI, ""),
 "fveui":  ("v", "so_firstviews.mp4", 43.0, 1.8, .5, .5, 1.0, 1, EUI, ""),
 "fvcamp": ("v", "so_firstviews.mp4", 8, 12, .5, .5, 0.95, 0, EUI, ""),
 "fvdopp": ("v", "so_firstviews.mp4", 44.6, 3.4, .5, .5, 1.0, 1, PHI, ""),
 "gran":   ("v", "so_manyfaces.mp4", 33, 12, .5, .40, 0.72, 0, PHI, ""),
 "spots":  ("v", "so_manyfaces.mp4", 50.5, 9, .6, .38, 0.72, 0, PHI, ""),
 "magmap": ("v", "so_manyfaces.mp4", 63, 4.5, .5, .40, 0.72, 0, PHI, ""),
 "uv":     ("v", "so_manyfaces.mp4", 91.6, 4.4, .5, .42, 0.72, 0, EUI, ""),
 "disk":   ("v", "so_manyfaces.mp4", 23.2, 3.4, .5, .41, 0.68, 0, PHI, ""),
 "pole":   ("v", "so_southpole.mp4", 33, 12, .5, .5, 0.68, 0, EUI, ""),
 "zoomc":  ("v", "so_zoomcampfire.mp4", 0, 8, .5, .47, 0.80, 1, EUI, ""),
 "flare":  ("v", "flare_may24.mp4", 0, 10, .5, .5, 1.0, 1, SDO, ""),
 "flare2": ("v", "flare_may24.mp4", 0, 10, .82, .47, 0.42, 0, SDO, ""),
 "oct23":  ("v", "flare_oct23.mp4", 0, 4.3, .5, .5, 1.0, 1, SDO, ""),
 "oct23z": ("v", "flare_oct23.mp4", 0, 4.3, .5, .5, 0.5, 0, SDO, ""),
 "feb":    ("v", "febflares.mp4", 26, 20, .78, .56, 0.36, 0, SDO, ""),
 "feb2":   ("v", "febflares.mp4", 72, 18, .78, .56, 0.36, 0, SDO, ""),
 "o304":   ("v", "flare_oct26_304.mp4", 0, 4.2, .5, .5, 1.0, 1, SDO, ""),
 "o171":   ("v", "flare_oct26_171.mp4", 0, 4.2, .62, .40, 0.45, 0, SDO, ""),
 "ecl":    ("v", "eclipse_1080.mp4", 95, 20, .66, .40, 0.55, 0, "NASA (from a WB-57 jet, total eclipse Aug 2026)", ""),
 "ecl2":   ("v", "eclipse_1080.mp4", 200, 20, .55, .45, 0.85, 0, "NASA (from a WB-57 jet, total eclipse Aug 2026)", ""),
 "iss":    ("v", "iss_aurora_1080.mp4", 4, 24, .5, .45, 0.90, 0, "NASA / ISS (aurora, Nov 2025)", ""),
 "iss2":   ("v", "iss_aurora_1080.mp4", 28, 28, .5, .45, 0.90, 0, "NASA / ISS (aurora, Nov 2025)", ""),
 "iss3":   ("v", "iss_aurora_1080.mp4", 56, 28, .5, .45, 0.90, 0, "NASA / ISS (aurora, Nov 2025)", ""),
 "park":   ("v", "parker_orbit.mp4", 36, 14, .5, .5, 1.0, 0, "NASA SVS", "VISUALISATION"),
 "park2":  ("v", "parker_orbit.mp4", 52, 14, .5, .5, 1.0, 0, "NASA SVS", "VISUALISATION"),
 "t171":   ("v", "transit_171.mp4", 0, 11, .5, .5, 1.0, 1, "NASA / SDO (Venus transit 2012)", ""),
 "thmi":   ("v", "transit_hmi.mp4", 0, 7, .5, .5, 1.0, 1, "NASA / SDO (Venus transit 2012)", ""),
 # Sun stills
 "s_multi": ("s", "flare_oct26_multi.jpg", .70, .50, .15, SDO, ""),
 "s_seq":   ("s", "transit_seq.jpg", .5, .5, 1.0, "NASA / SDO (Venus transit 2012)", ""),
 "s_seqz":  ("s", "transit_seq.jpg", .5, .22, .55, "NASA / SDO (Venus transit 2012)", ""),
 "s_hmi":   ("s", "transit_hmi.jpg", .5, .5, 1.0, "NASA / SDO (2012)", ""),
 "s_hmiz":  ("s", "transit_hmi.jpg", .40, .38, .38, "NASA / SDO (2012)", ""),
 "s_304":   ("s", "transit_304.jpg", .5, .5, 1.0, "NASA / SDO (Venus transit 2012)", ""),
 # Venus stills (all slow push-in / pull-out)
 "m10":    ("s", "PIA23791.jpg", .785, .5, .43, "NASA / JPL-Caltech (Mariner 10)", ""),
 "m10b":   ("s", "PIA23791.jpg", .225, .5, .43, "NASA / JPL-Caltech (Mariner 10)", ""),
 "m10z":   ("s", "PIA23791.jpg", .80, .45, .30, "NASA / JPL-Caltech (Mariner 10)", ""),
 "v104":   ("s", "PIA00104.jpg", .5, .5, 1.0, MAG, ""),
 "v104z":  ("s", "PIA00104.jpg", .45, .45, .5, MAG, ""),
 "v270":   ("s", "PIA00270.jpg", .5, .5, 1.0, MAG, ""),
 "v270z":  ("s", "PIA00270.jpg", .55, .55, .5, MAG, ""),
 "v271":   ("s", "PIA00271.jpg", .5, .5, 1.0, MAG, ""),
 "maat":   ("s", "PIA00254.jpg", .5, .30, 1.0, MAG, ""),
 "maat2":  ("s", "PIA00106.jpg", .5, .38, 1.0, MAG, ""),
 "vexp":   ("s", "PIA13001.jpg", .5, .5, 1.0, "ESA / NASA / JPL (Venus Express)", ""),
 "mnat":   ("s", "mag_natural.jpg", .5, .5, 1.0, "NASA SVS / Magellan", ""),
 "maph":   ("s", "mag_aphrodite_terra.jpg", .5, .5, 1.0, "NASA SVS / Magellan (false colour)", ""),
 "mish":   ("s", "mag_ishtar_terra.jpg", .36, .62, .55, "NASA SVS / Magellan (false colour)", ""),
 "mbeta":  ("s", "mag_beta_regio.jpg", .5, .5, 1.0, "NASA SVS / Magellan (false colour)", ""),
 "mmaat":  ("s", "mag_maat_mons.jpg", .5, .5, 1.0, "NASA SVS / Magellan (false colour)", ""),
 "mchas":  ("s", "mag_chasmata.jpg", .5, .5, 1.0, "NASA SVS / Magellan (false colour)", ""),
 # Jupiter
 "j2113":  ("v", "heic2113b.mp4", 0, 14, .5, .5, 1.0, 0, HUB, ""),
 "j1914c": ("v", "heic1914c.mp4", 0, 24, .5, .5, 1.0, 0, HUB, ""),
 "j1914c2":("v", "heic1914c.mp4", 8, 16, .5, .5, 0.75, 0, HUB, ""),
 "grs0":   ("v", "heic1914b.mp4", 0, 12, .5, .5, 1.0, 0, HUB, ""),
 "grs1":   ("v", "heic1914b.mp4", 12, 14, .5, .5, 1.0, 0, HUB, ""),
 "grs2":   ("v", "heic1914b.mp4", 26, 14, .5, .5, 1.0, 0, HUB, ""),
 "j2017":  ("v", "heic2017a.mp4", 0, 3.5, .5, .5, 1.0, 0, HUB, ""),
 "aur":    ("v", "heic1613a.mp4", 0, 11, .5, .5, 1.0, 0, HUB, ""),
 "waur":   ("v", "weic2510b.mp4", 0, 33, .40, .5, 0.62, 0, "NASA, ESA, CSA / Webb", ""),
 "jcam":   ("s", "PIA26350.jpg", .5, .5, 1.0, JUNO, ""),
 "jcamz":  ("s", "PIA26350.jpg", .55, .45, .5, JUNO, ""),
 "jcres":  ("s", "PIA21376.jpg", .5, .45, 1.0, JUNO, ""),
 "jgrs":   ("s", "PIA21772.jpg", .5, .5, 1.0, JUNO, ""),
 "jgrs2":  ("s", "PIA21775.jpg", .5, .5, 1.0, JUNO, ""),
 "jpole":  ("s", "PIA21778.jpg", .5, .5, .9, "NASA / JPL-Caltech / SwRI / ASI / INAF / JIRAM (Juno, infrared)", ""),
 "jpole2": ("s", "PIA22335.jpg", .5, .5, 1.0, "NASA / JPL-Caltech / SwRI / ASI / INAF / JIRAM (Juno, infrared)", ""),
 "webb1":  ("s", "jupiter-auroras1.jpg", .5, .5, 1.0, "NASA, ESA, CSA / Webb (2022)", ""),
 "webb2":  ("s", "jupiter-auroras2.jpg", .5, .5, 1.0, "NASA, ESA, CSA / Webb (2022)", ""),
 "sl9":    ("s", "opo9421b.jpg", .5, .5, 1.0, "NASA, ESA / Hubble (1994)", ""),
 "sl9b":   ("s", "opo9433a.jpg", .5, .55, 1.0, "NASA, ESA / Hubble (1994)", ""),
 "jio":    ("s", "PIA25726.jpg", .48, .45, 0.84, JUNO, ""),
 "gal4":   ("s", "PIA00601.jpg", .5, .5, .58, "NASA / JPL (Galileo)", ""),
 "gany":   ("s", "PIA24681.jpg", .5, .5, 1.0, JUNO, ""),
 "io":     ("s", "PIA25887.jpg", .5, .5, 1.0, JUNO, ""),
 "io2":    ("s", "PIA03529.jpg", .5, .5, 1.0, "NASA / JPL / University of Arizona (Galileo)", ""),
 "eur":    ("s", "PIA26331.jpg", .5, .5, 1.0, JUNO, ""),
 "eur2":   ("s", "PIA25330.jpg", .5, .5, .6, "NASA / JPL-Caltech / SwRI (Juno)", ""),
 "clip":   ("s", "PIA26445.jpg", .5, .40, .9, "NASA / JPL-Caltech", "ARTIST'S CONCEPT"),
}
FALLBACK = {"oct23": "flare", "oct23z": "flare2", "feb": "camp3", "feb2": "uv", "o304": "flare", "o171": "uv",
            "ecl": "pole", "ecl2": "fveui", "iss": "camp4", "iss2": "camp5", "iss3": "pole"}

# ---------------------------------------------------------------- shot list: (segment, fraction, source, zoom in(+1)/out(-1))
S = [
 (0, 0, "camp0", 1), (1, 0, "j1914c", 1), (2, 0, "flare", 1), (3, 0, "disk", 1), (4, 0, "v104", -1), (5, 0, "grs1", 1),
 (6, 0, "j2113", 1), (7, 0, "fvdisk", 1), (8, 0, "jio", 1), (8, .55, "v270", -1), (9, 0, "camp1", 1),
 # THE SUN
 (10, 0, "camp2", 1), (11, 0, "gran", 1), (12, 0, "zoomc", 1), (13, 0, "s_multi", 1), (14, 0, "feb", 1), (15, 0, "disk", -1),
 (16, 0, "flare", 1), (17, 0, "camp3", 1), (18, 0, "iss", 1), (19, 0, "fvdisk", 1), (20, 0, "pole", 1), (21, 0, "s_hmi", 1),
 (22, 0, "camp4", 1), (23, 0, "fveui", 1), (24, 0, "camp5", 1), (25, 0, "feb2", 1), (26, 0, "iss2", 1), (27, 0, "s_seq", 1),
 (28, 0, "ecl", 1), (29, 0, "ecl2", 1), (30, 0, "ecl", -1), (31, 0, "camp6", 1), (32, 0, "fveui", -1), (33, 0, "uv", 1),
 (34, 0, "fvcamp", 1), (35, 0, "pole", 1), (36, 0, "gran", -1), (37, 0, "ecl2", 1), (38, 0, "camp0", 1), (39, 0, "oct23", 1),
 (40, 0, "magmap", 1), (41, 0, "fvdopp", 1), (42, 0, "feb", 1), (43, 0, "spots", 1), (44, 0, "s_hmiz", 1), (45, 0, "s_hmi", 1),
 (46, 0, "oct23z", 1), (47, 0, "flare2", 1), (48, 0, "park", 1), (50, 0, "park2", 1), (51, 0, "camp2", 1), (52, 0, "zoomc", 1),
 (53, 0, "feb2", 1), (54, 0, "o304", 1), (55, 0, "iss", 1), (56, 0, "iss2", 1), (57, 0, "oct23", 1), (58, 0, "s_multi", -1),
 (59, 0, "iss3", 1), (60, 0, "fvdisk", 1), (61, 0, "o171", 1), (62, 0, "s_multi", 1), (63, 0, "feb", 1), (64, 0, "o171", 1),
 (65, 0, "pole", 1), (66, 0, "iss3", 1), (67, 0, "fveui", 1), (68, 0, "disk", 1), (69, 0, "s_304", 1), (70, 0, "s_seqz", 1),
 # VENUS (stills only, slow in/out)
 (71, 0, "m10", 1), (72, 0, "v270", -1), (73, 0, "m10b", 1), (74, 0, "m10z", -1), (75, 0, "m10", 1), (76, 0, "v104", -1),
 (77, 0, "v271", 1), (78, 0, "v270z", -1), (79, 0, "mnat", 1), (80, 0, "v104", -1), (81, 0, "v271", 1), (82, 0, "mbeta", -1),
 (83, 0, "mchas", 1), (84, 0, "m10b", -1), (85, 0, "mmaat", 1), (86, 0, "maat", 1), (87, 0, "maat2", -1), (88, 0, "s_seqz", 1),
 (89, 0, "m10z", 1), (91, 0, "m10", -1), (92, 0, "v270", 1), (93, 0, "maph", -1), (94, 0, "m10b", 1), (95, 0, "m10z", -1),
 (96, 0, "mish", 1), (97, 0, "vexp", 1), (98, 0, "v104z", -1), (99, 0, "v271", 1), (100, 0, "mbeta", 1), (101, 0, "maat", 1),
 (102, 0, "maat2", -1), (103, 0, "mmaat", 1), (104, 0, "mchas", -1), (105, 0, "vexp", 1), (106, 0, "m10", -1), (107, 0, "maph", 1),
 (108, 0, "v270", -1), (109, 0, "m10b", 1), (110, 0, "mnat", -1), (111, 0, "v271", 1), (112, 0, "vexp", -1), (113, 0, "mish", 1),
 (114, 0, "maph", -1), (115, 0, "m10z", 1), (116, 0, "m10", -1), (117, 0, "v104", 1), (118, 0, "mchas", -1), (119, 0, "maat", 1),
 (120, 0, "v104z", -1), (121, 0, "m10b", 1), (122, 0, "m10z", 1), (123, 0, "m10", -1), (124, 0, "s_hmi", 1), (125, 0, "s_seq", 1),
 (126, 0, "s_seqz", 1), (127, 0, "s_304", -1), (128, 0, "j2113", 1),
 # JUPITER
 (129, 0, "j2113", 1), (130, 0, "j1914c", 1), (131, 0, "j2017", 1), (132, 0, "j1914c2", 1), (134, 0, "jcam", 1), (135, 0, "j2113", 1),
 (136, 0, "webb2", 1), (137, 0, "jcres", 1), (138, 0, "grs0", 1), (139, 0, "jgrs", 1), (140, 0, "jgrs2", 1), (141, 0, "jcamz", 1),
 (142, 0, "grs1", 1), (144, 0, "grs2", 1), (146, 0, "j1914c", 1), (148, 0, "jgrs", -1), (149, 0, "jpole2", 1), (150, 0, "jpole", 1),
 (152, 0, "webb2", -1), (153, 0, "j1914c2", 1), (155, 0, "aur", 1), (156, 0, "webb1", 1), (157, 0, "webb2", 1), (158, 0, "waur", 1), (159, 0, "sl9", 1),
 (161, 0, "sl9b", 1), (162, 0, "j2113", 1), (163, 0, "jio", 1), (164, 0, "gal4", 1), (166, 0, "gany", 1), (167, 0, "io", 1),
 (169, 0, "io2", 1), (170, 0, "eur", 1), (171, 0, "eur2", 1), (172, 0, "jcam", -1), (173, 0, "eur", 1), (174, 0, "clip", 1),
 (175, 0, "gany", -1), (176, 0, "clip", 1), (177, 0, "eur2", 1), (178, 0, "eur", 1),
 # ENDING
 (179, 0, "camp2", 1), (179, .3, "m10", 1), (179, .62, "grs2", 1), (180, 0, "j2113", 1), (181, 0, "camp0", 1), (182, 0, "j1914c", 1),
 (183, 0, "m10", 1),
]
# shot start times: a new part starts during the music break (title card on the new picture)
first_of_part = {next(k for k, s in enumerate(segs) if s["part"] == p): p for p in range(5)}
starts = []
for (n, fr, src, d) in S:
    if fr == 0 and n in first_of_part and n > 0:
        p = first_of_part[n]; starts.append(OFF[p] - GAP + 0.7)
    else:
        starts.append(max(0.0, T(n, fr) - 0.35) if n else 0.0)
starts.append(TOTAL)
assert all(b - a > 1.5 for a, b in zip(starts, starts[1:])), [(S[k], round(starts[k + 1] - starts[k], 2)) for k in range(len(S)) if starts[k + 1] - starts[k] <= 1.5]

HI = {"eclipse_1080.mp4": "eclipse_wb57.mp4", "iss_aurora_1080.mp4": "iss_aurora.mp4"}   # 4K originals for the final
def srcfile(f):
    return HI[f] if FINAL and f in HI and os.path.exists(f"{C}/{HI[f]}") else f

def resolve(src):
    while src in FALLBACK and not os.path.exists(f"{C}/{V[src][1]}"): src = FALLBACK[src]
    return src

def prep_still(name, f, cx, cy, w):   # crop a 16:9 window and resize to 1.35x output size
    out = f"{SH}/still_{name}.png"
    if os.path.exists(out): return out
    im = Image.open(f"{I}/{f}").convert("RGB"); iw, ih = im.size
    cw = w * iw; ch = cw * 9 / 16
    if ch > ih: ch = ih; cw = ch * 16 / 9
    x0 = min(max(0, cx * iw - cw / 2), iw - cw); y0 = min(max(0, cy * ih - ch / 2), ih - ch)
    if cw > iw:   # wider than image: pad with black
        canvas = Image.new("RGB", (int(cw), int(ch))); canvas.paste(im.crop((0, int(y0), iw, int(y0 + ch))), (int((cw - iw) / 2), 0)); im2 = canvas
    else:
        im2 = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch)))
    im2.resize((int(OW * 1.35) // 2 * 2, int(OH * 1.35) // 2 * 2), Image.LANCZOS).save(out)
    return out

def zoomexpr(D, d):
    z0, z1 = (1.0, 1.13) if d > 0 else (1.13, 1.0)
    return f"({z0}+({z1}-{z0})*(t/{D})*(t/{D})*(3-2*t/{D}))"   # smoothstep

credits = []
files = []
for k, (n, fr, src0, d) in enumerate(S):
    src = resolve(src0)
    D = round(starts[k + 1] - starts[k] + X, 3)
    v = V[src]
    credits.append((starts[k], starts[k + 1], v[-2], v[-1]))
    out = f"{SH}/s{k:03d}_{src}.mp4"; files.append(out)
    if os.path.exists(out) and str(k) not in os.environ.get("REDO", "").split(","): continue
    zz = zoomexpr(D, d)
    geo = (f"scale=w='trunc({OW}*{zz}/2)*2':h='trunc({OH}*{zz}/2)*2':eval=frame:flags=bicubic,"
           f"crop={OW}:{OH}:(iw-{OW})/2:(ih-{OH})/2,setsar=1")
    if v[0] == "s":
        _, f, cx, cy, w = v[:5]
        img = prep_still(src, f, cx, cy, w)
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(D), "-i", img, "-vf",
             f"scale={OW}:{OH},{geo},{GRADE}", "-t", str(D), "-r", str(FPS)] + ENC + [out])
    else:
        _, f, ss, sd, cx, cy, w, pad = v[:8]
        f = srcfile(f)
        avail = dur(f"{C}/{f}") - ss - 0.2
        sd = min(sd, avail)
        k_speed = max(1.0, D / sd)        # slow down if the shot is longer than the source window
        pre = []
        if pad: pre.append("pad='max(iw,ih*16/9)':'max(ih,iw*9/16)':(ow-iw)/2:(oh-ih)/2:black")
        pre.append(f"crop='trunc(iw*{w}/2)*2':'trunc(iw*{w}*9/16/2)*2':'max(0,min(iw-iw*{w},iw*{cx}-iw*{w}/2))':'max(0,min(ih-iw*{w}*9/16,ih*{cy}-iw*{w}*9/32))'")
        pre.append(f"scale={OW}:{OH}:flags=bicubic")
        vf = [f"setpts={k_speed:.4f}*(PTS-STARTPTS)", f"fps={FPS}"] + pre + [geo, GRADE]
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(sd + 0.5), "-i", f"{C}/{f}", "-vf", ",".join(vf),
             "-t", str(D), "-r", str(FPS)] + ENC + [out])
    print(f"shot {k:3d} seg {n:3d} {src:8s} {D:5.1f}s", flush=True)

# ---------------------------------------------------------------- join with cross-dissolves (in chunks)
def chain(fl, st, out):
    inp, fc, last = [], [], "[0:v]"
    for f in fl: inp += ["-i", f]
    for j in range(1, len(fl)):
        o = f"[x{j}]"; fc.append(f"{last}[{j}:v]xfade=transition=fade:duration={X}:offset={st[j] - st[0]:.3f}{o}"); last = o
    run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", last,
         "-t", f"{st[-1] - st[0] + X:.3f}"] + ENC + [out])
CH = 20; parts = []
for c in range(0, len(files), CH):
    fl = files[c:c + CH]; st = starts[c:c + len(fl) + 1]
    out = f"{SH}/chunk{c // CH:02d}.mp4"; chain(fl, st, out); parts.append((out, st[0])); print("chunk", c // CH, flush=True)
chain([p for p, _ in parts], [s for _, s in parts] + [TOTAL], f"video_raw_{OH}.mp4")

# ---------------------------------------------------------------- text: chapter titles, credits, labels (ASS)
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f"{h}:{m:02d}:{s:05.2f}"
sc = OH / 1080
ass = [f"""[Script Info]
ScriptType: v4.00+
PlayResX: {OW}
PlayResY: {OH}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Inter Black,{int(120 * sc)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,{int(6 * sc)},0,1,{2 * sc:.1f},{4 * sc:.1f},5,0,0,0,1
Style: Kicker,Inter ExtraBold,{int(46 * sc)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H50000000,0,0,0,0,100,100,{int(6 * sc)},0,1,{2.2 * sc:.1f},{3.5 * sc:.1f},5,0,0,0,1
Style: Credit,Inter Medium,{int(22 * sc)},&H40FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,{1 * sc:.1f},{1 * sc:.1f},1,{int(40 * sc)},0,{int(32 * sc)},1
Style: Label,Inter Bold,{int(28 * sc)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,{int(3 * sc)},0,3,{8 * sc:.1f},0,7,{int(40 * sc)},0,{int(36 * sc)},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""]
cx, cy = OW // 2, OH // 2
ass.append(f"Dialogue: 0,{ts(0.3)},{ts(OFF[0] + segs[1]['t1'])},Kicker,,0,0,0,,{{\\fad(500,500)\\pos({cx},{int(cy + 80 * sc)})}}100% REAL FOOTAGE · NASA · ESA · HUBBLE · WEBB")
for p, name in ((1, "THE SUN"), (2, "VENUS"), (3, "JUPITER")):
    t0 = OFF[p] - GAP + 0.6; t1 = OFF[p] + 2.4
    ass.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},Kicker,,0,0,0,,{{\\fad(600,700)\\pos({cx},{int(cy - 80 * sc)})}}PART {p}")
    ass.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},Title,,0,0,0,,{{\\fad(600,700)\\pos({cx},{cy})}}{name}")
# merge equal consecutive credits
merged = []
for a, b, cr, lab in credits:
    if merged and merged[-1][2] == cr and merged[-1][3] == lab: merged[-1][1] = b
    else: merged.append([a, b, cr, lab])
for a, b, cr, lab in merged:
    ass.append(f"Dialogue: 0,{ts(a + 0.6)},{ts(b - 0.2)},Credit,,0,0,0,,{{\\fad(400,300)}}{cr}")
    if lab: ass.append(f"Dialogue: 0,{ts(a + 0.4)},{ts(b)},Label,,0,0,0,,{{\\fad(300,300)}}{lab}")
end = OFF[4] + segs[-1]["t1"]
ass.append(f"Dialogue: 1,{ts(end - 1.0)},{ts(TOTAL)},Kicker,,0,0,0,,{{\\fad(600,800)\\pos({cx},{int(cy + 90 * sc)})}}SUBSCRIBE FOR MORE REAL SPACE FOOTAGE")
ass.append(f"Dialogue: 1,{ts(end - 1.0)},{ts(TOTAL)},Title,,0,0,0,,{{\\fad(600,800)\\pos({cx},{cy})}}SPACE SNAPS")
open(f"text_{OH}.ass", "w").write("\n".join(ass) + "\n")

# ---------------------------------------------------------------- audio: voice parts on the timeline + music, ducked
run(["python3", "-I", f"{W}/music.py", f"{TOTAL:.3f}", "music.wav", ",".join(f"{o:.3f}" for o in OFF), ",".join(f"{d:.3f}" for d in PD)])
inp = []
for i in range(5): inp += ["-i", f"voice/part{i}.mp3"]
fc = [f"[{i}:a]aresample=48000,afade=t=in:st=0:d=0.03,adelay={int(OFF[i] * 1000)}|{int(OFF[i] * 1000)}[v{i}]" for i in range(5)]
fc.append("".join(f"[v{i}]" for i in range(5)) + "amix=inputs=5:normalize=0,apad[voice]")
run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[voice]", "-t", f"{TOTAL:.3f}", "-ac", "1", "voice_full.wav"])
name = "space-snaps-long-01.mp4" if FINAL else "space-snaps-long-01-preview.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"video_raw_{OH}.mp4", "-i", "voice_full.wav", "-i", "music.wav", "-filter_complex",
     f"[0:v]subtitles=text_{OH}.ass:fontsdir=/usr/share/fonts/opentype/inter,fade=t=in:st=0:d=0.8,fade=t=out:st={TOTAL - 1.5:.2f}:d=1.5[v];"
     "[1:a]asplit=2[voice][vkey];[2:a]volume=0.55[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium" if FINAL else "veryfast", "-crf", "18" if FINAL else "23",
     "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "256k" if FINAL else "160k", "-t", f"{TOTAL:.3f}",
     "-movflags", "+faststart", name])
print("built", name, round(TOTAL, 1), "s")
