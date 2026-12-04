# Short 15: This Is a Real Photo of a Black Hole

Why this topic (research 4 Dec 2026, treg): black-hole Shorts are among the biggest in the niche
(FactoHolic "What Is a Black Hole" 38M, "Largest Black Hole Ever" 4.7M, "The Largest Known Black Hole" 4.5M,
"The Biggest Black Hole Ever Found" 4.1M – most of them SpaceEngine renders, not real images).
Our angle: the actual EHT photo, with checked facts. Also the first test of the title formula "This Is a Real Photo of …" (KANAALPLAN §4).

## Voice text
Voice: MiniMax Speech 2.8 HD, "English_ManWithDeepVoice" (via treg, same voice as Short 12–14). Pauses as <#0.4#>.
pronunciation_dict: "M87/M eighty-seven". Cost $0.064 (643 characters). Length 42.9 s.

This is a real photo of a black hole.
Not a drawing. Not a simulation.
It sits at the heart of the galaxy M87, fifty-five million light-years away.
It weighs six and a half billion times as much as our Sun.
Its event horizon is wider than the orbits of all eight planets.
To see it, astronomers linked radio telescopes across the planet into one telescope the size of the Earth.
Sharp enough to read a newspaper in New York from a café in Paris.
The dark center is its shadow.
Light that falls in never comes out.
Follow Space Snaps for a new space fact every day.

## Big text on screen (top, y≈330)
- frame 1: A BLACK HOLE + label REAL EHT IMAGE
- 55 MILLION (counting up) / LIGHT-YEARS AWAY
- 6.5 BILLION / TIMES THE SUN
- WIDER THAN / ALL 8 PLANET ORBITS
- EARTH-SIZED / TELESCOPE (+ label ANIMATION at the bottom: eso1907g is an ESO animation)
- NEW YORK - PARIS / READ A NEWSPAPER
- THE SHADOW

## Title
This Is a Real Photo of a Black Hole 🕳️ #shorts

## YouTube description
This is a real photo of a black hole. 🕳️
Real image from the Event Horizon Telescope (EHT).
The black hole at the heart of the galaxy M87 is 55 million light-years away and weighs 6.5 billion times as much as our Sun. Its event horizon is wider than the orbits of all eight planets. To photograph it, astronomers linked radio telescopes around the world into one Earth-sized telescope – sharp enough to read a newspaper in New York from a café in Paris.

Follow Space Snaps for a new space fact every day!

Credits:
Image and footage: (CC BY 4.0) EHT Collaboration · ESO/L. Calçada, Digitized Sky Survey 2, ESA/Hubble, RadioAstron, De Gasperin et al., Kim et al., EHT Collaboration
The telescope-network shot (0:21–0:28) is an animation by ESO/L. Calçada.
Voice: AI voice (MiniMax)
Music: Space Snaps

#space #blackhole #eventhorizontelescope #astronomy #science #shorts

## Instagram caption
This is a real photo of a black hole. 🕳️
Real image from the Event Horizon Telescope.
55 million light-years away, 6.5 billion times the mass of our Sun – and photographed by a telescope the size of the Earth.

Follow @spacesnaps for a new space fact every day 🚀

Credits: EHT Collaboration, ESO/L. Calçada, DSS2, ESA/Hubble, RadioAstron · Voice: AI voice (MiniMax) · Music: Space Snaps

#space #blackhole #m87 #astronomy #science #universe #spacefacts

## Pinned comment
🔭 The black hole in this video is real – photographed by the Event Horizon Telescope (the globe with lines at 0:21 is an ESO animation). Source: eso.org/public/news/eso1907
Which black hole should we show next?

## Fact check (checked 2026-12-04, ESO press release eso1907, 10 April 2019)
- "first direct visual evidence of a supermassive black hole and its shadow" – ESO/EHT.
- Centre of Messier 87, Virgo cluster; "55 million light-years from Earth", "mass 6.5 billion times that of the Sun" (ESO).
  (Some sources say 53 million; 55 million is ESO's figure.)
- Event horizon: Schwarzschild radius = 2.95 km × 6.5e9 ≈ 1.9e10 km ≈ 128 AU → diameter ≈ 256 AU.
  Neptune's orbit is ~60 AU across → "wider than the orbits of all eight planets" holds.
- "Earth-sized virtual telescope", "enough to read a newspaper in New York from a café in Paris" (ESO, 20 micro-arcseconds).
  Script says "radio telescopes" without a number (eight in 2017; more joined later).
- "The dark center is its shadow" – ESO wording. "Light that falls in never comes out" refers to the event horizon (simplified).
- End card: 2021 polarised-light image of the same black hole (eso2105).

## Footage (4K, direct download, ESO, CC BY 4.0)
- Real EHT image (stills, shots 1, 2, 5, 8, 9): https://cdn.eso.org/images/large/eso1907a.jpg
- Zoom into M87 (real data composite; shots 3, 4, 7): https://cdn.eso.org/videos/ultra_hd/eso1907c.mp4
- EHT network on the globe (ANIMATION, shot 6): https://cdn.eso.org/videos/ultra_hd/eso1907g.mp4
- Zoom ending with the polarised image (end card): https://cdn.eso.org/videos/ultra_hd/eso2105b.mp4

## Build
`python3 build.py voice.mp3` (needs numpy + scipy, ffmpeg, Inter font). Voice timings in segs.json from
`silencedetect noise=-35dB:d=0.25` (voice-file time; build adds the 0.7 s lead).
