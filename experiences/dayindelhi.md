# @dayindelhi: co-op gaming streams with friends

- **Channel:** [youtube.com/@dayindelhi](https://www.youtube.com/@dayindelhi) · **Niche:** same-room and online co-op
  (FIFA 23, Tekken 7, Chained Together, PUBG, Little Nightmares III, SWAT Commander) · **Language:** Hindi / Hinglish
- **Setup:** Windows 11 laptop (Intel iGPU → `qsv`; 24 GB RAM), a second laptop with an RTX GPU for Whisper,
  Claude Code + another agent, Studio automation (manager access, so no OAuth API)
- **Uses:** everything: this blueprint was written down from this channel's private repo (Dec 2026).

## What we make and how the workflow fits
~40 long live streams (20 min to 6.5 h) sat unedited. The agent can't watch hours of video, but with hi-res frame
sheets (1 frame / 5 s) plus YouTube's Hindi auto-captions it writes a beat-by-beat STORY.md that is accurate enough
to cut from. The owner reviews the story and cut list on review links (`youtu.be/ID?t=…`), approves, and only those
minutes are fetched in 4K. A 6.5 h three-part co-op run becomes a 30–45 min edit plus 2–3 Shorts.
Since Dec 2026 the owner also watches the planned cut as a `review.html` rough cut (360p proxies + the stream audio
in sync, cards as text) and gives notes on that, before any 4K is fetched or rendered.

Per-game lessons from these edits are in [docs/games/](../docs/games/README.md).

## Rules we added
- Friends' names always stay: in the title, or at least the first line of the description + tags.
- 🔴 prefix only on live streams, never on edited uploads.
- A/B set = 1 polished standard + 2 bold creative thumbnails; faces from that stream's frames, picked by the owner.
- Profanity kept raw but logged with timestamps; sensitive jokes never in titles/thumbnails/Shorts.
- Burned Hinglish subtitles in a colour per speaker + a plain SRT uploaded.
- Long videos daily at 22:00 until the backlog is out, then every 2 days; Shorts at 13:00.

## What the agent got wrong, and the fix
| What happened | Fix / rule |
|---|---|
| Re-planned and queued a 4K download for a stream whose edit was already scheduled | "Already edited + published" table in the tracker; check it before planning anything |
| Shorts picked from funny lines / loud peaks: two people talking over random gameplay, swiped away | The Shorts gate: on-screen event, stakes in 2 s, payoff in frame, HUD kept |
| First highlight edit felt "short and choppy" | Flow over brevity: start before the setup, end after the reaction, transitions instead of jump cuts |
| Deleted a 4K source whose sheets had actually been made from the 360p proxy | Check `sheets_hr/index.md` names the real source before deleting |
| Typed one video's new title into another video in Studio (cancelled navigation) | Fresh tab per video + URL and title guard before typing + backups of originals |
| Identified friends by which side of the screen their cam was on: wrong in a different layout | Identify by reference crops in `Thumbnails/People/`, never by side |
| CPU Whisper turned shouting over game audio into word salad | YouTube auto-captions first; Whisper large-v3 on a GPU only when needed |
| Two identical 4K sheet jobs ran in parallel for 2 hours | Check running ffmpeg processes before starting a long job |
| Hand-clicked around Studio for every task, differently each time | One script command per Studio task; fix the script when Studio changes |
| Rendered the full edit, the owner asked for changes (too many knock-downs, a card renamed), rendered again: hours per round | Show a playable `review.html` rough cut from the proxies first (`review_page.py`); notes become `edit.json` changes that take seconds; render once, after approval |
| Downloaded full 4K of 6.5 h of streams (~70 GB) before knowing what to keep | Analyse on 1080p sheets + captions; fetch only the approved minutes in 4K (~9 GB) |

## Numbers (first week of edits, Dec 2026: tiny samples)
- Long edits: 11–13% average viewed (most people left around 1:00), CTR 0–1.7% → cold opens and packaging became the priority.
- Shorts whose first second was already the joke: 56–63% stayed to watch; Shorts that opened on a setup line: 27–41%.
- 34% of one Tekken Short's views came from searching "tekken 7" → game name early in titles.

## Tips for co-op / friends channels
- The best material is the banter around an on-screen event (a missed penalty, a friendly-fire scare), not the banter alone.
- Online co-op (Discord cams): measure each person's cam box per stream layout; layouts change.
- Same-room streams: the room cam is gold for reactions; zoom into it for outros and Shorts.
