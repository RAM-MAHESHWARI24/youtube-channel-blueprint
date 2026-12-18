# AGENTS.md

Instructions for coding agents (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). People should start
with [README.md](README.md); this file repeats the rules in the form an agent needs.

## First: which job are you doing?

| You were asked to | Do this |
|---|---|
| Set up or run someone's channel | Follow [PROMPT.md](PROMPT.md). Work in **their private channel repo** (made from `channel-template/`), read its own `AGENTS.md` + `RULES.md`, and use the scripts in `../yt-toolkit/` instead of writing new ones. Do not edit this repo or the toolkit for one channel. |
| Change this repo: docs, template, an experience page | Read [CONTRIBUTING.md](CONTRIBUTING.md). Keep docs channel-neutral; channel-specific stories go in `experiences/` or `examples/`. |

## Rules that are not negotiable (when running a channel)

1. **The human approves; the agent drafts.** Story, cut list, render, titles, thumbnails, schedule: show, then
   wait for a yes. Never upload, publish, make public, delete a video/playlist, or change privacy without an
   explicit yes for that exact action.
2. **Dry run first.** Every toolkit script that writes is a dry run until `--apply` / `--execute`. Show the dry run.
3. **Read before planning.** Before planning or downloading a stream, check the channel's `TRACKER.md`
   "Already edited + published" table and `NEXT_ACTIONS.md`. Re-planning a published edit wastes hours.
4. **One script command per task.** If a script breaks (YouTube changed), fix the script and write down the lesson;
   don't hunt for buttons by hand each time.
5. **Privacy sweep** every piece you cut ([docs/PRIVACY.md](docs/PRIVACY.md)): sign-in pages, emails, stream keys,
   room passwords, notifications, the desktop. Streams leak these more often than you'd think.
6. **Media never goes in git.** Sources, renders and full-res sheets stay in the media folder or are gitignored.
   Docs, plans, overview sheets and small QA grids do go in git.
7. **Secrets never get printed or committed**: OAuth client JSON, tokens, cookies, the Studio helper token.
8. **Identify people by their reference photos, never by screen side.** Cam layouts change between streams.
9. **Write it down.** Every decision the human makes goes into the channel repo (RULES.md or the project's docs)
   with the date, so the next session doesn't ask again.

## Repo map

| Path | What |
|---|---|
| `PROMPT.md` | The setup prompt people paste |
| `channel-template/` | The private channel repo skeleton (`tools/new_channel.py` copies it) |
| `docs/` | Shared playbook, channel-neutral |
| `examples/` | Real files from real channels (with permission) |
| `experiences/` | One page per contributing channel: lessons, rules, failures |
| `tools/new_channel.py` | Creates a channel repo from the template |
