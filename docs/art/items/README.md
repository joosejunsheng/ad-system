# Item artwork — First Forge

## Soft storybook redraw — 2026-12-19 (decision 130)

All **241 item SVGs** are redrawn in the equipment style (decision 128) by `tools/item_art.py`, with the same IDs and filenames. That includes final art for the 33 Sigils and trophies that were placeholders. Materials share the equipment palettes of their tier: ores and bars match the metal, logs the wood, gems the jewellery stones.

**PNG exports are retired.** `png/`, `verification.json`, `render-checks-*.json`, `TRACKER.md` and the HTML sheets below describe the old art and are stale. `python3 validate.py` now checks the SVG masters only.

To change an icon, edit `tools/item_art.py`, then:
1. Run `python3 tools/item_art.py`. Add `--preview-dir DIR` to write per-family review sheets.
2. Run `python3 docs/art/items/validate.py`.
3. In ad-frontend, run `npm run items:sync` and `npm run items:check`.

Sections below are history.

## Boss Sigil and trophy placeholders — 2026-12-18 (decision 120)

The manifest now lists **241 items: 208 with final art and 33 placeholders** for the Sigils and trophies of Ironroot Quarry through Astral Wastes. Placeholders come from `tools/art_placeholders.py`, carry `art_status: "placeholder"`, have no PNGs, and are synced to the frontend like final art. The full list and replacement steps are in [`../MISSING_ART.md`](../MISSING_ART.md).

## Current cleanup revision — 2026-12-18

Active library: **208 SVGs and 832 PNGs**, including Aether Dust. Twelve obsolete name-based inventory IDs are retired, not merged; all canonical quantities remain unchanged. Eight unused legacy drawings are archived under `retired-art/`, not exported to the frontend. Parent verification: 107 frontend tests, build, both asset checks, and 17 mounted browser checks passed (208 item + 528 equipment SVGs decoded). Backend targeted disposable-PostgreSQL verification: 80 test/subtest passes plus inventory race test, vet and build. Live rollout has not occurred. The earlier 207-item overview/archive and evidence below describe the historical baseline, not the current cleanup revision.

## Historical 207-item baseline


207 defined non-equipment identities: 200 resources/products, one boss sigil, two trophies, three training emblems and the proposed Trade Writ. 205 new transparent SVGs; two existing potion illustrations preserved byte-for-byte. Every identity has 40/64/128/256 PNG exports (828 total). Prior equipment and potion assets unchanged (3,180 files checked).

All 207 SVGs are synchronized into `ad-frontend/public/items/materials/` through an exact-ID allowlist. Inventory/inspector, crafting, smelting, alchemy, gathering/Cooking/action outputs, shop, healing picker, combat loot/history/activity/settlement and boss sigil/trophy displays use ItemIcon. EquipmentIcon delegates the three emblems without modifying the 528-equipment map. Unknown/broken images retain safe fallback and reset on identity change.

## Verification

- All 207 SVGs and 828 PNGs verified; 207 unique color-independent geometry signatures. Nonzero raster coverage and zero edge clipping, with current SVG/PNG hashes bound to browser render evidence.
- All 21 detail sheets visually inspected at enlarged and actual 40/64px sizes. Twenty food illustrations refined to distinct vessels, compositions and serving arrangements; corrected exports and previews refreshed. `food-review-1/2.html/.png` show final dishes.
- 102 frontend tests and production build passed. SVG import validation rejects namespace-prefixed executable tags, namespace switches, external/encoded references, event attributes, CSS, entities and malformed markup; positive tests preserve legitimate legacy gradients/clipping. Independent remediation re-review passed with no blockers; 31 focused checks and both sync checks passed.
- 16 production-built isolated browser checks passed, including every 207 item and 528 equipment SVG decoding. This is real component testing with explicit fixture data and a real-API blocker, not live-account or progression testing.
- Desktop 1440px and narrow 390px inventory inspection: no horizontal overflow; all displayed images loaded. Temporary preview stopped.

## Identity and availability

Canonical catalogue labels identify illustrations; they do not replace runtime API names. In particular potion_02 remains Meadowleaf Elixir in runtime UI although the catalogue label differs. The two legacy potion SVG titles remain original visual-concept labels to preserve original bytes. Trade Writ artwork does not enable trading, payments or the proposed policy. Images do not activate future content or change stats/loot.

## Files and maintenance

`manifest.json` is current status; `selection.json` is a historical frozen selection and prior-hash snapshot. `verification.json` contains current asset hashes; `render-checks-*.json` bind render evidence. `TRACKER.md` lists every identity. `items.html` is a self-contained complete overview; `items-detail-1` through `-21` are bounded light/dark sheets. `frontend-browser-verification.json` records actual mounted checks; desktop/mobile screenshots show isolated test data.

After editing a master, regenerate its four PNGs and embedded previews, refresh hash-bound render checks and verification, then run `npm run items:sync`, `npm run items:check`, `npm run art:check`, `npm test` and `npm run build` from ad-frontend. `npm run art:preview` prints an isolated preview URL; append `?assets=1` for all-image decoding and stop it after verification. `python3 validate.py` checks this packaged artwork against its recorded hashes and raster evidence.

`items-complete.zip` is a standalone artwork/evidence archive, not the frontend source code. Local implementation only; no commit or deployment implied. Explicit individual user approval is not inferred from production completion.