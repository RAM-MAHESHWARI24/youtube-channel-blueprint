# <Game>: <stream title> (`<VIDEO_ID>`): story

Status: draft v1 (<date>). Sources: `vod/<VID>/sheets_hr/` (hi-res, one frame per ~5 s), `sheets_overview/`,
`audio_peaks.txt`, captions `vod/<VID>/yt_auto_<lang>.srt` + `digest.md`.
People: codes from `channel.json` (H = …, K = …).
Sides & head-to-head results (for 1v1 / sports / versus streams — add confirmed rows to `data/results.csv`):
- Who is P1 / P2 (or which team/character per match; note any controller swaps): …
- Match results (`player vs opponent | game | score / W-L-D`): …
Layout: where each cam is; where the HUD elements are (score/clock, health bars, kill feed, boss bar). Shorts need them.

## Never use
Privacy and boredom, with the reason (docs/PRIVACY.md sweep list).
| range | why |
|---|---|

## Beats
One row per beat. **Game state comes from the frames, not guessed from the audio.**

| # | stream time | game state (score/clock, round, HP, deaths, boss bar) | what happens on screen | what is said (who) | setup / event / payoff | edit use |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## Arcs (setup → event → payoff across beats)
- Arc A: beats 3–7: …

## Main edit candidates
Which beats/arcs carry the long video, in order.

## Shorts candidates (docs/SHORTS_RULES.md gate: event + stakes in 2 s + payoff in frame + HUD readable)
| Short | beats | on-screen event | stakes text (first 2 s) | payoff frame | HUD to keep (relocate / rebuild) | pass? |
|---|---|---|---|---|---|---|

## Logs
- Profanity: `stream time → word` (kept or beeped per RULES.md).
- Sensitive jokes (real people, tragedies): never in titles, thumbnails, Shorts or cold opens.
- Speaker checks (audio): lines where the captions don't say who spoke.

## Open items
1. …
