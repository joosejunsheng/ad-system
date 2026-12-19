# Equipment artwork — First Forge

## Current PNG replacements

The first six zones' loot now uses generated PNGs ([record](../items/SIX_ZONE_LOOT_PNG.md)). Starter gear, the three emblems and the first three recipe tiers follow [STARTER_CRAFTED_PNG.md](STARTER_CRAFTED_PNG.md). For crafted equipment, the user's current direction is one shared silhouette per slot with material colors and small details distinguishing tiers; this supersedes the earlier distinct-geometry rules below. Active masters may be SVG or PNG, and runtime components try SVG then the same-basename PNG. Archived SVGs and older raster exports preserve the previous artwork.

The user approved the storybook medieval direction of the original Copper Sword/Axe/Dagger samples. This is the tracked production art collection for the canonical equipment catalogue, not a separate set of gameplay items.

## Current batch and cumulative coverage

Batch 06 completes canonical entries 331–528: the remaining Quarry set and ten further zone families through Astral Wastes.

- Batch 06: **198 new SVG masters and 792 transparent PNGs**, at 40/64/128/256px.
- Cumulative: **528 / 528 illustrated (100%)**, **2,112 PNG exports**, **zero missing illustrations**.
- **209 entries retain placeholder names and provisional collectible identities.** Their illustrations are complete, not their naming/design approval. Canonical IDs and names remain unchanged.
- All previous 330 SVGs and 1,320 PNGs were hash-checked unchanged; all 528 have distinct normalized geometry signatures.
- Three original drawings explicitly user-approved; 525 await individual review.
- All 528 SVGs are bundled in the frontend, allowlisted by canonical ID and verified decoding in a built real-component fixture. This is local integration, not deployment or new content availability.

Earlier previews/archives remain historical deliverables. Selection snapshots contain selection-time states; use the manifest for current state. No gameplay abilities, balance, acquisition or runtime activation changed.

## Frontend integration

`ad-frontend/src/shared/equipment/EquipmentIcon.tsx` is shared by inventory tiles, inspector, equipped slots, crafting recipes/results, shop catalogue/confirmation/receipt, combat reports/activity/settlement and boss equipment displays. Unknown IDs, emblems outside this catalogue and failed image loads retain safe slot-icon fallbacks. Identity changes reset failed-image state. Consumable/material art remains separate.

From `ad-frontend`, run `npm run art:sync` after editing masters, then `npm run art:check`, `npm test` and `npm run build`. Sync preflights the entire source set before copying and checks byte equality. Runtime paths are `/items/equipment/<canonical-id>.svg`.

`npm run art:preview` builds an isolated fixture without contacting the game API. Append `?assets=1` to its printed URL and read `window.equipmentArtTestResults`: six checks passed, including all 528 actual SVGs decoding. Desktop 1440px and narrow 390px inventory screenshots are saved here; no horizontal overflow. This does not claim live-account or natural-progression testing. Stop the temporary preview after use.

## Tracking

- `manifest.json`: all 528 IDs in canonical catalogue order, with distinct art/review/integration status fields.
- `TRACKER.md`: readable full-catalogue checklist, including links to finished SVGs.
- `verification.json`: ID coverage, actual counts and asset SHA-256 hashes.
- `render-checks-*.json`: browser raster evidence; corrections supersede earlier records by ID and size.
- `validate.py`: read-only coverage/file/PNG-dimension/alpha-channel checks against the current canonical catalogue. Run `python3 docs/art/equipment/validate.py --expected-complete 528` from the ad-system root for this milestone.

Do not count image sizes, sample copies, style sheets or repeated instances as additional templates. When the catalogue changes, reconcile by immutable ID rather than shifting existing mappings by index. Future batches must update the manifest, render evidence, tracker and verification together. Never mark user approval or runtime integration from file existence alone.

## Art rules

Transparent 256×256 editable SVGs, warm dark `#603d3c` contours, flat material facets and restrained wear. Outer outlines are about 4.5 units, inner accents about 3–4 units. No baked tile, label, rarity frame or glow. Icons must remain distinguishable at 40px, with larger 64px inventory/inspector checks.

Copper uses warm peach/ochre and oxblood leather. Tin uses muted silver/green-grey metal and sage bindings. Willow is warm wood; birch is pale bark with restrained dark marks. Tier-2 weapons change silhouette/construction as well as palette. Quartz has simple pale facets. Gloves are a left/right pair; earrings are illustrated as a pair within one canonical template.

These visual material treatments are illustration decisions, not new stats, abilities or rarity rules. Expand material and silhouette vocabulary deliberately rather than mass-recolouring a generic icon.

Iron uses angular ridges and overlapping plates; coalstone uses chamfered slab shapes, warm clamps and restrained seams; silver uses fluting, leaf-shaped blades and curved guards. Pine, oak and maple staves have different head structures. Agate, jasper and carnelian use banded oval, faceted hexagonal and teardrop stones. Hidden weapons have individual briar, tooth/leaf and well-pulley motifs, without implying new gameplay powers.

Batch 03 adds scalloped solar gold, articulated cobalt, rounded riveted nickel, angular charcoal chromite and ribbed pale titanium. The six special weapons use antler, marsh-lily, bell, ashen blade, nautical and crown-and-seal identities. These are visual designs, not new weapon abilities.

