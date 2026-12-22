# The livestream → edit workflow

**Analyse small, fetch 4K only for the final cut.** A stream is understood from frame sheets + captions; full
quality is downloaded only for the minutes that make the edit.

All commands run **from inside your channel repo**; scripts live in `../yt-toolkit/` (`$T` below).
Every step has a column in `TRACKER.md` (`python $T/pipeline/pipeline_status.py --write`).
What every script does, with all its options and traps: the toolkit's [SCRIPTS.md](https://github.com/RAM-MAHESHWARI24/yt-toolkit/blob/main/SCRIPTS.md).

**Read the [game guide](games/README.md) for your game** (where the HUD is, what to cut, what the Shorts crop
loses), [CAPTIONS_AND_SPEAKERS.md](CAPTIONS_AND_SPEAKERS.md) for word-timed captions and speaker colours,
[MOMENT_FINDING.md](MOMENT_FINDING.md) for multi-signal highlight ranking, and record the next stream with
[STREAM_SETUP.md](STREAM_SETUP.md) in mind.

**Before you start: check `TRACKER.md` "Already edited + published" and `NEXT_ACTIONS.md`.** Re-planning a
stream that is already out is the most common wasted afternoon. Leftover pieces of a published stream become
their own project.

---

## 1. Analysis kit (minutes, a few hundred MB)

```bash
python $T/pipeline/fetch_analysis.py VID          # vod/VID/: proxy_360p.mp4, audio.webm, yt_auto_<lang>.srt
python $T/pipeline/vod_audio_peaks.py VID         # loudest seconds (screams, goals, KOs) + dead air -> read the output
python $T/pipeline/vod_proxy_sheets.py VID        # 4-min contact sheets from the proxy (quick visual trace)
python $T/pipeline/vod_overview.py VID            # 24-frame overview.jpg: which game/screen is on when
python $T/pipeline/find_blacks.py VID             # vod/VID/blacks_center.txt: falls / deaths / respawns (centre of frame only)
```

`find_blacks.py` is for games where a fail ends in a black screen (climbing games, platformers, horror deaths). The
digest in step 3 then shows `[N falls]` per minute, and cold-open counters are built from it. Check a sample
against frames first: network drops are blacks too.

- **Captions + word times:** YouTube's auto-captions beat local Whisper on loud game audio + shouting. Always
  fetch YouTube's `json3` word-timed track too (`yt-dlp --skip-download --write-auto-subs --sub-format json3`,
  spaced ~20 s between videos): `.srt` has overlapping *display* spans, whereas `json3` gives each line's real
  speech span (first word .. last word), which cuts speaker-ID errors in half and stops subtitle overlap
  ([CAPTIONS_AND_SPEAKERS.md](CAPTIONS_AND_SPEAKERS.md)).
- **Video-language trap (observed Dec 2026):** a video with no language set may get no auto-captions, **but** on
  mixed-language (code-switched) streams, setting Studio's video language to the non-English language can *stop*
  YouTube from generating an auto track while leaving it on English lets YouTube auto-detect the spoken track
  (`a.<lang>`). Test on 1–2 videos and check `yt-dlp --list-subs` before changing video language in bulk.
- HTTP 429 / "confirm you're not a bot": stop, retry in 20–60 min. Don't work around it with cookies.

## 2. Hi-res frame sheets, then delete the big file

```bash
python $T/pipeline/fetch_source.py VID --height 1080          # media/VID/src_1080p.mkv (~¼ of 4K)
python $T/pipeline/make_sheets.py VID --src <media>/VID/src_1080p.mkv          # vod/VID/sheets_hr/: 1 frame / 5 s, 12 per sheet
python $T/pipeline/make_sheets.py VID --src ... --every 30 --out sheets_overview  # coarse map, 30 s/tile (commit this)
```

For a stream of several hours, `make_storyboard.py VID` packs the `sheets_overview` tiles into a few small images
(about one hour per image), to split it into chapters before reading closely.

Spot checks without downloading anything (a score, a face for a thumbnail, "what's on at 1:02:10?"):

