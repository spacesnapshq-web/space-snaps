"""Nile shot: NASA ISS time-lapse (Earth in 4K, Expedition 67-68) slowed 3.8x with motion interpolation (source 6.3-9.15 s: the ribbon is in frame the whole time) so the
river of light stays on screen while the voice talks about it. 9:16 window (top 74% of the frame) centred on the river.
The NASA video repeats every 5th frame (24 fps material in 30 fps): decimate drops the copies first,
otherwise each copy becomes a visible hitch once slowed down.
usage: python3 prerender.py"""
import subprocess
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "6.3", "-t", "2.85", "-i", "clips/n2908.mp4", "-vf",
                "decimate=cycle=5,crop=1160:2062:1508:0,scale=1080:1920:flags=lanczos,setpts=3.8*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", "clips/nile_slow.mp4"], check=True)
print("ok")
