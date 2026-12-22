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
| Controller input display *(optional, fighting/sports games)* | room cam cuts off players' hands, making it impossible to measure button-mashing vs blocking later | add a per-controller input-display source in OBS (recorded locally or tucked out of the main frame) |

**Privacy in the stream itself:** close WhatsApp/mail/Discord, use a scene without the desktop for breaks, never show
the stream key, your cam tool's director link, your own YouTube watch/Studio page (creates caption self-replays and
leaks Studio UI), or a phone-mirroring app. Every one of these turned up in real streams and became a never-use range
([PRIVACY.md](PRIVACY.md)).

**Before you go live:** set the game title, and check how your stream language affects YouTube auto-captions — on
mixed-language (code-switched) streams, leaving the stream language on English often lets YouTube auto-detect the
spoken ASR track (`a.<lang>`), whereas forcing the non-English language can suppress auto-caption generation
([CAPTIONS_AND_SPEAKERS.md §1](CAPTIONS_AND_SPEAKERS.md)).

---

## Multi-track local audio for same-room / dual-mic streams

Streaming sends YouTube **one mixed audio track**, so speaker-coloured subtitles later require machine-learning voice
ID on mixed audio (~96.5% after `json3` word spans, [CAPTIONS_AND_SPEAKERS.md](CAPTIONS_AND_SPEAKERS.md)). Recording
separate audio tracks locally in OBS while you stream makes speaker ID near-100% (`louder mic = speaker`) at **zero
extra GPU/CPU encode cost**:

1. **Settings → Advanced → Recording:** tick **"Automatically record when streaming"**.
2. **Settings → Output → Output Mode: Advanced → Recording tab:**
   - **Video Encoder:** `(Use stream encoder)` — reuses the live encode, ~2.5–3 GB/hour at 6,000 kbps.
   - **Recording Format:** **Hybrid MP4** (OBS 30.2+) or **MKV** (crash-safe).
   - **Audio Track:** tick **1, 2, 3, 4** (and **5** if using Discord). Keep the **Streaming** tab on **Track 1** only.
3. **Edit → Advanced Audio Properties** (Tracks column):
   - **Track 1:** everything (what live viewers hear).
   - **Track 2:** Host mic only.
   - **Track 3:** Player 2 mic only. *(If a wireless dual-mic receiver appears as one stereo device with L = Host and
     R = Player 2, add the device twice, pan one copy hard-left and the other hard-right with Mono off or a channel-remap
     filter, and route them to Tracks 2 and 3.)*
   - **Track 4:** Game / desktop audio only.
   - **Track 5:** Discord / remote voice chat only.
4. **Wear headphones** (close-held dynamic or lav mics bleed far less than a desk condenser), and run a **30-second
   bleed test** (Host solo → Player 2 solo → both) before your first full stream. After the stream, extract the light
   per-mic audio tracks (`ffmpeg -map 0:a:1 …`) and delete the local video file; edits still cut 4K video from the VOD.
