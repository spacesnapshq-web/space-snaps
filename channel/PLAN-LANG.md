# Space Snaps – plan lange video's (5–10 min)

*Opgesteld 8 december 2026, bijgewerkt dezelfde dag na het besluit in KANAALPLAN §4 en na het onderzoek naar grote kanalen (`onderzoek/2026-12-08-grote-kanalen-lange-videos.md`) (originele MiniMax-stem, formule van Short 12–23, ruimte-wonderen, 2–3 Shorts per dag). Uitwerking van `FORMAT-LANG.md` naar concrete stappen. Looptijd: 4 weken test, daarna evaluatie.*

## Doel
Binnen 4 weken weten of het nieuwe format ("Real Footage Explained", 8–10 min) beter werkt dan de twee lange video's tot nu toe.

| Meetpunt | Nu (lange video 1 en 2) | Doel per video (8–10 min) |
|---|---|---|
| % nog kijkend na 0:30 | ~50% | **≥ 60%** |
| % bekeken | 16–18% | **≥ 35%** |
| Views na 7 dagen | 28–78 | **≥ 300** |
| Nieuwe abonnees | 0 | **≥ 5** |

## Planning

| Week | Datum | Video | Waarom deze |
|---|---|---|---|
| 1 | 9–15 dec | **#1 The Deepest We've Ever Seen Into the Sun** (bouwt voort op "1.3 Million Earths") | Materiaal ligt klaar van lange video 1. Astrum haalde met SDO-beelden 11,5M. |
| 2 | 16–22 dec | **#2 Cassini's Last Look at Saturn** (bouwt voort op Short 29 en 30) | The Space Race haalde dit jaar 2,8M met bijna dezelfde opbouw; Astrum Cassini 9,3M. |
| 3 | 23–29 dec | **#3 What Juno Saw Inside Jupiter's Great Red Spot** | Beste abonnee-Short (10). Middelgrote kanalen haalden 1,5–3,2M. |
| 4 | 30 dec–5 jan | **#4 What a Black Hole Really Looks Like** (bouwt voort op "236 Billion km Black Hole" en Short 15) | Grootste vraag van alle onderwerpen (Kurzgesagt 33M). Echte EHT-foto's + ESO-metingen, aangevuld met NASA/ESO-animaties (label ANIMATION). Test meteen of animatie-aanvulling werkt. |
| — | **6 jan** | **Evaluatie** (zie hieronder) | |
| 5–6 | daarna | #5 Io: The Most Volcanic World We've Ever Seen, #6 What Space Really Does to Your Body | Alleen als de evaluatie positief is. |

Shorts gaan gewoon door (2 à 3 per dag in de vaste formule, KANAALPLAN §4 en §7). De Shorts-evaluatie van 16 december blijft staan.

## Stappen per video

**Dag 1–2: onderzoek en script (Claude)**
1. Map `longform/0X-<onderwerp>/` aanmaken.
2. **Onderzoekstabel** in `research.md`: wow-feit | uitleg | echt getal | bron (NASA/ESA). Onzeker = weglaten.
3. **Drie hooks** schrijven. De sterkste moet zonder geluid in 3 s te snappen zijn en sluit aan op de hook van de bijbehorende Short.
4. **Script** (`script.md`, ~1.000–1.300 woorden voor 8–10 min) volgens de opbouw uit `FORMAT-LANG.md` §3:
   cold open 0:15 (bekendste echte beeld + verrassend feit) → belofte (het lot van de sonde of 1–2 open vragen) → drie wow-feiten op een tijdlijn (terug naar de belofte rond 3:00 en 5:00) → de ingeloste belofte + beste shot → afsluiter (wat het opleverde, wat er komt, volgende video). Geen probleem→oplossing-verhaal.
   Controle vóór goedkeuring: elk feit een vergelijking met iets bekends? Eén citeerbare zin? Eén eerlijke zin over de beelden?
5. **Beeldlijst** (`footage.md`): per scène een echte bron, 4K-download gecontroleerd, licentie gecontroleerd (géén CC BY-NC op een gemonetiseerd kanaal).

**✋ Rodney keurt goed:** script, gekozen hook, titel en de stemkosten.

