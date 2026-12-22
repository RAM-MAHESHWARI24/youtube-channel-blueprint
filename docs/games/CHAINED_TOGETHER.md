# Chained Together and other climb / fail co-op games

From @dayindelhi's edits: online 2-player co-op, round cams top-left and top-right, runs of 3 streams (~6 hours) each
(Dec 2026: two run edits, a cold open, a Short).

## Where the game state lives
- **No altitude or progress HUD.** Height and zone come from the scenery and the game's own zone titles. Write a
  zone list (Hell → … → the summit) with stream times while mapping.
- The narrator's on-screen lines are free story beats ("You thought you were about to win? How laughable.").
- The summit screen ("Summit reached! Time: 5h 39m 33s") is the payoff of the whole run.

## Counting falls
- Every fall is: fall → (often) the pause menu ("Nearest safe location / Load checkpoint") → **~1.7 s of black** → respawn.
- Detect blacks **on the centre of the frame only** (the cams in the corners never go black):
  `crop=iw*0.5:ih*0.45:iw*0.25:ih*0.3,blackdetect=d=0.8:pix_th=0.10:pic_th=0.97` on the proxy. Blacks of 1.2–2.6 s are falls.
  The toolkit does this: `python $T/pipeline/find_blacks.py VID` → `vod/VID/blacks_center.txt`, and
  `cold_open.py <config> falls` counts them per part after removing never-use ranges and drops.
  This matched a hand-checked count exactly (82 fails on the final climb).
- Remove never-use ranges and network drops before counting; spot-check one stream against sheets.

## Counters (they *are* the story)
- A small **`RESETS n`** counter in a corner for the whole video keeps people watching. Count **every respawn**:
  fade-to-black falls (`blacks_center.txt`) **and** manual pause-menu "Nearest safe location" restarts, so skipped
  footage jumps the number cleanly without separating the two.
- A big **`ATTEMPT n / 83`** counter on the final section, turning gold on the summit.
- **A counter must agree with the title.** A cold open that counted past the title's number ("how can the counter go
  beyond 83?") confused the reviewer. The cold open counts only what the title promises; whole-video totals live in
  the corner counter.

## What to cut
- **Cut each fall clip before the pause menu fades in** (template-match the menu, centre region only). Menus over
  falls look like editing mistakes.
- **Stream self-replays:** players sometimes open their own live YouTube broadcast on screen mid-run to check audio or
  chat. In captions, that repeats an earlier block of dialogue at a fixed offset — run replay detection on word-timed
  captions ([../CAPTIONS_AND_SPEAKERS.md §4](../CAPTIONS_AND_SPEAKERS.md)) and widen **Never use** over the whole player/Studio check.
- Setup, the desktop, OBS / browser-source windows (they can show the director password of your cam tool), "WE WILL
  BE BACK" breaks, AFK chatter, and off-game family conversations (which often start 30–60 s *before* a break screen).
- **Content ID singing:** quiet waiting platforms tempt players to sing film/pop songs. Keep any sung line ≤ 5 s or
  trim/mute it, and exclude background music leaks completely.
- Long grinds: 8× time-skips with "> 40 MINUTES LATER", the counter still ticking.

## The story shape
- **Flow over brevity — guided by laughter peaks.** The first run's highlight edit felt "short and choppy, not the same
  video flow". The second run's edit keeps the talk between falls, starts scenes before the setup line, and runs
  ~30–35 min. Before locking a multi-part cut list, check it against each stream's top-10 laughter peaks
  ([../MOMENT_FINDING.md §3](../MOMENT_FINDING.md)) so an uncaptioned later part doesn't lose its funniest beats, and
  keep ±5 s around laugh peaks when trimming length.
- Acts = zones, each with a dip-to-black + zone title card (HELL · THE VAULT · … · THE SUMMIT).
- Hard cuts inside a zone, crossfades for skips, the final attempt **uncut**, the summit held, then fade out.
- **Cold open:** narrator taunt → fails back to back with the counter → freeze mid-air before the last jump →
  logo → Act 1. Draft it from the 360p proxies first, so the human picks a style before any 4K is fetched:
  `python $T/pipeline/cold_open.py projects/<Name>/cold_open.json all` (flip-book, counter and combined drafts; the
  config shape is in `templates/cold_open.example.json`).

## Shorts
- "82 fails. Attempt 83.": a montage of fails with the counter always on, ending on the summit text. It passes the gate
  because the counter is the stakes and the summit is the payoff.
- A single funny fall with no counter and no stakes doesn't pass the gate.

## Thumbnails that worked
Real summit reactions picked by the host, faces placed at each player's stream cam spot (left/right as on
stream), official logo used as the title. A reference sheet of the top-20 competitor thumbnails for the game showed the
genre's conventions (tilted logo, dark glow).
