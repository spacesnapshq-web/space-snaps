# Instagram-autopilot – werkplan voor elke automatische run

*Opgezet 7 dec 2026 op verzoek van Rodney: "vanaf nu mijn creator en manager van Insta, elke dag 2 Shorts maken en plaatsen".*
*Besluiten van Rodney (7 dec): volledig automatisch plaatsen (geen akkoord per post), stem tot $5 per maand zonder vragen, tijden 21:30 en 01:30 NL, alleen Instagram (YouTube niet aanraken).*

Elke run maakt en plaatst **precies één** Reel. Er zijn twee geplande runs per dag (slot 21:30 en slot 01:30 NL).
Rodney praat Nederlands; schrijf je eindverslag in het Nederlands. Alle video-inhoud en captions zijn Engels.

## 0. Voorbereiding (elke run, nieuwe container)
1. `add_repo` spacesnapshq-web/space-snaps met access `push`, clone naar `/home/user/space-snaps`, `register_repo_root`.
2. `pip install -q numpy scipy`; `ffmpeg` en de Inter-fonts staan al in de container.
3. Kit uitpakken: `mkdir -p kit && unzip -q -o space-snaps-kit.zip -d kit` (de bouwscripts verwachten `kit/space-snaps-kit`).
4. Lees `channel/KANAALPLAN.md` (§3 eerlijkheidsregels gelden altijd) en `channel/instagram-log.md`.
   Een nieuwere versie van het kanaalplan kan op een `claude/*`-branch staan:
   `git log --all -3 --format='%ci %D %s' -- channel/KANAALPLAN.md` – lees de nieuwste.

## 1. Mag ik nu plaatsen? (stoppen = geen fout, gewoon melden)
- **Tijdvenster:** plaats alleen tussen 45 min vóór en 90 min na het slot (21:30 of 01:30 NL). **Slot 01:30: plaats zodra de video klaar is (rond 01:05–01:15), niet wachten tot 01:25.** (Les 9 en 11 dec: twee keer herstartte de sessie rond 01:25 NL precies tijdens de plaatsingsopdracht, waardoor de Reel pas om 08:19 en 07:04 online kwam.) Te laat (bijv. sessie uren later gestart)? **Niet plaatsen**, alleen melden. (Les 5 dec: een vertraagde post ging 3 dagen te laat online.)
- **Max 2 per dag, ≥ 3 uur ertussen:** haal via Windsor `get_data` (connector `instagram`, fields `timestamp, media_caption, media_permalink`, `date_preset last_3dT`) de laatste posts op. Staat er al een post van < 3 uur geleden, of al 2 in de afgelopen 20 uur: niet plaatsen.
- **Niet dubbel:** staat de eerste zin van de caption die je wilt plaatsen al op Instagram, kies dan de volgende Short.

## 2. Welke Short?
1. **Eerst de voorraad**, in deze volgorde (al gemaakt en op YouTube, nog niet op Instagram):
   16-black-holes-collide, 17-olympus-mons, 18-titan-huygens, 19-space-body, 20-dart-asteroid, 21-closest-sun, 22-spacewalk, 23-apollo-17,
   daarna 26-perseverance-landing en hogere nummers zodra ze af zijn (map met `build.py`, voice-bestand en sectie "Instagram caption"; kijk ook op `claude/*`-branches).
   **Sla 24-artemis-2 en 25-space-toilet over** (Fish Audio-stem, Rodney 7 dec: "alles met Fish Audio mag je negeren").
   **Sla 17-olympus-mons over**: bevat een zelfgetekende vergelijking (clips/compare.png), in strijd met KANAALPLAN §3 regel 6 (6 dec).
   Controleer elke Short uit de voorraad op §3 (eigen tekeningen, AI, Fish-stem) voordat je hem plaatst; twijfel = overslaan en in de log zetten.
   Wat al geplaatst is staat in `channel/instagram-log.md` (en controleer op Instagram zelf).
2. **Is de voorraad op, maak dan een nieuwe Short** (§4).

## 3. Een bestaande Short bouwen
1. Lees `shorts/<map>/script.md`: sectie Footage (directe downloadlinks), Instagram caption, credits.
2. Download de footage naar de map die `build.py` verwacht (meestal `clips/`, soms ook `clips2/`; kijk naar `SRC` en `C`/`C2` bovenin `build.py`, en een eventuele `fetch*.sh`).
   Lukt een download niet (404/403/geblokkeerde host): probeer de alternatieve link in script.md. Lukt het niet, sla deze Short over, noteer het in de log en neem de volgende.
3. Bouw: `python3 build.py voice.mp3` (of `voice.flac`, kijk wat in de map staat en wat `build.py` verwacht). Duurt 5–15 min (run op de achtergrond).
4. **Controle** (verplicht): contactsheet van ~12 frames (`ffmpeg … tile=6x2`) bekijken: label REAL/ANIMATION klopt, ondertitels leesbaar, geen zwarte of kapotte shots, eindkaart aanwezig. Geluid: `volumedetect` – mean tussen −30 en −12 dB, max ≤ −0.5 dB. Klopt iets niet: niet plaatsen, melden.
5. Instagram-versie: `ffmpeg -i <4k>.mp4 -vf scale=1080:1920:flags=lanczos -r 30 -c:v libx264 -preset slow -crf 21 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart short-NN-<slug>.mp4` (< 100 MB).

