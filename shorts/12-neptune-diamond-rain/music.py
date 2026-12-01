import sys, json, os, numpy as np, wave
from scipy.signal import butter, sosfilt
# soundtrack for "It Rains Diamonds on Neptune" (based on pro-template/music.py)
# cold, deep drone in E minor that sinks and builds toward the core, crystal chimes on the diamond shots,
# booms only on 3 big moments, no whooshes, no flashes
dur = float(sys.argv[1]); out = sys.argv[2]; cuts = [float(c) for c in sys.argv[3].split(",")]
segs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "segs.json")))
L = 0.7
def S(i): return segs[i][0] + L
SR = 44100; n = int(dur * SR); t = np.arange(n) / SR
rng = np.random.default_rng(12)
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
t_deep, t_core, t_lab, t_end = S(9), S(11), S(13), S(16)
build = np.clip((t - t_deep + 4) / (t_core - t_deep + 4), 0, 1) * (t < t_lab) + (t >= t_lab) * 0.25
drone = (0.30 * np.sin(2 * np.pi * 41.2 * t) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.07 * t))
         + 0.22 * np.sin(2 * np.pi * 82.4 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t + 1))
         + 0.12 * np.sin(2 * np.pi * 123.5 * t + 0.6 * np.sin(2 * np.pi * 0.2 * t))
         + 0.08 * np.sin(2 * np.pi * 98.0 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.09 * t)))
pad = sum(0.035 * np.sin(2 * np.pi * f * t + rng.random() * 6) * (0.6 + 0.4 * np.sin(2 * np.pi * (0.13 + 0.05 * k) * t))
          for k, f in enumerate((329.6, 392.0, 493.9, 659.3)))
rumble = lp(rng.standard_normal(n), 110) * (0.4 + 2.4 * build)
mix = drone * (0.8 + 0.6 * build) + pad * (0.7 + 0.3 * (t > t_lab)) + rumble
ph = 2 * np.pi * np.cumsum(0.8 + 2.0 * build) / SR            # slow pulse, speeds up while we sink
mix += 0.22 * np.sin(2 * np.pi * 55 * t) * (0.5 + 0.5 * np.sin(ph)) ** 6 * build
# crystal chimes while diamonds are on screen (soft, high, random)
def chime(at, f, amp):
    i = int(at * SR); m = min(n - i, int(2.5 * SR))
    if m <= 0: return
    tt = np.arange(m) / SR; env = np.exp(-tt * 2.2) * np.clip(tt / 0.004, 0, 1)
    mix[i:i + m] += amp * env * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 3))
NOTES = (987.8, 1174.7, 1318.5, 1480.0, 1975.5)
for a, b in ((0.0, cuts[1] + 2.5), (t_core - 0.3, t_lab + 0.5), (S(15), S(15) + 1.5), (t_end, cuts[-1])):
    at = a + rng.uniform(0.1, 0.5)
    while at < b:
        chime(at, rng.choice(NOTES), rng.uniform(0.03, 0.06)); at += rng.uniform(0.35, 0.8)
def boom(at, amp=0.95, d=2.2):
    i = int(at * SR); m = min(n - i, int(d * SR)); tt = np.arange(m) / SR
    mix[i:i + m] += amp * np.sin(2 * np.pi * (38 + 60 * np.exp(-8 * tt)) * tt) * np.exp(-2.2 * tt)
for at, a in ((0.0, 0.9), (t_core - 0.25, 0.85), (S(17), 0.7)):
    boom(at, a)
r = np.clip((t - (t_core - 2.3)) / 2.0, 0, 1) ** 2 * (t < t_core - 0.25)   # riser into the diamonds
mix += bp(rng.standard_normal(n), 1000, 7000) * r * 0.18
fade = np.clip(np.minimum(t / 0.03, (dur - t) / 1.5), 0, 1)
mix = np.tanh(mix * fade * 0.55 * 1.2) / 1.2
st = np.stack([mix, mix], -1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(st, -1, 1) * 32000).astype(np.int16).tobytes())
print("music ok")
