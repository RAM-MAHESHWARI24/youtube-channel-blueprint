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
├── People/             reference crops of each person (private!), cutouts
├── rendered_png/       lossless masters (gitignored)
└── <Game>/
    ├── *.jpg           final 16:9 uploads
    ├── templates/      HTML sources
    └── assets/         official logos, key art, screenshots (reuse them for every video of that game)
```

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
