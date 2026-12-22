# Edit style (defaults: change them in your RULES.md)

From @dayindelhi's edits and the feedback on them. Good starting points for streams with talking players.

## Flow over brevity — but action first inside gameplay
The first highlight edit felt "short and choppy, not the same video flow". Later, an action edit left healing and
inventory menus inside good dialogue clips. Both lessons hold together:
- **Story / co-op adventure games:** start a scene a few seconds **before** the setup line; end **after** the
  reaction settles. Keep connective banter between big moments; length follows the story (pick **one narrative or
  running-gag spine** so a multi-hour run lands around ~25–35 min rather than meandering past 45 min).
- **Action / shooter rounds:** cut menus, healing, inventory, crafting, and long knocked-out or dead-spectating
  stretches. Keep dialogue over a menu only if it's a 2-second setup. Watch every clip's **full length** on
  `review.html`, not just its first frame.
- **One theme per video:** if a stream starts with 20 minutes of a normal warm-up match before the special boss mode
  in your title, don't put 5 minutes of the warm-up first — viewers who clicked for the boss leave by 0:40. Make the
  warm-up its own video.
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
- Max 2 lines, ~32–42 characters per line, 1–6 s on screen, reading speed ≤ **~17 chars/s** (`0.9 s + 0.07 s/char`).
  Time cues from `json3` word spans so consecutive lines never overlap ([CAPTIONS_AND_SPEAKERS.md](CAPTIONS_AND_SPEAKERS.md)).
  Never place captions over the HUD or a face cam.
- **Speaker colours + name tags** from `channel.json` people (4th cue field `"A"` or `"B?"`, plus a code like `"R"`
  for random squad-mates; burned subs show a small name tag on each speaker's first line, and two-speaker lines use
  inline codes `"A: … — B: …"`). Model guesses carry `"?"` so `review.html` highlights them until a human confirms.
  The `.srt` uploaded to YouTube strips all speaker codes and tags.
- Write lines the way people speak (romanized for mixed-language channels); mark unclear words `[?]`, never guess.
- Check one frame scaled to phone size before the full render.

## Audio
- **-14 LUFS integrated, true peak ≤ -1 dBTP** (YouTube turns louder audio down). Voices on top; never let a scream clip.

## Profanity and sensitive jokes
- Default here: keep it raw, but **log every instance** (`stream time → edit time → word`) in the project docs, so a
  beep pass later needs only the log (`volume=0` + a 1 kHz `sine` over the span).
- Jokes about real people or tragedies: kept or cut per RULES.md, but **never** in titles, thumbnails, Shorts or cold opens.

## Cards, counters and the HUD
- **Cards must say what we're watching — and belong to the game.** A card that only says "ROUND 2" confused the
  reviewer. A good card: official logo + game font, mode, difficulty / level "x of y", stage name **verified on the
  countdown / stage-select frame** (never from memory), and the goal, over a moving blurred `bg_clip`. Never reuse
  the same background clip or audio under two cards, and keep the opening title card ≤ 3.5 s *after* the cold open.
- **Order for the viewer, not the calendar.** Difficulty ladders, match order or zone order; no dates on cards.
  Put the win after the failures (e.g. a 2-minute `EASY: FAILED` wipe uncut before the `EASY: CLEARED` run).
- **Readable stakes on screen (shrinking tracker):** for objectives, boss phases or mission attempts (`GAS CANS 2/4`,
  `MISSION 1 · 2 · 3`), show the tracker big when the count changes, then smoothly shrink (0.6 s) to a persistent
  mini corner tracker for the rest of the round. Verify every count against the real HUD crop; a counter must also
  agree with the title's number.
- **A HUD that changes late looks broken.** Check every state change on a frame strip; use a static label when the
  time is only known to ±3 s.
- **Balance:** show the host succeeding, not only failing. A cut full of "knocked down" clips was sent back.

## Dead screens and dark footage
- When the game screen goes dead (rematch dialog, end menu) but the talk is good, zoom into the room cam for it (a
  ~0.8 s push-in, light `unsharp`), captions moved down.
- Near-black sections: lift gamma on those segments (`eq=gamma=1.25:contrast=1.05`).
- A stream drop or game crash: one caption over black ("(stream dropped, we rejoined)"), not a jump.

## Cold opens
- **Frame 1 = the literal promise of the title and thumbnail, already happening** (no logo, no lobby, no warm-up).
  In our retention curves, 85% of viewers left by 0:40 when the opening didn't match the click ([MOMENT_FINDING.md §4](MOMENT_FINDING.md)).
- **Best tension beat, unresolved (< 25–35 s):** include a voice + the friend + the stake in the first seconds, and
  cut *before* the payoff. **Never burn your final ending punchline in the cold open** (if the video ends on a funny
  own-grenade wipe, tease the bomb-timer panic in the cold open and save the grenade for the ending).
- In the **first 60 s**, show the stake + the friend + one mini-payoff before slowing down for setup.
- **Avoid the template / "AI" look:** no Impact-with-outline everywhere, no boxes behind numbers, no typewriter text,
  no white flashes, no per-frame jitter. Clean condensed type with soft shadows, the game's own subtitle style for
  in-game lines, one continuous camera move.
- Draft cold opens from the 360p proxies and let the human pick before fetching 4K (`$T/pipeline/cold_open.py`, see
  [WORKFLOW.md](WORKFLOW.md) step 4).
- Music: royalty-free only in finals (drafts can use synthesized sound, so no Content ID claims); keep players
  singing commercial songs ≤ 5 s or mute/trim it.

## Pre-render checklist (copy into `CUT_LIST.md`)
- [ ] Every clip watched at **full length** on `review.html`: no menu, heal, inventory, or dead spectating.
- [ ] Every clip has a one-line reason to stay (stake, payoff, callback, laugh). Clips without one go.
- [ ] Cold open: frame 1 matches the title/thumbnail promise, voiced, unresolved (< 35 s), doesn't spoil the ending.
- [ ] Cards: official logo + font, stage name verified on the countdown frame, distinct moving `bg_clip` per card.
- [ ] Trackers / HUD: every count matches the real HUD crop at that timestamp and agrees with the title.
- [ ] Subtitles: timed on `json3` word spans (no overlap), no `NO SUBS` clip with speech, every `?` speaker resolved, names spelled right.
- [ ] Cut points snapped to word boundaries (`0.1 s`), ±5 s kept around laugh peaks, ends on a payoff (never a menu).
- [ ] Profanity + sensitive-joke logs updated; nothing sensitive in title, thumbnail, Shorts, or cold open.
- [ ] Privacy: `vod_edit.py cuts` first/last frames checked; no desktop, notifications, stream replays, or room talk.

## Game commentary vs people talking
Games with constant commentary (sports): don't burn the commentary in. Burn 100% of what the people say, plus one
line per big state change. See [games/FIFA.md](games/FIFA.md).

Per-game rules (what to cut, where the HUD is, Shorts crops): [games/](games/README.md).

## Full-stream mention
Small lower-third "Full N-hour stream → link in description" near the start and end; the description links it.
