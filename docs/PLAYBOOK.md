# Packaging, cadence and hooks

Research + our own channel's numbers. **Most web numbers come from creator/vendor blogs, not YouTube.** Treat them
as starting hypotheses and judge everything against your own channel's medians. Facts from YouTube Help are marked (official).

## 1. Read your own numbers first
Snapshot Studio Analytics 48 h and 7 days after each release (CTR, % still watching at 0:30, average % viewed,
Shorts "stayed to watch"). Keep a small table in your channel repo. What @dayindelhi's first table showed (Dec 2026):
long edits lost almost everyone around 1:00 (11–13% average viewed), long-form CTR was 0–1.7%, and Shorts whose first
second was already the joke beat Shorts that opened on a setup line (63% vs 27–41% stayed). One Short got 34% of its
views from searching the game name. So: fix the first 30 s and the packaging before worrying about cadence.

## 2. Cadence
- No official number. Weekly long-form is the common small-channel baseline; per-video performance peaked at
  **2–4 long uploads/week** in one study (correlation). Shorts: **2–5/week** is the usual advice.
- A new video gets most Browse impressions in its first 48 h, so give each long video its 48 h before the next.
- Schedule Shorts 1–2 days after their long video, with Related video set to it.
- Publish ~1–2 h before your audience's peak (Studio → Audience → "When your viewers are on YouTube").
- Change one thing at a time; compare 4-week medians.

## 3. Thumbnails and titles
Full rules: [SEO.md](SEO.md) (titles, descriptions, metadata, channel cleanup) and [THUMBNAILS.md](THUMBNAILS.md).

- Must read at phone size (~240×135): one focal point, high contrast, 0–4 words, never text over eyes.
- A/B tests (official): YouTube picks the winner by **watch-time share, not clicks**. Not available for Shorts.
  Small channels: tests run long; don't call them early.
- Titles: the searchable thing (game name / matchup) or the hook first; accurate; no all-caps spam.
- Description: two plain lines with the key phrase → chapters (0:00 first, ≥3, each ≥10 s) → 2–3 hashtags.
  Tags matter little (official). Upload the SRT.

## 4. Cold opens and hooks
- **First 5–10 s = the payoff or the most chaotic moment**, cut tight, no logo, no intro card. Then one line of setup and go.
- Show the result first ("82 falls later…") or a <10 s teaser of 2–3 best moments.
- **Re-hook at 25–35 s**: a new question or joke. Aim for ≥50–70% still watching at 0:30.
- Promise early what the end delivers (a counter, the summit, the final round).

## 5. Per-release checklist
0. STORY.md written (after reading the [game guide](games/README.md)); cut list and Shorts picked from it.
1. Cold open ≤10 s; re-hook by 0:30.
2. Subtitles reviewed by a human; burned in + SRT uploaded.
3. Audio -14 LUFS / -1 dBTP verified (`vod_edit.py qa`).
4. Thumbnail set (1 standard + 2 creative) checked at phone size; logged in `Thumbnails/INDEX.md`.
5. Title: hook/game early, people's names kept; description: summary, chapters, full-stream link.
6. Schedule; Shorts 1–2 days later with Related video (after the long video is public). Every Short passed the gate.
7. 48 h and 7 days: snapshot the numbers.

## Sources
[YouTube Help: A/B test titles & thumbnails](https://support.google.com/youtube/answer/16391400) ·
[YouTube Help: Test & compare](https://support.google.com/youtube/answer/13861714) ·
[YouTube Help: custom thumbnails](https://support.google.com/youtube/answer/72431) ·
[vidIQ thumbnails](https://vidiq.com/blog/post/youtube-thumbnail-design-tips/) ·
[1of10 hooks](https://1of10.com/blog/how-to-hook-viewers-in-the-first-30-seconds-of-a-youtube-video/) ·
[postease Shorts data](https://postease.co/blog/youtube-shorts-strategy-explained) ·
[youlean loudness](https://youlean.co/how-to-edit-a-video-to-achieve-good-audio-loudness-on-youtube/) ·
[J cut](https://en.wikipedia.org/wiki/J_cut)
