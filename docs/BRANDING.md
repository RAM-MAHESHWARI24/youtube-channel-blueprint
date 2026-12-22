# Channel branding and rebranding: name, handle, avatar, banner & watermark

A channel name and visual kit won't save a weak opening, **but** a mismatched name or loud arcade watermark actively
hurts click-through rate, subscriber conversion, and immersion. Write your branding decisions into your private
repo's `docs/BRANDING.md` and keep the master PNGs in `branding/`.

Facts from YouTube Help are marked (official).

---

## 1. Naming (or renaming) a gaming channel

### Why old personal / city / vlog names cost clicks
Many gaming channels start on an older personal or city-vlog account (*"Day in \<City\>"*, a college nickname, a random
handle). When a stranger sees that handle under a penalty-shootout, boss-fight, or horror clip in Browse or Shorts, the
name signals *"not a gaming channel"* and lowers subscriber conversion.

### Rules that age well over 5+ years
- **Say the vibe, not a narrow format or city:**
  - Words like *"Game"* scale across competitive PvP, co-op chaos, single-player story epics, party games, and future
    IRL/board-game videos.
  - Words like *"Match"*, *"Queue"*, or *"1v1"* lean strictly competitive multiplayer and feel odd under a 12-part
    single-player story playthrough.
  - Dropping city or regional tags keeps your ceiling global even when players speak a mix of languages on mic.
- **Keep technical specs out of your brand:** never put `4K60`, `1440p`, `RTX`, or `PC` in your channel name or banner
  tagline. Viewers subscribe for your personality and stories, not your encode settings (save specs for benchmark
  titles; see [SEO.md](SEO.md)).
- **Conversational beats "tryhard gamer":** short phrases rooted in real late-night gaming culture (the *"one more game
  before bed"* loop) feel human and stand out next to generic `<Name>GamingYT` / `<Clan>OP` handles.

### Pre-flight collision audit (run before changing your handle)
Before locking a name, check all five:
1. **Exact `@handle` + YouTube Search (filtered by *Channel*):** dozens of micro-channels sharing a generic phrase
   (e.g. *"One More Match"*) make it hard to rank #1 for your own name; a slightly fresher twist (*"Second Last Game"*)
   lets you own Search Result #1 immediately.
2. **3-letter initials / acronym collision:** check whether your name's initials already belong to a large channel in
   your niche. If they do, **never** make a 3-letter monogram logo — always display your full name with an icon mark.
3. **Game titles, studio names & recurring bundles:** avoid names dominated by an active game title or major franchise
   event in search results.
4. **Unintended foreign or medical meanings:** check short prefixes/nicknames in global English and major languages so
   a shortened name doesn't read as a medical, political, or adult term abroad.
5. **Global English comprehension:** check whether an idiom is understood across North America, UK/Commonwealth, Europe,
   and Asia (3 crisp words beat hyphenated 4–5 word phrases).

---

## 2. Visual kit: bridging dark story games and bright co-op chaos

Variety gaming channels often play gritty, emotional single-player campaigns one night and loud co-op or sports games
the next. Neon arcade text everywhere clashes with cinematic story games; grimdark textures everywhere clash with co-op
comedy. Balance both:

| Asset | Studio spec (official) | What works across both AAA story & co-op |
|---|---|---|
| **Profile picture (YT Logo)** | PNG / static GIF, `≥ 98×98 px`, `≤ 4 MB` (`1024×1024` or `800×800` recommended; cropped to a **circle**) | Bold, flat **matte studio icon** (remove bubbly comic shine streaks) on a deep dark canvas (`#0B0E14`). **Zero tiny text** — test legibility at **`36×36 px`** (Shorts & mobile comments). Pull icon accent colors directly from your burned-subtitle speaker palette ([EDIT_STYLE.md](EDIT_STYLE.md)) so your avatar and in-video captions share one identity. |
| **Video watermark ("Side Logo")** | PNG / static GIF, **`150×150 px`** recommended (`512×512` PNG `< 1 MB` also accepted), `≤ 1 MB`, bottom-right of player; set Display time to **Entire video** | Use a **translucent frosted-white monochrome silhouette (~60–65% opacity)** with negative-space cutouts and a soft dark ambient shadow — **not** a full-saturation neon sticker. Test it over a dark horror/rain cutscene *and* a bright green sports pitch: frosted white looks cinematic and never pulls eyes away from emotional scenes. |
| **Channel banner** | `≥ 2048×1152 px`, `≤ 6 MB` (`2560×1440` recommended; keep all text + logo inside the centered **`1546×423 px` all-device safe zone**) | Set the channel title in **crisp pure white** on a clean dark studio background (keep brand accent colors inside the icon mark and subtle separator dots). Use a broad human tagline (`STORY • CO-OP • LATE NIGHT` + upload time pill), never encode specs (`4K60`). |
| **Horizontal OBS / intro lockups** | `2×` Retina transparent RGBA PNG (e.g. `~2600×640 px`) | Keep two versions: (1) color icon + pure-white title for co-op streams/end cards, and (2) all-white frosted monochrome for dark single-player story intros. Never slap your channel logo onto video thumbnails ([THUMBNAILS.md](THUMBNAILS.md) — thumbnails belong to the game + hook). |

---

## 3. Channel description (Customization → Profile → Description)

- Lead with **two plain sentences** naming what viewers get (story campaigns, couch 1v1s, online co-op with friends)
  and the spirit of the channel.
- Add your recurring players line (`🎮 …`) and upload cadence (`🕙 …`).
- **Studio validation trap:** never put `<` or `>` anywhere in the channel description (or video descriptions) —
  Studio's **Publish** button stays disabled. Use `•` or `→`.

---

## 4. Rebrand migration checklist

Changing branding in YouTube Studio (**Customization → Profile**) requires the **Channel Owner** account (managers
cannot publish profile/branding changes).

- **Rate limit (official):** YouTube allows **2 channel-name changes** and **2 `@handle` changes** within a 14-day
  window, and automatically holds your previous `@handle` reserved for **14 days** so old links redirect and you can
  revert if needed.
- **After publishing the new name & handle:**
  1. Update `handle` and channel name in `channel.json` and `RULES.md` (with the date).
  2. Bulk-replace the old `@handle` and channel `#hashtag` across existing public video descriptions
     (`studio_ops.py replace-desc`, dry run first; skip or note videos with active A/B tests if locked) and inside any
     metadata generator templates.
  3. Re-verify `https://www.youtube.com/@<NewHandle>` resolves cleanly in an incognito tab.