```bash
python $T/pipeline/grab_frames.py VID 90 754 1:02:10          # vod/VID/frames/ + a labelled sheet; --height 1080 for small text
python $T/pipeline/grab_frames.py VID --every 120 --from 0:30 --to 30:00
```

Check `vod/VID/sheets_hr/index.md` says `Source: src_1080p…` (**not** the proxy), then **delete the 1080p file**.
Keep the proxy and the full audio until the edit is published: the step 4 preview and step 5 need both.
Commit: `sheets_hr/index.md`, `sheets_overview/`, notes. The `sheets_hr/*.jpg` stay local (gitignored).

## 3. Transcript

```bash
python $T/pipeline/srt_digest.py VID > vod/VID/digest.md     # one line per minute + falls/laughs/profanity flags
```

For dialogue-heavy edits, generate draft cues from `json3` word spans (never `.srt` display times) or fix lines by
hand into `projects/<Name>/<name>_lines.txt` (`<stream time> <CODE>: <text>`, `[?]` for unclear words, speaker codes
from `channel.json`), then `srt_tools.py from-lines … --review REVIEW.md` for the human to check. GPU Whisper
(`whisper_transcribe.py`, `large-v3` with Demucs-vocal Silero VAD + prompt-echo cleanup) is strictly a fallback when
YouTube has no auto track yet. For single-track co-op streams, voice bundles + logistic regression on `json3` speech
spans reach ~96.5% speaker accuracy (opt-in only; see [CAPTIONS_AND_SPEAKERS.md](CAPTIONS_AND_SPEAKERS.md) and
[PRIVACY.md](PRIVACY.md)).

To find candidates across multi-hour streams, fuse vocal energy, gunfire/impacts, caption keywords, HUD motion, and
AudioSet laughter peaks per game profile ([MOMENT_FINDING.md](MOMENT_FINDING.md)). For shooters (PUBG, BGMI) where
hours of looting look identical on sheets, you can also rank gunfire bursts directly and confirm each hit on frame
strips (muzzle flash, ammo dropping, kill feed):

```bash
python $T/pipeline/find_action.py VID --ranges 630-3830 --proxy vod/VID/proxy_360p.mp4 --sheet vod/VID/action
python $T/pipeline/find_action.py VID --at 840,1090 --proxy vod/VID/proxy_360p.mp4 --sheet vod/VID/kills   # strips at caption leads ("headshot")
```

## 4. STORY.md, then CUT_LIST.md → human approves

1. **`projects/<Name>/STORY.md`** from `templates/STORY_TEMPLATE.md`: the beat-by-beat story from frames **and**
   subtitles together. Game state per beat (score/clock, round, HP, deaths, boss bar) is read from the frames,
   never guessed from audio. Setup → event → payoff. "Never use" ranges (privacy, boredom) at the top.
2. **`CUT_LIST.md` + `SHORTS.md` (+ per-window `TRANSCRIPT.md`)**: rows of stream times, why each row stays,
   transitions, HUD/trackers, and an unresolved cold open. Picked from `STORY.md`, never straight from the subtitle
   file. Run a word-timed window transcript across the draft rows ([CAPTIONS_AND_SPEAKERS.md §4](CAPTIONS_AND_SPEAKERS.md))
   to verify who said every quoted line, snap `in`/`out` timestamps to word boundaries (`0.1 s`), catch mid-stream
   self-replays or off-game family talk near break edges, and check coverage of the stream's top laughter peaks
   ([MOMENT_FINDING.md §3](MOMENT_FINDING.md)). Put Shorts in `CUT_LIST.md` or a companion `SHORTS.md` table; every
   Short must pass the [Shorts gate](SHORTS_RULES.md).
3. **`REVIEW_LINKS.md`**: the story in 3–4 paragraphs + a `youtu.be/VID?t=…` link per row, so the human
   can check every row in seconds.
