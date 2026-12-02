# estimated voice timings (seconds, voice-relative) for a preview without the mp3
import json, sys
SEGS = ["There's a storm on Jupiter bigger than the entire Earth.", "It's called the Great Red Spot.",
 "Its winds reach over four hundred miles per hour.", "Faster than any hurricane ever recorded on Earth.",
 "And it's old.", "Astronomers have watched it for nearly two hundred years.",
 "In the 1800s, it was so wide", "that three Earths could fit side by side.",
 "Today it is shrinking,", "but it is still wide enough to swallow the Earth.",
 "NASA's Juno spacecraft found it reaches about two hundred miles deep.",
 "Nobody knows how long it will last.", "One day, it might be gone.",
 "Follow Space Snaps for a new space fact every day."]
t = 0.5; out = []
for s in SEGS:
    n = len(s.replace("1800s", "eighteen hundreds").split())
    d = n / 3.0 + 0.1
    out.append([round(t, 2), round(t + d, 2), s])
    t += d + (0.45 if s.endswith((".", ":")) else 0.2)
json.dump(out, open(sys.argv[1], "w"), indent=0)
print("voice end", round(t, 2))
