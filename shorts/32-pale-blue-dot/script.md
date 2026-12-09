# Short 32 — This Tiny Dot Is Earth (Pale Blue Dot)

Formula: original (Short 12–23). Replaces the paused Short 27 (Voyager 1); reuses its clips.

## Voice text (MiniMax speech-2.8-hd, English_ManWithDeepVoice; outro spliced in; pauses 0.15 s inside / 0.30 s between sentences)
<#0.5#>This tiny dot is Earth.<#0.4#> Voyager 1 took this photo in 1990,<#0.3#> about four billion miles from home.<#0.4#> Earth is smaller than a single pixel.<#0.4#> That beam of light is sunlight,<#0.3#> scattered inside the camera.<#0.4#> Carl Sagan asked NASA to turn the camera around for one last look.<#0.4#> Thirty-four minutes later,<#0.3#> Voyager's cameras were switched off forever.<#0.4#> Everyone you have ever known lived on that dot.<#0.4#> And Voyager is still flying.<#0.4#> Last month,<#0.3#> it became the first spacecraft to reach one light-day from Earth.<#0.4#> Its signal now takes a full day to reach us.<#0.4#> Look again at that dot.<#0.3#> That's us.

## Shot plan
| Line | Shot | Label |
|---|---|---|
| This tiny dot is Earth | PIA23645 (2020 remaster), slow push in to the dot at (0.595, 0.520) | REAL PHOTO · NASA/JPL VOYAGER 1 |
| Voyager 1, 1990, 4 billion miles | SVS 15120 orbit-exit animation | ANIMATION · NASA |
| Smaller than a pixel | PIA23645 deep zoom on the dot | REAL PHOTO · NASA/JPL |
| Beam = scattered sunlight | PIA23645 wide (the rays) | REAL PHOTO · NASA/JPL |
| Sagan asked, one last look | PIA00451 Family Portrait mosaic, pan | REAL PHOTOS · NASA/JPL VOYAGER 1 |
| 34 minutes later, cameras off | PIA00453 (the six planets) | REAL PHOTOS · NASA/JPL |
| Everyone you know | PIA00452 original 1990 frame | REAL PHOTO · NASA/JPL · 1990 |
| Still flying | SVS 15120 Voyager beauty shot | ANIMATION · NASA |
| Last month, one light-day | PIA23682 Deep Space Network dish (Canberra) | REAL PHOTO · NASA |
| Signal takes a day | SVS 15120 beauty shot 2 | ANIMATION · NASA |
| Look again / that's us | PIA23645 push in to the dot again | REAL PHOTO · NASA/JPL |

## Fact check
- Taken 14 Feb 1990 by Voyager 1, ~4 billion miles away (NASA SVS 13544; JPL gives ~3.8 billion). Earth = 0.12 pixel (NASA).
- The rays are sunlight scattered in the camera optics, because Earth was only a few degrees from the Sun (JPL).
- Carl Sagan proposed turning the camera back (JPL/NASA).
- Frames taken at 04:48 GMT, "just 34 minutes before Voyager 1 powered off its cameras forever" (JPL, Pale Blue Dot Revisited, 2020).
- 18 Nov 2026: Voyager 1 is the first human-made object one light-day (~16.1 billion miles) from Earth (NASA). Science data silent since 14 Nov, but the carrier signal still arrives: "its signal" is correct.
- "Look again at that dot. That's here. That's home. That's us." — Carl Sagan, Pale Blue Dot (1994); voice uses a short paraphrase.

## Upload
**Title:** This Tiny Dot Is Earth 🌍 #shorts

**Description:**
This tiny dot is Earth: the Pale Blue Dot. Voyager 1 took this photo on 14 February 1990, about 4 billion miles from home, at Carl Sagan's request. Earth is smaller than a single pixel, and the beam around it is sunlight scattered inside the camera. Just 34 minutes later, Voyager 1's cameras were switched off forever. And Voyager is still flying: on 18 November 2026 it became the first spacecraft to reach one light-day from Earth, so its signal now takes a full day to reach us.

"Look again at that dot. That's here. That's home. That's us." – Carl Sagan

Footage: NASA/JPL-Caltech (PIA23645 "Pale Blue Dot Revisited", PIA00452, PIA00451 Family Portrait) · NASA Apollo 17 (AS17-148-22727 "Blue Marble") · NASA Deep Space Network (PIA23682) · Voyager animations: NASA's Scientific Visualization Studio (SVS 15120).
Voice: AI voice.

#space #voyager1 #palebluedot #nasa #carlsagan #earth #shorts

**Pinned comment:** Every person you have ever known is somewhere in that pixel. 🌍

## Build notes
- Original formula (Short 31 build.py) + new "pz" mode (exact PIL zoom on the Earth pixel; ffmpeg's scale+crop drifted at big zooms).
- Voice: original recipe, pauses 0.15 s inside / 0.30 s between sentences, 0.45 s before "That's us" (v1 in proef/).
- 44.8 s, −19.7 LUFS. Phone version: 1080p, 30 fps, CRF 21.

## Build v3 (9 dec)
- Hakkelige stukken opgelost: de zinnen "…turn the camera around for one last look", "Everyone you have ever known lived on that dot" en "Its signal now takes a full day to reach us" opnieuw los ingesproken (zonder pauzetags, ~$0,015) en ingeplakt. Geen knippen meer midden in een zin.
- 43,6 s, −19,6 LUFS.
- v4: Voyager Aarde+Maan (PIA00013, vaag) vervangen door de scherpe Blue Marble-foto van Apollo 17 (AS17-148-22727, NASA, publiek domein).
