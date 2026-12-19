# Game guides

Each game breaks an edit in its own way. FIFA hides the score in a corner a vertical crop throws away, Tekken's
payoff is a 2-second "YOU WIN", and Chained Together's story is how many times you fell. These pages hold what we learned
per game, so the next channel doesn't have to re-learn it on a wasted render.

Read the page for your game **before writing STORY.md**: it says where the game state lives on screen, what to
cut, what a Short needs, and which mistakes already cost someone hours.

| Game | Page | Covers |
|---|---|---|
| EA SPORTS FIFA / FC (11v11, Volta, penalties) | [FIFA.md](FIFA.md) | scorebug, commentary vs couch talk, penalty tracker, Shorts zoom + pan |
| Tekken and other 1v1 fighting games | [FIGHTING.md](FIGHTING.md) | health bars + round dots, who is who after a controller swap, menus, cam outro |
| PUBG / BGMI (battle royale + arcade/zombie modes) | [PUBG.md](PUBG.md) | finding the action, kill feed, mode/difficulty cards, squad names |
| Chained Together and other climb/fail co-op games | [CHAINED_TOGETHER.md](CHAINED_TOGETHER.md) | counting falls, counters, the pause-menu cut |
| Little Nightmares III and other no-HUD horror/puzzle co-op | [LITTLE_NIGHTMARES.md](LITTLE_NIGHTMARES.md) | stakes with no HUD, dark footage, co-op disconnects |
| SWAT Commander, story games (The Last of Us Part II), browser games | [OTHER.md](OTHER.md) | body cam, silent playthroughs, performance overlays, desktop leaks |

Coordinates in these pages come from real 3840×2160 streams. **Your layout is different**: measure your own
(`vod_edit.py frame`) and treat ours as an example of *what* to measure.

## Adding a game

Copy this outline to `docs/games/<GAME>.md` once you've finished one edit of a new game. Keep it short and
channel-neutral; name the people "the host", "player 2".

```markdown
# <Game>

From <channel>'s edits (<n> streams, <month year>).

## Where the game state lives
- HUD elements and where they sit (score/clock, health, round, objective, kill feed, minimap, counters).
- How to read the state from the proxy (which crop, which frame strip) before writing HUD times.

## What to cut
- Dead air specific to this game (menus, loading, replays, lobbies, restarts) and how long to keep of each.
- Never-use specific to this game (social screens with other players' IDs, disconnect dialogs…).

## The story shape
- What one "unit" is (match, round, attempt, chapter) and which cards/counters carry it.
- What viewers want to see (and the feedback that told you).

## Shorts
- What the vertical crop throws away, and how you put it back (relocated HUD, zoom + pan, wide mode).
- What a passing Short looks like for this game (event + stakes + payoff).

## Mistakes we made
| What happened | Fix |
|---|---|
```
