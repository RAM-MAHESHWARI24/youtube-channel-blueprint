# @SecondLastGame (formerly `@dayindelhi`): story & co-op gaming with friends

- **Channel:** [youtube.com/@SecondLastGame](https://www.youtube.com/@SecondLastGame) *(rebranded Dec 2026 from `@dayindelhi`)* ·
  **Niche:** single-player story playthroughs + same-room and online co-op (FIFA 23, Tekken 7, Chained Together, PUBG,
  Little Nightmares III, SWAT Commander, The Last of Us Part II) · **Language:** Hindi / Hinglish
- **Setup:** Windows 11 thin laptop (Intel iGPU → `qsv`; 24 GB RAM) for editing, Studio work and reviews + a second
  Windows laptop (RTX 3070) running GPU batch queues (ECAPA speaker embeddings, AudioSet laughter events, Whisper
  fallback), Claude Code, Studio automation (manager access, so no OAuth API)
- **Uses:** everything: this blueprint was written down from this channel's private repo (Dec 2026).

## What we make and how the workflow fits
~40 long live streams (20 min to 6.5 h) sat unedited. The agent can't watch hours of video, but with hi-res frame
sheets (1 frame / 5 s), YouTube's word-timed `json3` Hindi auto-captions, per-line speaker ID, and AudioSet laughter
peaks it writes a beat-by-beat `STORY.md` and a per-window `TRANSCRIPT.md` accurate enough to cut to tenths of a
second. The owner checks the cut list and watches a playable `review.html` rough cut (360p proxies or 4K sections +
stream audio in sync, live cards, shrinking progress trackers, speaker-coloured subs with `?` flags on guesses)
before any final render runs. A 6.5 h three-part co-op run becomes a ~30 min edit plus 4–7 gate-checked Shorts.

Per-game lessons from these edits are in [docs/games/](../docs/games/README.md); caption/speaker, highlight-finding,
and rebranding details are in [docs/CAPTIONS_AND_SPEAKERS.md](../docs/CAPTIONS_AND_SPEAKERS.md),
[docs/MOMENT_FINDING.md](../docs/MOMENT_FINDING.md), and [docs/BRANDING.md](../docs/BRANDING.md).

## Rules we added
- Friends' names always stay: in the title, or at least the first line of the description + tags.
- 🔴 prefix only on live streams, never on edited uploads.
- **One theme per video + literal frame-1 cold open:** frame 1 delivers what the title/thumbnail promised (unresolved
  tension beat with voices, never spoiling the ending punchline); warm-up matches become their own separate video.
- **Action-first trims in shooters, single-spine flow in story games:** watch every clip's full length on `review.html`
  to cut mid-clip healing/menus; pick one comedy/narrative spine to hold ~30 min on multi-episode horror/climb runs.
- **Shrinking stakes trackers + moving game cards:** objective/mission/boss trackers pop big on change and shrink to a
  persistent mini tracker; cards use official logo + font over distinct moving blurred gameplay (`bg_clip`).
- **Word-timed speaker-coloured Hinglish subs:** timed from YouTube `json3` speech spans (never overlapping `.srt`
  display times), speaker colour + first-line name tag per person (`R` for random squad-mates), plain SRT uploaded.
- **Leave mixed-language raw streams set to English in Studio** so YouTube auto-generates the Hindi (`a.hi`) ASR track.
- A/B set = 1 polished standard + 2 bold creative thumbnails; faces from that stream's frames, picked by the owner.
- Profanity kept raw but logged with timestamps; sensitive jokes never in titles/thumbnails/Shorts/cold opens.
- **Long videos at 22:00, Shorts at 13:00 (strictly one Short per slot):** verify live Studio schedule times (`info`),
  include direct `Full video` / `Full stream` links in Short descriptions at upload, and track parent publish dates in
  `data/shorts_links.csv` so `set-related` runs the day the main video goes public.
- **Head-to-head rivalry ledger (`data/results.csv`) & private persona notes (`docs/PEOPLE.md`):** log every 1v1 set
  and progression arc across nights (e.g. Tekken win rate climbing 25% → 40% → 67% → 100%, 12-0 streak; Rage Art as the
  deciding stakes beat) and summarize on-camera roles strictly inside the private repo.
- **Rebranded off the city-vlog name (`@dayindelhi` → `@SecondLastGame`):** checked 25+ candidates against handle,
  game-title, medical-prefix, and 3-letter acronym (`SLG`) collisions; paired a shine-free matte circular avatar
  (in burned-subtitle colors `#8CFF8C` + `#FFE14D`) with a pure-white `STORY • CO-OP • LATE NIGHT` banner and a
  translucent frosted-white corner watermark so dark story cutscenes (*TLOU2*) never clash, then bulk-swapped `@dayindelhi`
  across 31 descriptions (`replace-desc`).

## What the agent got wrong, and the fix
| What happened | Fix / rule |
|---|---|
| Re-planned and queued a 4K download for a stream whose edit was already scheduled | "Already edited + published" table in the tracker; check it before planning anything |
| Shorts picked from funny lines / loud peaks: two people talking over random gameplay, swiped away | The Shorts gate: on-screen event, stakes in 2 s, payoff in frame, HUD kept |
| First highlight edit felt "short and choppy"; later shooter edit left 15 s of healing/menus inside good talk | Flow over brevity in story games, action-first trims in shooters; watch every clip's **full length** on `review.html` |
| Cold open spoiled the ending punchline (SWAT grenade white-out), or video started with 5 min of a classic warm-up match before the promised boss mode | Unresolved cold open (cut on the question/panic); frame 1 = literal click promise; split warm-up matches into Video B |
| Speaker ID plateaued at ~88.5% and ~1,900 lines looked like "two speakers" — we tested ResNet/WavLM/Demucs/EM for hours with zero gain | The bug wasn't the voice model: `.srt` *display* times overlap the next line by seconds. Switching to `json3` word spans jumped accuracy to **96.5%** and dropped false turns to ~30 |
| Bulk-ran `set-language hi --execute` on **755 public videos** before testing auto-captions; every Hindi-set stream lost/lacked YouTube's `a.hi` auto track | Never bulk-mutate Studio language on raw mixed-language streams; test 1–2 videos and check player `captionTracks` (`yt-dlp --list-subs`) first |
| Added a "funny gameplay row" that turned out to be the hosts playing back their own live YouTube stream on screen 16 minutes later | Added constant-offset duplicate-caption replay detection to the window transcript check; widen Never-use over stream checks |
| End-of-episode Never-use cutoff chopped off a running gag's punchline 15 s before a disconnect; another row bled into off-game family talk before a break | Generate a word-timed `TRANSCRIPT.md` (with ±3 s outside context) for every cut window before fetching 4K |
| Deleted a 4K source whose sheets had actually been made from the 360p proxy | Check `sheets_hr/index.md` names the real source before deleting |
| Typed one video's new title into another video in Studio (cancelled navigation) | Fresh tab per video + URL and title guard before typing + backups of originals |
| Identified friends by which side of the screen their cam was on; swapped speakers in a cold open | Identify faces by `Thumbnails/People/` crops and voices by verified `speaker_review.json` + context |
| CPU/no-VAD Whisper hallucinated loops on quiet gameplay (`"karte hain"` ×50) and echoed its context prompt | YouTube auto-captions first; GPU Whisper `large-v3` only as stop-gap with Demucs-vocal Silero VAD + prompt-echo cleaner |
| Two identical 4K sheet jobs ran in parallel for 2 hours | Check running ffmpeg processes before starting a long job |
| Hand-clicked around Studio for every task; analytics screenshot clipped off the retention graph | One script command per Studio task; wait for Engagement cards in a tall viewport |
| Rendered full 4K edits before review, costing hours per revision | Preview on `review.html` first, use `vod_edit.py main --only <seg>` for risky cards/tags, render full 4K once |
| ~600 public Shorts clipped from third-party stand-up shows trained YouTube on comedy viewers (94% new viewers, 88% of returning viewers Shorts-only, gaming long-form CTR 0.7–2.2% / ~25 s AVD) + YPP reused-content block | Keep one original niche per channel; move third-party clipped Shorts to Private in reversible batches (owner decision) |
| Two Shorts scheduled into the same `13:00` slot (one stalled at 105 views vs 600–1,200); another Short opened on a wide static shot + setup talk (30.5% stayed) | One Short per slot verified live in Studio (`reschedule` clashes); re-cut flopped framing from 4K starting mid-fight with bigger fighters + stakes banner |
| Two live streams went out titled "Tekken 7" with previous night's FIFA tags and no description | Fix live title, chapters, `🎮 Players:` line, promised links, and tags immediately after every stream |

## Numbers (measured Dec 2026)
- **Early long-form retention & CTR (tiny Browse samples):** Tekken edit (8:15) got 1.4% CTR (951 impressions) and
  dropped from 100% → ~10–15% by **0:40** (flat ~5% after, small rewatch bumps near final rounds); FIFA edit (9:35)
  showed 1.6% CTR (381 impressions, 0:29 avg view) → drove the frame-1 promise and unresolved cold-open rules.
- **Shorts:** opening on the action/joke in second 1 held **56–63%** stayed-to-watch vs **27–41%** when opening on a
  setup line; 34% of one Tekken Short's views came from YouTube Search for the game title.
- **Single-track Speaker ID (797 hand-marked lines across 7 unseen streams, leave-one-stream-out):**
  - `.srt` display spans + ECAPA logreg: **85.8%** (3 streams) → **88.5%** after adding 3,500+ voice-bundle labels
    (ResNet was identical at 88.4%).
  - **`json3` word speech spans (+0.25 s delay) + bundle labels:** **96.5%** overall (93.4–97.5% per stream); at
    `p ≥ 0.65` it covers **90% of lines at 98.2% precision** (`p ≥ 0.70`: 82% of lines at 98.8%), cutting human
    to-do lines across 14 streams from 4,787 down to 2,341.
- **YouTube auto-captions vs GPU Whisper `large-v3` (37-min horror co-op stream):** YouTube covered **1,808 s** of
  speech vs Whisper's **1,185 s** with fewer word errors; phonetic match on loud zombie-mode clips was 95% (upper
  bound — random 2-min ear benchmark still to run).
