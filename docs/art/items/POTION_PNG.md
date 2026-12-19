# Starter potion PNG replacement — 2026-12-19

The three Hearthmeadow starters now use generated transparent PNGs: `potion_01` Dewmint Tonic (cyan), `potion_02` Meadowleaf Elixir (green), and `potion_03` Bitterroot Draught (purple). Names, IDs and effects are unchanged. Other potions retain their current illustrations.

Generated using the built-in image tool and the approved green bottle as style reference. Prompt: single centered corked glass bottle, thick dark outlines, chunky readable silhouette, glossy hand-painted cartoon shading, three-quarter angle, transparent margins, no text or UI. Dewmint uses mint-cyan liquid and a mint sprig; Bitterroot uses amethyst liquid and a root charm. Meadowleaf reuses the approved green preview.

Runtime files: `ad-frontend/public/items/materials/potion_01.png` through `potion_03.png`. Matching source PNGs live in this directory's `svg/` source folder, which now supports both formats. The item manifest retains stable SVG lookup paths; ItemIcon tries that path, then the same basename with `.png`, then the existing family icon. There are no item-specific extension overrides.

The replaced SVGs, including existing uncommitted edits, are preserved separately under `archive/potion-svg-2026-12-19/frontend/` and `source/`. They are removed from served/source lookup locations so PNG fallback is exercised. Art sync accepts PNG when SVG is absent and verifies copied bytes.

Verification: production build and nine focused art tests passed; 241-source synchronization check passed. Vite test startup emitted a sandbox WebSocket permission warning despite passing tests. Generated previews were visually reviewed; authenticated browser verification was not performed.