4. **`edit.json` + a playable rough cut.** Write the cut list into `projects/<Name>/edit.json` (stream times,
   cards, cues, HUD; see step 6) and make the preview page:

   ```bash
   python $T/pipeline/review_page.py projects/<Name>/edit.json    # -> projects/<Name>/review.html
   ```

   The human opens `review.html` in Chrome/Edge and presses **▶ Play all**: the whole edit in its real order and
   length, played from the 4K sections when already fetched or the 360p proxies as fallback, with the full-stream
   audio in sync. Title cards are drawn exactly as the render draws them (over moving blurred footage when they have
   a `bg_clip`), shrinking progress trackers and speaker-coloured captions appear live at their times (with `?` on
   unconfirmed speaker guesses), HUD states show as a text bar, `"speed"` pieces play fast and silent, rows without
   captions are flagged **NO SUBS**, and every row (and every Short) has its own **▶ this clip** button. Nothing has to be downloaded or rendered first, so a note like "trim 5 s here" or "swap
   rows 4 and 5" is an `edit.json` change and a re-run that takes seconds. Without the page, the same note costs a
   4K download and a full render.
   Link the page at the top of `CUT_LIST.md`, and watch every clip's **full length** (not just its first frame).
5. **Cold open drafts** (when the edit has one): for runs with a count (falls, deaths, attempts), write
   `projects/<Name>/cold_open.json` (see `templates/cold_open.example.json`) and make drafts from the proxies:

   ```bash
   python $T/pipeline/cold_open.py projects/<Name>/cold_open.json falls      # count falls per part: must match your hand count
   python $T/pipeline/cold_open.py projects/<Name>/cold_open.json all        # draft_flipbook / draft_counter / draft_combined .mp4
   ```

   The human picks a style from the 720p drafts (`qa_<name>.jpg` shows every 6th frame). `SOURCES_<name>.md`
   lists the stream windows the draft used: add them to the step 5 `--sections` list. Music in drafts is
   synthesized; the final uses a royalty-free track.

**Stop here until the human approves.** Their notes go into the cut list and `edit.json` as v2, v3; re-make
`review.html` after each change. Only the approved version moves on to step 5.

## 5. Fetch only the approved minutes in 4K

```bash
python $T/pipeline/fetch_source.py VID --sections 4:00-6:28,1:02:10-1:03:00
```

Writes video-only pieces + `sections.json`. Each piece's start is measured by matching a 3 s frame sequence
against the proxy (to 1/60 s); use only `"synced": true` pieces. **Sound = the full-stream audio at the same
stream times** (section downloads put audio and video out of sync, so audio is never taken from the pieces).

## 6. Render

One config per edit (`projects/<Name>/edit.json`, see `templates/edit.example.json`, the same file the
`review.html` preview in step 4 was made from) drives one script:

```bash
python $T/pipeline/vod_edit.py frame projects/X/edit.json 1234   # full-res frame: measure cam box [w,h,x,y]
python $T/pipeline/vod_edit.py cuts    projects/X/edit.json       # first/last frame of every segment: check each in/out on the 4K
python $T/pipeline/vod_edit.py hud     projects/X/edit.json       # scoreboard PNGs
python $T/pipeline/vod_edit.py banners projects/X/edit.json       # Short hook banners
python $T/pipeline/vod_edit.py map     projects/X/edit.json       # length, chapters, plain edit-time SRT (speaker codes stripped)
python $T/pipeline/vod_edit.py main    projects/X/edit.json --only card_r1,r1_open  # quick test render of risky cards/trackers first
python $T/pipeline/vod_edit.py main    projects/X/edit.json       # the full long video, -14 LUFS
python $T/pipeline/vod_edit.py shorts  projects/X/edit.json       # 1440x2560 Shorts
python $T/pipeline/vod_edit.py qa      projects/X/edit.json       # frame sheets + loudness: LOOK at every one
```

Encoder from `channel.json` → `render.encoder` (qsv / nvenc / amf / videotoolbox / x264).

