# Shorts: event-driven, HUD kept

Problem we hit: Shorts picked from funny lines and loud peaks "served no purpose". A stranger saw two people
talking over random gameplay and swiped. These rules fixed it.

1. **Pick from `STORY.md`, not from the subtitle file.** A Short is a mini-story inside the stream.
2. **The gate: every Short passes all four.**
   - **Something happens on screen:** goal, KO, save, death, boss kill, comeback, fail, clutch. The reaction rides on
     an event; it is never the event.
   - **Works without context:** the first 1–2 s show the stakes (banner text: "3-0 UP, 88TH MINUTE", "LAST PENALTY", "BOSS AT 10%").
   - **Payoff visible in frame:** ball in the net, K.O. screen, the death card.
   - **Stakes readable:** score / clock / health bar on screen (rule 3).
   A great line with no event goes in the long video only.
3. **Keep the HUD.** Vertical crops cut it off. Preferred: crop the **real** HUD box from the 4K piece and overlay it
   in the banner area (`shorts_hud.py overlay_chain`). Fallback: rebuild it in the game's style
   (`shorts_hud.py rebuild-score` / `rebuild-penalties`), values matching STORY.md.
4. **Structure:** stakes (0–2 s) → only the build-up needed → event → reaction → end on the payoff or a loop-friendly
   cut. 20–60 s. **The first second is already the action**: no setup line at 0:00.
5. **QA grid** per Short must show the HUD and the payoff frame.

Publishing:
- **One Short per time slot** (e.g. one daily `13:00` slot). Always verify live Studio schedule times (`studio_ops.py
  info`) before scheduling — two Shorts firing in the same slot split impressions and tank the weaker one; move clashes
  with `reschedule`.
- **Every Short points somewhere:** include a direct `Full edited video` or `Full live stream` link in the Short's
  description at upload, and register the Short + its parent video's publish date in `data/shorts_links.csv` so
  **Related video** (`set-related` / `link-shorts`) is set the day the long video goes public (Studio blocks pointing
  Related video to a still-private scheduled main upload).
- **Rescuing a strong moment that flopped (~30% stayed-to-watch):** if the joke/event was great in the room but viewers
  swiped, check the first 2 seconds. Re-cutting from the 4K source to **start mid-action** (cutting meta setup talk),
  zooming in so characters/faces fill the panel, sharpening the top stakes banner, and ending cleanly on a loopable
  payoff line rescues clips that failed on framing rather than content.
- "Stayed to watch": ≥70% good, ~50% average, <30% weak (blog consensus; compare with your own median).

## Layout: what the vertical crop cuts, and how we fixed it

A 16:9 stream doesn't fit 9:16. Every problem below happened on a real Short and was caught (or missed) on its QA frame.

**The stack that worked** (1440×2560, top to bottom), built with `vstack`/`pad`, not stacked full-frame overlays
(3 RGBA overlays per frame ran at 0.25× realtime; `pad` + `vstack` was 5–6× faster):

| Band | Height | What |
|---|---|---|
| Hook banner | ~220–280 px | stakes text + official game logo |
| Game panel | ~630–1200 px | zoomed/panned gameplay, relocated HUD on top of it |
| Caption seam | ~90–180 px | captions live here, between game and cam, never over faces or HUD |
| Cam | ~660–850 px | the room/player cam, 16:9 crop so nobody is cut |
| Footer | ~330–620 px | blurred, darkened extension of the cam: **no plain black bars**, and nothing important, because YouTube's Shorts UI (title, handle, Related-video chip, buttons on the right) covers it |

**What went wrong and the fix**
| Problem | Fix |
|---|---|
| Centre crop lost the ball / one fighter / the kill feed | zoom + pan keyframes on the action, or a full-width ("wide") game panel |
| HUD (score, health bars, boss bar) cut off: no stakes | relocate the real HUD box from the 4K piece (`shorts_hud.py`), or rebuild it in the game's style |
| Cam crop cut a player's torso/head when they leaned | crop the whole cam box at 16:9, or widen per Short; look at every QA frame |
| Cam crop was 45% empty ceiling | crop tight to the people, not to the cam border |
| Faces or captions under the Shorts UI at the bottom | keep the bottom ~25% for the blurred footer only |
| Captions over the cam or the HUD | caption seam band between game and cam |
| A tiny cam scaled up 4–7× looked mushy | 1440×2560 output (not 4K), light `unsharp`; long term record the cam separately ([STREAM_SETUP.md](STREAM_SETUP.md)) |

Export Shorts at **1440×2560@60**: at that size and above YouTube uses its higher-bitrate encode (VP9), while 4K vertical
only adds render time (a small cam crop has no extra detail to show).
Per-game crop notes: [games/](games/README.md).
