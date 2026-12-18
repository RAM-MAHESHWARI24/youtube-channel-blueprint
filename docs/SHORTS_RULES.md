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

Publishing: 1–2 days after their long video, **Related video** set to it (only possible once the long video is public).
"Stayed to watch": ≥70% good, ~50% average, <30% weak (blog consensus; compare with your own median).
