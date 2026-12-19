# PUBG / BGMI (battle royale, arcade and zombie modes)

From @dayindelhi's edits: online duo/squad streams with round cams in the top corners (Dec 2026: a classic-match edit and a
zombie-mode edit built from three streams).

## Where the game state lives
- **Kill feed top-right**, **squad list bottom-left** (in-game names: also how you check who played), health / ammo /
  heals bottom-centre, minimap bottom-right, "YOU KILLED … with <gun>, N KILLS" and the end card (`#20 · KILL 5`).
- Event modes add their own HUD: **boss bar top-centre**, an objective checklist top-left (gas cans 0/4 → generators
  → escape), a mode timer, "YOU SURVIVED · ROOKIE" end cards.
- Round player cams usually sit over the top corners. Check the HUD isn't under them in your layout.

## Finding the action
Hours of looting and running look the same on contact sheets. What found real fights: **gunfire bursts in the
audio** + kill words in the captions ("maar", "headshot", "knock"), then a frame strip around each hit to confirm
(muzzle flash, ammo count dropping 30→28, a zombie dropping). Peaks alone also find shouting over nothing.
The toolkit does both halves: `python $T/pipeline/find_action.py VID --ranges <a-b> --proxy vod/VID/proxy_360p.mp4
--sheet vod/VID/action` ranks windows by gunfire bursts and draws a frame strip per window; `--at 840,1090` draws
strips at caption leads instead.

## What to cut
- Lobby, plane, long rotations, looting (montage at 8× at most), death spectating that isn't funny, reconnects.
- **Never use:** the **Social / friends screen** (other players' IDs), lobby chat, stream-dropped Studio/OBS
  screens, and anything you open on the desktop mid-match (one stream had a phone-mirroring app with
  IPs, a QR code and a chat list for two minutes). A dropped stream becomes a one-line caption: "(stream dropped, we rejoined)".
- Random squad-mates' names are on screen constantly. That's normal in-game, but keep them out of titles, thumbnails and cards.

## The story shape
- Classic mode: unit = **match**, ending on the rank card. The death cam (the enemy's scope view) is a great payoff.
- Zombie / arcade modes: **tell viewers what they're watching.** Feedback on our first cut: the cards didn't say what the
  mode was. Cards that worked: official logo + "PUBG ZOMBIE MODE · SURVIVORS LEFT BEHIND" + difficulty (★ ROOKIE / ★★
  VETERAN / ★★★ NIGHTMARE) + "Level 1 of 3" + stage + goal ("4 gas cans → 4 generators → escape"), over a blurred
  gameplay frame. In `edit.json` that is a `card` with `eyebrow`, `title`, `sub`, `lines`, `logo` and a `bg_clip`
  (the footage keeps moving behind the card), and a `tag` for the objective count ("GAS CANS 2/4").
- **Order by difficulty, not by date.** Rookie → Veteran → Nightmare, stream order inside a tier, no dates on cards.
  Show the win after the failures so there's a reason to watch to the end.
- **Read the difficulty from the stage-select screen**, not from memory or the stream title. We had a run labelled
  Veteran that was Rookie, and a stream titled "SOLO" that was really a duo.
- **Balance:** the first cut had too many clips of the host being knocked down and too few of them dealing damage.
  Keep a couple of good "I'm down, requesting assistance" calls (they're the comedy), but the fights carry the
  video.

## Shorts
- Event = a kill streak, the 5th kill then sniped, a clutch revive, the horde at the door. Stakes in 2 s: "5 KILLS. THEN…",
  "0 AMMO".
- Keep the kill feed and the health/ammo bar (relocate them; a centre crop loses the kill feed).
- The end card ("YOU SURVIVED", "BETTER LUCK NEXT TIME #20") is the payoff frame.

## Mistakes we made
| What happened | Fix |
|---|---|
| Mode cards didn't explain the game mode | logo + mode + difficulty + level x of y + goal |
| Cut mixed difficulties and dates | strict difficulty ladder, no dates |
| Mostly clips of getting knocked down | find fights with audio bursts + kill words; balance |
| Wrong difficulty / wrong "solo" label | read it from the stage-select / squad-list frames |
| A family member walked into a player's cam for 5 s | privacy sweep every cam, not just the game |
