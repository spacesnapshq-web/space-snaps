# Footage list – long video 1 (16:9, real footage only)

Status: in progress (3 Dec 2026). ✅ = checked: direct download, 4K unless noted.

## 1. The Sun
- ✅ SDO, "Ten Years of Solar Dynamics Observatory" (AIA 171, 4K): https://svs.gsfc.nasa.gov/vis/a000000/a004700/a004776/SDOat10_AIA171.UHD2160_p30.mp4 (NASA SVS 4776)
- ✅ SDO X-flares in 4096x4096: SVS 14592 (largest flare of cycle 25, May 2024: https://svs.gsfc.nasa.gov/vis/a010000/a014500/a014592/20240514_AR13664X87_131A_4k.mp4), SVS 14709, 14710
- ✅ SDO, "Furious February Flares" (4K): https://svs.gsfc.nasa.gov/vis/a010000/a014900/a014973/14973_FebFlares_4K_H264.mp4 (SVS 14973)
- ✅ 2026 total solar eclipse, totality from NASA WB-57 (4K): https://svs.gsfc.nasa.gov/vis/a010000/a015000/a015075/2026Eclipse_WB57GoPro_Totality_H264-4K.mp4 (SVS 15075)
- ✅ ISS views aurora, Nov 2025 storm (5760x3240): https://svs.gsfc.nasa.gov/vis/a030000/a031300/a031375/ISS_20251112_071350-20251112_073549_3240p30.mp4 (SVS 31375) → for "storms hit Earth" (it is Nov 2025, not May 2024: say "solar storms like the ones in 2024 and 2025")
- Parker Solar Probe orbit visualisations (SVS 5428, 5534) → ARTIST'S IMPRESSION / visualisation label
- TODO: ESA Solar Orbiter close-ups (esa.int blocks automated download; Rodney or a manual link may be needed), SDO sunspots/granulation close-up, Venus transit 2012 (SDO).

## 2. Venus
- ✅ SDO 2012 Venus transit, 4K still sequence (4096x4096): https://svs.gsfc.nasa.gov/vis/a010000/a010900/a010996/171_4k_Transit_Sequence.jpg (SVS 10996)
- ✅ SDO 2012 Venus transit, whole-Sun video (1080x1080 only): https://svs.gsfc.nasa.gov/vis/a000000/a003900/a003940/AIA171A_WholeSun.mp4 (SVS 3940)
- TODO: Parker WISPR Venus surface + Magellan map (SVS 14095; SVS gave 503, retry later), Magellan false-colour terrain (SVS 3728), "Visions of Venus" (SVS 10965), JPL "Flying by a Venus volcano" (jpl.nasa.gov/videos/flying-by-a-venus-volcano), Magellan global views (JPL PIA00478 etc., stills).
- NOTE: real moving footage of Venus is rare. Plan: mostly real STILLS (Magellan, Mariner 10, Venus Express, BepiColombo, Parker WISPR) with a slow push-in, like the first shot of Short 14. Akatsuki is JAXA and Venera is Soviet: not on our source list, ask Rodney.

## 3. Jupiter
- ✅ ESA/Hubble heic1914b Zooming into the Great Red Spot (4K)
- ✅ ESA/Hubble heic1914c Global model of Jupiter (4K) (no label: model of real data)
- ✅ ESA/Hubble heic2017a Hubble's new views of Jupiter (4K)
- ✅ ESA/Hubble heic2113b Grand Tour pans (4K)
- ✅ ESA/Webb weic2510b Close-up of Jupiter's auroras, Dec 2023 (4K) – check for timestamps/split screen
- ✅ ESA/Hubble heic1613a Jupiter's auroras timelapse (1080p only)
- TODO: Shoemaker-Levy 9 Hubble images (1994), Juno/JunoCam (polar cyclones, Io, Europa, Ganymede), Webb 2022 Jupiter image (still).

## Used in the edit (build.py, 3 Dec 2026)
Pipeline: `python3 align.py` (sentence timings → segs.json), `python3 build.py` (1080p preview) / `python3 build.py final` (4K).
Clips go in `clips/` (not in git). Credits are burned in bottom-left per shot; labels VISUALISATION / ARTIST'S CONCEPT top-left.

**Sun**
- ESA Solar Orbiter (EUI/PHI), via media.esa.int (direct mp4, 1080p only):
  campfires 2007_014 (`orig-2007_014_AR_EN.mp4`), first views 2007_013, zooming in on campfires 2104_040,
  "Sun's many faces" 2411_016 (has ESA logo + burned-in subtitles → cropped to the top/centre), south pole 2506_006.
  URL pattern: `https://media.esa.int/legacy/delivery/public/videos/YYYY/MM/NNN/orig-YYMM_NNN_AR_EN.mp4?dl`
- NASA SDO: SVS 14592 (May 2024 flare), 14709, 14710 (+ multi-wavelength still), 14973 (Feb 2026 flares), 10996/3940 (2012 Venus transit stills + video).
- NASA WB-57 eclipse 2026 (SVS 15075), ISS aurora Nov 2025 (SVS 31375; credit says Nov 2025, voice says May 2024 storm).
- Parker Solar Probe orbit = SVS 5428 → label VISUALISATION.

**Venus** (stills only, slow push-in / pull-out)
- Mariner 10 (PIA23791), Magellan globes PIA00104/00270/00271, Maat Mons 3D PIA00254/00106, Venus Express surface warmth PIA13001,
  Magellan false-colour topography stills SVS 3728 (aphrodite, ishtar, beta regio, maat mons, chasmata, natural).
- Skipped: SVS `venus_atmosphere` (looks like a rendered cloud texture), Parker WISPR (no file found yet), Akatsuki/Venera (not our sources).

**Jupiter**
- ESA/Hubble heic1914b, heic1914c, heic2017a (first 3.5 s only, rest is split screen), heic2113b (first 14 s), heic1613a (auroras).
- ESA/Webb weic2510b (cropped: timestamps on the right), Webb 2022 Jupiter images `jupiter-auroras1`, `jupiter-auroras2` (esawebb.org).
- Juno: PIA26350, PIA21376, PIA21772, PIA21775, PIA21778 & PIA22335 (polar cyclones, infrared), PIA25726 (Jupiter + Io), PIA24681 (Ganymede),
  PIA25887 (Io), PIA26331 & PIA25330 (Europa). Galileo: PIA00601 (Galilean moons), PIA03529 (Io).
- Shoemaker-Levy 9 (Hubble 1994): opo9421b, opo9433a.
- Europa Clipper PIA26445 → label ARTIST'S CONCEPT. (No JUICE image yet.)
