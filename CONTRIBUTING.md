# Contributing

Thanks for helping other creators run their channels better. Working with a coding agent? Point it at
[`AGENTS.md`](AGENTS.md).

## Where does my idea go?

| Your idea | Where it goes |
|---|---|
| **What you learned running your channel** (niche, rules, what the agent got wrong, what worked) | A page in [`experiences/`](experiences/), from [`experiences/TEMPLATE.md`](experiences/TEMPLATE.md). This is the most valuable contribution. |
| A real STORY.md / CUT_LIST.md / edit.json / thumbnail spec from your channel | [`examples/<channel>-<video>/`](examples/), with everyone in it OK with being shown |
| A fix or improvement to the shared playbook | A pull request on [`docs/`](docs/), channel-neutral wording |
| A better default in the channel skeleton | A pull request on [`channel-template/`](channel-template/) |
| A script bug, a new script, macOS/Linux support | [yt-toolkit](https://github.com/RAM-MAHESHWARI24/yt-toolkit) |
| Your channel runs on this | One row in [`SHOWCASE.md`](SHOWCASE.md) |

## 1. Add your experience

1. Copy `experiences/TEMPLATE.md` to `experiences/<your-handle>.md`.
2. Fill in what is true for *your* channel: niche, language, setup, how you use the workflow, rules you added,
   mistakes the agent made and how you stopped them, numbers if you have them (CTR, retention before/after).
3. Lessons other people can act on beat general praise. "Shorts picked from loud moments failed; Shorts picked
   from on-screen events with stakes in the first 2 s did 2× the stayed-to-watch rate" is the kind of line that helps.
4. No private data: no emails, no stream keys, no names of people who didn't agree, no unreleased plans you care about.

Your agent can draft this for you at the end of a session (PROMPT.md asks it to offer).

## 2. Improve the docs

- Keep `docs/` **channel-neutral**: "your channel", "the host", not one creator's names. Real examples go in `examples/`.
- Mark facts from YouTube's own help pages as (official), and date anything about Studio's UI: it changes.
- Plain English, short sentences: many readers are not native speakers.

## 3. Pull requests

- One topic per PR. Say which channel/OS you tested on.
- Don't commit media, secrets, or anyone's face/voice data.
