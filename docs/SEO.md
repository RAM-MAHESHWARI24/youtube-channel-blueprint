# Titles, descriptions and metadata (SEO)

What @dayindelhi settled on after retitling ~40 videos and auditing ~900 (Dec 2026), plus YouTube's own guidance.
Facts from YouTube Help are marked (official). Everything else is a rule that worked for a small gaming channel:
put the ones you adopt in your RULES.md with the date.

## Titles
- **The searchable thing or the hook first**: the game name or matchup ("FIFA 23 Penalty Shootout: …", "Tekken 7 …").
  Phones show roughly the first 55 characters; keep the whole title ≤ 70.
  One Tekken Short got 34% of its views from people searching the game name.
- **Accurate.** Check the video before titling it: a stream titled "SOLO" was a duo; a "Winner Winner Chicken Dinner" died
  at #5; a "Geo Guesser" segment was really WorldGuessr. Wrong titles cost trust and search.
- **People:** co-op `… ft. Name`, versus `… vs Name`, **at the end** (after the hook). If the title runs out of room,
  the name moves to the description's players line. **Never drop a friend's name** when retitling.
- **🔴 / "LIVE" only while live.** Finished streams already show "Streamed"; the red dot on an edited upload is
  misleading.
- **Hardware** (GPU, laptop, 2K/4K) in the title **only when performance is the point** (benchmarks). Everywhere else
  one standard line in the description: `🖥️ Setup: <laptop> (<GPU>, <CPU>)`.
- Episodes: game name first, then the episode (`Little Nightmares III Co-op, EP-02 | ft. Name`). No leading sort
  numbers; playlist order does that.
- No all-caps spam, no clickbait the video doesn't pay off.
- **Don't retitle a video while its title/thumbnail A/B test runs.** Wait for the result.

## Descriptions
1. Two plain lines that say what happens, with the key phrase (game + mode + hook).
2. `🎮 Players: …` line (everyone who plays).
3. Chapters: first at `0:00`, at least 3, each ≥ 10 s (official). They come from `vod_edit.py map`.
4. Link to the full stream (for edits) or the edit (for streams), and the playlist.
5. 2–3 hashtags (the game first). The setup line if you use one.

Studio refuses `<` and `>` in descriptions (Save stays greyed out). Write `→`, not `->`.
Tags matter little (official): don't spend time on them.

## Other metadata that does matter
- **Game title** (Studio → Details → Game): links the video into the game's topic page. Typing the name isn't enough:
  pick the exact entry from the dropdown (e.g. "Tekken 7 2015").
- **Video language (test before bulk changes!):** an unset language can block subtitle upload and queue unwanted
  auto-dubs on finished edits, **but** on raw mixed-language (code-switched) streams, setting Studio's video language
  to the non-English language was observed (Dec 2026) to leave videos with *no* YouTube auto-caption track, whereas
  English-set streams received an auto-detected `a.<lang>` track ([CAPTIONS_AND_SPEAKERS.md §1](CAPTIONS_AND_SPEAKERS.md)).
  Never bulk-switch video language across existing streams without testing 1–2 videos and checking `yt-dlp --list-subs`.
- **Subtitles:** upload your cleaned SRT (for mixed-language channels, e.g. "Hindi (Latin)" for romanized Hindi) on
  edits *and* full streams: accessibility, translation and search (official).
- **Shorts:** Related video → the long edit (only possible once that video is public).
- **Notifications:** keep to about 3 uploads per 24 h. Subscribers aren't notified about more, and the uploads compete
  with each other. Space Shorts one a day.

## Playlists
Three kinds, each video in a fixed small number: **game library** (every video of a game), **series** (a run, a season),
**format** (Edited highlights, Shorts, couch vs online). People are tracked as data (`data/video_people.csv`), not as
playlists. The name in the title makes channel search work.

## Channel cleanup (one-time audit — and after every live stream)
An audit of an older channel found these. Each one hurts search, poisons recommendations, or looks abandoned:
- **unoriginal / third-party clipped Shorts** (e.g. stand-up comedy or TV clips on a gaming channel): trains YouTube to
  show your gaming thumbnails to non-gamers and triggers YPP **"reused content"** rejection (official). Move them to
  **Private** in batches (reversible) rather than deleting;
- personal / non-gaming videos left public on a gaming channel (unlist or privatize them; one niche per channel),
- **new live streams inheriting yesterday's title/tags from OBS or Studio defaults** (e.g. a football stream going out
  titled as a fighting game with last night's tags and an empty description): verify frames and fix title, chapters,
  `🎮 Players:` line, and tags **immediately after every stream**;
- date-only titles and raw file names (`VID_2025…`), typos, titles cut off mid-word or ending in `|`,
- dead streams under 2 minutes (unlist),
- duplicate titles, and an old Upload Defaults description pasted into every new video (clear it in Studio settings).
`channel/build_channel_map.py` lists most of these. Fix in batches, dry run first, never during an A/B test.
Renaming your channel or `@handle`? Follow [BRANDING.md](BRANDING.md) and bulk-swap old `@handles` across descriptions.

## Thumbnails and titles are tested together
A 3-way A/B test pairs each title with a thumbnail. YouTube picks the winner by **watch-time share, not clicks**
(official). Small channels: tests run long; don't call them early. See [THUMBNAILS.md](THUMBNAILS.md) and
[PLAYBOOK.md](PLAYBOOK.md).
