# Missing art

Updated 2026-12-19 (decision 130). Everything the game shows with an icon was audited against the frontend art manifests (`item-art.json`, `equipment-art.json`, `monster-art.json`); every mapped file exists.

| Kind | In content | Final art | Placeholder | No art |
|---|---:|---:|---:|---:|
| Items (resources, food, potions, bars, Sigils, trophies, emblems, Trade Writ, Aether Dust) | 241 | 241 | 0 | 0 |
| Equipment templates | 528 | 528 | 0 | 0 |
| Monsters (216 catalogue + 1 Training Grounds mock) | 217 | 216 | 0 | 1 |

The 33 Boss Sigil and trophy placeholders from decision 120 (Ironroot Quarry through Astral Wastes) were replaced with final art on 2026-12-19, when all 241 item icons were redrawn by `tools/item_art.py` (decision 130). To change an item icon, regenerate or edit its SVG in `docs/art/items/svg/`, then run `npm run items:sync` in ad-frontend. The sync overwrites every mapped item, whatever its manifest status.

## No art at all (1)

- `training_grounds_mock_01_mossrat` — the Training Grounds mock monster, development only (`mock_monsters.json`); it shows the default monster icon.

## Art that exists but is out of date

- Creature art records in `docs/art/monsters/` (tracker, bestiary, manifest) still use the old one-word names for the 132 normals renamed in decisions 118 and 120. The images are keyed by monster ID, so the game shows the right picture; only the record captions are stale.
- The 209 zone gear pieces renamed in decisions 118 and 120 keep their art (keyed by template ID); the equipment art records still show the old placeholder names.

## No art slot in the game

Zones have no per-zone picture (the world map is one shared background), and skills use the interface's own symbols, so neither is missing art.