Batch 04 adds swept Mithril, buttressed Adamant, crescent Mooniron, radial Sunsteel, segmented Voidiron and star-faceted Astralite. Special motifs include amber/tassel, fool/bell, hunting crescent, dark crown-limbed bow and toothed ring-mouth staff. Sunless Crownblade remains a bow despite its name. These are visual identities, not ability implementations.

Batch 05 adds ridged Dragonite, cathedral Godglass, swept Aetherium and branching Worldheart, alongside individually themed hide, bark, antler and pantry loot. Parent visual review corrected Worldheart Axe placement, the Godglass Dagger silhouette, necklace/earring open paths and a provisional bow detail; affected rasters/previews were regenerated before verification.

Batch 06 adds zone-specific utility, elite and boss silhouettes. Visual review corrected filled necklace cords in three new amulets; affected SVGs, rasters and previews were refreshed before synchronization.

### Ore ladder (decision 128)

Every crafted slot for tiers 1–10 (weapons, shield, armour and jewellery) uses the soft storybook style instead of flat facets: thick `#6b2a35` burgundy outlines (7 units), rounded shapes, upper-left light with linear-gradient shading and highlight strokes, slate or oxblood straps, ivory trims and dusty-rose gems. Each tier takes its metal, wood (bow, staff) and gem (staff head, jewellery) colours and adds one small cumulative detail; nothing glows and tier 10 stays modest. Generated by `tools/equipment_metal_ladder.py`. The 21 Hearthmeadow drops (19 monster drops, `hidden_01`, `hidden_02`) use the same style with their monster motifs and hide, fur, bark, moss, canvas, stone and green-gem materials, generated by `tools/equipment_hearthmeadow_drops.py`. Crafted tiers 11–20 add one material emblem each and fins from tier 15. Zone and hidden boss drops come from `tools/equipment_zone_drops.py`: zone palette, drop-only weapon, shield and helm shapes picked from the item's name (`tools/equipment_drop_shapes.py`), ornament that rises with region and rank, a name-keyword emblem (`tools/equipment_motifs.py`), and for bosses darker metal and spikes (no background halo). All 528 icons now use this style. PNG exports are deprecated and no longer produced.

## Previews

- `batch-06.html`: all 198 final illustrations, provisional identities labeled.
- `batch-06-detail-1` through `-20` (`.html` / `.png`): every new item enlarged and at actual 40/64px light/dark sizes.
- `batch-06-checklist.md`, `batch-06-verification.json`: per-template completion and verification.
- `frontend-browser-verification.json`: mounted checks and 528 real-asset decode results.
- `frontend-inventory-desktop.png`, `frontend-inventory-mobile.png`: real components with explicit isolated fixture data.

- `batch-05.html` / `.png`: all hundred new illustrations; placeholder identities labeled provisional.
- `batch-05-detail-1` through `-10` (`.html` / `.png`): enlarged and actual-size light/dark examples.
- `batch-05-special.html` / `.png`: five endgame hidden-boss weapons.
- `batch-05-checklist.md`, `batch-05-verification.json`: individual checks, provisional IDs and hash evidence.
- `batch-04.html` / `.png`: all eighty new icons.
- `batch-04-detail-1` through `-8` (`.html` / `.png`): enlarged and actual 40px light / 64px dark examples.
- `batch-04-special.html` / `.png`: five new hidden-boss weapons.
- `batch-04-checklist.md`, `batch-04-verification.json`: individual completion and hash evidence.
- `batch-03.html` / `.png`: all eighty new icons.
- `batch-03-detail-1` through `-8` (`.html` / `.png`): ten icons per sheet, enlarged and actual 40px light / 64px dark exports.
- `batch-03-special.html` / `.png`: the six new hidden-boss weapon designs.
- `batch-03-checklist.md`, `batch-03-verification.json`: individual completion and asset/hash evidence.
- `starter-weapons.html` / `.png`: Copper Sword, Willow Bow and Willow Staff, including 64px light/dark previews.
- `batch-01.html` / `.png`: the original twenty templates with 40px light/dark previews.
- `batch-02.html` / `.png`: overview of the fifty new templates.
- `batch-02-detail-1` through `-5` (`.html` / `.png`): ten icons per sheet, enlarged plus actual 40px light / 64px dark exports.
- `batch-02-checklist.md`: all fifty entries individually checked.
- `batch-02-verification.json`: batch counts, prior-asset preservation, and new asset hashes.
- `batch-02-selection.json`: immutable selection-time snapshot; pending statuses there are historical, not current status. Use the manifest for current status.

HTML previews are self-contained and require no game server. The whole-sheet screenshot was resized to its actual content height to avoid cropping. All 2,112 final PNGs were rasterized in Chromium; coverage is nonzero and no painted pixels touch the canvas edges. Every completed icon has been visually inspected, including left/right glove pairs. Batch 02–06 render records bind both SVG and PNG bytes to their checks using SHA-256 hashes. Original SVGs are the editable masters; after changing one, regenerate its PNGs and embedded previews, rerun raster checks, and refresh verification hashes.
