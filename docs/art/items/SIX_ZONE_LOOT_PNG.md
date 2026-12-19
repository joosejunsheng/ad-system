# First-six-zone monster loot PNG artwork — 2026-12-19

## Scope and provenance

The six canonical zones are Hearthmeadow, Ironroot Quarry, Tideglass Coast, Thornwatch Marsh, Sunken Archive and Stormpeak Range. Selection follows each monster's `loot_profile` in `data/content/monsters.csv`, the actual `drops` and `equipment_drops` in `loot_tables.json`, and zone sigils and boss trophies in `boss_challenges.json`. Gold remains the existing currency display, not a new stack item.

There are 203 distinct item identities: 89 stack items and 114 equipment templates. Eighteen existing log/fish PNGs are reused. Built-in image generation supplies 185 new images (71 materials/sigils/trophies and 114 equipment icons), each under its canonical ID. No loot probabilities, quantities, recipes, names or gameplay are changed.

Full deduplicated selection: `six-zone-loot-roster.json`. Exact generation prompts: `six-zone-loot-prompts.json`. Output paths: `six-zone-loot-generated.json`. Prompts match the approved painted, rounded, dark-outlined fantasy art, with distinct material and monster-derived motifs. Equipment is shown without a wearer; all assets request transparent backgrounds and no labels or UI.

## Files and fallback

Item masters: `docs/art/items/svg/{id}.png`; runtime: `ad-frontend/public/items/materials/{id}.png`. Equipment masters: `docs/art/equipment/svg/{id}.png`; runtime: `ad-frontend/public/items/equipment/{id}.png`. The source folders retain their existing names and support both formats.

Newly replaced source/runtime SVGs are preserved under each art family's `archive/six-zone-loot-svg-2026-12-19/{source,frontend}/` directory (370 originals), then removed from active directories. Existing log/fish PNGs and their previous archives are retained.

`ItemIcon` already tries SVG → same-basename PNG → family icon. `EquipmentIcon` now follows the same sequence, ending at its slot icon. Canonical allowlists stay unchanged; no per-item extension overrides are needed. Identity changes reset the image attempt state.

## Status and verification

Complete locally. After the interruption, 163 completed outputs were recovered by matching their exact generation prompts; only the 22 missing icons were generated. No completed image was regenerated. All 185 new PNGs are installed and all 370 SVG originals are archived. The development gallery `ad-frontend/test/six-zone-loot-art.html` uses the production components and includes a zone filter.

Verification passed: all 203 PNG chunk checksums, source/runtime equality, absent active SVGs and archived originals; the 241-item source validator; full runtime synchronization for 241 items and 528 equipment templates; 16 focused item/equipment tests; and the production build. Browser review confirmed 203/203 decoded PNGs through the production components and visually inspected all six zone collections. Some generated assets retain faint edge halos; the completed images were preserved as requested. The build retains its existing bundle-size warning. No deployment or authenticated gameplay session was performed.

Recheck with `node docs/art/items/promote-six-zone-loot.mjs --check` from ad-system. Runtime checks are `node scripts/sync-items-art.mjs --check` and `node scripts/sync-equipment-art.mjs --check` from ad-frontend.

Before replacement: all 16 focused item/equipment tests and the 241-item source validator passed. The legacy equipment catalogue validator already fails on a stale art-manifest name for `gear_ironroot_quarry_normal_01_01`; this predates the PNG changes. Current loot selection and prompts use `equipment.json` names instead. The dedicated loot validator checks PNG chunk checksums and exact source/runtime equality independently of that old metadata.
