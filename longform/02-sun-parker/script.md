# Long video 2 (format test #1): Parker, the spacecraft that touched the Sun

Status: **approved by Rodney, 8 Dec 2026**: script draft 1, hook A, title 1 ("NASA Flew Into the Sun. These Are the Images (Real Footage)"), voice cost.
Format: FORMAT-LANG §3 ("Real Footage Explained"). Facts and sources: `research.md`. Footage: `footage.md`.
Bridge Shorts: "1.3 Million Earths Fit Inside the Sun" and Short 21 "The Closest Images Ever Taken of the Sun".

## Three hooks (pick one)
| | Hook (first ~15 s) | Understandable without sound in 3 s? |
|---|---|---|
| **A (my pick)** | Parker WISPR footage + label REAL NASA FOOTAGE · CLOSEST EVER. "These are the closest pictures of the Sun ever taken. A spacecraft flew straight through its atmosphere, at four hundred and thirty thousand miles per hour. And for days, nobody knew if it had survived." | Yes: big text "CLOSEST EVER" on real footage. Same opening as Short 21, which already worked. |
| B | Eclipse corona (2026, NASA WB-57). "The surface of the Sun is about ten thousand degrees. The air above it is over a million. For more than eighty years, nobody could explain why. So NASA flew a spacecraft into it." | Partly: needs the numbers on screen. |
| C | Photo of Eugene Parker (91) watching the launch. "In 1958, experts called this man's idea nonsense. Sixty years later, NASA named a spacecraft after him and flew it into the Sun." | No: an old man's face says little without sound. Strong story, weaker first frame. |

## Title (pick one)
1. **NASA Flew Into the Sun. These Are the Images (Real Footage)** – my pick
2. The Closest We've Ever Been to the Sun (Real Footage)
3. The Spacecraft That Touched the Sun

Thumbnail: the brightest WISPR frame (streamers) + a small real Earth for scale (FORMAT-LANG: one object, small Earth, max 3 words): **"WE TOUCHED IT"** or **"CLOSEST EVER"**.

## Checks before approval (PLAN-LANG step 4)
- Every fact gets a comparison? Yes: front door and coin, Empire State Buildings, campfire, football field and 4 yards, Philadelphia to D.C. in one second, room temperature next to a furnace, a whip.
- One quotable line? **"We don't just orbit a star. We live inside its atmosphere."**
- One honest line about the footage? Two: SDO's colours are added, and Parker's camera looks sideways, not at the Sun.
- Promise in the first 45 s, paid off at the end? The closest pass and its images (payoff 6:30–8:15). The "why is the outside hotter" question is answered honestly: best clue, not solved.
- Callbacks to the promise around 3:00 and 5:00? Yes (marked ↩).
- No problem→solution structure, no red/green, counters or sound effects. ✔
- MiniMax rule: no sentence ends on "Sun." (otherwise it says "Sunday"). Checked ✔.
- Length: **1,192 words** → ~8:50–9:10 at 130–135 words per minute.

## Voice (made 8 Dec 2026)
- `voice/voice.mp3`: **8:09** (489 s), MiniMax "English_ManWithDeepVoice", speech-2.8-hd, mp3 44.1 kHz 256 kbps, pause markers `<#0.4#>` (sentence) and `<#0.8#>` (paragraph).
- Made per chapter (`voice/takes/s0–s6.mp3`), then `voice/trim_pauses_long.py`: sentence pauses 0.6 s, paragraph pauses 1.0 s (Shorts: 0.4 s everywhere; a long video may breathe a little more), 1.5 s between chapters.
- Fix: "If a storm like 1859" was read as "one thousand eight hundred fifty-nine" → sentence redone as "the one in eighteen fifty-nine" (`takes/fix-1859.mp3`) and spliced in at 303.0–309.7 s.
- Checked by transcription (faster-whisper small.en): every sentence as written.
- Cost: 7 chapters $0.7496 + fix $0.0117 = **$0.76**.
- Chapter starts in voice.mp3: cold open 0:00 · promise 0:15 · act 1 0:39 · act 2 1:53 · act 3 3:39 · payoff 6:00 · close 7:40 (end 8:09). The edit adds breathing room at the payoff footage, so the video will be ~8:20.
- New rule for scripts: write years as words when they don't open a sentence ("the one in eighteen fifty-nine").

## Voice text
Voice: MiniMax "English_ManWithDeepVoice" exactly as in KANAALPLAN §9 (speech-2.8-hd, mp3 256 kbps, pause markers, `trim_pauses.py`). No Shorts outro. Pause markers are added when the voice is made; here as plain text so it reads easily.

### 0:00 Cold open (hook A)
These are the closest pictures of the Sun ever taken.
A spacecraft flew straight through its atmosphere, at four hundred and thirty thousand miles per hour.
And for days, nobody knew if it had survived.

### 0:15 The promise
Its name is Parker.
It was built to answer a question that has bugged scientists for more than eighty years.
Why is the outside of the Sun hotter than the inside?
By the end of this video, you'll see exactly what Parker saw on its closest pass ever.
And what it found when it got there.
But first, you need to know what it was flying into.

### 0:45 Act 1 – The giant (wow-fact 1: 1.3 million Earths)
This is real footage from NASA's Solar Dynamics Observatory.
One thing to know: these colors are not what your eyes would see.
This spacecraft films light that is invisible to us, and scientists give each kind of light its own color.

