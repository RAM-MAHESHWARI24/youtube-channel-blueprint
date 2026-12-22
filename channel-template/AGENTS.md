# AGENTS.md: this channel's repo (PRIVATE)

You are working on **one YouTube channel** (see `channel.json`). This repo is its memory: plans, decisions,
stream analyses, thumbnails, logs. Keep it private.

## Read first, every session
1. `RULES.md`: this channel's own decisions (they override the shared playbook).
2. `TRACKER.md` (edit queue + "Already edited + published") and `NEXT_ACTIONS.md`. **Never plan or download a
   stream that is already edited.**
3. The shared playbook in `../youtube-channel-blueprint/docs/` (WORKFLOW, EDIT_STYLE, CAPTIONS_AND_SPEAKERS,
   MOMENT_FINDING, SHORTS_RULES, THUMBNAILS, BRANDING, SEO, PLAYBOOK, PRIVACY, STREAM_SETUP) and
   **`docs/games/<game>.md` for the game you're editing**. `git pull` it now and then; it gets updated.

## Where things are
| Path | What |
|---|---|
| `channel.json` | handle, channel ID, people + speaker colours, caption language, encoder, media folder |
| `vod/<VIDEO_ID>/` | one stream: proxy, audio, captions, sheets, digest, notes (media gitignored) |
| `projects/<Name>/` | one edit: STORY.md → CUT_LIST.md → REVIEW_LINKS.md → edit.json → yt_metadata_*.json |
| `Thumbnails/<Game>/` | final JPGs; `templates/` HTML; `assets/` logos/key art/screenshots |
| `Thumbnails/INDEX.md` | every thumbnail made / uploaded / A/B tested |
| `data/` | channel map, pipeline projects, playlist batches, backups of anything edited |
| media folder (`channel.json` paths.media) | 1080p/4K downloads and renders, outside git |

## Scripts
All scripts are in `../yt-toolkit/` (run them from this folder; they find `channel.json` themselves):
`pipeline/` (fetch, sheets, captions, edit, QA), `thumbnails/`, `channel/` (map, catalog), `studio/` (optional,
unofficial Studio automation), and the official-API `yt_*.py` scripts. `../yt-toolkit/SCRIPTS.md` says what each one
does, its options and its traps: read it before picking a script. Use them; don't write one-off copies.
If one is wrong for this channel, fix it in a way that would work for any channel and tell the human: it
can go back to the toolkit as a pull request.

## Non-negotiable
- The human approves story, cut list, render, packaging and schedule. Nothing gets published, deleted or made
  public without an explicit yes for that action. Dry runs first.
- Privacy sweep every cut (`docs/PRIVACY.md`). Log profanity and sensitive jokes per the edit style.
- Identify people by `Thumbnails/People/` references, never by screen side.
- Never commit media, secrets or voice profiles. Commit docs and small images after each step.
- When the human decides something, write it into `RULES.md` with the date.
