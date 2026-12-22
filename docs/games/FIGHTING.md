# Tekken and other 1v1 fighting games

From @dayindelhi's Tekken 7 edits (same-room couch versus, 1080p and 4K streams, Dec 2026: two long edits + 4 Shorts).

## Where the game state lives
- **Health bars + round dots + timer across the top**, character names under the bars. "K.O.", "PERFECT",
  "YOU WIN" full-screen at the end of each round/match: those are your payoff frames.
- Your own set-score HUD (`0-2 → 8-2`) goes **below the P1 nameplate** (top-left; 430×82 at x=24, y=124 on 1080p) so it
  never covers the health bars or the fight in the centre.
- A win counter in the menu counts a **side** (P1/P2 or a character), not a person. If players swap controllers, the
  counter lies about who won.

## Who is who
- **Never decide who plays which character from the screen side or the counter.** In one stream the players swapped
  controllers mid-match. Rounds 2–3 were the other person, and the "winner" in the plan was wrong until the host
  corrected it. Check the audio, pull 1080p room-cam strips at character-select and win-pose screens (who has which
  controller up), and ask the human.
- **Automating match maps across marathon nights:** detect match start/end boundaries from the top health-bar HUD lines,
  read which side the `WINS` streak counter sits on, and pair each match with a cam strip + select/win-pose frame so a
  2-hour couch session becomes a verified match table (`data/results.csv`) in minutes.
- Character switches are story ("panics and switches to a third fighter"): put them in the HUD tag line.
- **Rivalry & "mashing vs learning" arcs across nights:** logging head-to-head match records (`data/results.csv`) turns
  separate uploads into a real progression story (e.g. a player climbing from 25% → 40% → 67% → 100% win rate across
  four couch sessions, or a 12-0 streak).

## What to cut
- Stage select and character select: trim to **~3–4 s** (keep the "VS" screen; it introduces the matchup).
- Rematch menus, "failed to add to favourites" pop-ups, loading: cut.
- Training-mode chatter and button explanations can stay if they're funny ("kuch bhi dabao") and set up the button-masher
  winning later.
- A whole Tekken set is mostly talk + hype, so a near-uncut edit (menus, loading and desktop removed) of ~7 min worked better than
  a highlight reel.

## The story shape
- Unit = **match** (best of 3 rounds); the set score is the story (0-2 down → 8 straight wins, or a 12-0 streak).
- **Rage Art / Super move = the stakes beat:** in casual friend groups where nobody reliably blocks supers, *"rage glow
  activates → super startup freeze → lands or whiffs → couch reaction"* decides most close rounds and is the strongest
  mid-match climax and Short hook.
- **Cold open:** a Rage Art turnaround, a "PERFECT", or the final K.O. with the losing side's reaction, plus the badge
  showing the stakes (0-2).
- **Ending:** the funniest talk usually happens over the static rematch dialog. Hold "YOU WIN" full screen, then
  push in to the room cam (~0.8 s ease-in-out) for the outro, fade out over the last 0.5 s. Captions move down when the cam
  is full screen.
- Profanity in heated rounds: keep raw if that's your rule, but **log** each one (stream time → edit time → word).

## Shorts
- A centre 9:16 crop of a fighting game cuts **one of the two fighters and both health bars**. Use a full-width
  game panel (`"game": {"wide": true}`) with the cam stacked below, or relocate the health bars.
- **One continuous scene, no jump cuts** (35–46 s Shorts held better as one unbroken round).
- First second = the hit/K.O. or the trash talk *right before* it. The best one opened on a one-liner and K.O.'d within 3 s
  (63% stayed to watch). Ones that opened on a setup line got 27–41%.
- Search traffic: 34% of one Tekken Short's views came from searching the game name, so put "Tekken 7" early in the title.

## Mistakes we made
| What happened | Fix |
|---|---|
| Plan credited the wrong player after a controller swap | identify by audio + cam + the human, never by side/counter |
| Captions at the default bottom margin covered the couch cam | `MarginV` just above the cam's top edge; normal margin only in the full-screen cam outro |
| Short crop kept one fighter and lost the health bars | wide game panel or relocated HUD |
