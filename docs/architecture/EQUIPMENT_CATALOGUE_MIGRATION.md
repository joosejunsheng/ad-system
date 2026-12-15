# Equipment Catalogue Content Migration

**Status:** implemented content-migration contract; balance values remain proposed and must be tested before activation.

## Scope

The 20-tier catalogue contains 528 canonical templates:

- 280 predictable crafted templates (14 item types × 20 tiers),
- 20 legacy hidden-boss weapons,
- 228 monster target-farming templates across all 12 combat zones.

Every template has a stable `id`, an externally readable `equipment_code`, a fixed tier/base range, and a `roll_floor`. `amulet` remains the canonical identifier in data, API and UI.

The generated loot catalogue has one or more canonical table profiles for every catalog monster. Outside Hearthmeadow, supplied monsters commonly share a zone/rank profile, so those profiles expose the zone/rank pool rather than falsely claiming a particular individual monster owns an item. Hearthmeadow keeps its reviewed named-target tables.

## Safe application path

1. Deploy the code that can read `roll_floor` and can deserialize old frozen gear rules.
2. Deploy generated `equipment.json`, `loot_tables.json`, `combat_balance.json`, and readable catalogue tables together.
3. Restart the API so it loads immutable content once. Startup validates every referenced equipment template before it accepts combat traffic.
4. Enable zones explicitly through `Battle.ActiveZones`; generating a tier never activates it for players.

No database data migration is required for this content expansion. `cmd/migrate` remains schema-only and idempotent; it must not reroll, replace, or update `equipment_instances`.

## Existing instances and active runs

- Existing `equipment_instances.rolled_stats` remain authoritative. The stored value/range/quality is never recalculated from a newer template.
- Existing legacy +5 starter weapons still decode through the established legacy path.
- Frozen Farm snapshots serialize the roll-rule template indexes. Snapshots created before `roll_floor` existed deserialize a missing floor as the old global ordinary floor (75%); they do not gain elite/boss power and are not rejected.
- A newly dropped item uses the frozen rules in the run that rolled it. Content changes after Farm start affect only a later run.
- Equipment creation remains in the same settlement transaction as the Farm result. Replaying a settled request cannot create a second instance.

## Power and drop rules

- Normal pool: four templates per zone, 1% per-template base chance and ordinary 75% floor.
- Elite pool: eight templates per zone, 4–8% per-template base chance and 82% floor.
- Boss pool: seven templates per zone, 10–20% per-template base chance; accessories are half the corresponding chance. Boss ordinary pieces have 88–90% floor.
- Tier-19/20 boss weapon uniques use a bounded 94% floor. They retain the same stat-line count/rules as their tier; strength comes from availability and floor, not hidden extra lines.

The generator writes `combat_balance.json` and `docs/catalogue/tables/combat_balance.md`. The validator checks zone tier bands, increasing reference weapon/armour bases, rank HP/attack ordering, and all target-farming pool/rate invariants. These are safeguards against accidental curve regressions, not a declaration that the proposed balance is production-final.

## Rollback

Content rollback is safe only for future drops. Keep the old content bundle available, set the active-zone configuration back if needed, and restart the API. Do not mutate existing equipment instances or active-run snapshots to match an older catalogue.
