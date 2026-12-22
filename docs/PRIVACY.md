# Privacy: what streams leak, and what never leaves your machine

## Your channel repo is PRIVATE
It holds friends' names and faces, unreleased plans, stream screenshots and possibly voice profiles.
Create it with `gh repo create <name> --private`. Never flip it public; share lessons through `experiences/` instead.

## Privacy sweep: before any cut goes out
Sweep every 30 s of the kept ranges on the sheets, then zoom in on anything suspicious. Found in real streams:
- Google / platform **sign-in pages** (name + email visible)
- **Stream key** or the YouTube Studio live dashboard
- Room passwords / invite links in a URL bar (e.g. vdo.ninja director pages)
- Phone / WhatsApp / Telegram / Discord **notifications**
- The **desktop** at the start and end (file names, other windows), the email inbox
- **Playing back your own stream / Studio page live on screen** (leaks Studio UI and creates duplicate caption blocks)
- **Off-game room / family talk just before or after an AFK break** (often starts 30–60 s while the character is still
  moving in-game: check 3 s outside every cut window on a word-timed transcript)
- A friend saying something about a third person that they wouldn't want public

Put each in the STORY.md "Never use" table with the reason. The cut list must not touch them.

**Fix live-stream leaks immediately — don't leave them in a backlog:** if an already-public stream leaked phone
numbers, WhatsApp chats, emails, or a Studio stream-key page, **unlist the VOD or cut the range in YouTube Studio
Editor right away** (and **rotate the stream key immediately** if it appeared on screen). Keeping a leak out of the
highlight edit doesn't protect anyone while the raw VOD stays public.

## People
- Ask everyone before naming them in titles, showing their face in thumbnails, or adding them to `People/`.
  Record the answer in `channel.json` (`ok_to_name`) or RULES.md. Respect "leave me out" in old videos too.
- **On-stream persona notes** (`docs/PEOPLE.md` — speech habits, play styles, rivalry quirks summarized from transcripts)
  stay **strictly inside your private channel repo**: never copy them into public docs or shared repos.
- **Voice profiles** (`speaker_id.py`, `data/voices/*.npy`) are biometric data. Opt-in only, gitignored, never
  shared, deleted on request. You can do everything without them.

## Secrets
OAuth client JSON, tokens (`~/.yt-toolkit/`), browser cookies, the Studio helper token: never printed, never
committed, never pasted into chat. The toolkit and template `.gitignore` files exclude them; don't override.

## Shared repos
Nothing from your channel goes into `youtube-channel-blueprint` or `yt-toolkit` unless you choose to contribute it,
and then only what everyone involved agreed to.
