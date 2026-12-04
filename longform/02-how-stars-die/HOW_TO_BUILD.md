# How to rebuild long video 2 (for a new Claude session)

Everything needed is in this folder, except the downloaded footage (~3.5 GB, not in git).
`fetch_clips.sh` downloads all of it again from ESO / ESA-Hubble / ESA-Webb.

Branch: `longform-02-how-stars-die`.

## Steps
```bash
cd longform/02-how-stars-die
sudo apt-get install -y ffmpeg fonts-inter        # if missing
pip install numpy scipy pillow                     # if missing
bash fetch_clips.sh        # ~3.5 GB
python3 build.py           # 1080p preview -> space-snaps-long-02-preview.mp4 (~30 min on 4 cores)
python3 build.py final     # 4K final      -> space-snaps-long-02.mp4
```
`segs.json` (sentence timings) is committed; `python3 align.py` only needs re-running if the voice files change.
Voice: `voice/tts0-4.json` are the exact MiniMax requests (speech-2.8-hd, English_ManWithDeepVoice), `voice/part0-4.mp3` the result. Cost: $1.93.

## Files
- `script.md` – script; `voice/` – voice-over; `align.py` – sentence timings → `segs.json`
- `build.py` – the edit: sources (V), shot list (S), labels, credits, chapter titles, mix
- `music.py` – generated ambient music; `youtube.md` – title, description, chapters, credits, pinned comment
