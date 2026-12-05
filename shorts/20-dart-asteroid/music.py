import sys, json, os, numpy as np, wave
from scipy.signal import butter, sosfilt
# soundtrack for Short 20 "NASA Crashed a Spacecraft Into an Asteroid" (based on Short 19)
# deep drone in D minor: builds through the approach into the impact, calms down for Hubble,
# rises again into the result; booms only on 3 moments (hook, "On purpose", "-32 minutes"); no whooshes, no flashes
dur = float(sys.argv[1]); out = sys.argv[2]; cuts = [float(c) for c in sys.argv[3].split(",")]
segs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "segs.json")))
L = 0.7
def S(i): return segs[i][0] + L
SR = 44100; n = int(dur * SR); t = np.arange(n) / SR
rng = np.random.default_rng(20)
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
t_imp, t_hub, t_res, t_end = S(3), S(7), S(9), S(14)
build = (np.clip(t / t_imp, 0, 1) ** 1.5 * (t < t_hub)
         + (t >= t_hub) * (0.35 + 0.55 * np.clip((t - t_hub) / (t_res - t_hub), 0, 1)) * (t < t_end)
         + (t >= t_end) * 0.25)
build = np.convolve(build, np.ones(4410) / 4410, mode="same")    # no hard steps
drone = (0.30 * np.sin(2 * np.pi * 36.7 * t) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.07 * t))
         + 0.22 * np.sin(2 * np.pi * 73.4 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t + 1))
         + 0.12 * np.sin(2 * np.pi * 110.0 * t + 0.6 * np.sin(2 * np.pi * 0.2 * t))
         + 0.08 * np.sin(2 * np.pi * 87.3 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.09 * t)))
pad = sum(0.035 * np.sin(2 * np.pi * f * t + rng.random() * 6) * (0.6 + 0.4 * np.sin(2 * np.pi * (0.13 + 0.05 * k) * t))
          for k, f in enumerate((293.7, 349.2, 440.0, 587.3)))
rumble = lp(rng.standard_normal(n), 110) * (0.4 + 2.4 * build)
mix = drone * (0.8 + 0.6 * build) + pad * (0.7 + 0.3 * (t > t_end)) + rumble
ph = 2 * np.pi * np.cumsum(0.8 + 2.0 * build) / SR            # slow pulse, speeds up on the approach
mix += 0.22 * np.sin(2 * np.pi * 55 * t) * (0.5 + 0.5 * np.sin(ph)) ** 6 * build
def boom(at, amp=0.95, d=2.2):
    i = int(at * SR); m = min(n - i, int(d * SR)); tt = np.arange(m) / SR
    mix[i:i + m] += amp * np.sin(2 * np.pi * (38 + 60 * np.exp(-8 * tt)) * tt) * np.exp(-2.2 * tt)
for at, a in ((0.0, 0.85), (t_imp - 0.1, 0.8), (t_res - 0.1, 0.6)):   # hook, "On purpose", -32 minutes
    boom(at, a)
r = np.clip((t - (t_imp - 2.3)) / 2.0, 0, 1) ** 2 * (t < t_imp - 0.1)   # riser into the impact
mix += bp(rng.standard_normal(n), 1000, 7000) * r * 0.18
fade = np.clip(np.minimum(t / 0.03, (dur - t) / 1.5), 0, 1)
mix = np.tanh(mix * fade * 0.55 * 1.2) / 1.2
st = np.stack([mix, mix], -1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(st, -1, 1) * 32000).astype(np.int16).tobytes())
print("music ok")
