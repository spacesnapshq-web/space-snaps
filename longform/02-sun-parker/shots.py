# Shot list for long video 2 (Sun / Parker). Used by build.py and subs.py.
# One shot starts at the start of voice segment `seg` (segs.json, index = sentence) and runs until the next shot.
# fields: seg, src, ss (source start, s), region (x, y, w, h in source pixels, or None = whole frame),
#         mode ("cover" fills 16:9 / "fit" shows the whole region on black), cx, cy (centre, 0-1), z0 -> z1 (zoom), slow, label
# Labels follow KANAALPLAN §3: real footage -> REAL ... ; NASA/ESA visualisations -> ANIMATION.

C = "clips/"
SRC = {
    "wispr": C + "wispr.mp4", "touches": C + "touches.mp4", "peri": C + "peri.mp4", "tour": C + "tour.mp4",
    "flare": C + "flare.mp4", "iss": C + "iss-aurora.mp4", "heat": C + "heatshield.mp4", "visit": C + "parker-visit.mp4",
    "swind": C + "swind.mp4", "sbres": C + "switchback-res.mp4", "sbsun": C + "switchback-sun.mp4",
    "camp20": C + "so-camp20.mp4", "camp21": C + "so-camp21.mp4", "sozoom": C + "so-zoom.mov",
    "sdoA": C + "sdo10-120.mp4", "sdoB": C + "sdo10-1500.mp4", "sdoC": C + "sdo10-2700.mp4", "gopro": C + "eclipse.mp4",
    # stills
    "portrait": C + "parker-portrait.jpg", "portrait2": C + "parker-portrait2.jpg",
    "watch33": C + "KSC-20180812-PH_GEB01_0033.jpg", "watch53": C + "KSC-20180812-PH_GEB01_0053.jpg",
    "watch13": C + "KSC-20180812-PH_GEB01_0013.jpg", "launchpic": C + "KSC-20180812-PH_AWG03_0006.jpg",
    "earth": C + "earth.jpg", "corona": C + "corona-wb57.png", "pole": C + "esa-southpole.png", "cassini": C + "cassini.jpg",
}
STILL = {"portrait", "portrait2", "watch33", "watch53", "watch13", "launchpic", "earth", "corona", "pole", "cassini"}

WA = (1036, 142, 1770, 1886)     # WISPR panel inside NASA's film (no drawn Sun icon, no "to scale")
WB = (645, 0, 2560, 2160)        # large WISPR panel (film 93-98 s and 120-128 s)
HCS = (1000, 143, 2800, 1575)    # WISPR panel + NASA's own "HELIOSPHERIC CURRENT SHEET" label
POLE = (4700, 380, 2000, 1700)   # corona panel of ESA's south-pole collage

L_WISPR = "REAL NASA FOOTAGE · PARKER SOLAR PROBE (WISPR)"
L_SDO = "REAL NASA FOOTAGE · SOLAR DYNAMICS OBSERVATORY · COLOURS ADDED"
L_SO = "REAL ESA & NASA FOOTAGE · SOLAR ORBITER · COLOURS ADDED"
L_ANIM = "ANIMATION · NASA"
L_ISS = "REAL NASA FOOTAGE · ISS · AURORA, NOV 2025 STORM"

