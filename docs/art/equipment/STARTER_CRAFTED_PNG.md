# Starter and first-three-tier crafted PNG artwork — 2026-12-19

## Scope and direction

Replace 42 recipe equipment identities from tiers 1–3 and the three starter emblems. The default starter weapon is `gear_sword_01` (Copper Sword), so this batch also updates the beginner weapon. The set includes the tier-matched Willow/Birch/Pine bows and staves and Quartz/Agate/Jasper jewellery. Canonical IDs, names, starter grants, stats and recipes are unchanged.

User direction: crafted equipment keeps one design per slot; material colors and small details distinguish the tiers. Generate 14 base slot designs and three emblems with built-in image generation, then derive the 28 tin/iron-tier variants by editing the corresponding base image. Preserve silhouette, framing and construction. This supersedes the old SVG rule requiring different construction at every tier.

Exact selection and prompts are in `starter-crafted-roster.json` and `starter-crafted-prompts.json`; final output provenance is `starter-crafted-generated.json`. Copper is warm reddish metal; tin is pale silver with a sage cast; iron is darker cool steel. Wood and gemstones change to their canonical tier's materials. Emblems represent Vitality (Bulwark), Wisdom (Ward), and Luck (Fortune).

## Installation

Equipment masters: `docs/art/equipment/svg/{id}.png`, runtime copies: `ad-frontend/public/items/equipment/{id}.png`. Emblem masters: `docs/art/items/svg/{id}.png`, runtime copies: `ad-frontend/public/items/materials/{id}.png`. Preserve all 90 original source/runtime SVGs under each family's `archive/starter-crafted-svg-2026-12-19/{source,frontend}/` directory, removing them only from active directories. Existing `EquipmentIcon` handles SVG → same-basename PNG → slot icon, including emblems; no extension overrides are required.

Promotion/check tool: `promote-starter-crafted.mjs`. Comparison gallery: `ad-frontend/test/starter-crafted-art.html`, showing each slot's three tiers together through the production component.

## Status and verification

All 45 PNGs are installed and all 90 source/runtime SVG originals archived. The batch comprises 17 base designs/emblems and 27 reference-based variants from the built-in image tool, plus one user-authorized local recolor. The image service rejected the Pine Bow twice; the user explicitly approved local recoloring of the Willow Bow. `recolor-pine-bow.py` performs that deterministic material edit with unchanged dimensions and byte-identical alpha. Its derived output is saved in `derived/gear_bow_03.png`. An initial hue-only recolor affected wood shadows; the final pass restricts the iron tint to feathered fitting regions.

Verification passed: all 45 PNG chunk checksums, source/runtime equality, active-SVG absence and 90 archived originals; 241-item source validation; complete 528-equipment and 241-item runtime synchronization; all 16 focused item/equipment tests; and browser 45/45 PNG loads through the production EquipmentIcon, including all three emblems. The complete side-by-side tier gallery was visually reviewed.

The production build was attempted but failed in unrelated in-progress dashboard work: TS1261 (`AwaySummary.ts` / `awaySummary.ts` casing resolution) and TS2693 (type used as a value). No source-code changes from this art batch caused those imports. The earlier equipment-catalogue validator's stale-name mismatch remains a known baseline limitation; this batch has independent PNG and archival checks. Nonfatal Vite websocket sandbox warnings occurred during the passing tests. No deployment or authenticated gameplay check was performed.
