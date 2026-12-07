import sys, json, os, numpy as np, wave
from scipy.signal import butter, sosfilt
# soundtrack for Short 27 "Voyager 1 went quiet again" (based on Short 26)
# deep drone that builds through the 2023-24 rescue toward "It answered" (ding), then falls back to a quiet,
# tense bed for the 2026 silence; booms on the hook, "one memory chip had died" and "stopped again"; whoosh on the jump to April 2024
dur = float(sys.argv[1]); out = sys.argv[2]; cuts = [float(c) for c in sys.argv[3].split(",")]
segs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "segs.json")))
L = 0.7
def S(i): return segs[i][0] + L
SR = 44100; n = int(dur * SR); t = np.arange(n) / SR
rng = np.random.default_rng(12)
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
t_deep, t_core, t_lab, t_end = S(5), S(15), S(16), S(16)   # build through the rescue, peak on "It answered"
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
def boom(at, amp=0.95, d=2.2):
    i = int(at * SR); m = min(n - i, int(d * SR)); tt = np.arange(m) / SR
    mix[i:i + m] += amp * np.sin(2 * np.pi * (38 + 60 * np.exp(-8 * tt)) * tt) * np.exp(-2.2 * tt)
for at, a in ((0.0, 0.85), (S(8) - 0.1, 0.6), (S(16) - 0.1, 0.75)):   # hook, dead chip, silent again
    boom(at, a)
r = np.clip((t - (t_core - 2.3)) / 2.0, 0, 1) ** 2 * (t < t_core - 0.25)   # riser into touchdown
mix += bp(rng.standard_normal(n), 1000, 7000) * r * 0.18
def ding(at, amp=0.10):   # soft bell on a green check (two partials, fast decay)
    i = int(at * SR); m = min(n - i, int(1.2 * SR)); tt = np.arange(m) / SR
    mix[i:i + m] += amp * (np.sin(2 * np.pi * 1318.5 * tt) + 0.45 * np.sin(2 * np.pi * 1975.5 * tt)) * np.exp(-5 * tt) * np.minimum(tt / 0.004, 1)
ding(S(15) + 0.05, 0.13)   # only on "It answered"
i0 = int((S(14) - 0.35) * SR); m = int(0.7 * SR); tt = np.arange(m) / SR   # whoosh into the time jump
env = np.sin(np.pi * tt / 0.7) ** 2
mix[i0:i0 + m] += bp(rng.standard_normal(m), 400, 3500) * env * 0.16
fade = np.clip(np.minimum(t / 0.03, (dur - t) / 1.5), 0, 1)
mix = np.tanh(mix * fade * 0.55 * 1.2) / 1.2
st = np.stack([mix, mix], -1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(st, -1, 1) * 32000).astype(np.int16).tobytes())
print("music ok")
