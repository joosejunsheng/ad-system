# Encounter catalogue

This directory is the canonical readable reference for player-versus-environment encounters.

## Authoritative files

- `data/content/monsters.json` — 216 monsters across 12 zones: 144 normals, 48 elites and 24 bosses.
- `data/content/world_bosses.json` — the shared-map World Boss event contract: two UTC windows per day, five-minute qualification, one shared World HP bar and five tiers.
- `data/content/world_bosses.source_v1.json` — an untouched snapshot of the supplied export. The canonical copy normalizes two contradictory legacy fields in that export (`personal_scaling_rule` and the AssaultPower wording) to match its own final `no_personal_scaling`/fixed-World-HP model.
- `data/content/monsters.csv` — tabular export of the monster catalog for balancing and review.
- `data/content/monsters.validation.json` — the supplied validation report for the monster export.
- `data/content/loot_tables.json` — canonical per-`loot_profile` reward tables. The active Emberwood Fringe normal and elite profiles are populated with canonical resource IDs; boss rewards remain a separate future contract.

The JSON files are the runtime-oriented source for future Go content loading. The Markdown and CSV files are review formats; changing them does not change runtime content until the JSON is reconciled.

## Reading order

1. [Monster system handbook](MONSTER_SYSTEM.md) for rank rules, party scaling, abilities and validation boundaries.
2. [Monster catalog](MONSTER_CATALOG.md) for the complete zone-by-zone roster and numbers.
3. [World Boss system](WORLD_BOSS_SYSTEM.md) for scheduled public-map events, qualification, contribution and rewards.
4. [Legacy boss proposal](BOSSES_LEGACY.md) only when tracing the superseded 36-spawn / hidden-drop proposal.

## Latest contract notes

- Normal monsters are solo-only. Elites and catalog bosses are solo-ready and optionally support parties of 2–6 using the catalog's party multipliers.
- World Bosses are a separate public event with two starts per UTC day (`00:00` and `12:00`), not the former 36-spawn daily rotation.
- World Boss contribution is server-verified damage to one fixed shared World HP bar. Personal scaling, World Integrity and Assault Power are not used by the final event model.
- The supplied files are content canon, not proof that every zone, tier or reward is in the first external playtest. Activation remains an explicit release configuration decision.

## Active first-region loot

`emberwood_fringe` is the currently active backend zone. Its 12 normal monsters use `emberwood_fringe_normal_loot` (2–4 gold plus chances for `fish_01` and `herb_01`); its four elites use `emberwood_fringe_elite_loot` (8–12 gold plus `fish_01`, `herb_01`, and `herb_02`). These inputs reach the implemented `recipe_food_01`, `recipe_potion_01`, and `recipe_potion_02` craft path. The two catalog bosses deliberately have no table yet, because boss reward policy remains out of this starter slice.
