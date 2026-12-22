# Finding the moments (multi-signal + laughter + retention loop)

Loudness peaks alone (`vod_audio_peaks.py`) find screaming at menus and constant gunfire while missing deadpan jokes
and silent clutches. Serious highlight workflows fuse **audio, speech, captions and HUD motion** with per-game weights,
then pair that machine pass with a full read of the caption digest for story and comedy.

---

## 1. Signal fusion (per 1-second bin)

Convert every raw signal into a rolling robust z-score against the surrounding ~2 minutes (median / MAD) so a loud
shooter or a quiet late-night stream doesn't skew thresholds:

| Signal | Source | Catches | Misses |
|---|---|---|---|
| `voice` | 300–3000 Hz vocal-band energy | shouting, panic, celebration, loud laughs | quiet deadpan lines |
| `action` | > 3 kHz transient burst count | gunfire, explosions, impacts | calm / puzzle / stealth games |
| `laugh` | AudioSet event model (AST: laughter / giggle / chuckle classes, ≥ 97th–99th percentile of stream) | genuine co-op laughter (never tagged in YouTube captions) | silent grins (check cam) |
| `excite` / `names` / `game` / `profanity` | auto-captions (phonetic match across scripts) | *"help!"*, *"headshot"*, shouting a teammate's name | untranscribed crosstalk |
| `boring` *(negative)* | per-game stop-words in captions | inventory, crafting, settings, graphics, loading talk | — |
| `density` | caption words per second | rapid banter | — |
| `hud` | pixel delta inside the game's HUD boxes (360p proxy at 1 fps) | objective ticks, centre kill banners, radio/event logs | HUD-less games |
| `dead` *(negative)* | near-zero whole-frame motion for ~8 s (facecams masked out) | pause menus, loading screens, static lobbies | — |
| `COMBO` *(bonus)* | `voice z > 2` **and** (`action` or `hud`) | *"players get loud because something happened on screen"* | — |

Score non-overlapping ~12 s windows by their weighted sum, skip **Never use** privacy windows automatically, and emit
a ranked `MOMENTS_<vid>.md` report (+ optional contact-sheet strips) listing *which signals fired* alongside the
caption lines.

---

## 2. Per-game profile tuning

Every genre signals action differently, so weights live in a per-game profile (`hud_boxes` and `cam_boxes` measured as
frame fractions on one full-res frame, plus 15–25 game words and boring words):

| Genre / game type | Highest-weight signals | Weight adjustments & notes |
|---|---|---|
| **Horde / zombie shooters** (constant gunfire) | `voice`, `hud` (objective checklist + knockdown banner), `COMBO` | Turn `action` **down** (~0.3): gunfire never stops, so raw gunfire bursts are noise. |
| **Battle royale / tactical PvP** | `hud` (centre kill line + top-right kill feed), `action`, `voice` | Pair with frame strips around hits to confirm ammo drop / kill banner. |
| **Tactical co-op comedy** (e.g. SWAT) | `voice`, `hud` (event/radio log), **full transcript read** | Best beats are calm deadpan banter (*"you're my commanding officer"*); signal recall is low (~35–40%). |
| **No-HUD horror / puzzle co-op** | `voice`, `excite` words, `find_blacks.py` | Turn `action` down (~0.2); scares spike `voice` right before a fade-to-black death. |
| **Climb / rage co-op** (e.g. Chained Together) | `voice`, `laugh`, `excite` words, `find_blacks.py` | Falls show up as centre-frame blacks + voice/laugh spikes; counts come from verified blacks + menu restarts. |

---

## 3. Measure against chance — and read for humour

Never trust a highlight finder without scoring it against **approved human edits** on the same stream:

- **Recall** = share of final hand-approved clips whose start falls inside the top-N suggested windows.
- **Chance level** = share of the searched stream duration covered by those top-N windows (what random darts score).

On real co-op streams (Dec 2026), tuned multi-signal profiles hit **71–78% recall** (vs 27–54% chance) on action-heavy
zombie rounds, but only **36% recall** (vs 26% chance) on deadpan tactical co-op comedy.

> **Core rule: signals find action; humour and story need reading.**
> Use multi-signal ranking as pass 1 (*where did things happen on screen?*) and `srt_digest.py` + `STORY.md` as pass 2
> (*what are the setups, running gags, and payoffs?*).

### Laughter as a cut-list audit and trim guide

Before locking a cut list on a multi-hour co-op run:
1. Check how many of each stream's **top-10 laughter peaks** (≥ 99th percentile, ≥ 25 s apart) land inside your cut
   windows. On a 3-part run, this immediately exposed an entire uncaptioned final part whose funniest moments had
   been under-sampled (only 17/30 top laughs covered).
2. When trimming a draft from 45 min down to 30 min, **keep ±5 s around laugh peaks**; drop windows that have neither
   a laugh peak, a fail/action cluster, nor a story setup/payoff beat first.

---

## 4. Closing the loop with your own retention curve

Public advice is generic; your own **Audience Retention curve** (YouTube Studio → Analytics → Engagement) is ground truth.

Snapshot analytics at **48 hours, 7 days, and 28 days** (make sure automated screenshots wait for cards to render and
use a tall viewport so the full retention graph is visible), and log each published edit against its clip list:

| What the curve shows | What it means | Fix for the next edit |
|---|---|---|
| **Steep drop in 0:00–0:40** (e.g. 85% gone by 0:40) | Opening failed to deliver what the title + thumbnail promised | Frame 1 = the literal title/thumbnail moment already happening (no warm-up match, no lobby, no logo); title card ≤ 3.5 s *after* the hook over moving footage; stake + friend + one mini-payoff inside 60 s. |
| **Low CTR (< 2%)** alongside weak opening | Packaging and cold open aren't selling one clear hook | One theme per video (split warm-up matches into Video B); test 3 thumbnails/titles that promise the cold-open event literally. |
| **Mid-video cliff at timestamp `T`** | A specific segment dragged (menu, healing, dark wandering, repeated attempt) | Map `T` back to `edit.json`, note the offending clip type, tighten the pre-render checklist. |
| **Rewatch bump / spike** | Payoff, joke, or clutch people scrubbed back to see | Candidate for a Short (if it passes the [Shorts gate](SHORTS_RULES.md)) and higher weight in that game's moment profile. |
