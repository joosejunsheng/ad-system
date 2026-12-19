# Zone 1 and zone 2 monster PNG replacements — 2026-12-19

User request: replace the unusable SVG monsters in the first two combat zones with generated images matching the approved painted inventory theme. This supersedes the SVG-only direction for these 36 identities, not the rest of the roster.

## Scope and identity

Hearthmeadow and Ironroot Quarry each contain 12 normal monsters, four elites and two bosses. IDs, names, ranks and families come from `data/content/monsters.csv`. The older art manifest abbreviates some Ironroot names; generation and the review fixture use the current canonical names without modifying gameplay content.

## Generation and files

Built-in image generation, one transparent PNG per monster. The exact 36 prompts and identities are in `zone-1-2-prompts.json`; output provenance is in `zone-1-2-generated.json`. Prompts request dimensional storybook shading, readable silhouettes, warm dark outlines and full creature cutouts. Woodland creatures characterize Hearthmeadow; ore, rivets and mining machinery characterize Ironroot. Elite and boss anatomy is more imposing. Visual motifs are art interpretations, not new abilities or lore.

Masters: `docs/art/monsters/svg/{monster_id}.png` (existing source directory supports both formats). Runtime copies: `ad-frontend/public/items/monsters/{monster_id}.png`. Original edited SVGs from both repositories are preserved in `archive/zone-1-2-svg-2026-12-19/{source,frontend}/` and removed from active lookup directories. Historical raster exports are not current masters.

`MonsterPortrait` and `MonsterIcon` now try the canonical SVG, then same-basename PNG, then the generic skull. Unknown IDs stay allowlisted, and changing monster ID resets loading state. No per-monster extension overrides. This shared component covers Combat, Sanctuary and boss displays.

## Verification

The development gallery at `ad-frontend/test/zone-monster-art.html` mounts the production component for all 36 monsters and reports decoded PNGs. `validate-zone-png.mjs` checks dimensions, RGBA headers, runtime equality, absent active SVGs and preserved archives. The normal monster sync check still covers the entire 220-monster roster.

Completed: all 36 generated portraits were visually reviewed in the browser, and 36/36 decoded through production `MonsterPortrait`. All 220 canonical source masters passed the updated mixed-format validator and the frontend synchronization check. All 36 runtime PNGs match their source bytes; all 72 SVG originals are archived outside active folders. The production build and nine existing monster-art tests passed after the fallback change; the sandbox emitted a non-fatal Vite websocket warning. Deployment and authenticated gameplay were not performed.
