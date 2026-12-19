# The prompt

Paste everything below the line into Claude Code (or another coding agent with shell access), opened in an
**empty folder** where you want your YouTube work to live. Fill in the first line.

---

I want to run my YouTube channel from a private git repo, using the YouTube Channel Blueprint.
My channel is: <@YOUR_HANDLE or channel URL>.

Set it up with me step by step. Ask me before anything that depends on my preferences, and before anything that
publishes, uploads, deletes or changes my channel. Explain each install before you run it.

**1. Get the shared repos (public, read-only for us)** into this folder:
- `git clone https://github.com/RAM-MAHESHWARI24/youtube-channel-blueprint`
- `git clone https://github.com/RAM-MAHESHWARI24/yt-toolkit`
Read `youtube-channel-blueprint/AGENTS.md`, `docs/WORKFLOW.md` and `docs/PRIVACY.md` before going further.
Don't edit these two repos for my channel; if a script needs a fix, tell me (it can become a pull request later).

**2. Create my private channel repo**
- Ask me for a folder name (suggest `<handle>-channel`). Run
  `python youtube-channel-blueprint/tools/new_channel.py <name>`: it copies `channel-template/` and runs `git init`.
- If `gh` is installed and logged in, offer to create the GitHub repo as **private**:
  `gh repo create <name> --private --source <name> --push`. Never public: it will hold my friends' names and
  faces, unreleased plans and stream screenshots. If `gh` isn't there, explain how to install it or skip it.

**3. Interview me and fill in `<name>/channel.json` and `<name>/RULES.md`:**
- Channel handle and channel ID (UC…; find it from the handle with yt-dlp if I don't know it), my time zone.
- Who appears on the channel: name, a 1-letter speaker code, a subtitle colour each. Ask if each person is OK
  being named in titles/descriptions.
- Language(s) spoken in my videos (sets the auto-caption language), and the subtitle style I want.
- What I make (streams? co-op? solo? tutorials?), upload schedule, Shorts or not.
- My editing machine: OS, GPU (sets the encoder: Intel → qsv, NVIDIA → nvenc, AMD → amf, Mac → videotoolbox,
  else x264), free disk space, and where big media files should go (outside every repo).
- Thumbnail rules I care about (faces or not, fonts, game logos).
Write my answers into the files, show me the diff, and commit.

**4. Install the tools** (in a venv next to the repos, not inside them): follow
`youtube-channel-blueprint/docs/SETUP.md`. Python packages from `yt-toolkit/requirements.txt`; ffmpeg
(or imageio-ffmpeg), yt-dlp, Deno, Playwright's Chromium. Skip the optional ones (Whisper, rembg, speaker ID)
unless I want them.

**5. First map of my channel**: from inside my channel repo, run
`python ../yt-toolkit/channel/build_channel_map.py` and show me `CHANNEL_MAP.md`: how many videos, live streams,
Shorts, playlists. Point out obvious problems (videos in no playlist, missing thumbnails, inconsistent titles),
but change nothing yet.

**6. Pick the first stream to edit** with me, then follow `docs/WORKFLOW.md` from step 1. Track every step in
`TRACKER.md` (`python ../yt-toolkit/pipeline/pipeline_status.py --write`). Stop for my approval after the
STORY.md + CUT_LIST.md (show me the `review.html` rough cut from `review_page.py` so I can watch it first) and
after the render's QA sheets.

Optional, only if I ask: the YouTube Data API (owner accounts; `yt-toolkit/AGENT_GUIDE.md`) or Studio automation
through my signed-in Chrome (`docs/STUDIO_AUTOMATION.md`: read the warnings to me first).

When we edit a game that has no page in `youtube-channel-blueprint/docs/games/` yet, offer to draft one after the
first edit (from `docs/games/README.md`'s outline).

When we're done for the day: commit my channel repo (docs, plans, small images; never media, never secrets),
and if we learned something other creators would benefit from, draft a page for
`youtube-channel-blueprint/experiences/` and ask me if I want to contribute it.
