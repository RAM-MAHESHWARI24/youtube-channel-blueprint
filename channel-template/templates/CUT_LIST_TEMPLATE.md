# <Project>: cut list (DRAFT v1, <date>, for approval)

Built from [STORY.md](STORY.md) and the hi-res sheets. Review with [REVIEW_LINKS.md](REVIEW_LINKS.md).

**Watch the whole cut:** open [review.html](review.html) in Chrome and press ▶ Play all (rough cut from the 360p
proxies with the stream audio; made by `python $T/pipeline/review_page.py projects/<Project>/edit.json`).
HUD to keep visible: …

**Working titles (3 for the A/B test):** 1. … 2. … 3. …

| # | in → out (stream time, tenths on word boundaries) | ≈len | content (frames) | why it stays (who: dialogue / laugh / payoff) | transition in |
|---|---|---|---|---|---|
| 0 | | | **cold open**: literal title/thumbnail promise, voiced, unresolved (< 25–35 s; don't spoil the ending) | | hard cut → title |
| 1 | | | | | |
| | | **≈total** | target length; rows to drop first: … | | |

## Overlays / trackers
- Shrinking progress / mission / attempt tracker (verified against real HUD counts and title numbers): …

## Skipped / never-use
- ranges + why (loading, menus, stream self-replays, off-game room talk, privacy never-use).

## Shorts (event + stakes in 2 s + payoff frame, HUD kept — or link [SHORTS.md](SHORTS.md))
1. **"<hook>"**: in–out (event → stakes → who says what → payoff frame → gate pass/fail).

## Pre-render checklist
- [ ] Every clip watched at full length on `review.html` (no menus, healing, inventory, long spectating).
- [ ] Per-window `TRANSCRIPT.md` checked: every quote speaker-verified, cuts snapped to `json3` word boundaries, top laughs covered, no self-replays or break-edge family talk.
- [ ] Cards have official logo + font, verified stage names, and distinct moving `bg_clip`s; trackers match the real HUD.
- [ ] No `NO SUBS` clip with speech; every `?` speaker resolved; no overlapping cues.
- [ ] Profanity + sensitive logs updated; nothing sensitive in title, thumbnail, Shorts, or cold open.
- [ ] `vod_edit.py cuts` first/last frames checked for privacy; ends on a payoff, not a menu.

## Logs
- Profanity / sensitive / speaker checks (copied from STORY.md for the kept rows).

## Open items
1. …