- **Multi-signal moment finder (`moments.py`, recall vs random-window chance):** **71%** (vs 27% chance) and **78%**
  (vs 54% chance) on PUBG Zombie streams after down-weighting constant gunfire; **36%** (vs 26% chance) on SWAT
  Commander where the comedy is deadpan dialogue; AST laughter audit caught **13 of 30** top laughs missing from an
  early 3-part Chained Together cut list.

## Audit: what is currently wrong in `DayInDelhi-YT` (as of 2026-12-22)

Recorded here from a read-only audit of the private repo so nothing is forgotten and other channels avoid the same traps:

1. **1.19 GB git repository bloat from `git add -f` (violates Rule 6 & approaches GitHub hard limits):**
   - `HEAD` tracks **1,185 MB across 3,369 files**: **914 MB in `Thumbnails/`** (raw 4K screenshots up to 7.15 MB each,
     174 MB in `Thumbnails/rendered_png/`, 1,360 files / 67 MB in `Thumbnails/People/` including `candidates/`,
     duplicated multi-MB `*__bg.png` cutouts, and `Thumbnails/ChainedTogether/src/` force-added past `.gitignore`)
     plus **261 MB in `vod/`** (15 `audio_whisper.opus` files totaling **215.6 MB** — one stream's `.opus` is **56.3 MB**,
     already past GitHub's 50 MB warning and a longer stream will hit GitHub's 100 MB push rejection — alongside
     force-added `sheets_hr_proxy*/` JPGs).
   - Root cause: `docs/LEGION.md` explicitly instructed agents to `git add -f` Opus audio into git to pass jobs between
     the two laptops, and thumbnail/sheet commits bypassed `.gitignore`. Fix: move intermediate PNGs/JPGs/Opus files
     to the external media folder (or sync between machines via Syncthing/SMB/local `yt-dlp`), stop using `git add -f`,
     and rewrite history (`git filter-repo`) before the repo becomes unpushable.
