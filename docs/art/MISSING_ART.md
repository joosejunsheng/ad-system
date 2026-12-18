# Missing art

Updated 2026-12-18 (decision 120). Everything the game shows with an icon was audited against the frontend art manifests (`item-art.json`, `equipment-art.json`, `monster-art.json`); every mapped file exists.

| Kind | In content | Final art | Placeholder | No art |
|---|---:|---:|---:|---:|
| Items (resources, food, potions, bars, Sigils, trophies, emblems, Trade Writ, Aether Dust) | 241 | 208 | 33 | 0 |
| Equipment templates | 528 | 528 | 0 | 0 |
| Monsters (216 catalogue + 1 Training Grounds mock) | 217 | 216 | 0 | 1 |

Placeholders are drawn by `tools/art_placeholders.py` (shapes only: the art validator allows no text) and synced like final art. Sigils are zone-tinted boss tokens with one rim stud per zone number; trophies are zone-tinted plaques with one bar (first boss) or two bars (final boss). Each is listed in `docs/art/items/manifest.json` with `art_status: "placeholder"` and no PNGs. To replace one, overwrite its SVG in `docs/art/items/svg/`, update its manifest row, add PNGs, and run `node scripts/sync-items-art.mjs` in ad-frontend; the script never overwrites an item whose status is not `placeholder`.

## Items with placeholder art (33)

| Zone | Boss Sigil | First-boss trophy | Final-boss trophy |
|---|---|---|---|
| Ironroot Quarry | `sigil_ironroot_quarry` | `trophy_quarry_king_core` Quarry King Core | `trophy_deep_maw_fang` Deep Maw Fang |
| Tideglass Coast | `sigil_tideglass_coast` | `trophy_salt_leviathan_scale` Salt Leviathan Scale | `trophy_glass_reaper_shard` Glass Reaper Shard |
| Thornwatch Marsh | `sigil_thornwatch_marsh` | `trophy_bog_hydra_fang` Bog Hydra Fang | `trophy_thorn_king_crown` Thorn King Crown |
| Sunken Archive | `sigil_sunken_archive` | `trophy_black_tome_page` Black Tome Page | `trophy_drowned_librarian_key` Drowned Librarian's Key |
| Stormpeak Range | `sigil_stormpeak_range` | `trophy_storm_crown_shard` Storm Crown Shard | `trophy_white_death_frost_core` White Death Frost Core |
| Obsidian Foundry | `sigil_obsidian_foundry` | `trophy_world_anvil_fragment` World Anvil Fragment | `trophy_cinder_emperor_ember` Cinder Emperor Ember |
| Moonveil Necropolis | `sigil_moonveil_necropolis` | `trophy_pale_regent_sceptre` Pale Regent's Sceptre | `trophy_moon_eater_eye` Moon Eater Eye |
| Verdant Expanse | `sigil_verdant_expanse` | `trophy_root_king_heartwood` Root King's Heartwood | `trophy_verdant_maw_tusk` Verdant Maw Tusk |
| Crystal Rift | `sigil_crystal_rift` | `trophy_crystal_king_prism` Crystal King's Prism | `trophy_rift_sovereign_core` Rift Sovereign Core |
| Voidborne Citadel | `sigil_voidborne_citadel` | `trophy_null_commander_banner` Null Commander's Banner | `trophy_void_herald_horn` Void Herald's Horn |
| Astral Wastes | `sigil_astral_wastes` | `trophy_astral_devourer_maw` Astral Devourer's Maw | `trophy_last_star_ember` Last Star Ember |

Sigils are named "<Zone> Boss Sigil".

## No art at all (1)

- `training_grounds_mock_01_mossrat` — the Training Grounds mock monster, development only (`mock_monsters.json`); it shows the default monster icon.

## Art that exists but is out of date

- Creature art records in `docs/art/monsters/` (tracker, bestiary, manifest) still use the old one-word names for the 132 normals renamed in decisions 118 and 120. The images are keyed by monster ID, so the game shows the right picture; only the record captions are stale.
- The 209 zone gear pieces renamed in decisions 118 and 120 keep their art (keyed by template ID); the equipment art records still show the old placeholder names.

## No art slot in the game

Zones have no per-zone picture (the world map is one shared background), and skills use the interface's own symbols, so neither is missing art.
