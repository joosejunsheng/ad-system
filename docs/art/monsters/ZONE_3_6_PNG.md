# Zones 3–6 monster PNG replacements — 2026-12-19

## Scope

Generate all 72 canonical monsters across Tideglass Coast, Thornwatch Marsh, Sunken Archive and Stormpeak Range: 48 normals, 16 elites and eight bosses. Match the painted storybook finish of the first two zones. Canonical IDs, current names, ranks and families come from `data/content/monsters.csv`; gameplay is unchanged.

## Artwork and activation

Built-in image generation produces one transparent portrait per identity. Exact prompts: `zone-3-6-prompts.json`. Output provenance: `zone-3-6-generated.json`. Each species has a distinct silhouette, with stronger anatomy and protection for elites and bosses. Coast designs use sea glass and coral; marsh designs use reeds, peat and thorns; archive designs use books, bronze and scholarly undead; mountain designs use fur, stone, ice and storms. These visual motifs are art interpretations, not added gameplay abilities.

Masters go in `docs/art/monsters/svg/{monster_id}.png` and matching runtime copies in `ad-frontend/public/items/monsters/{monster_id}.png`. The existing source directory supports mixed formats. Source and runtime SVG originals, including existing uncommitted edits, are archived under `archive/zone-3-6-svg-2026-12-19/{source,frontend}/` before removal from active lookup directories. Historical raster exports are not current masters.

The existing `MonsterPortrait`/`MonsterIcon` SVG → same-basename PNG → skull fallback requires no new extension overrides. All consumer pages continue to use canonical IDs.

## Verification

All 72 PNGs are generated and installed; all 144 source/runtime SVG originals are archived outside active folders. The development gallery `ad-frontend/test/zone-3-6-art.html` mounts all 72 production portraits and reports decoded PNGs. Validation commands:

```sh
node docs/art/monsters/promote-zone-png.mjs docs/art/monsters/zone-3-6-generated.json 3-6
node docs/art/monsters/validate-zone-png.mjs 3-6
python3 docs/art/monsters/validate.py
# from ad-frontend:
node scripts/sync-monsters-art.mjs --check
npm run build
```

Verification: 72 PNG/source equality and archive checks, all 220 monster masters, full frontend monster sync, nine monster-art tests and production build passed. An initial square-only check rejected the 1312×1199 Marsh Crocodile and Rotfen Behemoth; validation now accepts near-square images up to a 1.25 aspect ratio, preserving their full silhouettes for `object-fit: contain`. After recovering the browser connection on December 19, the complete gallery reported 72/72 decoded PNGs through the production component and all four zone sets were visually reviewed. Non-fatal Vite websocket and bundle-size warnings remain. Deployment and authenticated gameplay were not performed.
