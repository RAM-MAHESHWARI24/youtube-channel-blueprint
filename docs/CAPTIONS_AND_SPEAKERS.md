# Captions, word timing and speaker ID

How to turn raw stream audio into accurate, non-overlapping, speaker-coloured burned subtitles (plus a clean
uploaded `.srt`), even when everyone is mixed onto one VOD audio track and speaking two languages in the same
sentence.

If you haven't recorded your next stream yet, read [STREAM_SETUP.md](STREAM_SETUP.md) first: recording one OBS
audio track per microphone makes speaker ID trivial. Everything below is for streams that already only have one
mixed audio track.

---

## 1. Text source: YouTube auto-captions first, GPU Whisper only as a fallback

On loud game audio with shouting and code-switched speech, **YouTube's own auto-captions beat local Whisper**:
in side-by-side tests on mixed-language co-op streams (Dec 2026), YouTube covered ~50% more spoken seconds with
fewer word errors and zero silent-stretch hallucinations.

### The Studio video-language trap (observed Dec 2026)

YouTube Help states that *"Automatic captions will be in the video's default language only"* (official). In
practice, on **mixed-language (code-switched) streams** (such as Hinglish, where players mix Hindi and English):

- Streams whose Studio video language was left on **English** received an auto-detected non-English ASR track
  (e.g. `a.hi`, kind `asr`) automatically.
- Streams whose Studio video language was explicitly switched to the non-English language (`hi`) had **no auto
  track generated at all** — empty Translations table, empty "Edit subtitles" dialog, and no `captionTracks` in
  the watch-page player.
- Also note a Studio UI quirk (observed Dec 2026): when language *X* is set as the video's primary language,
  Studio hides *X* from the Translations table. Always verify whether a track exists via the player's caption list
  (`yt-dlp --list-subs`), not just Studio's Translations rows.

**Rule:** Never bulk-switch video language across your channel before testing 1–2 streams and confirming that
auto-captions still generate.

### What auto-captions get wrong on mixed-language streams

- English words are transliterated into the native script (or English-only sentences skipped). Plain word-error
  rate (WER) is unfair across scripts: evaluate caption quality with a **transliteration-aware phonetic match**,
  and test on a **random 2-minute stretch** checked by ear (hand-picked highlight lines overestimate accuracy
  because loud, clear lines are why they were picked).
- No meaningful punctuation, no speaker labels, and no laughter tags (YouTube emits sound tags like `[Music]`,
  applause, or `[ __ ]` for bleeped profanity — note that `[ __ ]` *is* speech by a player, not silence).
- Weakest spots: two people shouting at once, loud gunfire, weapon/map names, and compressed Discord guests.

### When YouTube has no track yet: GPU Whisper fallback rules

Never run Whisper without VAD on gameplay audio: during silent stretches or constant gunfire, Whisper loops its
context prompt or hallucinates repeated phrases. When you must fall back to `faster-whisper` (`large-v3` on a GPU):

1. **Detect speech on a vocal stem, transcribe the real mix:** split a voices-only track with Demucs (10-minute
   chunks → 16 kHz mono Opus) and run Silero VAD on the **vocal stem** to build `clip_timestamps` (join gaps ≤ 1.5 s,
   max clip 28 s), while feeding the **original audio mix** to Whisper (`condition_on_previous_text=False`,
   `hallucination_silence_threshold=2.0`).
2. **Post-clean the output:** strip segments that read back or paraphrase the Whisper context prompt, and merge
   identical consecutive lines ≤ 8 s apart.
3. Replace the Whisper fallback as soon as YouTube's auto-caption track lands.

---

## 2. Line timing: always use `json3` word spans, never `.srt` display times

**This single change fixes overlapping subtitles, mid-word cuts, and half of all speaker-ID errors.**

An `.srt` or `.vtt` file downloaded from Studio or `yt-dlp` carries **display times**: a line stays on screen for
seconds while the next person is already talking (for example, `11:36.16–11:41.36` overlapping `11:38.08–11:44.92`).
If you listen to a line's `.srt` window to identify the speaker, you hear the next speaker too.

YouTube's `json3` subtitle format carries a start timestamp (`tStartMs + tOffsetMs`) for **every word**:

```bash
yt-dlp --skip-download --write-auto-subs --sub-langs <lang> --sub-format json3 -o "vod/VID/subs" "https://www.youtube.com/watch?v=VID"
```

*(Space multi-video fetches by ~20 s to avoid HTTP 429 rate limits; never bypass a 429.)*

From `json3`, compute each caption line's **speech span**:

```
speech_start = first_word_start
speech_end   = last_word_end   (next word's start capped at ~1.5 s, or +0.6 s on the final word)
```

Use `json3` speech spans everywhere:
- **Speaker ID:** listening only over the speech span (+ ~0.25 s word-onset calibration) jumped leave-one-stream-out
  speaker accuracy on unseen streams from **88.5% to 96.5%**, and cut false "two voices in one line" detections by >95%.
- **Cut-list edges:** check whether an `in` or `out` timestamp lands inside a spoken line and snap cuts to word
  boundaries (to `0.1 s`).
- **Draft `edit.json` cues:** `start = first_word`, `end = min(last_word + 0.4 s, next_first_word - 0.05 s, clip_end)` —
  cues never overlap.
- **Per-window transcript before you cut:** `yt-toolkit/pipeline/window_transcript.py` prints every cut window as
  time / speaker / line with laughter marks, flags bad edges, and finds **replays** (a block of lines repeating an earlier
  block: the stream was showing a YouTube replay of itself; frame-check, then never use it).