**Dag 3–4: maken (Claude)**
6. **Stem**: de originele kanaalstem, MiniMax "English_ManWithDeepVoice", precies zoals in KANAALPLAN §9 (mp3 256 kbps, pauzetekens, `trim_pauses.py`, geen extra EQ). De vaste Shorts-outro niet gebruiken: een lange video eindigt op het eindscherm. Kosten ≈ $1,60 per lange video (KANAALPLAN §9); eerst Rodney vragen.
7. **Montage** 16:9, 4K/1080p: om de 4–6 s iets nieuws in beeld, labels REAL … FOOTAGE / ANIMATION, getallen groot met dubbele eenheden, gele accentwoorden, **ondertitels**, hoofdstuktitels. Geen rood/groen, tellers of extra geluidseffecten.
8. **Thumbnail**: één object, een kleine echte aarde, max. 3 woorden. Twee varianten voor de test van YouTube ("Test & Compare").
9. **YouTube-teksten** (`youtube.md`): titel + 2 alternatieven, beschrijving met hoofdstukken, wat geen foto is, credits, vastgezette reactie.

**✋ Rodney bekijkt de video en keurt goed.**

**Dag 5: publiceren (Rodney)**
10. Uploaden, inplannen in het vaste venster (19:00–20:00 US Eastern = 01:00–02:00 NL), categorie 28.
11. Eindscherm: volgende lange video of de afspeellijst "Real Footage Explained".
12. Vastgezette reactie plaatsen.
13. Bij de bijbehorende Short(s) de lange video koppelen via **Related Video**.

**Dag 5–7: de brug vanuit Shorts (Claude + Rodney)**
14. 1–2 nieuwe Shorts uit hetzelfde materiaal knippen of maken, met de lange video als Related Video.

**Na 48 uur en na 7 dagen: meten (Claude via Windsor)**
15. Retentie na 0:30, % bekeken, views, abonnees, verkeer via Shorts. Noteren in `channel/longform-log.md`.

## Beslismomenten
- **Na video 1 en 2 (± 23 dec):** ligt de retentie na 0:30 onder de 50%? Dan eerst de opening aanpassen (korter, ander eerste shot) voordat video 3 gemaakt wordt.
- **Evaluatie 6 januari, na 4 video's:**
  - doelen grotendeels gehaald → doorgaan met 1 per week, video's #5 en #6 maken;
  - retentie goed maar weinig views → titels en thumbnails testen ("Real Footage" wel/niet, ander getal);
  - retentie slecht → lengte terug naar 5–6 min of onderwerpkeuze herzien;
  - vergelijken: welke Short-koppeling bracht de meeste kijkers?

## Wat Rodney doet (samengevat)
- Per video 2× goedkeuren (script, eindvideo) en stemkosten akkoord geven.
- Uploaden, vastgezette reactie, Related Video koppelen bij de Shorts.
- Eenmalig: afspeellijst "Real Footage Explained" aanmaken.
- Eenmalig: deze sessie of een nieuwe chat schrijfrechten op de GitHub-repo geven, zodat alles bewaard blijft.

## Risico's (eerlijk)
- **Tijd:** lange video 1 kostte 3–4 uur alleen al om te renderen. Een video per week naast 2–3 Shorts per dag is krap. Lukt het niet, dan liever één per twee weken dan minder kwaliteit.
- **Kleine aantallen:** met een paar honderd views per video zijn de cijfers grillig. Beoordeel na 4 video's, niet na 1.
- **Kopieerkanalen:** tientallen nieuwe kanalen maken in 2026 hetzelfde soort "real images"-video's en halen 3–500 views. Zonder verhaal (de sonde, de belofte) en zonder de Shorts-brug lopen wij hetzelfde risico.
- **AI-stem (besluit Rodney 8 dec):** de lange video's gebruiken stem A (de huidige MiniMax-stem). Een mensenstem (ingehuurde verteller, ≈ $15–40 per video) komt pas als de cijfers erom vragen: de opening houdt kijkers vast (≥ 60% bij 0:30), maar kijkers klagen in reacties over de stem of haken halverwege massaal af. Dan één proefvideo met een ingehuurde stem, de rest gelijk. Zie `onderzoek/2026-12-08-stem-lange-videos.md`.
- **Herhaling:** YouTube let op sjabloonmatige video's ("inauthentic content"). Wissel daarom onderwerp, opbouw en shots af.
- **Eén ding per keer:** de lange video's houden dezelfde stem en stijl als de Shorts, zodat alleen de lengte verandert. Wil je daarna iets uit KANAALPLAN §10 testen, doe dat dan in één video tegelijk.
