# Short 24: Real Footage From the Artemis II Moon Mission

Idea 6 Dec 2026: the research for Short 23 showed "shuttle launch from the booster camera" at 59M views. NASA has no direct download of that
shuttle booster footage, so this Short uses the newest real ride-along footage instead: cameras on Orion during Artemis II (April 2026),
the crew's photos from behind the Moon, and footage from inside Orion during re-entry and splashdown.
Chosen by Rodney on 6 Dec 2026. All footage and photos are real NASA material. No animations (NASA's "lunar flyby visualization" is NOT used).

## Voice text
Voice (final, 6 Dec 2026): Fish Audio S2.1 Pro via treg, licensed public voice "Calm Reflective Male Narrator" (reference_id 8acfc846774d43879ebcfa7006d058bf),
no pause tags (Fish reads the punctuation), the outro is part of the take. First take as mp3: $0.0108 (call 01a24cf56b38773c9ca8ffa5633f5a37).
Remade as WAV 44.1 kHz (lossless) on 6 Dec 2026 because the high tones crackled (mp3 artefacts): $0.0108 (call 01a24d904a527d36a36e0811cce79483), 41.4 s. voice.flac = 0.5 s silence + take with the FX below. Timings (segs.json) from silencedetect -42 dB / 0.12 s.

Why: Rodney found the MiniMax voice ("English_ManWithDeepVoice", $0.0784, call 01a24cc478367517b200f19af7ad73b5) too slow, then still too robotic
after the pauses were shortened. Samples tried: Gemini 3.8 Flash TTS "Charon" ($0.0126, 55.5 s, too slow) and Fish default voice ($0.0108;
a first Fish call through the JSON route came back unusable, $0.0108 lost). From free previews of five licensed Fish narrator voices Rodney chose this one.

This is real footage from a rocket flying to the Moon. April, twenty twenty-six. Artemis Two lifts off with four astronauts on board, the first people
to head for the Moon since nineteen seventy-two. After two minutes, the boosters fall away. Five days later, they swing around the far side of the Moon,
and watch the Earth set behind it. Then the Moon blocks out the Sun, a solar eclipse seen from deep space. They reach two hundred fifty-two thousand miles
from Earth. Farther than any humans, ever. Coming home, they slam into the air at thirty-nine times the speed of sound. Outside, over four thousand degrees.
Then three parachutes, and a splash in the Pacific. Follow Space Snaps for a new space fact every day.

EQ (Rodney 6 Dec: "hoge toon / klinkt plat", then "nog iets te scherp" → less treble boost, then "hoge tonen kraken" → lossless voice file, de-esser, lowpass, then "nog steeds scherp" → softer variant B chosen: less treble, stronger de-esser, lowpass 10 kHz): voice.flac (lossless, no extra mp3 step) = 0.5 s silence + take with `equalizer=f=1250:t=o:w=0.9:g=-8,equalizer=f=1400:t=o:w=0.5:g=-4,equalizer=f=750:t=o:w=0.6:g=2,equalizer=f=2200:t=o:w=0.6:g=-4,equalizer=f=3800:t=o:w=1.0:g=2,highshelf=f=5500:g=-4,equalizer=f=180:t=o:w=1:g=2,deesser=i=0.8:m=0.6:f=0.45:s=o,lowpass=f=10000:p=2,alimiter=limit=0.95` (cuts the nasal peak at 1–1.6 kHz, fills the dip at 3–4.5 kHz). Raw take kept locally in proef/take.wav (not in git).

## Shots and big text (top, y≈330)
| Line | Shot | Big text | Label |
|---|---|---|---|
| hook | Orion camera, liftoff 0:21 (turned 90° so the ground is at the bottom) | ARTEMIS II / ON ITS WAY TO THE MOON | REAL FOOTAGE · ORION CAMERA · NASA (first 3.6 s) |
| April 2026, lifts off | KSC launch from the causeway, slow motion (source 0:52) | APRIL 2026 / 4 ASTRONAUTS ON BOARD | REAL LAUNCH FOOTAGE · NASA · SLOW MOTION |
| since 1972 | Orion camera, liftoff 0:38 – the pad falls away | FIRST SINCE 1972 / A CREW HEADING FOR THE MOON | REAL FOOTAGE · ORION CAMERA · NASA |
| boosters | "Climb to Orbit" 0:21 – the solid rocket boosters separate | 2 MINUTES / THEN THE BOOSTERS DROP | |
| far side | art002e012632 – the Moon's curved limb on the far side | THE FAR SIDE / OF THE MOON | REAL ARTEMIS II PHOTOS · NASA |
| Earthset | art002e021278 – Earth sinking behind the Moon | EARTHSET / SEEN FROM BEHIND THE MOON | |
| eclipse | art002e009301 – the Moon fully eclipsing the Sun | SOLAR ECLIPSE / SEEN FROM DEEP SPACE | |
| 252,756 miles | art002e021219 – Earth over the far side | 252,756 MILES / FARTHEST HUMANS HAVE EVER BEEN (count-up) | |
| farther than anyone | art002e009287 – Earth over the Moon's limb (push-in) | | |
| 39× speed of sound | GP011149 0:00 – re-entry glow through the pilot's window (dark top gradient for the text) | 39× / THE SPEED OF SOUND | REAL FOOTAGE · INSIDE ORION · NASA |
| 4,000 °F | GP011149 0:24 | 4,000 °F / OUTSIDE · INSIDE: MID-70s °F | |
| parachutes | GP011149 10:00 – three main parachutes | SPLASHDOWN / PACIFIC OCEAN · 10 APRIL 2026 | |
| splash | "A2 chutes to splashdown" 0:07.9 – the splash | | |
| end card | Splashdown aerial (KSC GSS 60fps) 2:44 – Orion in the water | | REAL SPLASHDOWN FOOTAGE · NASA |

clips/topshade.png: 1080×1920 transparent PNG, black from 62 % opacity at the top fading to 0 at y=760 (numpy/PIL, made once).

## Title
Not CGI: Real Footage From the Artemis II Moon Mission 🚀 #shorts
(Backup: We Went Back to the Moon – Real Artemis II Footage 🌕 #shorts)

## YouTube description
Real footage from NASA's Artemis II mission around the Moon. 🚀
No CGI: cameras on the Orion spacecraft, photos taken by the crew, and footage from inside Orion.
On 1 April 2026, Artemis II lifted off from NASA's Kennedy Space Center with four astronauts: Reid Wiseman, Victor Glover, Christina Koch (NASA) and Jeremy Hansen (CSA) – the first crew to head for the Moon since Apollo 17 in 1972. The solid rocket boosters powered the first two minutes of flight. On 6 April they flew around the far side of the Moon, saw parts of it no human eye had ever seen, watched the Earth set behind the Moon and saw a solar eclipse from deep space. At 252,756 miles from Earth, they became the farthest humans have ever travelled, beating Apollo 13's record from 1970. Coming home, Orion hit the atmosphere at about 39 times the speed of sound, with temperatures outside above 4,000 °F – while the cabin stayed in the mid-70s. On 10 April 2026, three parachutes brought them down in the Pacific off San Diego.

Follow Space Snaps for a new space fact every day!

Credits:
Real footage and photos: NASA (Orion cameras, Artemis II crew photos, Kennedy Space Center launch and splashdown footage)
Voice: AI voice (Fish Audio)
Music: Space Snaps

#space #artemis #artemisii #moon #nasa #rocket #shorts

## Instagram caption
Real footage from NASA's Artemis II mission around the Moon. 🚀
No CGI – cameras on Orion, photos from the crew, and the view from inside during re-entry.
The boosters, the far side of the Moon, an eclipse from deep space and a splash in the Pacific.

Follow @spacesnaps for a new space fact every day 🚀

Credits: NASA · Voice: AI voice (Fish Audio) · Music: Space Snaps

#space #artemis #artemisii #moon #nasa #rocket #spacefacts

## Pinned comment
🔭 Everything in this video is real – cameras on the Orion spacecraft, photos taken by the Artemis II crew, and NASA's launch and splashdown footage (April 2026). Source: images.nasa.gov and nasa.gov
Would you fly around the Moon?

## Fact check (checked 2026-12-06)
- Launch: NASA (video "Orion Camera View of Artemis II Liftoff"): "Artemis II launched at 6:35 p.m. EDT on April 1, 2026 … crew of four … approximately 10-day journey around the Moon and back."
- First since 1972: Apollo 17 (7–19 Dec 1972) was the last crewed Moon mission (see Short 23); Artemis II is the first crew sent to the Moon since. NASA "Artemis II Crew Lunar Flyby Photography Training": "the first people in more than 50 years to set eyes on the far side of the Moon".
- Boosters: NASA (video "Orion Camera View of Artemis II Climb to Orbit"): "the solid rocket boosters that propelled Orion for the first two minutes of flight".
- Flyby five days after launch: launch 1 April, flyby 6 April (NASA "Artemis II Crew Eclipses Record…": "Six days into the … mission", i.e. day 6 counting launch day).
- Far side: same release: "The astronauts will be the first to see some parts of the far side of the Moon with human eyes."
- Earthset: NASA photos art002e021278, art002e021219 ("Earthset … as they passed behind the Moon's far side").
- Eclipse: NASA photo art002e009301 ("the Moon fully eclipsing the Sun").
- Distance record: NASA release "NASA's Artemis II Crew Eclipses Record for Farthest Human Spaceflight": passed Apollo 13's 248,655 miles; "At its farthest point … about 252,756 miles". Voice says "two hundred fifty-two thousand", text shows 252,756.
- Re-entry: NASA "Rigorous Analysis Confirms NASA's Artemis II Heat Shield Performance": "maximum velocity of 39 times the speed of sound and experienced external temperatures exceeding 4,000 degrees Fahrenheit … cabin temperature in the mid-70 degree Fahrenheit range".
- Splashdown: NASA "Artemis II Return to Earth": "splashed down at 8:07 p.m. EDT on April 10, 2026, off the coast of San Diego"; "A2 chutes to splashdown": "the spacecraft's three main parachutes at the moment of … splashdown in the Pacific Ocean".

## Footage (all NASA, images.nasa.gov – download with curl -L over https)
- art002m1200912222_Liftoff_1 – Orion Camera View of Artemis II Liftoff, 3840×2160 59.94p, 0:54
- art002m1200912237_SAJ-Jettison – Orion Camera View of Artemis II Climb to Orbit, 1280×1024 25p, 2:14
- KSC-04012026-C4829 – Artemis II launch (slow motion), 3840×2160 59.94p, 6:28 (cut 0:30–1:20 as launch.mp4)
- GP011149 – Orion Camera View of Artemis II Parachute Deployment and Splashdown (pilot's window), 1920×1080, 11:50, 4 GB (cut 0:00–0:45 and 9:20–11:10)
- A2 chutes to splashdown – 1642×920 30p, 0:26
- KSC-20260410-MH-JBP01-0001-Artemis_II_Splashdown_GSS_Visual_60fps-M19183 – 4096×2160 60p, 2:57, 2.2 GB (cut 2:30–2:57)
- Photos: art002e012632, art002e021278, art002e009301, art002e021219, art002e009287 (~orig.jpg)
Not used: art002m1200970119 (eclipse video, too dark), art002m1200920156 (upper-stage separation), lunarflyby_1min_2160p30 (visualization – not real).