- If YouTube heard the stream as **English** (mixed Hindi/English talk, English game commentary) there is no Hindi auto
  track: fetch `--sub-langs en` instead; word times are just as good, the text is rougher.

*(Fallback when `json3` is unavailable: YouTube `.srt` timestamps lag stream audio by ~0.75–1.6 s. Measure the
per-stream delay by aligning Silero VAD speech onsets against caption starts before sampling voice windows.)*

---

## 3. Single-track speaker ID (who said each line)

 Voice embeddings are biometric data: **opt-in only for people who agreed, gitignored (`data/voices/`), never shared**
([PRIVACY.md](PRIVACY.md)).

### What worked (96.5% on unseen streams)

1. **Windowed voice prints:** extract ECAPA-TDNN speaker embeddings over 2 s windows with a 0.5 s hop across the
   stream's 16 kHz audio, cached on disk.
2. **Voice bundles (bootstrap thousands of labels in minutes):** cluster caption lines across streams by average-linkage
   cosine similarity (~0.45) into bundles of 8+ lines. Listening to 2–3 sample clips names an entire bundle at once
   (with an option to split a mixed bundle into 4 sub-clusters or override individual sample lines as hand marks).
   Prioritize clusters resembling the quieter / remote player (compressed Discord audio has fewer confident lines than
   a clean local mic).
3. **Lightweight classifier:** a multinomial logistic regression over window embeddings inside each line's `json3`
   speech span, trained on hand-verified lines plus bundle labels (any named voice with 30+ lines gets its own class;
   evaluate strictly on held-out hand marks by leave-one-stream-out).
4. **Machine pre-pass before human review:**
   - Sound-tag-only lines (`[Music]`, applause, laughter — **not** `[ __ ]` bleeped speech) → `none`.
   - Lines where the model is ≥ 75% confident and hears **no internal speaker turn** → pre-accepted as `auto` (~99%
     accurate on hand marks).
   - **Speaker-turn detector:** scan each line's window probabilities for a single log-likelihood change-point
     (`gain ≥ 2`). Tag hits as `⇄ A→B` so a single key (`T`) splits the line on the nearest `json3` word boundary
     and assigns both speakers.
5. **Human review only where it matters:** review `⇄` turn lines and low-confidence (`< 75%`) lines **inside the
   kept cut-list windows**, not across 3 hours of discarded footage. Unknown squad-mates ("randoms") will otherwise
   pull toward your closest regular speaker — give randoms their own code (e.g. `R`).

### What didn't help (don't waste time re-testing)

- Heavier or second voice-print backbones (ResNet vs ECAPA: 88.4% vs 88.5%; concatenated: within noise; WavLM-SV: worse).
  **Mixed display spans were the ceiling, not the voice embedding.**
- Running Demucs vocal separation *before* speaker embeddings (hurts voice timbre).
- Per-stream unsupervised centring, whitening, or label-shift EM (diverges when one player talks 80% of the stream).

---

## 4. Per-window transcript check before locking a cut list

Before fetching 4K or writing final subtitles, generate a **`TRANSCRIPT.md`** for the rows in `CUT_LIST.md`
(`$T/pipeline/window_transcript.py`) combining `json3` word spans, speaker labels (`A` hand mark, `A·` bundle/auto,
`a? 68%` guess — or `?` straight from `hi`/`en` `json3` on a brand-new stream before any speaker model exists), and
laughter peaks ([MOMENT_FINDING.md](MOMENT_FINDING.md)):

1. **Speaker verification on every quoted beat:** catches swapped attributions in cold opens and punchlines before
   you colour or title them.
2. **Word-boundary edge check:** flags any row whose `in` or `out` slices through a spoken line (e.g. *"OUT 13:08
   cuts '…and go to sleep': end at 13:10.7"*) or drops a laugh peak within 4 s of the cut.
   *(Implementation trap: make sure your cut-list timestamp parser keeps fractional tenths `\d+:\d\d(?::\d\d)?(?:\.\d+)?`
   and skips dropped rows, or re-running the check will truncate `.5` back to `:00` and re-flag fixed cuts.)*
3. **Stream self-replay check:** detect blocks of ≥ 4 caption lines that repeat an earlier block at a constant time
   offset. Streamers sometimes play back their own live broadcast on screen to check audio/video; captions look like
   real gameplay talk until replay detection flags the duplicate offset. Add the replay range to **Never use**.
4. **Privacy boundary check:** read 3 s of context outside every window (`(outside)`). Off-game family or room talk
   often starts 30–60 s *before* an AFK break while the character is still moving on screen.

---

## 5. Rewriting and burning speaker-coloured subtitles

1. **Generate draft `edit.json` cues** from the approved windows' `json3` speech spans:
   `[start, end, raw_text, speaker_code]` (guesses below 75% get `"?"`, e.g. `"B?"`).
2. **Rewrite into natural spoken text** (e.g. romanized Hinglish for Hindi/English streams: keep game terms, player
   names and English phrases in clean Latin script), checking frame sheets for visual context.
   - Lock obvious context lines without `?` (*"Alex, revive me!"* is never Alex).
   - Two-person lines share one cue with inline codes: `"A: Try Veteran. — B: Seriously?"`.
   - Cap reading speed at **~17 chars/s** (`0.9 s + 0.07 s/char`); split long lines at a clause break.
3. **Verify on `review.html`:** subtitles play live in each speaker's colour from `channel.json`; uncertain speakers
   show `?` and silent speech clips show `NO SUBS`. Resolve every `?` before the final render.
4. **Burn + plain SRT:** `vod_edit.py main` burns speaker colours and adds a small `[Name]` tag on each speaker's
   first appearance; `vod_edit.py map` strips speaker codes and tags to write a clean `.srt` for YouTube upload.
