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

## Cards, counters and the HUD
- **Cards must say what we're watching.** A card that only says "ROUND 2" confused the reviewer. A good card:
  official logo, mode, difficulty / level "x of y", stage, the goal, over a blurred gameplay frame.
- **Order for the viewer, not the calendar.** Difficulty ladders, match order or zone order; no dates on cards.
  Put the win after the failures.
- **Counters are story** (falls, attempts, set score). A counter must agree with the title's number.
- **A HUD that changes late looks broken.** Check every state change on a frame strip; use a static label when the
  time is only known to ±3 s.
- **Balance:** show the host succeeding, not only failing. A cut full of "knocked down" clips was sent back.

## Dead screens and dark footage
- When the game screen goes dead (rematch dialog, end menu) but the talk is good, zoom into the room cam for it (a
  ~0.8 s push-in, light `unsharp`), captions moved down.
- Near-black sections: lift gamma on those segments (`eq=gamma=1.25:contrast=1.05`).
- A stream drop or game crash: one caption over black ("(stream dropped, we rejoined)"), not a jump.

## Cold opens
- Stakes in 0–2 s, then the payoff or a cliffhanger freeze, a brand moment, a hard cut into Act 1. ~10–20 s.
- **Avoid the template / "AI" look:** no Impact-with-outline everywhere, no boxes behind numbers, no typewriter text,
  no white flashes, no per-frame jitter. Clean condensed type with soft shadows, the game's own subtitle style for
  in-game lines, one continuous camera move.
- Draft cold opens from the 360p proxies and let the human pick before fetching 4K (`$T/pipeline/cold_open.py`, see
  [WORKFLOW.md](WORKFLOW.md) step 4).
- Music: royalty-free only in finals (drafts can use synthesized sound, so no Content ID claims).

## Game commentary vs people talking
Games with constant commentary (sports): don't burn the commentary in. Burn 100% of what the people say, plus one
line per big state change. See [games/FIFA.md](games/FIFA.md).

Per-game rules (what to cut, where the HUD is, Shorts crops): [games/](games/README.md).

## Full-stream mention
Small lower-third "Full N-hour stream → link in description" near the start and end; the description links it.
