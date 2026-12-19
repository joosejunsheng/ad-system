# Log and fish PNG artwork — 2026-12-19

Scope: all 20 canonical wood IDs and all 20 fish IDs, using the approved glossy, dark-outlined cartoon inventory previews. Canonical names, item IDs, tiers and gameplay stay unchanged. The approved Amberwood preview maps to `wood_11`, its real catalogue identity; the two fish previews map to `fish_01` and `fish_02` without introducing the proposed preview names into gameplay.

## Generation

Built-in image generation produced each remaining item individually, referencing the approved Willow Log or silver-blue fish. Four approved images are reused. Shared prompt: one centered transparent inventory icon, dark outlines, chunky readable silhouette, glossy hand-painted shading, upper-left highlights, no text/UI/background. Each prompt names its canonical species and tier, requesting species-specific bark/leaves or fins/body shape; magical tiers reflect their names. Generated outputs and their canonical mappings are recorded in `log-fish-generated.json`.

## Runtime

Files live at `ad-frontend/public/items/materials/{id}.png`, with matching masters in `docs/art/items/svg/{id}.png` (the existing source folder supports both formats). `ItemIcon` retains the general SVG → same-basename PNG → generic family icon fallback. No per-item extension overrides are needed.

Old SVG files from both runtime and source folders are preserved under `archive/log-fish-svg-2026-12-19/{frontend,source}/`. The archive preserves pre-existing uncommitted SVG edits too. They are absent from active lookup folders. `promote-raster.mjs` performs guarded copying and archiving from the generated mapping.

## Review

Completed: browser fixture decoded 40/40 PNGs through production `ItemIcon`; all 241 source assets and frontend synchronization passed; six focused art tests and production build passed. The test run emitted a non-fatal sandbox websocket-listener warning. Authenticated gameplay and deployment were not performed.

`ad-frontend/test/log-fish-art.html` mounts all 40 production `ItemIcon` components and reports how many decode successfully as PNG after SVG failure. It is a development fixture, not a gameplay route. Source integrity and frontend byte equality are checked by the item validator and `npm run items:check`.
