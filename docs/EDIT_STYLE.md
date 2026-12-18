# Edit style (defaults: change them in your RULES.md)

From @dayindelhi's edits and the feedback on them. Good starting points for streams with talking players.

## Flow over brevity
The first highlight edit felt "short and choppy, not the same video flow". For story edits:
- Start a scene a few seconds **before** the setup line; end **after** the reaction settles.
- Keep the connective talk between big moments. Length follows the story (a 6-hour run can be 30–45 min).
- Bridge skips with transitions, never back-to-back jump cuts. Use J/L-cuts: let the next scene's laugh start
  before the picture cuts, or a reaction ring over the next shot.

## Transitions
| Situation | Transition |
|---|---|
| Inside a phase | hard cut |
| Short skip (minutes) or scenery change | crossfade 0.5 s (`xfade=fade`) or zoom-in 0.4 s (`xfade=zoomin`) for a hype jump: mix them |
| Big phase/zone change only | dip to black 0.6 s + title card (small "PART N" above a big zone name, ~1.6 s) |
| Long grind skipped (tens of minutes) | time-skip: ~3 s at 8× with ">> 40 MINUTES LATER". Rarely. |
| Never | whip slides, blur wipes, flash transitions on talk (punch-in 5–10% instead) |

## Subtitles (burned in + SRT uploaded)
- Heavy plain sans (Arial Bold; Arial Black for punch lines), **~5% of frame height** (≈108 px on 2160p,
  64–80 px on a vertical Short), white or the speaker's colour, 6 px black outline + 2 px shadow on 2160p.
- Max 2 lines, ~32–42 characters per line, 1–6 s on screen. Never over the HUD or a face cam.
- **Speaker colours** from `channel.json` people (label + colour per person; unknown / several = white).
  The SRT uploaded to YouTube stays plain.
- Write lines the way people speak (romanized for mixed-language channels); mark unclear words `[?]`, never guess.
- Check one frame scaled to phone size before the full render.

## Audio
- **-14 LUFS integrated, true peak ≤ -1 dBTP** (YouTube turns louder audio down). Voices on top; never let a scream clip.

## Profanity and sensitive jokes
- Default here: keep it raw, but **log every instance** (`stream time → edit time → word`) in the project docs, so a
  beep pass later needs only the log (`volume=0` + a 1 kHz `sine` over the span).
- Jokes about real people or tragedies: kept or cut per RULES.md, but **never** in titles, thumbnails, Shorts or cold opens.

## Full-stream mention
Small lower-third "Full N-hour stream → link in description" near the start and end; the description links it.
