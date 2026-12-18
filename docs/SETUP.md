# Setup by hand

What the prompt does for you, step by step. Tested on Windows 11; macOS/Linux should work. Please report.

## 1. Folders
```bash
mkdir youtube && cd youtube
git clone https://github.com/RAM-MAHESHWARI24/youtube-channel-blueprint
git clone https://github.com/RAM-MAHESHWARI24/yt-toolkit
python youtube-channel-blueprint/tools/new_channel.py mychannel-channel --handle @mychannel
gh repo create mychannel-channel --private --source mychannel-channel --push     # PRIVATE
```

## 2. Python environment (outside the repos)
```bash
python -m venv venv
venv\Scripts\activate            # Windows   (macOS/Linux: source venv/bin/activate)
pip install -r yt-toolkit/requirements.txt
python -m playwright install chromium
```
`requirements.txt` brings yt-dlp, imageio-ffmpeg (a bundled ffmpeg, so no system install is needed), numpy, Pillow, Playwright.
Optional (`requirements-optional.txt`): faster-whisper (transcripts), rembg (cutouts), speechbrain + torch (speaker ID).

## 3. JavaScript runtime for yt-dlp
YouTube extraction needs one, or most formats disappear. Install [Deno](https://deno.com) (preferred) or Node.js
and keep it on PATH (or set `DENO_PATH`).

## 4. Fill in `channel.json`
| key | what |
|---|---|
| `handle`, `channel_id` | `@name` and `UC…` (yt-dlp prints `channel_id` for any of your videos) |
| `timezone` | e.g. `+05:30`, used for scheduling |
| `people` | `{code, name, color, ok_to_name}` per person: speaker codes + subtitle colours |
| `captions.language` | your videos' spoken language code (`hi`, `en`, `es`…) |
| `render.encoder` | `qsv` (Intel), `nvenc` (NVIDIA), `amf` (AMD), `videotoolbox` (Mac), `x264` (any CPU, slow) |
| `paths.media` | big files, **outside every repo**, on a drive with room (a 4K hour of stream ≈ 12 GB) |
| `logos` | `{"game key": "Thumbnails/<Game>/assets/logo.png"}` for Short banners |

Env overrides: `YT_CHANNEL_DIR`, `YT_MEDIA_DIR`, `YT_ENCODER`, `FFMPEG_PATH`, `YT_DLP_PATH`, `DENO_PATH`.

## 5. Check
From inside your channel repo:
```bash
python ../yt-toolkit/channel/build_channel_map.py      # writes CHANNEL_MAP.md (about 10 min for ~1000 videos)
```

## 6. Optional: the official YouTube Data API
For owners: `yt-toolkit/AGENT_GUIDE.md` (Google Cloud project, OAuth desktop client, `yt_auth.py`).