SHOTS = [
    # cold open
    (0,   "wispr", 120.0, WB, "cover", .45, .50, 1.00, 1.10, 1.0, L_WISPR),
    (1,   "wispr", 92.6,  WB, "cover", .50, .45, 1.05, 1.15, 1.5, L_WISPR),
    (2,   "wispr", 57.0,  WA, "cover", .50, .55, 1.00, 1.12, 1.0, L_WISPR),
    # promise
    (3,   "touches", 160.0, None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ANIM + " · PARKER SOLAR PROBE"),
    (4,   "sozoom", 0.5,  None, "cover", .55, .55, 1.10, 1.20, 1.0, L_SO),
    (5,   "sdoB", 2.0,    None, "cover", .5, .5, 1.00, 1.15, 1.0, L_SDO),
    (6,   "wispr", 13.0,  None, "cover", .5, .5, 1.00, 1.04, 1.0, "REAL WISPR IMAGES IN A NASA GRAPHIC"),
    (8,   "peri", 2.0,    None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · PARKER'S ORBIT"),
    # act 1 - the giant
    (9,   "sdoA", 1.0,    None, "cover", .5, .5, 1.00, 1.18, 1.0, L_SDO),
    (10,  "flare", 1.0,   None, "cover", .5, .5, 1.05, 1.12, 1.0, L_SDO),
    (11,  "flare", 12.0,  None, "cover", .5, .5, 1.05, 1.12, 1.0, L_SDO),
    (12,  "flare", 21.0,  None, "cover", .5, .5, 1.05, 1.12, 1.0, L_SDO),
    (13,  "sdoC", 3.0,    None, "cover", .5, .5, 1.25, 1.00, 1.0, L_SDO),
    (14,  "sdoB", 15.0,   None, "cover", .5, .5, 1.00, 1.06, 1.0, L_SDO),
    (15,  "camp21", 0.5,  None, "fit", .5, .5, 1.00, 1.06, 1.0, L_SO),
    (16,  "tour", 26.0,   None, "cover", .5, .5, 1.00, 1.10, 1.0, L_ANIM + " · ORBITS"),
    (18,  "sdoA", 20.0,   None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SDO),
    (19,  "earth", 0.0,   None, "fit", .5, .5, 0.80, 0.92, 1.0, "REAL PHOTO · APOLLO 17 · NASA"),
    (20,  "flare", 49.0,  None, "cover", .5, .5, 1.00, 1.12, 1.0, L_SDO),
    (21,  "camp20", 13.0, None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SO),
    (22,  "camp20", 91.0, None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SO),
    (23,  "sdoC", 20.0,   None, "cover", .5, .5, 1.00, 1.12, 1.0, L_SDO),
    (24,  "camp21", 34.0, None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SO),
    (25,  "sozoom", 5.0,  None, "cover", .5, .5, 1.00, 1.08, 1.0, L_SO),
    # act 2 - the mystery and the man
    (27,  "sozoom", 0.0,  None, "cover", .5, .5, 1.00, 1.06, 1.0, L_SO),
    (28,  "gopro", 100.0, None, "cover", .5, .5, 1.00, 1.06, 1.0, "REAL NASA FOOTAGE · WB-57 JET · ECLIPSE, 12 AUG 2026"),
    (30,  "corona", 0.0,  None, "cover", .5, .5, 1.00, 1.12, 1.0, "REAL NASA IMAGE · WB-57 JET TELESCOPE · 12 AUG 2026"),
    (31,  "sdoB", 30.0,   None, "cover", .72, .45, 1.50, 1.65, 1.0, L_SDO),
    (33,  "camp20", 150.0, None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SO),
    (34,  "portrait", 0.0, None, "cover", .5, .4, 1.00, 1.10, 1.0, "EUGENE PARKER · PHOTO 2017 · NASA"),
    (35,  "swind", 0.0,   None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · SOLAR WIND"),
    (41,  "portrait2", 0.0, None, "cover", .5, .4, 1.08, 1.00, 1.0, "EUGENE PARKER · PHOTO 2017 · NASA"),
    (44,  "visit", 120.0, None, "cover", .5, .5, 1.00, 1.06, 1.0, "REAL NASA FOOTAGE · EUGENE PARKER VISITS HIS SPACECRAFT, 2017"),
    (46,  "sdoC", 20.0, None, "cover", .5, .5, 1.00, 1.06, 1.0, L_SDO),
    (48,  "wispr", 87.0,  None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ANIM + " · SOLAR WIND AND EARTH"),
    (50,  "wispr", 180.0, None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ANIM + " · EARTH'S MAGNETIC FIELD"),
    (51,  "iss", 6.0,     None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ISS),
    (53,  "touches", 284.0, None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · PARKER SOLAR PROBE"),
    (55,  "visit", 400.0, None, "cover", .5, .5, 1.00, 1.06, 1.0, "REAL NASA FOOTAGE · EUGENE PARKER VISITS HIS SPACECRAFT, 2017"),
    (57,  "watch33", 0.0, None, "cover", .55, .6, 1.00, 1.12, 1.0, "REAL NASA PHOTO · EUGENE PARKER WATCHES THE LAUNCH, 12 AUG 2018"),
    # act 3 - the journey, storms, first touch
    (58,  "wispr", 0.0,   None, "cover", .5, .5, 1.00, 1.05, 1.6, "REAL NASA FOOTAGE · LAUNCH, 12 AUG 2018"),
    (59,  "tour", 120.0,  None, "cover", .5, .5, 1.00, 1.10, 1.0, L_ANIM + " · ORBITS"),
    (61,  "peri", 30.0,   None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · PARKER'S ORBIT AND VENUS"),
    (63,  "heat", 57.0,   None, "cover", .5, .5, 1.00, 1.06, 1.0, "REAL NASA FOOTAGE · PARKER'S HEAT SHIELD, 2018"),
    (65,  "heat", 80.0,   None, "cover", .5, .5, 1.00, 1.06, 1.0, "REAL NASA FOOTAGE · PARKER'S HEAT SHIELD, 2018"),
    (66,  "heat", 160.0,  None, "cover", .5, .5, 1.00, 1.06, 1.0, "REAL NASA FOOTAGE · PARKER'S HEAT SHIELD, 2018"),
    (68,  "sdoB", 35.0,   None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SDO),
    (71,  "flare", 29.0,  None, "cover", .5, .5, 1.00, 1.10, 1.0, "REAL NASA FOOTAGE · SDO · X8.7 FLARE, 14 MAY 2024 · COLOURS ADDED"),
    (73,  "flare", 55.0,  None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SDO),
    (74,  "camp20", 60.0, None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SO),
    (76,  "sdoA", 30.0,   None, "cover", .5, .5, 1.20, 1.35, 1.0, L_SDO),
    (78,  "wispr", 136.2, None, "cover", .5, .5, 1.00, 1.06, 3.0, "REAL AURORA FOOTAGE · NASA"),
    (80,  "iss", 39.0,    None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ISS),
    (83,  "iss", 72.0,    None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ISS),
    (84,  "sdoC", 5.0,    None, "cover", .5, .5, 1.00, 1.08, 1.0, L_SDO),
    (86,  "sdoA", 35.0,   None, "cover", .5, .5, 1.10, 1.00, 1.0, L_SDO),
    (87,  "touches", 194.0, None, "cover", .5, .5, 1.00, 1.04, 1.0, L_ANIM + " · INSIDE AND OUTSIDE THE CORONA"),
    (89,  "touches", 162.0, None, "cover", .5, .5, 1.05, 1.12, 1.0, L_ANIM + " · PARKER SOLAR PROBE"),
    (91,  "sbsun", 0.0,   None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ANIM + " · SWITCHBACKS"),
    (93,  "sbres", 18.0,  None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ANIM + " · SWITCHBACKS"),
    (95,  "peri", 47.0,   None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · PARKER'S ORBIT"),
    # payoff - the closest pass
    (96,  "peri", 56.0,   None, "cover", .5, .5, 1.00, 1.10, 1.0, L_ANIM + " · PARKER'S ORBIT"),
    (97,  "wispr", 13.0,  None, "cover", .5, .5, 1.00, 1.03, 1.0, "REAL WISPR IMAGES IN A NASA GRAPHIC"),
    (99,  "wispr", 24.0,  None, "cover", .5, .5, 1.00, 1.05, 1.0, "REAL WISPR IMAGES IN A NASA GRAPHIC"),
    (101, "touches", 286.0, None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · PARKER SOLAR PROBE"),
    (102, "touches", 246.0, None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · PARKER SOLAR PROBE"),
    (104, "tour", 300.0,  None, "cover", .5, .5, 1.00, 1.04, 1.0, L_ANIM + " · PARKER'S ORBIT"),
    (106, "launchpic", 0.0, None, "cover", .5, .3, 1.00, 1.06, 1.0, "REAL NASA PHOTO · LAUNCH, 2018"),
    (108, "wispr", 120.0, WB, "cover", .45, .50, 1.00, 1.15, 1.8, L_WISPR + " · CLOSEST EVER"),
    (109, "wispr", 44.5,  None, "cover", .5, .5, 1.00, 1.06, 2.0, L_ANIM + " · PARKER AND ITS WISPR CAMERA"),
    (111, "wispr", 93.0,  WB, "cover", .50, .45, 1.00, 1.12, 1.3, L_WISPR),
    (112, "wispr", 108.0, (0, 380, 3840, 1400), "fit", .5, .5, 1.00, 1.04, 1.0, "REAL WISPR IMAGES · OUTLINES BY NASA"),
    (115, "wispr", 174.0, HCS, "cover", .5, .5, 1.00, 1.05, 1.0, "REAL WISPR IMAGES · LINES AND LABEL BY NASA"),
    (116, "wispr", 75.0,  WA, "cover", .5, .5, 1.00, 1.10, 1.0, L_WISPR),
    (118, "sbres", 28.0,  None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ANIM + " · SWITCHBACKS"),
    (120, "camp20", 117.0, None, "cover", .5, .5, 1.00, 1.10, 1.0, L_SO),
    (121, "peri", 21.0,   None, "cover", .5, .5, 1.00, 1.08, 1.0, L_ANIM + " · PARKER'S ORBIT"),
    # close
    (122, "watch13", 0.0, None, "cover", .6, .4, 1.00, 1.10, 1.0, "REAL NASA PHOTO · EUGENE PARKER AT THE LAUNCH, 2018"),
    (124, "tour", 330.0,  None, "cover", .5, .5, 1.00, 1.06, 1.0, L_ANIM + " · PARKER'S ORBIT"),
    (125, "pole", 0.0,    POLE, "cover", .5, .5, 1.00, 1.08, 1.0, "REAL IMAGE · ESA & NASA / SOLAR ORBITER · SUN'S SOUTH POLE, 2025"),
    (126, "cassini", 0.0, None, "fit", .5, .5, 1.00, 1.06, 1.0, "REAL IMAGE · NASA/JPL · CASSINI"),
]

# big text: (from seg, to seg, BIG, small line)  - dual units on screen (FORMAT-LANG)
BIG = [
    (0, 0, "CLOSEST EVER", "IMAGES OF THE SUN"),
    (1, 1, "430,000 MPH", "692,000 KM/H"),
    (5, 5, "HOTTER OUTSIDE?", "THAN INSIDE"),
    (14, 14, "1.3 MILLION", "EARTHS FIT INSIDE"),
    (15, 15, "99.8%", "OF ALL MASS IN THE SOLAR SYSTEM"),
    (18, 19, "SUN = FRONT DOOR", "EARTH = A COIN, TWO FOOTBALL FIELDS AWAY"),
    (20, 20, "27 MILLION °F", "15 MILLION °C · THE CORE"),
    (21, 22, "4 MILLION TONS", "TURNED INTO ENERGY EVERY SECOND"),
    (23, 23, "8 MINUTES", "FOR SUNLIGHT TO REACH YOU"),
    (24, 24, "10,000 °F", "5,500 °C · THE SURFACE"),
    (32, 32, "1,000,000°+", "THE CORONA"),
    (34, 34, "1958", "EUGENE PARKER, AGE 31"),
    (43, 43, "\"NONSENSE\"", "ONE REVIEWER"),
    (46, 47, "1962", "MARINER 2 MEASURES THE SOLAR WIND"),
    (49, 49, "1,000,000 MPH", "1.6 MILLION KM/H · THE SOLAR WIND"),
    (51, 52, "WE LIVE INSIDE", "THE SUN'S ATMOSPHERE"),
    (57, 57, "12 AUGUST 2018", "EUGENE PARKER, 91, WATCHES THE LAUNCH"),
    (59, 59, "67,000 MPH", "108,000 KM/H · EARTH AROUND THE SUN"),
    (62, 62, "7 × VENUS", "USED AS A BRAKE"),
    (64, 64, "4.5 INCHES", "11.4 CM OF CARBON FOAM"),
    (65, 65, "2,500 °F", "1,370 °C · FRONT OF THE SHIELD"),
    (66, 67, "85 °F", "29 °C · BEHIND IT"),
    (76, 76, "1859", "THE BIGGEST SOLAR STORM ON RECORD"),
    (85, 85, "EVERY 12 SECONDS", "SINCE 2010"),
    (87, 87, "28 APRIL 2021", "INTO THE CORONA"),
    (89, 89, "FIRST TOUCH", "OF A STAR"),
    (96, 96, "24 DECEMBER 2024", "THE CLOSEST PASS"),
    (97, 97, "3.8 MILLION MILES", "6.1 MILLION KM FROM THE SURFACE"),
    (100, 100, "4 YARDS", "FROM THE END ZONE"),
    (101, 101, "430,000 MPH", "692,000 KM/H"),
    (103, 103, "FASTEST", "HUMAN-MADE OBJECT EVER"),
    (104, 105, "NO CONTACT", ""),
    (106, 107, "SIGNAL RECEIVED", "26 DECEMBER 2024"),
    (122, 122, "1927 – 2022", "EUGENE PARKER"),
    (126, 127, "NEXT: CASSINI", ""),
]

CHAPTERS = [(9, "1", "THE GIANT"), (27, "2", "THE MYSTERY"), (58, "3", "THE JOURNEY"), (96, "4", "THE CLOSEST PASS")]

# extra silence in the voice (after segment i, seconds): room for the title and for the payoff footage
GAPS = {2: 2.0, 107: 0.8, 108: 4.0}
TITLE = (2, "THE SPACECRAFT THAT TOUCHED THE SUN")   # shown in the gap after segment 2
TAIL = 16.0   # end screen time after the last word (YouTube end screen: up to 20 s)
