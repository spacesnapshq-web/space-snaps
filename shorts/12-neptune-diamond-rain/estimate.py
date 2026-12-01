# estimated voice timings (seconds, voice-relative) for a preview without the mp3
import json, sys
SEGS = ["On Neptune, it rains diamonds.", "Not water.", "Not ice.", "Real diamonds.",
 "Neptune has the fastest winds in the solar system:", "up to thirteen hundred miles per hour.",
 "But the real story is deep inside.",
 "Its atmosphere contains methane,", "a gas rich in carbon.",
 "Thousands of miles down,", "the pressure is over a million times stronger than on Earth.",
 "There, the carbon could be squeezed into diamonds,", "falling like hailstones toward the core.",
 "In 2017,", "scientists blasted plastic with powerful lasers,", "and tiny diamonds appeared.",
 "So right now, on Neptune,", "it might be raining diamonds.",
 "Follow Space Snaps for a new space fact every day."]
t = 0.5; out = []
for s in SEGS:
    n = len(s.replace("2017", "twenty seventeen").split())
    d = n / 3.0 + 0.1
    out.append([round(t, 2), round(t + d, 2), s])
    t += d + (0.45 if s.endswith((".", ":")) else 0.2)
json.dump(out, open(sys.argv[1], "w"), indent=0)
print("voice end", round(t, 2))