Our star is big in a way that's hard to picture.
You could fit about one point three million Earths inside it.
It holds ninety-nine point eight percent of all the mass in the solar system.
Every planet, every moon, every asteroid. Together, they're just the crumbs.

If the Sun were as tall as a front door, Earth would be the size of a coin.
And that coin would be about two football fields away.

At its core, it's about twenty-seven million degrees Fahrenheit.
Every second, it turns about four million tons of itself into pure energy.
That's like ten Empire State Buildings, disappearing every second.
And the light from all that energy reaches your face in about eight minutes.

The surface is around ten thousand degrees Fahrenheit.
Hot. But not strange.
The strange part is what's above it.

### 2:15 Act 2 – The mystery and the man (wow-fact 2: outside hotter than inside)
Above the surface sits the Sun's atmosphere. The corona.
Normally, the glare hides it. You can only see it with your own eyes during a total eclipse, like this one, filmed from a NASA jet in 2026.
And the corona is not ten thousand degrees.
It's more than a million.
It's like walking away from a campfire, and getting hotter with every step.

In 1958, a young physicist named Eugene Parker had an idea.
If the corona is that hot, he said, it can't sit still.
It must be boiling off into space. All the time. In every direction.
A wind. A solar wind.
The experts hated it. The reviewers rejected his paper. One of them called it nonsense.
But the journal's editor couldn't find a single mistake in the math. So he published it anyway.
Four years later, a NASA spacecraft on its way to Venus measured that wind.
Parker was right.

That wind is still blowing, right now.
It rushes past Earth at about a million miles per hour.
The only reason it doesn't strip away our air is Earth's magnetic field.
We don't just orbit a star. We live inside its atmosphere.

↩ But why the corona is so hot in the first place was still a mystery.
To find out, someone would have to fly into it.

In 2017, NASA named that spacecraft after him.
It was the first time NASA had named a mission after a living person.
On August twelfth, 2018, Eugene Parker, ninety-one years old, watched it launch.

### 4:15 Act 3 – Why we watch, and the first touch (wow-fact 3: solar storms)
Getting close to the Sun is surprisingly hard.
Earth races around it at sixty-seven thousand miles per hour, and everything we launch keeps that speed.
To fall inward, you have to get rid of almost all of it.
So Parker used Venus as a brake. Seven times.

And it carries a shield. Four and a half inches of carbon foam.
On the front, almost twenty-five hundred degrees Fahrenheit.
Behind it, about eighty-five. Room temperature, a few inches from a furnace.

Why go to all this trouble?
Because the Sun doesn't just shine. It throws things.
This is one of the strongest flares in years, filmed by NASA in May 2024.
A big flare releases as much energy as millions of hydrogen bombs, in a few minutes.
Sometimes the Sun also hurls a cloud of billions of tons of gas into space.
If that cloud hits Earth, we get a storm.

In 1859, the biggest one ever recorded hit our planet.
Telegraph wires threw sparks. Some operators got electric shocks.
The northern lights were seen as far south as the Caribbean.
In 2024 and 2025, huge storms, the strongest in more than twenty years, lit up skies that almost never see an aurora.
If a storm like the one in eighteen fifty-nine hit today, it could knock out satellites, GPS, and power grids.
That's why NASA's Solar Dynamics Observatory takes a picture of the Sun every twelve seconds, and has done so since 2010.

But watching from far away only tells you so much.
On April twenty-eighth, 2021, Parker crossed a line no spacecraft had ever crossed.
It flew into the corona itself, and stayed there for five hours.
For the first time in history, a spacecraft had touched our star.

And it found something nobody expected.
The magnetic field in the solar wind kept snapping back on itself, like a whip. Again and again.
Scientists call them switchbacks. Later passes traced some of them all the way down to the surface.

↩ But Parker still wasn't as close as it would get.

### 6:30 The payoff – The closest pass
Then came Christmas Eve, 2024.
Parker dove to just three point eight million miles above the surface.
That might sound far. But picture the distance between Earth and the Sun as one football field.
Parker would be just four yards from the end zone.
It was moving at four hundred and thirty thousand miles per hour. Fast enough to get from Philadelphia to Washington DC in one second.
Nothing humans have built has ever moved faster.

During the pass, there was no contact. Mission control could only wait.
Just before midnight on December twenty-sixth, a signal arrived. Parker was alive.

And this is what it saw.
Parker can't look straight at our star. Its camera looks sideways, past the edge of its shield.
What you're seeing is the solar wind, streaming past, from inside the corona.
Those bright clouds are eruptions from the solar surface. For the first time, a camera this close caught several of them crashing into each other, piling up on top of one another.
The images also show the boundary where the Sun's magnetic field flips, from north to south.

So, did Parker solve the mystery?
Not completely. But it found the best clue yet.
Those switchback waves, rippling along the magnetic field, seem to carry enough energy to heat up the solar wind and push it out into space.
Why the corona itself is so much hotter than the surface, scientists are still arguing about.
Parker is still collecting the data to settle it.

### 8:15 The close
Eugene Parker died in 2022, at the age of ninety-four.
He lived to see the spacecraft with his name fly into the corona he wrote about in 1958.

Parker is still out there, diving past the Sun about every three months.
And in 2025, Europe's Solar Orbiter gave us the first ever look at the Sun's south pole.

Next time: a spacecraft that ended its mission by diving into Saturn, on purpose.
Cassini.
