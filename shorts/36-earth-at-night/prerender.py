"""Nile shot: NASA ISS time-lapse (Earth in 4K, Expedition 67-68) slowed 2x with motion interpolation so the
river of light stays on screen while the voice talks about it. 9:16 window (top 74% of the frame) centred on the river.
usage: python3 prerender.py"""
import subprocess
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3.5", "-t", "5.6", "-i", "clips/n2908.mp4", "-vf",
                "crop=1160:2062:1508:0,scale=1080:1920:flags=lanczos,setpts=2.0*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", "clips/nile_slow.mp4"], check=True)
print("ok")
