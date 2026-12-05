# shortens the long pauses MiniMax puts in for <#0.4#> (~0.8 s) to max 0.4 s; keeps the 0.68 s lead
# pauses under 0.5 s inside a sentence are cut to 0.2 s (Short 21)
# usage: python3 trim_pauses.py voice_raw.mp3 voice.mp3
import subprocess, re, sys
src, dst = sys.argv[1], sys.argv[2]; KEEP = 0.40
log = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout)
keep, t = [], 0.0
for a, b in zip(st, en):
    if a < 0.01 or b > dur - 0.05: continue
    k = 0.2 if b - a < 0.5 else KEEP
    if b - a <= k: continue
    keep.append((t, a + k / 2)); t = b - k / 2
keep.append((t, dur))
parts = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[p{i}];" for i, (a, b) in enumerate(keep))
fc = parts + "".join(f"[p{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[o]",
                "-c:a", "libmp3lame", "-b:a", "256k", "-ar", "44100", dst], check=True)
print("pieces", len(keep))
