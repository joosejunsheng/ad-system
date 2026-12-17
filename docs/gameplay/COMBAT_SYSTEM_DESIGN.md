# Combat system design (authoritative)

Version 1.1, 2026-12-08 (Asia/Singapore)

This document records the latest `Combat_System_Design.md` supplied by the user. It supersedes the attribute formulas and progression assumptions in the earlier `docs/gameplay/COMBAT_STATS.md` specification. The formulas are the current contract; every numeric value is configurable initial balance and must be simulated before production.

## Progression model

The seven combat attributes are independent skill tracks. Each starts at level 1 and can currently reach level 99. One level grants one point in that attribute; there is no shared character level or shared attribute-point pool.

| Attribute | Per level | Combat identity |
|---|---|---|
| Strength | +2 Melee Attack; +0.05% Armor Penetration | Heavy melee / warrior |
| Agility | +0.40% Attack Speed; +0.05% Evasion; +0.30% dagger/light-weapon skill damage | Assassin / fast attacker |
| Dexterity | +2 Ranged Attack; +0.10% Accuracy | Archer / precision |
| Intelligence | +2 Magic Attack; +0.05% Magic Penetration | Mage |
| Vitality | +20 Maximum HP; +2 Defense | Survivability |
| Wisdom | +2 Magic Resistance; +0.05% Critical Resistance | Magical resilience |
| Luck | +0.10% Critical Chance; +0.50% Critical Damage | Critical specialist |

The three damage channels are Melee, Ranged and Magic. Weapon affinity is automatic: heavy melee → Strength, dagger/light → Agility, bow/crossbow/thrown → Dexterity, staff/wand/spell → Intelligence. Vitality, Wisdom and Luck train through dedicated relics, called emblems in the game: every character owns the Bulwark (Vitality), Ward (Wisdom) and Fortune (Luck) Emblems and wears Bulwark by default in the Emblem slot (decision 78).

Combat XP uses one encounter result and one allocation function: 75% to the equipped weapon's affinity skill and 25% to an equipped relic. Without a relic, 100% goes to the weapon skill. A capped track cannot gain more power; its share flows to an uncapped paired track when possible, otherwise to non-power Mastery XP.

## Derived statistics

Configurable level-one bases are Attack 100, Maximum HP 1000, Defense 100, Magic Resistance 100, Attack Speed 1.0, Accuracy 95%, Crit Chance 5%, Crit Damage 150%, Evasion 5%, and zero penetration/critical resistance. Maximum HP's base grows 3.5% per combat level, the highest trained Strength, Agility, Dexterity or Intelligence: 1,000 at level 1, about 5,780 at 52 and 25,370 at 95 (decision 89). With all seven attributes at level 1, the expected baseline is Melee/Ranged/Magic Attack 102, Max HP 1020, Defense/MR 102, Attack Speed 1.004, Accuracy 95.1%, Crit Chance 5.1%, Crit Damage 150.5%, Evasion 5.05%, and penetration/critical resistance 0.05%.

The engine applies base + attribute contributions exactly once, then equipment/buff flat and percentage modifiers. Typed attacks are Attack plus their channel's attribute contribution. `Config.Breakdown` explains each derived stat as additive sources (base, each attribute, gear, cap) and is tested to match `Derive`; `POST /v1/api/character/profile` serves it. The implementation is in `ad-backend/internal/combat/config.go`; its defaults are mirrored in `data/balance/combat_system.json`.

## Damage pipeline

`ad-backend/internal/combat/resolve.go` owns the shared PvE pipeline:

1. Hit chance = clamp(attacker Accuracy − defender Evasion, configured floor, configured ceiling).
2. Select Melee, Ranged or Magic attack power.
3. Apply skill coefficient, flat damage and specialization multiplier.
4. Apply physical or magic damage bonus and Boss Damage when the target is a boss.
5. Roll critical after target Critical Resistance; multiply by Critical Damage.
6. Apply penetration to the matching Defense/Magic Resistance.
7. Mitigation = `K / (K + effective defense)`.
8. Apply defender Damage Reduction.
9. Round final damage and enforce the configured minimum.
10. Calculate Lifesteal from actual post-mitigation damage.

The resolver uses a seeded random source so a battle can be replayed and audited. `ad-backend/internal/combat/pve.go` provides a deterministic player-versus-enemy encounter loop with attack-speed scheduling, HP/lifesteal, an event log and an attack limit. `ad-backend/internal/combat/monster.go` fights a player against a catalog monster, including the monster ability library. `ExpectedAttack` (in `odds.go`) averages one attack over the same pipeline's hit and critical rolls, and `EstimateMatchup` runs the encounter loop with fixed seeds; `POST /v1/api/battle/preview` serves both. Since 2026-12-09 it is served by `POST /v1/api/battle/fight`, with persistent attribute tracks and battle records (see [BACKEND_API.md](../architecture/BACKEND_API.md#character-and-battle-routes)).

## Secondary stats and exclusions

Boss Damage, Lifesteal, Cooldown Reduction, Movement Speed, Damage Reduction, Elemental Damage/Resistance, Status Effect Chance/Resistance and Healing/Shield Effectiveness are independent secondary stats. They do not receive automatic primary-attribute conversions unless a future decision adds one.

The latest design intentionally excludes, for player skills, shields, damage-over-time, multi-hit attacks, block, counter, execute, stun, mana/energy, in-fight HP regeneration (between-fight rest and out-of-Combat recovery exist since decision 77), Healing Effectiveness and generic/skill damage bonuses from this scaffold. The example name “Dagger Flurry” is therefore treated as a single resolved skill until multi-hit is explicitly re-approved. Monsters follow the newer catalog ability library (decision 38): its `short_barrier` shield and timed self-buffs are implemented for monsters only; `corrosive_spit` (damage over time) is unused by the catalog and not implemented (decision 45).

## Configurability and open balance

Hit/crit/evasion/penetration/resistance caps, mitigation K, minimum damage, attack-speed cap, lifesteal cap, coefficients, gear bonuses and skill definitions are data/configuration. No value in `combat_system.json` is a final balance promise. Future work should add skill/content loading, gear instances, elemental/status rules if approved, and server-owned battle snapshots before exposing combat through the Go API.

## Compatibility note

`docs/gameplay/COMBAT_STATS.md`, `legacy/prototype/combat.py`, and `data/balance/combat.json` describe the earlier combat-first prototype and are retained as historical/legacy material. They are not combined with this model. A migration should replace the prototype's character schema and UI only after the new service passes balance simulations and a deliberate save migration is designed.
