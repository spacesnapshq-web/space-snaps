# Short 26: How Perseverance Survived 7 Minutes of Terror

First Short in the new **problem → fix chain** format (KANAALPLAN §10). Status: **story version built 7 Dec 2026** (`space-snaps-short-26.mp4`, 40.1 s, not in git), waiting for Rodney's review.
Why this topic: research 6 Dec 2026 (see Short 25) – real Mars landing up to 18M views, little strong competition; NASA has real footage from the spacecraft's own cameras.
All footage real (NASA/JPL-Caltech, NASA/JPL-Caltech/UArizona). The only non-real shot (atmospheric entry) is a NASA/JPL animation → label ANIMATION. No own drawings (§3 rule 6).

## Research table (source: NASA/JPL Mars 2020 landing press kit, jpl.nasa.gov/news/press_kits/mars_2020/landing/mission)
Press kit values are planned values ("about"); landing on 18 Feb 2021 went as planned.

| Step | Problem | Real fix | Why it works | Real number |
|---|---|---|---|---|
| 1 Entry | Hits Mars' air very fast → friction heat | Heat shield | Ablative shield absorbs and carries heat away | entry ≈12,100 mph / 19,500 km/h; shield surface ≈2,370 °F / 1,300 °C, peak ≈75 s after entry |
| 2 Parachute | Still supersonic, air is thin | Supersonic parachute | Large area brakes in thin air | opens ≈240 s after entry, ≈7 mi / 11 km up, at ≈940 mph / 1,512 km/h; 70.5 ft / 21.5 m wide |
| 3 Find a spot | Jezero Crater has cliffs, boulders, dunes | Terrain-Relative Navigation | Cameras compare photos with an onboard map, pick a safe spot | position accurate to ≈130 ft / 40 m in <10 s; can shift touchdown up to 2,000 ft / 600 m |
| 4 Too fast | Parachute alone can't slow it enough in thin air | Drop free from back shell, rocket descent stage | Rockets brake to almost zero | starts ≈190 mph / 306 km/h at 6,900 ft / 2,100 m; slows to 1.7 mph / 2.7 km/h at ≈66 ft / 20 m |
| 5 Touchdown | Rockets near the ground would blast dust and rocks | Sky crane lowers the rover on cables | Engines stay high above the ground | rover lowered 25 ft / 7.6 m below the descent stage, starting at ≈20 m |
| 6 Alone | Radio to Earth takes ≈11 min; no human can steer | Fully autonomous landing | Everything is pre-programmed and decided onboard | EDL ≈7 min; signal ≈11 min 22 s one way |

Unsure / not used: exact touchdown speed (not in press kit), "hottest" claims beyond 1,300 °C.

## Hooks (3 options)
1. **"This is a real photo of a rover falling to Mars."** + HiRISE photo of Perseverance under its parachute (taken from orbit). ← **chosen**: real-footage brand, instantly visual, works without sound (big text: A REAL PHOTO / A ROVER FALLING TO MARS).
2. "Seven minutes. Twelve thousand miles per hour. No help from Earth."
3. "NASA had to land a car on Mars without touching the controls."

## Voice text – story version (7 Dec 2026, after Rodney's feedback: "too many problems, too little story")
**Final voice: MiniMax Speech 2.8 HD "English_ManWithDeepVoice", improved settings** (Rodney 7 Dec: back to the old channel voice, test A chosen):
no pause tags, plain punctuation, language_boost English, speed 1, pitch 0, no emotion, **wav 44.1 kHz** (no mp3). $0.0673 (673 characters,
call 01a251cb71eb792dab73e8d78ad5fc99), 43.7 s. voice.flac = 0.5 s silence + take with only highpass 60 Hz + limiter (no Fish EQ).
Timings (segs.json) from silencedetect -42 dB / 0.12 s. Video 45.7 s, −18.4 LUFS.
Earlier takes kept locally in proef/ (not in git): Fish story version ($0.0101, proef/voice-fish.flac + segs-fish.json), Fish problem-list version
($0.0107, take-v1.wav), MiniMax tests A/B/C ($0.0245 each, proef/stemtest/). Lesson: one tension line up front, then the story; no "Problem 1–5" lists.

