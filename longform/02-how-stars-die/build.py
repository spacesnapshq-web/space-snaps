# Space Snaps long video 2: How Stars Die (16:9)
# usage: python3 build.py            -> 1080p30 preview  (space-snaps-long-02-preview.mp4)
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
ESO = "ESO"; HUB = "ESA/Hubble & NASA"; WEBB = "NASA, ESA, CSA / Webb"; EHT = "EHT Collaboration (via ESO)"
DSS = "ESO / Digitized Sky Survey 2"
V = {
 # Betelgeuse
 "bz":     ("v", "eso2003b.mp4", 9, 16, .5, .5, 1.0, 0, DSS, ""),
 "bz2":    ("v", "eso2003b.mp4", 16, 10, .5, .5, 1.0, 0, DSS, ""),
 "bvlt":   ("v", "eso2003b.mp4", 26.5, 9, .5, .5, 1.0, 0, ESO, ""),
 "bdisk":  ("v", "eso2003b.mp4", 35.5, 4, .5, .5, 1.0, 0, ESO, ""),
 "bdim":   ("v", "eso2003c.mp4", 0, 25, .5, .5, 0.80, 0, "ESO / M. Montargès et al.", ""),
 "s_b19":  ("s", "eso2003a.jpg", .5, .5, 1.0, "ESO / M. Montargès et al. (Dec 2019)", ""),
 "s_bdust":("s", "eso2003d.jpg", .5, .5, 1.0, "ESO / P. Kervella / M. Montargès et al.", ""),
 # Antares
 "az":     ("v", "eso1726b.mp4", 4, 22, .5, .5, 1.0, 0, DSS, ""),
 "az2":    ("v", "eso1726b.mp4", 22, 14, .5, .5, 1.0, 0, DSS, ""),
 "aimg":   ("v", "eso1726b.mp4", 45.5, 4.3, .5, .5, 1.0, 0, "ESO / K. Ohnaka", ""),
 "s_ant":  ("s", "eso1726a.jpg", .5, .5, 1.0, "ESO / K. Ohnaka", ""),
 # Eta Carinae
 "ez":     ("v", "heic1912b.mp4", 8, 22, .5, .5, 1.0, 0, HUB, ""),
 "ez2":    ("v", "heic1912b.mp4", 30, 14, .5, .5, 1.0, 0, HUB, ""),
 "eend":   ("v", "heic1912b.mp4", 44, 10.5, .5, .5, 1.0, 0, HUB, ""),
 "s_eta":  ("s", "heic1912a.jpg", .5, .5, 1.0, HUB, ""),
 "s_etaz": ("s", "heic1912a.jpg", .55, .45, .55, HUB, ""),
 # Southern Ring + Helix (white dwarfs)
 "rz":     ("v", "weic2207a.mp4", 20, 24, .5, .5, 1.0, 0, WEBB, ""),
 "rend":   ("v", "weic2207a.mp4", 46, 13.5, .5, .5, 1.0, 0, WEBB, ""),
 "s_ring": ("s", "weic2207a.jpg", .25, .5, .5, WEBB, ""),
 "s_ringz":("s", "weic2207a.jpg", .25, .5, .26, WEBB, ""),
 "s_ring2":("s", "weic2207a.jpg", .75, .5, .5, WEBB, ""),
 "hpan":   ("v", "weic2601b.mp4", 0, 30, .5, .5, 1.0, 0, WEBB, ""),
 "s_helix":("s", "heic0307a.jpg", .5, .5, 1.0, "NASA, ESA, C.R. O'Dell (Vanderbilt) et al. / Hubble", ""),
 "s_helixz":("s", "heic0307a.jpg", .5, .5, .5, "NASA, ESA, C.R. O'Dell (Vanderbilt) et al. / Hubble", ""),
 "s_hwebb":("s", "weic2601a.jpg", .5, .5, 1.0, WEBB, ""),
 # Southern Crab (sky zoom only, generic star fields)
 "sky1":   ("v", "heic1907b.mp4", 2, 14, .5, .5, 1.0, 0, DSS, ""),
 "sky2":   ("v", "heic1907b.mp4", 16, 16, .5, .5, 1.0, 0, DSS, ""),
 "scrab":  ("v", "heic1907b.mp4", 38, 11.5, .5, .5, 1.0, 0, HUB, ""),
 # SN 1987A + LMC
 "sn87":   ("v", "heic1704a.mp4", 0, 14.8, .5, .5, 0.62, 0, HUB, ""),
 "sn87b":  ("v", "heic1704a.mp4", 0, 14.8, .5, .5, 0.80, 0, HUB, ""),
 "s_lmc":  ("s", "heic1704a.jpg", .5, .5, 1.0, HUB, ""),
 "s_lmcz": ("s", "heic1704a.jpg", .45, .45, .5, HUB, ""),
 # Cassiopeia A
 "cz":     ("v", "weic2311b.mp4", 28, 18, .5, .5, 1.0, 0, WEBB, ""),
 "cend":   ("v", "weic2311b.mp4", 46, 13.5, .5, .5, 1.0, 0, WEBB, ""),
 "cpan":   ("v", "weic2624a.mp4", 0, 30, .5, .5, 1.0, 0, WEBB, ""),
 "s_cas":  ("s", "weic2330a.jpg", .5, .5, 1.0, WEBB, ""),
 "s_casz": ("s", "weic2330a.jpg", .45, .45, .45, WEBB, ""),
 "s_casm": ("s", "weic2311a.jpg", .5, .5, .8, WEBB, ""),
 # Crab Nebula
 "kpan":   ("v", "heic2607b.mp4", 0, 30, .5, .5, 1.0, 0, HUB, ""),
 "kwpan":  ("v", "weic2326a.mp4", 0, 30, .5, .5, 1.0, 0, WEBB, ""),
 "kz":     ("v", "weic2326c.mp4", 12, 18, .5, .5, 1.0, 0, WEBB, ""),
 "kend":   ("v", "weic2326c.mp4", 32, 17.5, .5, .5, 1.0, 0, WEBB, ""),
 "kmiri":  ("v", "weic2417a.mp4", 0, 30, .5, .5, 1.0, 0, WEBB, ""),
 "s_crab": ("s", "heic0515a.jpg", .5, .5, 1.0, HUB, ""),
 "s_crabc":("s", "heic0515a.jpg", .5, .5, .32, HUB, ""),
 "s_crab24":("s", "heic2607a.jpg", .5, .5, .8, HUB, ""),
 "s_crabw":("s", "weic2326a.jpg", .5, .5, 1.0, WEBB, ""),
 "s_crabwc":("s", "weic2326a.jpg", .52, .5, .35, WEBB, ""),
 # kilonova
 "kilo":   ("v", "heic1717b.mp4", 0, 20, .5, .5, 1.0, 0, "ESO / L. Calçada / M. Kornmesser (via ESA/Hubble)", "ARTIST'S IMPRESSION"),
 "kilo2":  ("v", "heic1717b.mp4", 20, 17, .5, .5, 1.0, 0, "ESO / L. Calçada / M. Kornmesser (via ESA/Hubble)", "ARTIST'S IMPRESSION"),
 "s_kilo": ("s", "heic1717a.jpg", .5, .33, .75, "NASA and ESA / Hubble (NGC 4993, Aug 2017)", ""),
 "s_kiloz":("s", "heic1717a.jpg", .52, .30, .35, "NASA and ESA / Hubble (NGC 4993, Aug 2017)", ""),
 # Milky Way centre / Sgr A*
 "gz":     ("v", "eso1825c.mp4", 0, 20, .5, .5, 1.0, 0, DSS, ""),
 "gz2":    ("v", "eso1825c.mp4", 20, 22, .5, .5, 1.0, 0, ESO, ""),
 "gz3":    ("v", "eso1825c.mp4", 42, 19, .5, .5, 1.0, 0, ESO, ""),
 "s2":     ("v", "eso1825b.mp4", 0, 20, .5, .5, 1.0, 0, "ESO / M. Kornmesser", "ARTIST'S IMPRESSION"),
 "sgz":    ("v", "eso2208mwb.mp4", 9, 26, .5, .5, 1.0, 0, ESO, ""),
 "alma":   ("v", "eso2208mwb.mp4", 0.2, 4.0, .5, .5, 1.0, 0, "ESO (ALMA, part of the Event Horizon Telescope)", ""),
 "sgimg":  ("v", "eso2208mwb.mp4", 40.5, 11.5, .5, .5, 1.0, 0, EHT, ""),
 "s_sgr":  ("s", "eso2208a.jpg", .5, .5, 1.0, EHT, ""),
 "s_sgrp": ("s", "eso2406a.jpg", .5, .5, 1.0, EHT, ""),
 # M87
 "mz":     ("v", "opo1332a.mp4", 4, 26, .5, .5, 1.0, 0, HUB, ""),
 "mjet":   ("v", "opo1332a.mp4", 30, 11.5, .5, .5, 1.0, 0, HUB, ""),
 "s_m87":  ("s", "eso1907a.jpg", .5, .5, 1.0, EHT, ""),
 "s_m87z": ("s", "eso1907a.jpg", .5, .5, .55, EHT, ""),
 "s_m87p": ("s", "eso2105a.jpg", .5, .5, 1.0, EHT, ""),
 "s_jet":  ("s", "opo0020a.jpg", .5, .5, 1.0, "NASA and The Hubble Heritage Team (STScI/AURA)", ""),
 # deep field
 "s_deep": ("s", "weic2209a.jpg", .5, .5, 1.0, WEBB, ""),
 "s_deepz":("s", "weic2209a.jpg", .45, .55, .5, WEBB, ""),
}
FALLBACK = {}