2. **Confirmed privacy leaks on live/public VODs sitting untrimmed for 5+ days (+ unconfirmed stream-key rotation):**
   - Five already-published streams flagged on 2026-12-17 for showing **WhatsApp chats and phone numbers** remain
     unchecked `[ ]` in `NEXT_ACTIONS.md` §A2 on 2026-12-22, and another stream exposed the **YouTube Studio stream-key
     panel** near the end (excluded from its highlight cut list, omitted from §A2's Studio Editor trim list for the
     raw VOD, with no log confirming the stream key was rotated). Privacy trims on live VODs must happen the day
     they're found (or unlist the VOD until trimmed).
3. **Parser bugs in `scripts/window_transcript.py` corrupting `TRANSCRIPT.md` edge checks:**
   - `parse_cutlist()` matches timestamps with `r"\d+:\d\d(?::\d\d)?"`, **stripping fractional tenths** (`.5`, `.6`,
     `.8`) — note that `yt-toolkit/pipeline/window_transcript.py` (`76fd607`) inherited this same regex. After v3/v4
     cut lists were snapped to tenths (`7:14.5`, `2:32.7`), re-running `window_transcript.py` truncated them back to
     integer seconds (`7:14`, `2:32`) and kept printing false-positive *"cuts inside a spoken line"* edge warnings
     across all four `TRANSCRIPT.md` files.
   - Dropped rows are skipped only when column 0 has `~~id~~` (`~~3b~~`), so rows marked `**DROPPED in v2**` in the
     content column (Little Nightmares rows `2, 7, 11, 14` and skip row `6x`) are still transcribed and flagged.
   - Splitting on `+` misparses parenthetical fast-forward notes like `2:17.6 → 3:17.6 (+ 10 s of 3:17.6–4:50)` as a
     full speech window, and `a → b → **target_len**` only avoids breaking by accidentally discarding the 3rd match
     (while also ignoring inner `(17:00 → 18:30 uncut)` annotations).