## 4. Een nieuwe Short maken (als de voorraad op is)
- Volg het kanaalplan (nieuwste versie) helemaal: onderwerp uit §5/§10 dat nog niet gedaan is (check de kit-README "Done so far", alle `shorts/`-mappen op alle branches en de log), §3 eerlijkheidsregels, §10 vorm (keten probleem → oplossing, 3 hooks, elke ~2 s iets nieuws).
- **Nummer:** het eerstvolgende vrije nummer over **alle** branches (`git ls-tree -r --name-only` per branch). Werk op een nieuwe branch `claude/short-NN-<slug>`; niet op main.
- **Feiten:** alleen uit primaire bronnen (NASA, ESA, ESO, JPL, persberichten). Onderzoekstabel in `script.md`. Onzeker → weglaten. Theorieën met "could"/"might".
- **Beelden:** alleen echte opnames en wetenschappelijke animaties van betrouwbare bronnen (label ANIMATION/ARTIST'S IMPRESSION), directe downloads, licentie die hergebruik toestaat. Nooit AI-beelden, nooit eigen tekeningen, nooit stock.
- **Stem (vast sinds 7 dec, Short 26):** MiniMax "English_ManWithDeepVoice" via treg `minimax.voice-gen.speech-2-8-hd` (`call`, output_format url): model speech-2.8-hd, language_boost English, voice_setting speed 1 / vol 1 / pitch 0, **geen emotion**, audio_setting format wav, sample_rate 44100, channel 1. **Geen pauzetekens**, gewone zinnen met leestekens, outro "Follow Space Snaps for a new space fact every day." in dezelfde tekst. Daarna 0,5 s stilte ervoor, alleen `highpass=f=60` + `alimiter`, opslaan als `voice.flac`, timings met `silencedetect=noise=-42dB:d=0.12`. **Geen Fish Audio.**
- **Budget:** max $5 per kalendermaand aan treg-kosten voor deze autopilot (stem ≈ $0.07). Tel de bedragen in de log op; zou deze run erover gaan: geen nieuwe Short maken, melden.
- Bouw met een kopie van de pipeline van de laatste Short (build.py/subs.py/music.py), pas paden en shotlijst aan. Zet `script.md` (met YouTube-titel, beschrijving, Instagram caption, credits, factcheck, footage-links) en de bouwbestanden (niet de clips/video's) op de branch en push.

## 5. Openbare link (Instagram haalt de video zelf op)
- Branch **`reels`** in de repo bevat alleen de video die nu geplaatst wordt. Gewone commits, **nooit force-push, nooit branches verwijderen** (mag niet in deze omgeving):
  ```
  W=<scratchpad>/wt-reels; rm -rf $W; git worktree prune
  git fetch origin +refs/heads/reels:refs/remotes/origin/reels      # expliciete refspec! 'git fetch origin reels' maakt in een verse clone GEEN origin/reels
  git worktree add -B reels $W origin/reels || exit 1               # mislukt dit: STOP (anders commit je op main)
  cd $W && git rm -q --ignore-unmatch 'reels/*' ; mkdir -p reels ; cp <video> reels/ ; git add reels/<video> ; git commit -m "reels: <video>"
  git ls-tree -r --name-only HEAD     # moet precies één bestand tonen: reels/<video>
  git push origin reels
  ```
  Werk altijd in de aparte worktree en stop bij elke fout (`set -e`), zodat er nooit een video op main belandt.
  (Les 9 dec: zonder expliciete refspec mislukte de worktree, belandde de commit op lokale main; niet gepusht, teruggedraaid.)
- Link: `https://raw.githubusercontent.com/spacesnapshq-web/space-snaps/reels/reels/<video>` – wacht tot `curl -r 0-99` HTTP 206 geeft. Gebruik per video een unieke bestandsnaam (cache).

## 6. Plaatsen
- Windsor `execute_action`, connector `instagram`, action `create_video_post`, account `17841475820456868`, params: `video_url`, `share_to_feed: true`, `caption`.
- **Caption:** de sectie "Instagram caption" uit script.md, met deze vaste correcties:
  - account-handle altijd **@spacessnaps_hq** (niet @spacesnaps of @spacesnapshq);
  - elke hashtag met `#`, geen `#shorts`;
  - credits volledig (zoals in de YouTube-beschrijving), inclusief welke shots een animatie zijn en van wie; "Voice: AI voice (MiniMax)", "Music: Space Snaps".
- **Time-out of onduidelijk antwoord: NOOIT opnieuw plaatsen in dezelfde run.** Les 13 dec: de opdracht van 20:07 stond nog niet in `get_action_history`, een herhaling werd 13 min later (buiten Windsor's 10-min-dubbelbescherming) óók uitgevoerd → Short 28 stond er twee keer op. Een time-out betekent meestal dat de opdracht vertraagd tóch aankomt. Wacht, controleer na ≥ 20 min met `get_action_history` én `get_data`, en staat hij er dan nog niet: niet opnieuw plaatsen, alleen melden.

## 7. Afronden
1. Voeg een regel toe aan `channel/instagram-log.md` op **main** (`git pull --rebase` eerst, alleen dat bestand wijzigen): datum/tijd NL, short-map, Instagram-link, treg-kosten van deze run, opmerkingen.
2. Eindverslag (Nederlands, kort): wat geplaatst is + link, of waarom niet; wat Rodney eventueel moet doen.

## Nooit
- YouTube aanpassen of uploaden.
- Iets verwijderen (posts, branches, bestanden van anderen).
- Fish Audio gebruiken.
- AI-beelden, eigen tekeningen of stockbeelden.
- Meer dan één Reel per run plaatsen.
