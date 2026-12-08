# Space Snaps – plan lange video's (5–10 min)

*Opgesteld 8 december 2026. Uitwerking van `FORMAT-LANG.md` naar concrete stappen. Looptijd: 4 weken test, daarna evaluatie.*

## Doel
Binnen 4 weken weten of het nieuwe format ("Real Footage Explained", ~8 min) beter werkt dan de twee lange video's tot nu toe.

| Meetpunt | Nu (lange video 1 en 2) | Doel per video |
|---|---|---|
| % nog kijkend na 0:30 | ~50% | **≥ 60%** |
| % bekeken | 16–18% | **≥ 35%** |
| Views na 7 dagen | 28–78 | **≥ 300** |
| Nieuwe abonnees | 0 | **≥ 5** |

## Planning

| Week | Datum | Video | Waarom deze |
|---|---|---|---|
| 1 | 9–15 dec | **#6 The Sun Like You've Never Seen It** (bouwt voort op "1.3 Million Earths") | Beelden en bronnen liggen al klaar van lange video 1. Snelste test van het format. |
| 2 | 16–22 dec | **#1 Jupiter's Storm Is Bigger Than Earth – So Why Is It Shrinking?** | Beste abonnee-Short (10 abonnees). Hubble/Juno-beelden deels al gecheckt. |
| 3 | 23–29 dec | **#2 What Space Really Does to Your Body** | Meest bekeken Short (2.017 views). |
| 4 | 30 dec–5 jan | **#3 How Perseverance Survived 7 Minutes of Terror** | Nieuw onderwerp, weinig concurrentie, echte landingsbeelden. |
| — | **6 jan** | **Evaluatie** (zie hieronder) | |
| 5–6 | daarna | #4 Biggest Black Holes – Size Comparison, #5 How Astronauts Get Back to Earth | Alleen als de evaluatie positief is. |

Shorts gaan gewoon door (max. 2 per dag, KANAALPLAN §7). De Shorts-evaluatie van 16 december blijft staan.

## Stappen per video

**Dag 1–2: onderzoek en script (Claude)**
1. Map `longform/0X-<onderwerp>/` aanmaken.
2. **Onderzoekstabel** in `research.md`: vraag | antwoord | echt getal | bron (NASA/ESA). Onzeker = weglaten.
3. **Drie hooks** schrijven. De sterkste moet zonder geluid in 3 s te snappen zijn en sluit aan op de hook van de bijbehorende Short.
4. **Script** (`script.md`, ~1.050–1.250 woorden) volgens de opbouw uit `FORMAT-LANG.md` §3:
   cold open 0:15 → belofte 0:30 → vraag 1 → vraag 2 (terug naar de hoofdvraag) → vraag 3 + beste shot → antwoord → afsluiter 0:45.
5. **Beeldlijst** (`footage.md`): per scène een echte bron, 4K-download gecontroleerd, licentie gecontroleerd (géén CC BY-NC op een gemonetiseerd kanaal).

**✋ Rodney keurt goed:** script, gekozen hook, titel en de stemkosten.

**Dag 3–4: maken (Claude)**
6. **Stem**: Fish Audio, kanaalstem + EQ (KANAALPLAN §9), als WAV/FLAC. Kosten naar schatting ≈ $0,10–0,20 per video (≈ 10× een Short van $0,011).
7. **Montage** 16:9, 4K/1080p: om de 4–6 s iets nieuws in beeld, labels REAL … FOOTAGE / ANIMATION, getallen groot met dubbele eenheden, **ondertitels**, hoofdstuktitels.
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
  - doelen grotendeels gehaald → doorgaan met 1 per week, video's #4 en #5 maken;
  - retentie goed maar weinig views → titels en thumbnails testen ("Real Footage" wel/niet, ander getal);
  - retentie slecht → lengte terug naar 5–6 min of onderwerpkeuze herzien;
  - vergelijken: welke Short-koppeling bracht de meeste kijkers?

## Wat Rodney doet (samengevat)
- Per video 2× goedkeuren (script, eindvideo) en stemkosten akkoord geven.
- Uploaden, vastgezette reactie, Related Video koppelen bij de Shorts.
- Eenmalig: afspeellijst "Real Footage Explained" aanmaken.
- Eenmalig: deze sessie of een nieuwe chat schrijfrechten op de GitHub-repo geven, zodat alles bewaard blijft.

## Risico's (eerlijk)
- **Tijd:** lange video 1 kostte 3–4 uur alleen al om te renderen. Een video per week naast dagelijkse Shorts is krap. Lukt het niet, dan liever één per twee weken dan minder kwaliteit.
- **Kleine aantallen:** met een paar honderd views per video zijn de cijfers grillig. Beoordeel na 4 video's, niet na 1.
- **Herhaling:** YouTube let op sjabloonmatige video's ("inauthentic content"). Wissel daarom onderwerp, opbouw van de keten en shots af.
