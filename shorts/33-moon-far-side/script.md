# Short 33: The Side of the Moon You Never See

Idea 10 Dec 2026 (research `channel/onderzoek/2026-12-10-nieuwe-onderwerpen.md`: "far side of the moon" 4M views 2 months ago, 990K). Chosen by Rodney ("Ja").
Formula: Short 12–23 recipe (original MiniMax voice, one wow fact, real footage, yellow accent words).

## Voice text (MiniMax speech-2.8-hd, English_ManWithDeepVoice, $0.0668, call 01a26072fc0b79d493f4b45b4906e638)
<#0.5#>This is the side of the Moon you can never see from Earth.<#0.4#> A NASA camera, a million miles away, filmed it passing in front of our planet.<#0.4#> The Moon spins exactly once every time it circles the Earth.<#0.4#> So it always shows us the same face.<#0.4#> No human had ever seen the other side, until nineteen sixty-eight.<#0.4#> The Apollo Eight crew flew behind the Moon, and saw it with their own eyes.<#0.4#> It looks completely different.<#0.4#> Almost no dark plains.<#0.4#> Just craters on top of craters.<#0.4#> And it's not the dark side.<#0.4#> It gets just as much sunlight as the side we see.<#0.4#> ~~In this video, it's fully lit by the Sun.~~

Last sentence re-recorded on its own ($0.0048, call 01a260747fd17edb8d554e20365babd2): "In this video, the far side is in full sunlight."
(Reason: in the first take "the Sun." sounded like "Sunday", and Whisper heard it that way too.)
tighten.py: pauses 0.30 s between sentences, 0.20 s at commas, mid-phrase pauses only capped at 0.18 s (lesson from Short 32: do not cut mid-phrase pauses short). Outro from Short 19. 44.1 s.

## Shots
| Line | Shot | Big text | Label |
|---|---|---|---|
| side you never see | DSCOVR EPIC lunar transit 5 Jul 2016 (real frames, short dissolves) | THE FAR SIDE / OF THE MOON | REAL FOOTAGE · NASA DSCOVR EPIC · 2016 |
| a million miles away | DSCOVR EPIC lunar transit 16 Jul 2015 | 1,000,000 MILES / NASA'S DSCOVR CAMERA | … · 2015 |
| spins once | NASA SVS 4709 "The Moon's Rotation" | 1 SPIN = 1 ORBIT / ONCE EVERY 27 DAYS | VISUALIZATION · NASA |
| same face | LRO near side (GSFC e001861) | SAME FACE | NASA LRO DATA · NEAR SIDE |
| until 1968 | Apollo 8 Earthrise AS08-14-2383 | 1968 / APOLLO 8 | REAL PHOTO · NASA APOLLO 8 · 1968 |
| own eyes | Apollo 8 far side AS08-12-2209 (Joliot-Curie) | THEIR OWN EYES / BORMAN · LOVELL · ANDERS | |
| completely different | LROC WAC far side mosaic (GSFC e001939) | A DIFFERENT WORLD | NASA LRO DATA · FAR SIDE |
| no dark plains | compare.png: e001861 + e001939 side by side | NO DARK PLAINS | NASA LRO DATA · NEAR AND FAR SIDE |
| craters on craters | Apollo 8 AS08-17-2670 | CRATERS ON CRATERS | REAL PHOTO · NASA APOLLO 8 |
| not the dark side | Artemis II art002e012632 | NOT DARK / "THE DARK SIDE" IS A MYTH | REAL PHOTO · NASA ARTEMIS II · 2026 |
| same sunlight | Artemis II art002e012216 | SAME SUNLIGHT | |
| full sunlight | DSCOVR 2016, zoom on the Moon | FULLY LIT / DSCOVR · 5 JULY 2016 | REAL FOOTAGE · NASA DSCOVR EPIC · 2016 |

Build v1 (10 Dec): 45.1 s, −19.7 LUFS. Cover: cover-short-33.png ("THE SIDE OF THE MOON / YOU NEVER SEE").

## Upload texts
Title: The Side of the Moon You Never See 🌕 #shorts

Description:
This is the far side of the Moon, the side you can never see from Earth. 🌕
NASA's EPIC camera on the DSCOVR satellite, about a million miles away, filmed it passing in front of our planet on 5 July 2016.

The Moon spins exactly once every time it circles the Earth (about every 27 days), so it always shows us the same face. No human saw the other side until December 1968, when Frank Borman, Jim Lovell and Bill Anders of Apollo 8 flew behind the Moon. It looks completely different: almost no dark lava plains, just craters on top of craters. And it is not the "dark side": it gets just as much sunlight as the side we see. In this video, the far side is in full sunlight.

Footage: NASA DSCOVR EPIC (lunar transits 2015 and 2016) · NASA Apollo 8 (AS08-14-2383 Earthrise, AS08-12-2209, AS08-17-2670) · NASA/Goddard/Arizona State University (LRO near side and LROC far side mosaic) · NASA Artemis II (art002e012632, art002e012216) · Moon rotation: NASA's Scientific Visualization Studio (SVS 4709, visualization).
Voice: AI voice.

#space #moon #farsideofthemoon #nasa #apollo8 #astronomy #shorts

Pinned comment: Did you know the far side isn't actually dark? 🌕 It gets just as much sunlight as our side.

## Build v2 (10 Dec): smoother DSCOVR footage
Rodney: "Kan je die beelden in het begin niet vloeiender maken". EPIC only took one image every ~18 min (15 real frames from epic.gsfc.nasa.gov).
smooth_epic.py: the Moon moves in a straight line at constant speed, so its real image (frame 7) is placed at the in-between positions;
the Earth behind it cross-fades between the real frames (the spot behind the Moon is filled from the nearest real frame where it is uncovered,
42 px margin so EPIC's colour fringes disappear). Machine interpolation (minterpolate) was rejected: it gave a double Moon.
Used for the hook, the "fully lit" zoom (camera follows the Moon) and the end card.

## Build v3 (10 Dec): Earth turns smoothly too
Rodney: "nu doet de aarde wat de maan eerst deed". smooth_epic.py now also rotates each real frame on the globe towards the in-between moment
(orthographic projection; centre, radius, viewing latitude and 4.72° of rotation per real frame fitted on real frame pairs, which matches
Earth's real rotation in ~18 min) and blends the two neighbouring real frames. The slow zoom on the EPIC shots was removed (it moved in 2-pixel steps).