This is a real photo of a rover falling to Mars. And no one on Earth could help it. Radio signals take eleven minutes to reach us. The landing takes seven.
So when NASA heard it had hit the atmosphere, it was already on the ground. Or in pieces. It hit the air at twelve thousand miles per hour. The heat shield
glowed at thirteen hundred degrees. A parachute burst open, seventy feet wide. But the crater below was full of cliffs. So the rover looked down, matched
the ground to a map, and steered itself to a safe spot. Rockets fired. A sky crane lowered it on cables. Touchdown. Eleven minutes later, the room exploded.
Follow Space Snaps for a new space fact every day.

## Shots as built (build.py)
Sources (images.nasa.gov): `landing.mp4` = JPL-20210222-M2020f-0001 "Perseverance Rover's Descent and Touchdown on Mars: Onboard Camera Views" (3840x2160, real),
`edl_anim.mp4` = JPL-20201221-M2020f-0002 "Mars 2020 Perseverance Rover Landing Animations" (ANIMATION), `PIA24270.jpg` = HiRISE captured Perseverance during descent (real).
The landing video shows several camera panels side by side; build.py crops one panel per shot (LEFT30, RIGHTRT, GROUND, COLUMN, DUST).

Story version shots: see SHOTS in build.py (hook HiRISE → animation 27/33/47/50 s → real footage: parachute 14.5 s, cliffs 80 s, first look 33 s,
map 140 s, safe spot 156 s, rockets 171 s, sky crane 174 s, touchdown 182 s, mission control 193 s → end card = first frame).
Big text: A REAL PHOTO · 11 MINUTES · OR IN PIECES (red) · 12,100 MPH (red) · 1,300 °C (red) · 70 FT · CLIFFS ✗ (red) · CAMERAS + MAP · SKY CRANE ·
TOUCHDOWN ✓ (green) · ▶▶ 11 MIN LATER. Sound: booms on hook, "or in pieces" and touchdown, one ding on touchdown, whoosh into the time jump.
Video 40.1 s. Cover: `cover-short-26.png`.

## Title
How NASA Landed a Car on Mars 🚀 #shorts
(Backup: This Is a Real Photo of a Rover Falling to Mars #shorts)

## YouTube description
How do you land a car-sized rover on Mars – with no help from Earth? 🚀
Real footage from NASA's Perseverance landing (18 Feb 2021), filmed by cameras on the spacecraft itself.

Radio signals took about 11 minutes to travel between Mars and Earth, and the landing took about 7. So when NASA heard Perseverance had entered the atmosphere, it was already on the ground – or in pieces.
It hit the air at about 12,100 mph (19,500 km/h). The heat shield glowed at about 1,300 °C (2,370 °F). A 70-foot (21.5 m) parachute burst open. The crater below was full of cliffs, so the rover matched camera images to a map and steered itself to a safe spot. Rockets fired, and a sky crane lowered it on cables. Touchdown – and 11 minutes later, mission control exploded.

Follow Space Snaps for a new space fact every day!

Credits:
Real footage: NASA/JPL-Caltech (Perseverance descent and touchdown cameras, mission control)
Real photo: NASA/JPL-Caltech/University of Arizona (HiRISE on Mars Reconnaissance Orbiter)
Animation: NASA/JPL-Caltech (approach and atmospheric entry)
Voice: AI voice (Fish Audio)
Music: Space Snaps

#space #mars #nasa #perseverance #marsrover #shorts

## Pinned comment
🔭 All footage in this video is real – filmed by cameras on NASA's Perseverance spacecraft. Source: NASA/JPL (images.nasa.gov)
(the approach and atmospheric entry at 0:05–0:20 are an animation by NASA/JPL)
Would you have watched those 11 minutes, or looked away? 😬
