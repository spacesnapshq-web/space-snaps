# Short 26: How Perseverance Survived 7 Minutes of Terror

First Short in the new **problem → fix chain** format (KANAALPLAN §10). Status: **built 6 Dec 2026** (`space-snaps-short-26.mp4`, 47.3 s, not in git), waiting for Rodney's review.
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

## Voice text (126 words)
Voice: Fish Audio S2.1 Pro via treg, channel voice (reference_id 8acfc846774d43879ebcfa7006d058bf), WAV 44.1 kHz, 6 Dec 2026: $0.0107
(call 01a24dbd6164795192cab4d3cc60b558), 45.6 s. voice.flac = 0.5 s silence + take with the channel EQ (see Short 25). Timings (segs.json)
from silencedetect -42 dB / 0.12 s; "Problem X:" merged with its sentence. Raw take in proef/take.wav (not in git).

This is a real photo of a rover falling to Mars. Taken from orbit. Perseverance hit the atmosphere at twelve thousand miles per hour. Problem one: heat. The heat shield reached thirteen hundred degrees Celsius. Problem two: it's still supersonic. So a parachute opens, seventy feet wide. Problem three: the crater is full of cliffs and boulders. So cameras compare the ground with a map, and pick a safe spot. Problem four: Mars air is too thin to stop it. So the rover drops free, and rockets fire. Problem five: rockets would blast rocks everywhere. So a sky crane lowers the rover on cables. Touchdown. And no one on Earth could help. Radio takes eleven minutes. Follow Space Snaps for a new space fact every day.

## Shots as built (build.py)
Sources (images.nasa.gov): `landing.mp4` = JPL-20210222-M2020f-0001 "Perseverance Rover's Descent and Touchdown on Mars: Onboard Camera Views" (3840x2160, real),
`edl_anim.mp4` = JPL-20201221-M2020f-0002 "Mars 2020 Perseverance Rover Landing Animations" (ANIMATION), `PIA24270.jpg` = HiRISE captured Perseverance during descent (real).
The landing video shows several camera panels side by side; build.py crops one panel per shot (LEFT30, RIGHTRT, GROUND, COLUMN, DUST).

| Seg | Shot | Big text | Label (now at y 1505, inside the safe zone) |
|---|---|---|---|
| 0 hook | PIA24270 inset, parachute + back shell, push-in | A REAL PHOTO / A ROVER FALLING TO MARS | REAL PHOTO · NASA MRO (HiRISE) (y 525) |
| 1 orbit | PIA24270, pan from inset to the box in the wide photo | | |
| 2 12,000 mph | anim 37.5 s, capsule arriving at Mars | 12,100 MPH (red count-up) / 19,500 KM/H ↑ | ANIMATION · NASA/JPL |
| 3 heat | anim 47.0 s, streak in the Martian sky | 1,300 °C (red count-up) / 2,370 °F ↑ · THE HEAT SHIELD | ANIMATION · NASA/JPL |
| 4 heat shield | anim 50.0 s, glowing shield | | ANIMATION · NASA/JPL |
| 5 supersonic | landing 13.0 s, 30%-speed panel, parachute bursting out | SUPERSONIC ✗ (red) / PROBLEM 2 · STILL TOO FAST | REAL FOOTAGE · NASA/JPL |
| 6 parachute | landing 18.0 s, real-time panel, parachute open | ✓ PARACHUTE (green) / 70 FT · 21.5 M WIDE | |
| 7 cliffs | landing 80.0 s, down-look camera, cliffs | CLIFFS ✗ / PROBLEM 3 · AND BOULDERS | REAL FOOTAGE · NASA/JPL |
| 8 map | landing 140.0 s, ground (push-in) | ✓ CAMERAS + MAP / IT PICKS A SAFE SPOT | |
| 9 too thin | landing 156.0 s, ground rushing up | AIR TOO THIN ✗ / PROBLEM 4 · CAN'T STOP IT | |
| 10 rockets | landing 171.0 s, left column: descent stage + rover | ✓ ROCKETS / 190 → 1.7 MPH · 306 → 2.7 KM/H | REAL FOOTAGE · NASA/JPL |
| 11 flying rocks | landing 173.0 s, rover down-look camera, dust | FLYING ROCKS ✗ / PROBLEM 5 | |
| 12 sky crane | landing 174.0 s, left column on cables | ✓ SKY CRANE / ROVER 25 FT · 7.6 M BELOW | |
| 13 touchdown | landing 182.0 s, left column, dust | TOUCHDOWN ✓ | |
| 14 no help | landing 193.0 s, JPL mission control celebrating | ▶▶ 11 MIN LATER / EARTH FINDS OUT | REAL FOOTAGE · NASA/JPL MISSION CONTROL |
| 15 outro | end card = exactly the first frame (loop) | | REAL PHOTO · NASA MRO (HiRISE) |

Sound: drone building to touchdown, booms on hook / sky crane / touchdown, soft "ding" on every green ✓, whoosh into the ▶▶ time jump.
Not used: "Mars air is 1% of Earth's" (not checked) → "AIR TOO THIN". Cover: `cover-short-26.png` (first frame + title).

## Title
How NASA Landed a Car on Mars 🚀 #shorts
(Backup: This Is a Real Photo of a Rover Falling to Mars #shorts)

## YouTube description
How do you land a car-sized rover on Mars? 🚀
Real footage from NASA's Perseverance landing (18 Feb 2021), filmed by cameras on the spacecraft itself.
Perseverance hit the atmosphere at about 12,100 mph (19,500 km/h). The heat shield reached about 1,300 °C (2,370 °F). A 70-foot (21.5 m) supersonic parachute slowed it down, cameras compared the ground with a map to find a safe spot, rockets braked it from 190 mph to 1.7 mph, and a sky crane lowered the rover on cables. The whole landing took about seven minutes – and because radio signals took about 11 minutes to reach Earth, the rover had to do it all by itself.

Follow Space Snaps for a new space fact every day!

Credits:
Real footage: NASA/JPL-Caltech (Perseverance descent and touchdown cameras)
Real photo: NASA/JPL-Caltech/University of Arizona (HiRISE on Mars Reconnaissance Orbiter)
Animation: NASA/JPL-Caltech (atmospheric entry)
Voice: AI voice (Fish Audio)
Music: Space Snaps

#space #mars #nasa #perseverance #marsrover #shorts

## Pinned comment
🔭 All footage in this video is real – filmed by cameras on NASA's Perseverance spacecraft. Source: nasa.gov / jpl.nasa.gov
(the entry scene at the start is an animation by NASA/JPL)
Which part would scare you most: the heat, the parachute or the sky crane?
