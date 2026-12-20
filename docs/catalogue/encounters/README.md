# Encounter catalogue

This directory is the canonical readable reference for player-versus-environment encounters.

## Authoritative files

- `data/content/monsters.json` — 216 monsters across 12 zones: 144 normals, 48 elites and 24 bosses.
- `data/content/world_bosses.json` — the shared-map World Boss event contract: two UTC windows per day, five-minute qualification, one shared World HP bar and five tiers.
- `data/content/world_bosses.source_v1.json` — an untouched snapshot of the supplied export. The canonical copy normalizes two contradictory legacy fields in that export (`personal_scaling_rule` and the AssaultPower wording) to match its own final `no_personal_scaling`/fixed-World-HP model.
- `data/content/monsters.csv` — tabular export of the monster catalog for balancing and review.
- `data/content/monsters.validation.json` — the supplied validation report for the monster export.
- `data/content/loot_tables.json` — generated canonical combat reward tables for every catalog `loot_profile`, including resource/gold and rank-weighted equipment pools.
- [DROP_TABLES.md](DROP_TABLES.md) — generated review of every zone's monsters and effective drop tables (gold, materials, Sigils, trophies, gear with tier and roll floor). Regenerate with `python3 tools/drop_report.py`.
- `data/content/combat_balance.json` — generated equipment/monster progression anchors for all 12 zones; validation data, not runtime player power scores.

The JSON files are the runtime-oriented source for future Go content loading. The Markdown and CSV files are review formats; changing them does not change runtime content until the JSON is reconciled.

## Reading order

1. [Monster system handbook](MONSTER_SYSTEM.md) for rank rules, party scaling, abilities and validation boundaries.
2. [Monster catalog](MONSTER_CATALOG.md) for the complete zone-by-zone roster and numbers.
3. [World Boss system](WORLD_BOSS_SYSTEM.md) for scheduled public-map events, qualification, contribution and rewards.
4. [Legacy boss proposal](WORLD_BOSS_SYSTEM.md) only when tracing the superseded 36-spawn / hidden-drop proposal.

## Latest contract notes

- Normal monsters are solo-only. Elites and catalog bosses are solo-ready and optionally support parties of 2–6 using the catalog's party multipliers.
- World Bosses are a separate public event with two starts per UTC day (`00:00` and `12:00`), not the former 36-spawn daily rotation.
- World Boss contribution is server-verified damage to one fixed shared World HP bar. Personal scaling, World Integrity and Assault Power are not used by the final event model.
- Since supply, `data/content/monsters.json` has changed in three ways that [MONSTER_CATALOG](MONSTER_CATALOG.md) does not show: Hearthmeadow bosses retuned (decision 76), Hearthmeadow normals at 40% attack (decision 77), and every monster's `base_xp` multiplied by 0.6, with Mossback and Bramblehorn resized (decision 79).
- The supplied files are content canon, not proof that every zone, tier or reward is in the first external playtest. Activation remains an explicit release configuration decision.

## Generated combat loot and active first-region scope

All 12 zones now have resource/gold and equipment tables. Each zone has four normal, eight elite and seven boss equipment templates: normal rolls are 1% with the ordinary floor, elite rolls are 4–8% with an 82% floor (every zone now gives each monster its own named items and material table on the same curve; decisions 117, 118 and 120), and boss rolls are 10–20% (accessories half) with 88–90% floors. Tier-19/20 boss weapon uniques use a bounded 94% floor without extra hidden lines. Non-Hearthmeadow supplied monsters commonly share a zone/rank `loot_profile`, so that table represents the rank pool rather than attributing every item to one named monster.

`hearthmeadow` is the first active backend combat zone; the other eleven are open internally (decision 120), each behind the previous zone's final boss. Its starter resource/gold tables retain the canonical `fish_01`, `herb_01` and `herb_02` path into `recipe_food_01`, `recipe_potion_01`, and `recipe_potion_02`; normal and elite tables also award `hide_01` and `gem_01` (Quartz), while bosses award materially larger hide/Quartz yields. This keeps early Field Gear materials accessible without boss attendance while preserving bosses as the superior source. Its reviewed named target drops remain per-monster. Hearthmeadow is also the shared starter identity for the separate 10-region resource catalogue; combat zones and resource regions are deliberately different taxonomies. Generating later-zone content does not activate it; activation remains `Battle.ActiveZones` configuration.
