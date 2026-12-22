# Thumbnails: HTML/CSS → 1280×720 JPG

Every thumbnail is a small HTML page rendered by headless Chromium (Playwright). Why:
- **Deterministic and editable**: change one word, re-render; the source is in git.
- **No AI distortion**: real frames, official logos, real fonts. Faces are never generated or stretched.
- **Cheap A/B sets**: YouTube's "Test & compare" takes 3 variants; make them from one spec file.

```bash
python ../yt-toolkit/thumbnails/make_ab_thumbs.py data/thumb_specs_<video>.json
```
Each spec entry (see `templates/thumb_spec.example.json`): `name`, `game_dir`, `frames` (copied into
`Thumbnails/<Game>/assets/screenshots/`, namespaced per thumbnail), `html` (use `{{S}}/<frame>`), `css`.
Output: `Thumbnails/<Game>/templates/<name>.html` → `Thumbnails/rendered_png/<name>.png` → `Thumbnails/<Game>/<name>.jpg` (q95).

## Folder layout (in your channel repo)
```
Thumbnails/
├── INDEX.md            every thumbnail made / uploaded / A/B tested (keep unused variants: your swap pool)
├── People/             small curated reference crops of each person (private!; gitignore `People/candidates/` dumps)
├── rendered_png/       lossless masters (gitignored — never force-add)
└── <Game>/
    ├── *.jpg           final 16:9 uploads (~200–500 KB at 1280×720 q95)
    ├── templates/      HTML sources
    └── assets/         official logos, key art (gitignore raw 4K `src/` dumps and per-variant `__bg.png` cutouts)
```

> **Git hygiene warning:** Never bypass `.gitignore` with `git add -f` on raw 4K frame captures, `rendered_png/`
> masters, `People/candidates/` contact sheets, or duplicated multi-megabyte `__bg.png` cutouts. One channel grew its
> private git repo past **900 MB in `Thumbnails/` alone** in a week doing that. Keep heavy source frames and lossless
> intermediates in your external media folder or gitignored; commit only HTML templates, `INDEX.md`, reusable logos,
> and final compressed `.jpg` uploads.

## Rules that worked
- **A/B set = 1 polished standard + 2 bold creative.** Name them `_a_standard`, `_b_creative`, `_c_creative`.
- **Official game logo + key art** (store page / press kit), saved once under `<Game>/assets/` and reused. Note the
  font pairing per game in your RULES.md (e.g. Anton + Bebas Neue).
- **Faces come from that stream's own frames**, picked by the human. `face_candidates.py` makes timestamped
  sheets of a cam box every N seconds so they can choose; `cutout.py` makes sticker cutouts (rembg).
- **Identify people against `People/` reference crops, never by screen side.**
- Facecams are 1:1, scaled **down** only (`object-fit: cover`, equal width/height, `border-radius: 50%`).
- **Safe zone:** nothing important at bottom-right (x > 1090, y > 630): YouTube's duration badge sits there.
- Check every thumbnail at phone size (~240×135) before upload.
- Specs (official, checked Dec 2026): 16:9, JPG/PNG, min 640 px wide, 3840×2160 recommended, **50 MB** limit
  (was 2 MB until 2025). JPG q95 looks the same as PNG after YouTube re-compresses it, at ~1/5 the size.
  Don't upscale small images to hit 4K.

## More rules from real sets
- **Faces small or absent.** Either no face (dramatic key art, a boss, a split) or a crisp framed cam inset / cutout
  at a sensible size. A giant face cutout distracted more than it sold.
- **Real reaction frames from the payoff** (the summit, the save, the K.O.), picked by the human from
  `face_candidates.py` sheets. Place each person where their cam was on stream (left player left).
- **Per-episode faces:** cut facecams from *that* episode's frames and update the `EP-n` pill. Reuse another episode's
  face only when this one's cam is washed out.
- **Look at the competition first:** a reference sheet of the top ~20 thumbnails for the game shows the genre's style
  (e.g. a tilted logo on a dark glow). Save it in `Thumbnails/<Game>/assets/reference/`.
- **One focal point, 0–4 words**, never text over eyes. Read it at ~240×135 before upload.
- Log every set in `Thumbnails/INDEX.md`, and **record the A/B winner** when the test ends.

## Rendering gotchas
- CSS `-webkit-text-fill-color: transparent` (gradient text) together with `-webkit-text-stroke` renders black or
  invisible letters in Chromium. Use a solid fill + `-webkit-text-stroke: 8px #000; paint-order: stroke fill;`.
- Wait for fonts before the screenshot (`document.fonts.ready`, then ~350 ms).
- Pillow `ImageDraw` shapes with a semi-transparent fill **replace** the alpha underneath instead of blending: blend
  colours yourself and draw opaque.
- Render at 1280×720 while your face crops are ~300 px; a 4K render would upscale the faces and soften them. Capture
  bigger crops (from 1440p/4K frames) before moving templates to 4K.
- Look at every rendered JPG, HUD PNG and banner before upload. Automated checks don't see a washed-out pill or a clipped logo.
