# YouTube Channel Blueprint

**Run your YouTube channel from a private git repo, with an AI coding agent as your editor, packager and channel manager.**

Paste one prompt into Claude Code (or Codex, Gemini CLI, Cursor…). The agent sets up a private repo for *your*
channel, wires in the [yt-toolkit](https://github.com/RAM-MAHESHWARI24/yt-toolkit) scripts, and then works with you on:

- **Turning long livestreams into edited videos + Shorts**: without downloading 70 GB of 4K, and without you scrubbing hours of footage.
- **Thumbnails** as HTML/CSS → 1280×720 JPG, three A/B variants per video, versioned in git, never AI-mangled faces.
- **Channel housekeeping**: a full map of every video and playlist, titles/descriptions/tags in bulk, playlists, scheduling, subtitles.
- **A memory**: every decision, edit plan and lesson lives in markdown in your repo, so next week's agent knows what this week's did.

It is the system behind [@SecondLastGame](https://www.youtube.com/@SecondLastGame) (formerly `@dayindelhi`), a small
Hindi/Hinglish gaming channel (story campaigns + couch & online co-op with friends), written down so you can copy it.

> ⭐ If this helps your channel, star the repo: it's how other creators find it.

---

## How it works

Three folders side by side:

```
~/youtube/
├── youtube-channel-blueprint/   PUBLIC  (this repo)  docs, the prompt, community lessons    → git pull for updates
├── yt-toolkit/                  PUBLIC                the scripts                            → git pull for updates
└── my-channel/                  PRIVATE (yours)       your data, plans, thumbnails, decisions → push to a private repo
```

Big media (1080p/4K downloads, renders) lives in a fourth folder **outside every repo** (default `~/Videos/yt-media`).

**Why a private repo?** It holds your unreleased plans, your friends' names and faces, stream screenshots that may
show private screens, and voice profiles. Never make it public. The blueprint's [docs/PRIVACY.md](docs/PRIVACY.md) explains what to keep out.

## The livestream → edit workflow (the core idea)

An agent can't watch a 3-hour stream. But it can read **frame sheets** (one timestamped frame every 5 s, 12 per
image) and **the stream's auto-captions** side by side, and that's enough to write the story beat by beat.

| # | Step | Tool |
|---|---|---|
| 1 | Download the *analysis kit*: 360p proxy, full audio, YouTube auto-captions | `fetch_analysis.py` |
| 2 | Download 1080p once, make hi-res frame sheets, **delete the 1080p** | `fetch_source.py --height 1080` → `make_sheets.py` |
| 3 | Read sheets + captions → **`STORY.md`**: every beat with game state, what's said, setup → event → payoff | agent + you |
| 4 | **`CUT_LIST.md`**: which minutes, which transitions, which Shorts (each must pass the [Shorts gate](docs/SHORTS_RULES.md)), plus a playable **`review.html`** rough cut (proxy + synced audio) so you approve the edit before anything renders | agent → **you approve** (`review_page.py`) |
| 5 | Download **only the approved minutes** in 4K (video-only, frame-matched to the proxy) | `fetch_source.py --sections` |
| 6 | Render: cuts, transitions, HUD, burned speaker-coloured subtitles, -14 LUFS; QA sheets | `vod_edit.py` |
| 7 | Upload, subtitles, 3-way title + thumbnail A/B test, playlists, schedule | `studio_ops.py` or YouTube Studio |

A 40-minute edit from a 6.5-hour stream: ≈9 GB of 4K pieces instead of ≈70 GB. Full detail: [docs/WORKFLOW.md](docs/WORKFLOW.md).

## Quick start

You need: a computer with Python 3.10+, git, and a coding agent with shell access. The agent installs the rest
(ffmpeg, yt-dlp, Deno, Playwright) and tells you what it's doing.

1. Make an empty folder for your YouTube work and open it in your coding agent.
2. Paste [`PROMPT.md`](PROMPT.md) and fill in your channel handle.
3. Answer its questions (who's on your channel, language, schedule, which machine you edit on).

The agent clones this repo and the toolkit, creates `my-channel/` from [`channel-template/`](channel-template/),
makes it a **private** GitHub repo, and fills it with your channel's first map.

Doing it by hand instead? [docs/SETUP.md](docs/SETUP.md).

## What's in here

| Path | What |
|---|---|
| [PROMPT.md](PROMPT.md) | The prompt you paste into your agent |
| [channel-template/](channel-template/) | Skeleton of your private channel repo (copied once by `tools/new_channel.py`) |
| [docs/](docs/) | The shared playbook: [workflow](docs/WORKFLOW.md), [edit style](docs/EDIT_STYLE.md), [captions & speaker ID](docs/CAPTIONS_AND_SPEAKERS.md), [finding moments](docs/MOMENT_FINDING.md), [Shorts rules](docs/SHORTS_RULES.md), [thumbnails](docs/THUMBNAILS.md), [channel branding](docs/BRANDING.md), [titles & SEO](docs/SEO.md), [packaging & cadence](docs/PLAYBOOK.md), **[per-game guides](docs/games/README.md)** (FIFA, Tekken, PUBG, Chained Together, Little Nightmares III…), [stream setup](docs/STREAM_SETUP.md), [Studio automation](docs/STUDIO_AUTOMATION.md), [privacy](docs/PRIVACY.md), [setup](docs/SETUP.md) |
| [yt-toolkit SCRIPTS.md](https://github.com/RAM-MAHESHWARI24/yt-toolkit/blob/main/SCRIPTS.md) | What every toolkit script does: inputs, outputs, options, traps, and which workflow step uses it |
| [examples/](examples/) | Real files from @dayindelhi: a `STORY.md`, a `CUT_LIST.md`, an `edit.json` |
| [experiences/](experiences/) | **Lessons from real channels** (add yours!): what worked, what broke, per niche |
| [SHOWCASE.md](SHOWCASE.md) | Channels run with this blueprint |

## Contributing

The most useful thing you can add is **your experience**: a page in [`experiences/`](experiences/) about your
channel's niche, what the agent got wrong, what rules you added. Script fixes go to
[yt-toolkit](https://github.com/RAM-MAHESHWARI24/yt-toolkit). See [CONTRIBUTING.md](CONTRIBUTING.md).

Both repos are patched continuously while running a real channel; expect frequent updates (`git pull`).

## Honest limits

- Built and tested on **Windows** (Intel QSV encoding). macOS/Linux should work (encoder + fonts are configurable) but are untested: reports welcome.
- `studio_ops.py` automates YouTube Studio through your own signed-in Chrome. It is **unofficial**, can break when Studio changes, and automated use may be against YouTube's Terms. It's optional; read [docs/STUDIO_AUTOMATION.md](docs/STUDIO_AUTOMATION.md) first.
- The agent drafts; **you approve**. Nothing is uploaded, deleted or made public without your yes.

License: MIT.