# ---------------------------------------------------------------- shot list: (segment, fraction, source, zoom in(+1)/out(-1))
S = [
 # HOOK
 (0, 0, "kend", 1), (1, 0, "s_crab", 1), (3, 0, "rend", 1), (4, 0, "cend", 1), (5, 0, "s_crabwc", 1), (6, 0, "kmiri", 1),
 (7, 0, "sgimg", 1), (8, 0, "s_eta", -1), (9, 0, "bdisk", 1),
 # PART 1 DYING STARS
 (10, 0, "bz", 1), (12, 0, "bvlt", 1), (14, 0, "s_b19", 1), (15, 0, "bdisk", 1), (17, 0, "s_b19", -1), (18, 0, "az", 1),
 (21, 0, "sky1", 1), (23, 0, "s_ant", 1), (24, 0, "az2", 1), (26, 0, "bz2", 1), (28, 0, "s_b19", 1), (30, 0, "bdim", 1),
 (33, 0, "s_bdust", 1), (33, .55, "s_b19", 1), (35, 0, "bvlt", 1), (36, 0, "bz2", 1), (37, 0, "bz", -1), (38, 0, "az", 1), (40, 0, "aimg", 1), (41, 0, "s_ant", 1),
 (42, 0, "ez", 1), (44, 0, "ez2", 1), (45, 0, "eend", 1), (46, 0, "s_etaz", 1), (47, 0, "sky2", 1), (50, 0, "rz", 1),
 (52, 0, "rend", 1), (53, 0, "s_ring", 1), (54, 0, "s_ringz", 1), (56, 0, "s_ring2", -1), (57, 0, "s_helix", 1), (58, 0, "hpan", 1),
 (59, 0, "s_hwebb", 1), (60, 0, "s_eta", 1), (61, 0, "ez2", 1), (63, 0, "s_etaz", -1), (64, 0, "az2", 1), (66, 0, "scrab", 1),
 (68, 0, "s_casz", 1), (69, 0, "s_lmc", 1), (70, 0, "s_lmcz", 1), (71, 0, "s_lmc", 1), (72, 0, "sky1", 1), (73, 0, "sky2", 1), (75, 0, "s_lmc", -1),
 (76, 0, "gz", 1), (77, 0, "s_lmcz", 1), (79, 0, "sn87", 1), (80, 0, "sn87b", 1), (82, 0, "cz", 1), (83, 0, "cend", 1),
 (84, 0, "s_cas", 1), (85, 0, "cpan", 1), (87, 0, "s_casm", 1), (88, 0, "s_casz", -1), (89, 0, "s_crab24", 1),
 # PART 2 NEUTRON STARS
 (92, 0, "sky2", 1), (93, 0, "kz", 1), (95, 0, "kend", 1), (96, 0, "s_crab", 1), (97, 0, "kpan", 1), (98, 0, "s_crabc", 1),
 (100, 0, "s_crabwc", 1), (102, 0, "kwpan", 1), (104, 0, "s_crabw", -1), (105, 0, "kmiri", 1), (107, 0, "s_crabc", -1), (109, 0, "kpan", 1),
 (111, 0, "s_crab24", 1), (112, 0, "kend", 1), (114, 0, "s_crabwc", 1), (115, 0, "sky1", 1), (117, 0, "gz", 1), (117, .6, "s_crabc", 1), (119, 0, "s_crab", 1),
 (120, 0, "kwpan", 1), (122, 0, "kmiri", 1), (124, 0, "s_crabc", 1), (126, 0, "s_crab24", -1), (127, 0, "kpan", 1), (128, 0, "gz2", 1),
 (130, 0, "s_crabw", 1), (132, 0, "gz3", 1), (133, 0, "s_crabwc", 1), (134, 0, "s_crabwc", -1), (135, 0, "sn87b", 1), (137, 0, "s_lmcz", 1),
 (138, 0, "kilo", 1), (141, 0, "kilo2", 1), (142, .5, "gz3", 1), (144, 0, "s_kilo", 1), (145, 0, "kilo2", 1), (146, 0, "s_kiloz", 1), (147, 0, "s_kilo", -1),
 (148, 0, "kend", 1), (150, 0, "s_crab", -1), (151, 0, "kmiri", 1), (152, 0, "s_crabc", 1), (155, 0, "sgz", 1),
 # PART 3 BLACK HOLES
 (156, 0, "sgz", 1), (158, 0, "sgimg", 1), (159, 0, "s_m87z", 1), (161, 0, "s_sgr", 1), (162, 0, "gz", 1), (164, 0, "sky2", 1),
 (165, 0, "gz2", 1), (166, 0, "sky1", 1), (168, 0, "gz", 1), (170, 0, "gz3", 1), (171, 0, "sky2", 1), (172, 0, "s2", 1), (174, 0, "s_m87z", 1),
 (176, 0, "s2", 1), (177, .45, "s_sgr", 1), (178, 0, "s_sgrp", 1), (179, 0, "sgimg", 1), (179, .6, "s2", 1), (181, 0, "gz2", 1), (182, .4, "gz3", 1), (183, 0, "s_m87p", 1),
 (184, 0, "gz", 1), (186, 0, "gz2", 1), (187, 0, "gz3", 1), (189, 0, "s2", 1), (191, 0, "gz3", 1), (192, 0, "sgz", 1),
 (194, 0, "sgimg", 1), (196, 0, "s_deepz", 1), (197, 0, "alma", 1), (199, 0, "alma", -1), (200, 0, "s_deepz", 1), (201, 0, "mz", 1), (202, 0, "s_m87", 1),
 (203, 0, "s_m87z", 1), (204, 0, "s_m87", 1), (205, 0, "s_m87p", 1), (207, 0, "mjet", 1), (208, 0, "s_jet", 1), (209, 0, "mjet", 1), (211, 0, "sgz", 1),
 (212, 0, "s_sgr", 1), (213, 0, "s_sgrp", 1), (214, 0, "s_m87z", -1), (215, 0, "gz3", 1), (217, 0, "s2", 1), (218, 0, "s_deep", 1),
 (219, 0, "s_sgr", -1), (221, 0, "s_deep", 1), (222, 0, "s_deepz", 1), (224, 0, "mz", 1), (225, 0, "s_m87", 1), (226, 0, "s_m87p", -1),
 (228, 0, "s_sgrp", 1), (229, 0, "s_sgr", 1),
 # ENDING
 (230, 0, "s_ring", 1), (231, 0, "rend", 1), (232, 0, "kend", 1), (233, 0, "sgimg", 1), (234, 0, "cend", 1), (235, 0, "s_crab", 1),
 (236, 0, "s_helix", 1), (237, 0, "s_deep", 1), (239, 0, "s_m87", 1),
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
# drop a shot that would start less than 2 s after the previous kept shot (or less than 2 s before the next)
kS, kst = [], []
for k in range(len(S)):
    if kst and starts[k] - kst[-1] < 2.0: continue
    kS.append(S[k]); kst.append(starts[k])
while len(kst) > 1 and TOTAL - kst[-1] < 2.0: kS.pop(); kst.pop()
S, starts = kS, kst + [TOTAL]
print("shots:", len(S))
assert all(b - a > 1.5 for a, b in zip(starts, starts[1:])), [(S[k], round(starts[k + 1] - starts[k], 2)) for k in range(len(S)) if starts[k + 1] - starts[k] <= 1.5]

HI = {}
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
ass.append(f"Dialogue: 0,{ts(0.3)},{ts(OFF[0] + segs[1]['t1'])},Kicker,,0,0,0,,{{\\fad(500,500)\\pos({cx},{int(cy + 80 * sc)})}}REAL IMAGES · ESO · HUBBLE · WEBB · EHT")
for p, name in ((1, "DYING STARS"), (2, "NEUTRON STARS"), (3, "BLACK HOLES")):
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
ass.append(f"Dialogue: 1,{ts(end - 1.0)},{ts(TOTAL)},Kicker,,0,0,0,,{{\\fad(600,800)\\pos({cx},{int(cy + 90 * sc)})}}SUBSCRIBE FOR MORE OF THE REAL UNIVERSE")
ass.append(f"Dialogue: 1,{ts(end - 1.0)},{ts(TOTAL)},Title,,0,0,0,,{{\\fad(600,800)\\pos({cx},{cy})}}SPACE SNAPS")
open(f"text_{OH}.ass", "w").write("\n".join(ass) + "\n")

# ---------------------------------------------------------------- audio: voice parts on the timeline + music, ducked
run(["python3", "-I", f"{W}/music.py", f"{TOTAL:.3f}", "music.wav", ",".join(f"{o:.3f}" for o in OFF), ",".join(f"{d:.3f}" for d in PD)])
inp = []
for i in range(5): inp += ["-i", f"voice/part{i}.mp3"]
fc = [f"[{i}:a]aresample=48000,afade=t=in:st=0:d=0.03,adelay={int(OFF[i] * 1000)}|{int(OFF[i] * 1000)}[v{i}]" for i in range(5)]
fc.append("".join(f"[v{i}]" for i in range(5)) + "amix=inputs=5:normalize=0,apad[voice]")
run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[voice]", "-t", f"{TOTAL:.3f}", "-ac", "1", "voice_full.wav"])
name = "space-snaps-long-02.mp4" if FINAL else "space-snaps-long-02-preview.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"video_raw_{OH}.mp4", "-i", "voice_full.wav", "-i", "music.wav", "-filter_complex",
     f"[0:v]subtitles=text_{OH}.ass:fontsdir=/usr/share/fonts/opentype/inter,fade=t=in:st=0:d=0.8,fade=t=out:st={TOTAL - 1.5:.2f}:d=1.5[v];"
     "[1:a]asplit=2[voice][vkey];[2:a]volume=0.55[mus];"
     "[mus][vkey]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];"
     "[duck][voice]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium" if FINAL else "veryfast", "-crf", "18" if FINAL else "23",
     "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "256k" if FINAL else "160k", "-t", f"{TOTAL:.3f}",
     "-movflags", "+faststart", name])
print("built", name, round(TOTAL, 1), "s")
