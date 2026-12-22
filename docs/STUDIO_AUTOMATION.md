# YouTube Studio automation (optional, experimental)

Two ways for an agent to change your channel:

| | Official Data API (`yt-toolkit/yt_*.py`) | Studio automation (`yt-toolkit/studio/studio_ops.py`) |
|---|---|---|
| Who | channel **owner** (OAuth sign-in) | owner **or manager**, through your signed-in Chrome |
| Can do | visibility, titles/descriptions/tags, playlists, inventory | all of that **plus** upload + schedule, video language, SRT upload, caption download, **3-way A/B tests**, Shorts Related video, analytics snapshots, finishing drafts |
| Stability | stable, documented | **unofficial**: breaks when Studio's page changes; patched as we go |
| Terms | fine | automated use of the site **may be against YouTube's Terms of Service**; your account, your call |
| Quota | 10,000 units/day (an edit = 50) | none; it runs at human pace |

**Use the official API when you can.** Use Studio automation only on channels you own or manage, dry run first,
one task at a time, never overnight bulk runs.

## How it works
`studio_ops.py` connects to your **already signed-in Chrome** over Chrome remote debugging (local only), and either
calls the same internal endpoints the Studio page calls, or clicks Studio's own dialogs when a page-made token is
needed. It never fakes bot checks and refuses to act if the tab is not acting as the `channel_id` in `channel.json`.

Setup: enable `chrome://inspect/#remote-debugging`, then `python ../yt-toolkit/studio/studio_ops.py serve` and click
**Allow** once; other commands reuse that connection. Turn remote debugging off when done: it gives local
programs your logged-in session.

## Commands (all dry runs until `--execute`)
| Task | Command |
|---|---|
| Upload + schedule (from a metadata JSON) | `upload projects/X/yt_metadata_x.json [--only K]` |
| Reschedule a queued upload (channel time zone) | `reschedule <vid> "<YYYY-MM-DD HH:MM>"` |
| Playlists (batch JSON of ops) | `run data/playlist_ops/<batch>.json` (`meta_to_batch.py` builds one from metadata) |
| Video language (before subtitles!) | `set-language <vid> <lang>` |
| Upload subtitles | `upload-srt <vid> <file.srt>` |
| Download auto-captions (owner route, no rate limit) | `download-captions <vid> [--lang <row name>]` |
| 3-way title + thumbnail A/B test | `ab-test projects/X/yt_metadata_x.json` |
| Shorts Related video + description funnel links | `set-related <short> <main>` / `link-shorts` (`data/shorts_links.csv`, after main is public) |
| Description / tags / handle bulk-replace | `set-meta <vid> --desc-file F --add-tags T..` / `replace-desc --old @old --new @new` |
| Channel branding / profile description | `channel-profile` (owner account only; see [BRANDING.md](BRANDING.md)) |
| Visibility | `set-visibility <vid> PRIVATE/UNLISTED/PUBLIC` |
| Bulk titles / tags | `retitle` (`data/title_drafts.csv`), `retag` (`data/tag_plan.csv`) |
| Per-video / 28-day channel analytics | `info <vid>..` / `analytics <vid>..` / `channel-analytics` |

## Lessons that cost us something
- **Wrong video overwritten (fixed):** a page navigation was silently cancelled by Studio's "leave page?" prompt, and
  the next title was typed into the previous video. Now: a fresh tab per video, and nothing is typed until the URL
  **and** the title box match that video (read through the API); backups of every original in `data/`.
- **Drafts default to UNLISTED** in the publish dialog. Always pick Private explicitly.
- **A/B test silently not saved** when the page also had another unsaved change. Run tests in a clean tab and re-open to verify.
- **Set the video language carefully — never bulk-switch raw streams untested.** On finished edits with an uploaded
  SRT, setting the language stops unwanted auto-dubs and unlocks subtitle upload. On raw mixed-language streams that
  still need YouTube auto-captions, switching Studio's language from English to the non-English language was observed
  (Dec 2026) to prevent auto-caption generation, and Studio hides the primary language from the Translations table so
  `download-captions` cannot distinguish "no track" from "primary-language track" without checking player
  `captionTracks` ([CAPTIONS_AND_SPEAKERS.md §1](CAPTIONS_AND_SPEAKERS.md)).
- **Account switches in Chrome only show after a reload:** when attaching to an existing `youtube.com` tab, check all
  open tabs and reload once before trusting the active channel banner.
- **Analytics screenshots need a tall viewport + card wait:** wait for the Engagement cards to finish rendering in a
  tall viewport, otherwise the Audience Retention curve is cut off below the fold.
- **Log every visibility / metadata mutation:** record before-and-after values in `data/` so a video never silently
  flips from Unlisted to Private without an audit trail.
- A running A/B test hides the title box: check for it before any title edit.
- Selectors change; when a command breaks, find the new selector once and fix the command. Don't hand-click every time.