What a segment can do besides play footage (all keys in [SCRIPTS.md](https://github.com/RAM-MAHESHWARI24/yt-toolkit/blob/main/SCRIPTS.md#vod_editpy-the-config-driven-render)):

| Key | Use it for |
|---|---|
| `"card": {"eyebrow", "title", "sub", "lines", "bg" / "bg_clip", "logo", "font"}` | Act / mode / level title cards. `bg_clip` keeps footage moving blurred behind the card (never reuse the same `bg_clip` under two cards) |
| `"tag": {"items": [["GAS CANS", 2, 4]], "at", "dur"}` | Objective / mission / boss progress tracker: pops in big on a count change, then smoothly shrinks (0.6 s) to a persistent mini tracker for the rest of the round |
| `"speed": 8` | A fast-forward skip (silent) over looting or walking |
| `"freeze_at": T` | Hold a frame while the last line plays (hides a menu or cinematic) |
| `"fade_in"` / `"fade_out"` | Fade to/from black at zone changes |
| `"chapter": "..."` | A YouTube chapter starts here (`map` writes the list) |
| `"outro": true` / `"cam_only": true` | Zoomed cam: the goodbye, or over desktop/black screens |
| `"src": "p2"` | Multi-stream edits: pick the source; with 4K `sections`, `a`/`b` stay in stream time |
Transitions, subtitles and pacing: [EDIT_STYLE.md](EDIT_STYLE.md). Human reviews the render.

## 7. Publish

Thumbnails: [THUMBNAILS.md](THUMBNAILS.md). Titles/descriptions: [SEO.md](SEO.md). Metadata: `projects/X/yt_metadata_<name>.json`
(`templates/yt_metadata.example.json`). Then, in Studio by hand or with [Studio automation](STUDIO_AUTOMATION.md):
upload + schedule → set the video language → upload the SRT → 3-way title+thumbnail A/B test → playlists →
after the main is public, set each Short's Related video to it. Checklist: [PLAYBOOK.md §7](PLAYBOOK.md).

Mark the project `"done": true` in `data/pipeline_projects.json` **the moment it's scheduled**.

---

## Other tools

- **Raw cuts without re-encoding** (privacy cuts of a full stream): `cut_keep.py RAW OUT --keep 65-965,980-end`
  → `OUT.map.json`; move subtitles with `srt_tools.py remap IN.srt OUT.srt --map OUT.map.json`, then `clean`.
- **Transition samples** to choose a style: `transition_samples.py RENDER --a 60 --b 238`.
- **Shorts HUD**: `shorts_hud.py` relocates the real HUD into a vertical Short, or rebuilds it.
- **Cold opens** are worth special effort (first 10–35 s decide retention; see [MOMENT_FINDING.md §4](MOMENT_FINDING.md)).
  Deliver the literal promise of the title/thumbnail on frame 1 with an unresolved tension beat, or use a counter
  montage ("ATTEMPT 1 → 83" over fast fails) / flip-book of the run.
- **Two-machine GPU worker split (keep media out of git!):** if you edit on a thin laptop and offload heavy GPU jobs
  (ECAPA voice embeddings, AudioSet laughter events, Whisper fallback, or NVENC renders) to a second PC, coordinate
  work through a small JSON task queue in git (`queue.json` + `LOG.md`, committing after each finished task). **Never
  use git as a file-transfer bus (`git add -f` on `.opus` audio or frame dumps)**: a dozen stream audio files will
  bloat `.git` past 1 GB and hit GitHub's 50/100 MB file limits. Fetch the audio directly on the GPU machine or sync
  the external media folder with Syncthing / `rsync` / SMB, and commit only small text/JSON outputs.

## Gotchas (learned the hard way)

- **Never delete a 4K/1080p source before checking `sheets_hr/index.md` names it as the source**: sheets made from
  the proxy by mistake are useless once the big file is gone.
- **Never run an `fps` filter over a 4K AV1 file**: it decodes every frame (10+ min). Seek with `-ss` for single frames;
  use the proxy for strips.
- **Never cut into the desktop**: check the frame at each segment's end; the stream's desktop appears right after a game ends.
- **Chapters must be ≥ 10 s** each, the first at 0:00, at least 3.
- **HUD vs the in-game score:** if an event time is only known to ±3 s, use a static label, not a live score;
  a HUD that changes late looks wrong.
- Paths with `'` or `:` break ffmpeg filter strings: `vod_edit.py` runs ffmpeg from the subtitle folder with bare file names. Keep it that way.
- Never name an ASS style `Default` (libass has its own, tiny).
- Before a long job, check the same job isn't already running (two sheet jobs on one 4K file ran for 2 hours).
- argparse: don't put `--` before a video ID unless the ID starts with `-`; then put all options before the `--`.