4. **Contradictory / stale instructions left across `DayInDelhi-YT/docs/`:**
   - `docs/CAPTIONS.md` line 3 still declares *"Rule: no local Whisper"* and step 2 of its pipeline table still tells
     agents to run `set-language <vid> hi --execute`, directly contradicted by the warning banner 15 lines below
     (*"Don't run `set-language … hi`"* and *"Whisper on the Legion is the stop-gap"*).
   - `docs/OBS_RECORDING.md` still recommends `(set-language hi where missing)` and states single-track voice models
     cap at 86% (*"better voice models don't fix it"*), outdated after `json3` speech spans reached 96.5%.
   - `vod/ChainedTogether_Run2/CUT_LIST.md` Open Item 1 still says `set-language hi done; download-captions in a few
     hours` even though that stream was reverted to English two days earlier.
5. **Unexplained visibility mutation & incomplete bulk-operation audit log:**
   - One PUBG stream (`_Q1s…`) recorded as set to **Unlisted** on Dec 17 was discovered to be **Private** on Dec 22
     with no log of what changed it, and `data/set_language_hi_todo.txt` did not match the actual pre-change languages
     of the 755 videos touched by `set_language_all.sh`. Every write command needs an append-only before/after audit log.
6. **89+ scripts in `DayInDelhi-YT/scripts/` diverging from `yt-toolkit` + missing root `AGENTS.md` / `RULES.md` / `TRACKER.md`:**
   - Because `DayInDelhi-YT` predates `channel-template/`, it lacks root `AGENTS.md`, `RULES.md`, and `TRACKER.md`
     (scattering rules across 15+ docs) and keeps ~90 scripts locally — mixing one-off legacy renderers
     (`vod_render_fifa23_*.py`) with general tools built Dec 19–22 (`window_transcript.py`, `reschedule`, and
     `channel-analytics` were ported in `yt-toolkit` `76fd607`, while `moments.py`, `yt_words.py`, `speaker_model.py`,
     `speaker_review.py`, `speaker_bundles.py`, `speaker_rules.py`, `tekken_matches.py`, `results_table.py`,
     `legion_run.py`, and `replace-desc` / `link-shorts` / `channel-profile` still await porting).

## Tips for co-op / friends channels
- The best material is the banter around an on-screen event (a missed penalty, a friendly-fire scare), not the banter alone.
- Online co-op (Discord cams): measure each person's cam box per stream layout; layouts change.
- Same-room streams: record each mic on its own OBS track while streaming ([docs/STREAM_SETUP.md](../docs/STREAM_SETUP.md)),
  and use the room cam for reaction punch-ins, outros and Shorts.
