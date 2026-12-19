# Record streams so they're easy to edit

Most editing pain starts in OBS. These settings came out of @dayindelhi's audit of its own streams (a laptop
streaming 2560×1600 to YouTube) and the edits that followed. Change them before the next stream; you can't fix them
afterwards.

| Setting | Problem we hit | Use |
|---|---|---|
| Canvas / output | 16:10 laptop screen (2560×1600) streamed as-is: black side bars, odd sizes (2304×1440, 3456×2160) that every edit had to pillarbox (`"norm": true`) | **16:9**: 2560×1440 or 1920×1080 output; run the game at 16:9 too |
| Output mode | Simple mode: no control of rate or keyframes | **Advanced** |
| Rate control | received bitrate swung 3–34 Mbps | **CBR**, 15,000–18,000 kbps for 1440p60 (9,000–12,000 for 1080p60), under ~70% of your stable upload |
| Keyframe interval | auto | **2 s** (YouTube Live asks for it) |
| Encoder | — | NVENC H.264 (P5/P6, High profile) or your GPU's equivalent; audio AAC 160 kbps, 48 kHz |
| Cam | a ~440×240 cam baked into a 1080p frame can't be made sharp in a vertical Short | bigger cam box, or **record the cam separately** (OBS Source Record, or a wide side-by-side canvas) for crisp Shorts |
| Cam position | cam over the game's HUD or where captions go | a corner the game doesn't use; note it per game ([games/](games/README.md)) |
| Mic levels | screams clipping at 0 dBFS | peaks around -6 dB; the edit normalizes to -14 LUFS anyway |

**Privacy in the stream itself:** close WhatsApp/mail/Discord, use a scene without the desktop for breaks, never show
the stream key, your cam tool's director link or a phone-mirroring app. Every one of these turned up in real streams
and became a never-use range ([PRIVACY.md](PRIVACY.md)).

**Before you go live:** set the video language in the stream settings (auto-captions depend on it) and the game title.
