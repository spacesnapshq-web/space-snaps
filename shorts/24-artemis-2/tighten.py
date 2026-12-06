# Short 24: tighter voice (Rodney 6 Dec: "de spraak moet wat vloeiender") - same MiniMax take, pauses shortened
# usage: python3 tighten.py   (voice-no-outro.mp3 + ../19-space-body/voice.mp3 -> voice.mp3, segs.json)
import subprocess, json
P = 0.05   # padding kept around each speech chunk (silencedetect -35 dB, d=0.25)
CH = [(0.68, 3.88), (4.72, 5.14), (5.60, 6.68), (7.39, 10.17), (10.98, 14.58), (15.34, 16.31), (17.04, 18.28), (19.09, 19.97),
      (20.23, 22.26), (23.08, 25.15), (25.98, 27.70), (28.36, 30.96), (31.79, 34.74), (35.46, 36.89), (37.22, 37.54), (38.32, 42.49),
      (43.29, 43.92), (44.24, 45.84), (46.72, 48.00), (48.72, 50.28)]
GAP = [0.30, 0.12, 0.25, 0.30, 0.30, 0.15, 0.30, 0.15, 0.30, 0.30, 0.18, 0.30, 0.22, 0.15, 0.30, 0.30, 0.12, 0.30, 0.18]   # after chunk i
TEXT = [("This is real footage from a rocket flying to the Moon.", [0]), ("April 2026.", [1, 2]),
        ("Artemis II lifts off with four astronauts on board.", [3]), ("The first people to head for the Moon since 1972.", [4]),
        ("After two minutes,", [5]), ("the boosters fall away.", [6]), ("Five days later, they swing around the far side of the Moon.", [7, 8]),
        ("And they watch the Earth set behind it.", [9]), ("Then the Moon blocks out the Sun,", [10]), ("a solar eclipse seen from deep space.", [11]),
        ("They reach 252,000 miles from Earth.", [12]), ("Farther than any humans, ever.", [13, 14]),
        ("Coming home, they slam into the air at 39 times the speed of sound.", [15]), ("Outside, over 4,000 degrees.", [16, 17]),
        ("Then three parachutes,", [18]), ("and a splash in the Pacific.", [19])]
START = 0.63   # keep the opening pause close to the original (0.68 s)
fc, lab, new, t = [], [], [], START
fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{START - P}[g0]"); lab.append("[g0]")
for i, (a, b) in enumerate(CH):
    a0, b0 = a - P, b + P
    fc.append(f"[0:a]atrim={a0}:{b0},asetpts=N/SR/TB,afade=t=in:d=0.01,afade=t=out:st={b0 - a0 - 0.01:.3f}:d=0.01[c{i}]"); lab.append(f"[c{i}]")
    new.append((round(t + P, 2), round(t + P + b - a, 2))); t += b0 - a0
    g = GAP[i] if i < len(GAP) else 0.55
    fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{g}[s{i}]"); lab.append(f"[s{i}]"); t += g
fc.append("[1:a]atrim=start=35.47,asetpts=N/SR/TB[o]"); lab.append("[o]")
fc.append("".join(lab) + f"concat=n={len(lab)}:v=0:a=1")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voice-no-outro.mp3", "-i", "../19-space-body/voice.mp3", "-filter_complex", ";".join(fc),
                "-ar", "44100", "-ac", "1", "-b:a", "256k", "voice.mp3"], check=True)
segs = [[new[ix[0]][0], new[ix[-1]][1], txt] for txt, ix in TEXT]
segs.append([round(t + 0.14, 2), round(t + 0.14 + 2.76, 2), "Follow Space Snaps for a new space fact every day."])   # outro speech starts 0.14 s in
open("segs.json", "w").write("[" + ",\n".join(json.dumps(s, ensure_ascii=False) for s in segs) + "]\n")
print("voice end of take", round(t, 2))
