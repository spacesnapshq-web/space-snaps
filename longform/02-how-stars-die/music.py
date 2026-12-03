# soundtrack for long video 1: calm cinematic drone, a colour per part, swells in the breaks between parts
# usage: python3 music.py TOTAL out.wav OFF0,OFF1,.. DUR0,DUR1,..
import sys, numpy as np, wave
from scipy.signal import butter, sosfilt
tot = float(sys.argv[1]); out = sys.argv[2]
OFF = [float(x) for x in sys.argv[3].split(",")]; PD = [float(x) for x in sys.argv[4].split(",")]
SR = 44100; n = int(tot * SR); t = (np.arange(n) / SR).astype(np.float32)
rng = np.random.default_rng(7)
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x).astype(np.float32)
def env(a, b, ramp=3.0):   # 0..1 window from a to b with soft edges
    return np.clip(np.minimum((t - a) / ramp, (b - t) / ramp), 0, 1).astype(np.float32)
# root per part: hook D, Sun D, Venus C, Jupiter A, ending D
ROOT = [73.42, 73.42, 65.41, 55.0, 73.42]
mix = np.zeros(n, np.float32)
for i in range(5):
    a = OFF[i] - (3.0 if i else OFF[0]); b = OFF[i] + PD[i] + (3.2 if i < 4 else 6)
    e = env(a, b, 2.5); f = ROOT[i]
    mix += e * (0.30 * np.sin(2 * np.pi * f * t) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.05 * t))
                + 0.18 * np.sin(2 * np.pi * 2 * f * t + 0.5 * np.sin(2 * np.pi * 0.11 * t))
                + 0.10 * np.sin(2 * np.pi * 3 * f * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t + 1)))
    for k, m in enumerate((4, 5, 6, 8)):     # soft pad (minor-ish colour)
        r = [4, 4.76, 6, 8][k]
        mix += e * 0.028 * np.sin(2 * np.pi * f * r * t + rng.random() * 6) * (0.6 + 0.4 * np.sin(2 * np.pi * (0.06 + 0.03 * k) * t))
mix += lp(rng.standard_normal(n).astype(np.float32), 90) * 0.5            # low space rumble
# swells + one soft boom at each chapter change
for i in range(1, 5):
    g0 = OFF[i - 1] + PD[i - 1]; g1 = OFF[i]
    sw = np.clip((t - g0) / max(0.1, g1 - g0), 0, 1) * (t < g1 + 0.3)
    mix *= (1 + 0.5 * sw).astype(np.float32)
    j = int((g1 - 0.6) * SR); m = min(n - j, int(3 * SR)); tt = np.arange(m) / SR
    mix[j:j + m] += (0.6 * np.sin(2 * np.pi * (36 + 50 * np.exp(-7 * tt)) * tt) * np.exp(-1.8 * tt)).astype(np.float32)
fade = np.clip(np.minimum(t / 2.0, (tot - t) / 3.0), 0, 1)
mix = np.tanh(mix * fade * 0.6)
pcm = (np.clip(mix, -1, 1) * 30000).astype(np.int16)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(np.repeat(pcm[:, None], 2, 1).tobytes())
print("music ok", round(tot, 1))
