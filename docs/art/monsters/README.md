# First Forge — complete creature artwork

## Painted portrait completion — 2026-12-21

The current repaint covers 220 canonical identities: 144 normals, 48 elites, 24 zone bosses and four World Bosses. The first 108 paintings are preserved; the remaining 112 have been replaced with individually generated transparent paintings. See [current completion record](REMAINING_PAINTED.md). The older SVG and raster-export reports below describe previous artwork, not completion of this repaint.

## Historical SVG redraw — 2026-12-19 (decision 129)

All 220 masters in `svg/` were replaced with soft storybook portraits matching the equipment art: same IDs, filenames and titles. Generate with `python3 tools/monster_art.py` (from ad-system; `--out`, `--preview-dir`, `--only`); body plans and zone palettes are in `tools/monster_parts.py`. Gradients and clip paths are now allowed, and PNG exports are retired, so `validate.py` checks the SVGs only. The sections below describe the earlier flat-style set; its PNGs, render checks, roster sheets and bestiary are historical.

## Historical integration — 2026-12-18

All 220 SVGs are now exact-ID mapped and synchronized to frontend public assets. Portraits appear in active Farm combat, Sanctuary duels, boss cards and returned boss reports. Name-only aggregate Farm history remains text: no ambiguous name-to-ID guesses. Parent reran 115 tests and production build, all three art checks, and eight automatic mounted fixture checks. Author browser evidence includes three further desktop/mobile checks (11 total), with all 220 assets decoded. Isolated fixture only; no live account mutation or deployment. Independent integration review passed with no security or logic blockers. Temporary preview stopped after verification. `frontend-*.png` and `frontend-browser-verification.json` record evidence. Earlier artwork-only archive/gallery remain historical deliverables; no content activation implied.

**220 SVG masters; 880 transparent PNG exports; no missing identities.**

| Rank | Count |
|---|---:|
| Normal | 144 |
| Elite | 48 |
| Zone boss | 24 |
| World Boss | 4 |

Canonical source: `data/content/monsters.json` (216, zone bosses included) plus the four distinct identities in `world_bosses.json`. World Boss difficulty tiers are not duplicate illustrations. Superseded legacy boss lists are excluded. Exact IDs/names are preserved.

## Style and progression

Transparent 256×256 masters, warm #603d3c outlines and flat muted facets. Elites use heavier anatomy, armour, appendages and stance; bosses use dominant silhouettes and individual motifs. Zone themes progress from woodland creatures through quarry/coast/marsh and ancient archive/mountain forms to foundry, undead, overgrown, crystal, void and astral threats. Strength is a visual design judgment, not a numeric combat guarantee. No combat values changed.

## Browse

- `bestiary.html`: self-contained searchable gallery, zone/rank filters, light/dark toggle; all 220 images decoded and filters checked in browser.
- `roster-01-1.png` through `roster-13-1.png`: 37 bounded detail sheets covering every identity at enlarged and actual 40/64px sizes on light/dark surfaces.
- `rank-progression-1/2/3.png`: normal/elite/boss comparisons across all twelve zones.
- `boss-progression-1` through `-4.png`: all 28 boss identities.
- `progression-summary.png`: early/middle/final zone comparison.

## Verification

`python3 validate.py` checks all completed SVGs, exact canonical titles, safe primitives, dimensions, alpha PNG format and hash-bound browser render records. All 880 exports have nonzero coverage and zero edge clipping. `verification.json` records all 1,100 asset hashes, 220 distinct normalized geometry signatures and visual-review scope. Original six SVGs and 24 PNGs remain byte-identical to `remaining-selection.json` baseline. Every roster sheet and all three rank ladders were inspected; individual user approval is not inferred.

Two previously blocked generators were executed only after explicit user permission. One arbitrary minimum-shape assertion was removed; it was not a valid art-quality gate. The validator was extended to accept the already-approved safe polyline primitive. Subsequent full validation passed.

## Boundaries and packaging

Artwork only: no frontend wiring, content activation, gameplay change, service restart, commit or deployment. The full ZIP includes all masters, four PNG sizes, current previews/gallery, metadata, raster evidence and standalone validator. Original `monsters-batch-01.zip` remains a historical six-image archive. Historical selections have frozen statuses; `manifest.json` owns current completion.
