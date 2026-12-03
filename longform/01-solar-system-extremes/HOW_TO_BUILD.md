# How to rebuild long video 1 (for a new Claude session)

Everything needed is in this folder, except the downloaded footage (~7 GB, not in git).
`fetch_clips.sh` downloads all of it again from NASA / ESA / Hubble / Webb.

Branch: `longform-01-edit` (not main).

## Steps
```bash
git fetch origin longform-01-edit && git checkout longform-01-edit
cd longform/01-solar-system-extremes
sudo apt-get install -y ffmpeg fonts-inter        # if missing
pip install numpy scipy pillow                     # if missing
bash fetch_clips.sh        # ~7 GB, 1-2 h (NASA SVS is slow, script retries/resumes)
python3 build.py           # 1080p preview  -> space-snaps-long-01-preview.mp4  (~30 min)
python3 build.py final     # 4K final        -> space-snaps-long-01.mp4          (~2.5 h on 4 cores)
```
`segs.json` (sentence timings) is already committed; `python3 align.py` only needs re-running if the voice files change.

## What the files do
- `script.md` – script; `voice/part0-4.mp3` – voice-over
- `align.py` – matches the voice to script sentences → `segs.json`
- `build.py` – the whole edit: shot list, zooms, crops, crossfades, credits, labels, chapter titles, mix
- `music.py` – generated ambient music bed
- `footage.md` – every source + notes on what was cropped or skipped
- `fetch_clips.sh` – downloads all sources into `clips/` and `clips/img/`

## Delivery note
The 4K file is ~2.9 GB. The Claude app only accepts files up to 400 MB, so a 4K file cannot be sent
in chat. A 1080p copy fits:
```bash
ffmpeg -i space-snaps-long-01.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -preset medium \
  -b:v 2700k -maxrate 4000k -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart \
  space-snaps-long-01-1080p.mp4
```
