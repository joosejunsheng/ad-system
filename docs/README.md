# Current design library

Read the [development plan](../README.md), [current handoff](../PROGRESS.md), [product requirements](PRD.md) and [current decisions](DECISIONS.md) first. Superseded specifications are removed; Git history is the historical record. A filename containing a date or a version is not by itself obsolete: current acceptance evidence and supplied canonical contracts remain authoritative until replaced.

## Implemented contracts

- [Combat model](gameplay/COMBAT_SYSTEM_DESIGN.md), [progression](gameplay/PROGRESSION.md), [sustain](gameplay/SUSTAIN.md)
- [Equipment crafting tiers 1–20](gameplay/EQUIPMENT_CRAFTING.md), [weapon lines](gameplay/WEAPON_STATS.md), [armour lines](gameplay/ARMOUR_STATS.md)
- [Regional bosses](gameplay/BOSS_ENCOUNTERS.md), [boss pressure acceptance](gameplay/BOSS_PRESSURE_ACCEPTANCE.md)
- [Nine cumulative Starweaving trees](gameplay/STARWEAVING.md)
- [Backend API](architecture/BACKEND_API.md), [frontend architecture](architecture/FRONTEND_ARCHITECTURE.md), [Farm progress](architecture/COMBAT_FARM_LIVE_PROGRESS.md), [content migration](architecture/EQUIPMENT_CATALOGUE_MIGRATION.md)
- [Canonical catalogue](catalogue/INDEX.md), [encounter activation](catalogue/encounters/README.md), [current artwork](art/README.md)

## Current future requirements

- [World Bosses](catalogue/encounters/WORLD_BOSS_SYSTEM.md): four identities and two scheduled public events per UTC day; not playable yet.
- [Future power systems](gameplay/FUTURE_POWER_SYSTEMS.md), [social progression](gameplay/SOCIAL_PROGRESSION_PROPOSAL.md), [quests](gameplay/QUESTS.md), [story](content/STORY.md).

Canonical definitions live in `data/content/`; readable tables are projections. The catalogue has 20 resource tiers across ten resource regions and twelve separate combat zones. All skills cap at 99, with separate skilling and combat curves. Content availability, implementation, rollout and validated balance are distinct; consult the handoff before making claims.
