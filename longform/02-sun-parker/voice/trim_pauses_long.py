# Long-video version of shorts/20-dart-asteroid/trim_pauses.py:
# sentence pauses (MiniMax <#0.4#> ≈ 0.8 s) -> 0.6 s, paragraph pauses (<#0.8#> ≈ 1.2 s) -> 1.0 s.
# A long video may breathe a little more than a Short (Shorts use 0.4 s everywhere).
# usage: python3 trim_pauses_long.py in.mp3 out.wav
import subprocess, re, sys
src, dst = sys.argv[1], sys.argv[2]
SENT, PARA = 0.60, 1.00
log = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout)
keep, t = [], 0.0
for a, b in zip(st, en):
    if a < 0.01 or b > dur - 0.05: continue
    k = PARA if b - a > 1.0 else SENT
    if b - a <= k: continue
    keep.append((t, a + k / 2)); t = b - k / 2
keep.append((t, dur))
parts = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[p{i}];" for i, (a, b) in enumerate(keep))
fc = parts + "".join(f"[p{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[o]",
                "-ar", "44100", "-c:a", "pcm_s16le", dst], check=True)
print(src, "pieces", len(keep))
