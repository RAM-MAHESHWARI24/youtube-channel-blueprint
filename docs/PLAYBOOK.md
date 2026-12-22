# Packaging, cadence and hooks

Research + our own channel's numbers. **Most web numbers come from creator/vendor blogs, not YouTube.** Treat them
as starting hypotheses and judge everything against your own channel's medians. Facts from YouTube Help are marked (official).

## 1. Read your own numbers first
Snapshot Studio Analytics 48 h, 7 days and 28 days after each release (CTR, % still watching at 0:30, full Engagement
retention curve screenshot, average % viewed, Shorts "stayed to watch"). Keep a learn-loop table in your channel repo
mapping mid-video dips and rewatch bumps back to specific clips ([MOMENT_FINDING.md §4](MOMENT_FINDING.md)). What
@dayindelhi's first curves showed (Dec 2026): one 8-min edit lost ~85% of viewers by 0:40 with 1.4% CTR because the
opening didn't immediately deliver what the click promised, while Shorts whose first second was already the joke beat
Shorts that opened on a setup line (63% vs 27–41% stayed). One Short got 34% of its views from searching the game name.
So: **the cold open + packaging are the whole game** — fix the first 40 s before worrying about cadence.

## 2. Cadence
- No official number. Weekly long-form is the common small-channel baseline; per-video performance peaked at
  **2–4 long uploads/week** in one study (correlation). Shorts: **2–5/week** is the usual advice.
- A new video gets most Browse impressions in its first 48 h, so give each long video its 48 h before the next.
- Schedule Shorts 1–2 days after their long video, with Related video set to it.
- **One Short per slot.** Two Shorts published at the same time compete for the same Shorts-feed test: a strong Short
  launched in another Short's slot got ~1/6 of its neighbour's views (our channel, Dec 2026). Check the real schedule in
  Studio (`studio_ops info`), not your metadata files, and move clashes with `studio_ops reschedule`.
- Publish ~1–2 h before your audience's peak (Studio → Audience → "When your viewers are on YouTube").
- Change one thing at a time; compare 4-week medians.

## 2b. Recurring rivalries and on-stream roles (friends / squad channels)
- **Head-to-head ledger (`data/results.csv` → `docs/RESULTS.md`):** log every 1v1 match and set (`player, opponent,
  game, W/L/D, score, stream`) as you write `STORY.md`. Real numbers turn isolated videos into multi-week storylines
  (*"20-4 rivalry"*, *"25% → 100% win-rate progression across 4 nights"*, *"even 3-2 rivalry in FIFA vs blowout in
  Tekken"*).
- **Private on-stream persona notes (`docs/PEOPLE.md`, private repo only):** once you have speaker-labelled transcripts
  and match logs across several streams, jot down each regular's **on-camera role** (*planner/narrator*, *urgent
  real-time caller & deadpan one-liner*, *trash-talker who gets instant karma*, *game specialist*) and have the host
  confirm ✔/✘. Use it to write truer titles and pick stronger Short hooks — and never commit `PEOPLE.md` to a public
  repo ([PRIVACY.md](PRIVACY.md)).

## 3. Channel branding, thumbnails and titles
Full rules: [BRANDING.md](BRANDING.md) (channel name, `@handle`, circular avatar, translucent watermark, banner),
[SEO.md](SEO.md) (titles, descriptions, metadata, channel cleanup), and [THUMBNAILS.md](THUMBNAILS.md).

- Must read at phone size (~240×135): one focal point, high contrast, 0–4 words, never text over eyes.
- A/B tests (official): YouTube picks the winner by **watch-time share, not clicks**. Not available for Shorts.
  Small channels: tests run long; don't call them early.
- Titles: the searchable thing (game name / matchup) or the hook first; accurate; no all-caps spam.
- Description: two plain lines with the key phrase → chapters (0:00 first, ≥3, each ≥10 s) → 2–3 hashtags.
  Tags matter little (official). Upload the SRT.

## 4. Cold opens and hooks
- **Frame 1 = the literal promise of the title/thumbnail, already happening** (no logo, no lobby, no warm-up match;
  one theme per video).
- **Best tension beat, unresolved (< 25–35 s):** voice + friend + stake in the first seconds, cut *before* the payoff
  (never spoil your ending punchline in the cold open). Put the title card ≤ 3.5 s *after* the hook, over moving footage.
- **First 60 s:** deliver the stake, the co-op dynamic, and one mini-payoff before slowing down for setup. Aim for
  ≥ 50–70% still watching at 0:30.
- Promise early what the end delivers (a counter, a mission tracker, the summit, the final round).

## 5. Who your channel is trained on
YouTube recommends your new videos to the people who watched your old ones. If most of your views came from a different
kind of video (for example clips cut from other creators' shows), your gaming uploads are shown to that audience and get
low CTR and ~25 s views. Signs in `channel-analytics`: >90% new viewers, returning viewers watching only Shorts, long
videos with no "typical views" number, a top video that isn't your content. Clips of other people's shows without your own
commentary are also **reused content** under YouTube's monetisation policy (official). Fix: make those videos Private
(reversible, keeps history) in batches, and accept a short-term drop in total views. It's the owner's decision; don't
automate it without asking.

## 6. Per-release checklist
0. STORY.md written (after reading the [game guide](games/README.md)); cut list and Shorts picked from it.
1. Cold open ≤10 s; re-hook by 0:30.
2. Subtitles reviewed by a human; burned in + SRT uploaded.
3. Audio -14 LUFS / -1 dBTP verified (`vod_edit.py qa`).
4. Thumbnail set (1 standard + 2 creative) checked at phone size; logged in `Thumbnails/INDEX.md`.
5. Title: hook/game early, people's names kept; description: summary, chapters, full-stream link.
6. Schedule; Shorts 1–2 days later with Related video (after the long video is public). Every Short passed the gate.
7. 48 h and 7 days: snapshot the numbers.
8. **Right after every live stream:** real title (the game actually played!), description with chapters and the links you
   promised on stream, tags for *this* stream (Studio copies the previous stream's tags: remove them). A live left as
   "<game name>" with another stream's tags is invisible to search.

## Sources
[YouTube Help: A/B test titles & thumbnails](https://support.google.com/youtube/answer/16391400) ·
[YouTube Help: Test & compare](https://support.google.com/youtube/answer/13861714) ·
[YouTube Help: custom thumbnails](https://support.google.com/youtube/answer/72431) ·
[vidIQ thumbnails](https://vidiq.com/blog/post/youtube-thumbnail-design-tips/) ·
[1of10 hooks](https://1of10.com/blog/how-to-hook-viewers-in-the-first-30-seconds-of-a-youtube-video/) ·
[postease Shorts data](https://postease.co/blog/youtube-shorts-strategy-explained) ·
[youlean loudness](https://youlean.co/how-to-edit-a-video-to-achieve-good-audio-loudness-on-youtube/) ·
[J cut](https://en.wikipedia.org/wiki/J_cut)
