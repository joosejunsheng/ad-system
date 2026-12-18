# Aetherdungeon design library

This folder contains the product requirements and proposed level 1–99 content for a desktop-browser idle MMO built by its creator with AI assistance. Aetherdungeon is the folder name and a working project label, not a confirmed game title.

## Read first

- [Development plan](../README.md): phases, first-playtest scope, and immediate next tasks.
- [Progress tracker](../PROGRESS.md): current handoff, task status, and chronological work log.
- [Product requirements](PRD.md): confirmed experience, scope, and acceptance criteria.
- [Decision record](DECISIONS.md): confirmed choices, revisions, and unresolved questions.
- [Progression and economy](gameplay/PROGRESSION.md): independent skill levels, item caps, enhancement rules, and paid trade permissions.
- [Equipment crafting](gameplay/EQUIPMENT_CRAFTING.md): Field Gear's direct-material rules, standalone Smelting, and the later crafting hierarchy.
- [Idle timing architecture](architecture/IDLE_TIMING.md): proposed timestamp-based settlement, concurrency rules, and shared-event scheduling.
- [Starweaving](gameplay/STARWEAVING.md): the constellation skill, its permanent bonuses, and proposed numbers.
- [Armour and amulet stat lines](gameplay/ARMOUR_STATS.md): defense lines for the five armour slots, the amulet's mixed lines, odds and ranges per tier.
- [Weapon stat lines](gameplay/WEAPON_STATS.md): how weapons roll their base, attribute and offense lines, the odds, ranges per tier and roll colours (decision 68).
- [Zone boss encounters](gameplay/BOSS_ENCOUNTERS.md): built for Hearthmeadow (decision 76): elite-dropped Sigils, 5-minute damage-check boss fights, trophies and selling, rare boss equipment with bad-luck protection, an exact win-chance estimate and boss-gated zone unlocks; distinct from World Bosses.
- [Combat sustain and economy](gameplay/SUSTAIN.md): built (decision 77): rest after each Farm win, Health recovery outside Combat, lighter Hearthmeadow normals and a 30-Elixir starter stock, with healing-versus-gold numbers per level.
- [Social progression proposal](gameplay/SOCIAL_PROGRESSION_PROPOSAL.md): friends, private Sigil hunts, skilling cooperation and permanent endgame expeditions; design only.
- [Quest graph](gameplay/QUESTS.md): proposed quest DAG data model, objectives, player state, operations, and validation rules.
- [Latest combat system design](gameplay/COMBAT_SYSTEM_DESIGN.md): authoritative seven-attribute, three-channel model and Go/PvE implementation contract (v1.1, 2026-12-08).
- [Legacy combat prototype specification](gameplay/COMBAT_STATS.md): superseded Python combat-first formulas and historical UI proposals.
- [Frontend architecture](architecture/FRONTEND_ARCHITECTURE.md): React/Vite structure, local idle gateway, dashboard pages and Go API seam.
- [Backend API](architecture/BACKEND_API.md): Go/PostgreSQL endpoints, timestamp settlement, transactions and local runbook.
- [Combat Farm live progress](architecture/COMBAT_FARM_LIVE_PROGRESS.md): proposed random-encounter, bounded-feed and frontend-progress architecture.
- [Equipment catalogue content migration](architecture/EQUIPMENT_CATALOGUE_MIGRATION.md): idempotent content deployment, frozen-run compatibility, and no-reroll guarantees.
- [Story programme](content/STORY.md): three-year conversation-based release structure.
- [Encounter catalogue](catalogue/encounters/README.md): final supplied monster and World Boss content, schema and activation boundary.
- [Legacy boss proposal](catalogue/encounters/BOSSES_LEGACY.md): superseded 36-spawn schedule and hidden-drop proposal.
- [Content index](catalogue/INDEX.md): resource, equipment, recipe, and boss tables.

## Content files

`data/content/` contains JSON intended for future implementation. It is design data, not a working game or production-balanced economy. The generated level-99 economy remains proposed balance; the supplied monster and World Boss files under [encounters](catalogue/encounters/README.md) are the current content contract but still require explicit activation and balance testing. `tools/build_catalogue.py` seeds the generated economy and readable tables; `tools/validate_content.py` checks references, counts, levels, recipe reachability, caps, encounter invariants and link integrity.

## Scope

Each skill has 99 levels on one shared XP curve. The full catalogue has 20 unlock milestones (1, 3, 6, 9, 12, 16, 20, 24, 28, 32, 37, 42, 47, 52, 58, 64, 71, 78, 86, 95) across 10 resource regions (decision 67). The encounter catalogue separately contains 12 combat zones; Hearthmeadow is their shared starter identity, not a one-to-one regional mapping. The first external playtest uses only the starting region and a small subset of tiers. Later tiers provide room for expansion; they do not imply a completed game.

The user's most recent additions include hidden boss weapons and cash-purchased items that make selected powerful bound equipment tradable. These are retained explicitly rather than silently omitted from the earlier PRD.
