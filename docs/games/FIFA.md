# EA SPORTS FIFA / FC (11v11, Volta, penalty shootouts)

From @dayindelhi's edits: same-room 1v1 couch streams, 4K60, room cam in the frame (Dec 2026: four streams, one
long edit + 4 Shorts each).

## Where the game state lives
- **Scorebug top-left** (teams, score, match clock). It's small: in a 360p proxy it's about 184×16 px. Read scores from a
  scorebug strip, not from the commentary: `crop=184:16:0:20,scale=368:-1,tile=6x28` at `fps=1/3` on the proxy gives
  the whole match's score on one image.
- **Minimap bottom-centre**, replays and the "GOAL" banner full-screen.
- Penalty shootouts: the ✓/✗ tracker only shows for a few seconds after each kick.
- **Volta** (futsal/street) has a different, smaller HUD and goals come fast. If a goal's time is only known to ±3 s, show a static label
  (`VOLTA`, `MATCH 2`) instead of a live score.

**Verify every goal on frames before writing HUD times.** One live-score HUD flipped to 3-1 **6.5 s after** the
in-game scorebug did. Next to the real scorebug, a late HUD looks broken.

## Our own HUD (score badge)
- Put it where it **doesn't fight the in-game scorebug**: top-centre (`x=(W-w)/2, y=36` on 4K, an 860×140 badge) worked;
  with a **top-centre room cam**, put it at the bottom instead (y≈1990 on 4K) and lift captions above the minimap
  (`caption_margin_v` ≈ 420).
- One badge state per score change (`ARG 3 - 0 ITA (65')` → `CHOKE ALERT 3 - 2 (88')` → `SURVIVED! 3-2 FT`). The tag
  line carries the story; the score must match the scorebug.
- Pillow gotcha: `rounded_rectangle(fill=(*c, 42))` *replaces* alpha instead of blending, so the badge came out washed
  out. Blend the tint yourself (`bg*0.78 + accent*0.22`) at alpha 235–255.

## Commentary vs couch talk (the 3-bucket rule)
FIFA's English commentary never stops (55+ lines in one match: line-ups, tactical filler). It is already clear audio;
burning it in buries the couch banter people watch for.
1. **Routine play-by-play, line-ups:** never burned in, not in the uploaded SRT. Keep `[Comm]` tags only in your
   working review file to find goals.
2. **Couch dialogue:** burn 100% of it. When a couch reaction overlaps commentator hype, the people win.
3. **Score-flip anchors:** one short line per big state change where the commentary raises the stakes
   ("3-0 UP AT 65'… NOW 3-2 AT 88'!!", "1 MINUTE ADDED TIME! HOLD ON!!"). A 9:34 edit needed only 20 cues in total.

Whisper hears very little couch talk under commentary + crowd noise, and hallucinates over menu music and crowd roars. Start
from YouTube's auto-captions, then write the lines by hand from the review SRT and the frames.

## What to cut
- Kit/team select, line-ups, half-time, replays (unless the replay *is* the joke), pause menus, "Live Editor" /
  server waits, the desktop after the final whistle. A 30-min stream with 2 matches became a 9:34 edit.
- Keep: goals with their build-up, near misses and big saves, the final whistle of a close game, and the talk
  that sets up a rivalry ("pro player se noob").

## The story shape
- One **match = one act**, with a title card or badge state when a new match starts. Comebacks and chokes carry the
  video: "3-0 up at 65', 3-2 at 88'" is the hook, not "we played FIFA".
- **Cold open** = the most tense second of the stream (88' panic scream, the 120' equaliser), then smash-cut back to kickoff.
- Extra time and penalties: keep the **whole shootout** uncut in the main video. It's the best 2 minutes you have.
- **Outro:** after the final whistle the game screen is dead (menus). Zoom into the room cam for the closing banter
  (crop the cam box to 16:9 and scale it to full frame; add `unsharp=5:5:0.6` because a ~850 px cam scaled up 4.5× is
  soft). Captions drop to the normal bottom margin there.

## Shorts (what the vertical crop throws away, and the fix)
- **A plain 9:16 centre crop loses the ball, the scorebug and usually the goal.** What worked:
  - **1.9× action zoom with pan keyframes** following the ball (`shorts[].game.x = [[t, x], …]`), on a 1440×1200
    game panel, room cam under it.
  - Full-width ("wide") game panel for set pieces where the whole pitch matters (penalties, a long solo run).
  - **Relocate the real scorebug** (crop it from the 4K piece, overlay it on the game panel for the whole Short) or
    rebuild it (`shorts_hud.py rebuild-score`); penalties get a rebuilt ✓/✗ tracker (`rebuild-penalties`) because the
    real one disappears between kicks.
- **Cam crop:** the 4K room cam box was 881×477; a tight 520×306 crop cut a player who leaned back. Widen it
  (580×341) for that Short, or use the full 16:9 cam box (848×477) so everyone on the couch stays in frame. Check the QA
  frames of every Short for cut-off heads.
- **Top-centre room cam:** keep the Short's banner and the game crop below it (`game.y` = cam height), never over faces.
- Shorts that worked: the last penalty saved, "2-1 up at 113'… then 120'", a 0-1 → 1-1 solo goal. Each opens on the
  stakes ("LAST PENALTY", "113th MINUTE: 2-1") and ends on the ball in the net or the save.

## Mistakes we made
| What happened | Fix |
|---|---|
| HUD showed the new score 6.5 s after the real one | verify on a proxy frame strip; static label when unsure |
| Burned FIFA commentary lines; couch jokes got lost | 3-bucket rule above |
| Shorts crop cut off the scorebug, so viewers had no stakes | relocate or rebuild the HUD on every Short |
| Couch cam crop cut a leaning player's head | widen the crop per Short; check QA frames |
| Long edits lost most viewers around 1:00 | cold open = the tensest moment; re-hook by 0:30 |
