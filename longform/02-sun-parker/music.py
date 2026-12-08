# Soundtrack for long video 2: calm warm drone in D (same palette as the Sun Shorts), no booms, whooshes or
# other sound effects (decision 8 Dec). It breathes with the story: quiet under the facts, a slow swell into the
# closest pass, open and bright in the 4 s of pure WISPR footage, soft at the end.
# usage: python3 music.py <duration> music.wav timeline.json
import sys, json, wave, numpy as np
dur = float(sys.argv[1]); out = sys.argv[2]; tl = json.load(open(sys.argv[3]))
seg = tl["segT"]; gaps = tl["gaps"]
SR = 44100; n = int(dur * SR); t = np.arange(n) / SR
rng = np.random.default_rng(2)
def lp(x, f):
    # smooth noise with an FFT low-pass (no scipy needed)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (fr / f) ** 4)
    y = np.fft.irfft(X, len(x)); return y / (np.std(y) + 1e-9) * np.std(x) * min(1, (f / 2000) ** 0.5)

# intensity curve (0..1), keyframes in seconds
k_pay = seg[96][0]; k_saw = gaps["108"][0]; k_saw_end = k_saw + gaps["108"][1]; k_close = seg[122][0]
keys = [(0, .55), (seg[3][0], .35), (seg[9][0], .30), (seg[27][0], .38), (seg[58][0], .42), (seg[87][0], .55),
        (k_pay, .65), (k_saw - 1.0, .70), (k_saw + 0.6, 1.0), (k_saw_end, .9), (k_saw_end + 3, .55),
        (k_close, .40), (seg[-1][1], .45), (dur, .30)]
kx, ky = zip(*keys)
lvl = np.interp(t, kx, ky)

# chord changes every ~16 s between D, Bm and G (slow, never busy)
chords = [(146.8, 220.0, 293.7, 370.0), (123.5, 185.0, 246.9, 293.7), (98.0, 146.8, 196.0, 246.9), (146.8, 220.0, 293.7, 440.0)]
CL = 16.0
idx = (t // CL).astype(int) % len(chords)
xf = np.clip((t % CL) / 3.0, 0, 1)   # 3 s crossfade into each chord
pad = np.zeros(n)
for c in range(len(chords)):
    on = (idx == c) * xf + (idx == (c + 1) % len(chords)) * (1 - xf) * ((t % CL) < 3.0)
    on = np.convolve(on, np.ones(2205) / 2205, mode="same")
    for j, f in enumerate(chords[c]):
        ph = rng.random() * 6
        pad += on * 0.05 * np.sin(2 * np.pi * f * t + ph + 0.3 * np.sin(2 * np.pi * 0.11 * t)) * (0.65 + 0.35 * np.sin(2 * np.pi * (0.05 + 0.02 * j) * t))

drone = (0.30 * np.sin(2 * np.pi * 36.7 * t) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.06 * t))
         + 0.20 * np.sin(2 * np.pi * 73.4 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.045 * t + 1))
         + 0.07 * np.sin(2 * np.pi * 110.0 * t + 0.6 * np.sin(2 * np.pi * 0.17 * t)))
air = lp(rng.standard_normal(n), 900) * 0.035
rumble = lp(rng.standard_normal(n), 100) * 0.6
shimmer = sum(0.012 * np.sin(2 * np.pi * f * t + rng.random() * 6) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t + k)) for k, f in enumerate((587.3, 740.0, 880.0)))

mix = drone * (0.6 + 0.5 * lvl) + pad * (0.5 + 0.9 * lvl) + air * lvl + rumble * (0.3 + 0.7 * lvl) + shimmer * np.clip((lvl - .5) * 2, 0, 1)
fade = np.clip(np.minimum(t / 1.5, (dur - t) / 3.0), 0, 1)
mix = np.tanh(mix * fade * 0.9) * 0.8
# light stereo width: tiny delay on the right channel
d = int(0.012 * SR)
st = np.stack([mix, np.concatenate([np.zeros(d), mix[:-d]])], -1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(st, -1, 1) * 32000).astype(np.int16).tobytes())
print("music ok")
