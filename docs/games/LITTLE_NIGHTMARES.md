# Little Nightmares III and other no-HUD horror / puzzle co-op

From @dayindelhi's edits: online 2-player co-op over two episodes, round cams top-left and top-right (Dec 2026).

## Where the game state lives
- **There is no HUD**: no health bar, no counters, only button prompts and tutorial hints. Deaths fade to black and
  restart at a checkpoint.
- So the **stakes must come from you**: banner text on Shorts ("NO HEALTH BAR. HOW BAD CAN A FALL BE?"), zone title
  cards in the main video (THE WORKSHOP, THE DARK, FLOODED HALLS…), and the players' own lines.
- The loudest audio peaks are the scares; check each one on frames (the monster turns, a hand over a mouth, black).

## What to cut
- **Co-op network screens:** "Other player paused the game", "waiting on host", "You have lost connection to other
  player", restart-from-checkpoint menus. Bridge with one caption over black: "(the game broke, we restarted)".
- Controls menus, phone calls, the end card / black at the end of an episode.

## Dark footage
- Whole sections are near-black on a phone. Lift them in the render: `eq=gamma=1.25:contrast=1.05`, only on those segments.
- Very dark, slow sneaking: 8× skips, or cut to the moment the threat appears.
- A washed-out cam in one episode: take thumbnail faces from another episode's frames.

## The story shape
- Zones are acts (dip-to-black + zone card). An episode change gets a "PART 2" card.
- **Cold open** = the biggest scare with the reaction: the enemy turns → a player covers their mouth → grabbed → black.
  Stakes are readable in 2 s with no HUD at all.
- Irony works as a hook: a "no fall damage, right?" line followed by a death.
- Sensitive jokes (real people, tragedies) are logged and kept per your RULES.md, but never used in titles,
  thumbnails, Shorts or cold opens.

## Shorts
- Event = a death, a scare, a puzzle solved together. With no HUD, the banner text carries the stakes, and the payoff
  is the black screen + the cam reaction. Keep both cams in the layout; the reaction is half the Short.

## Thumbnails
Per-episode facecams from **that episode's own frames** (never reuse another episode's cam crop when the cam was fine),
an `EP-n` pill that matches the episode, official key art, one scary focal point.
