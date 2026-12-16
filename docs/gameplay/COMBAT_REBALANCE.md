# Combat progression recalibration

**Status:** in progress — started 2026-12-16. This document is the working record for every balance decision, probe, target, change and verification command in the combat recalibration pass.

## Goal

Make the full 12-zone / 20-tier Farm progression viable from a new character through Astral Wastes, while keeping late-game boss challenges demanding. A hard encounter must fail because preparation, gear, healing budget or build decisions are insufficient — not because its numerical scale has escaped the player-growth curve.

## Non-negotiable player contract

- **Farm is long-form automatic combat.** A Farm can contain normals and elites. Its expected loadout must therefore beat every eligible Farm encounter reliably; a 50% elite is not "challenging," it is a random run terminator.
- **Boss challenges are the hard content.** Bosses may be materially demanding and require preparation, but must not require an unbounded consumable stack or mathematically impossible damage/survival check.
- **Source-ranked item lines remain.** Normal/elite/boss modifier budgets communicate item progression. They are not a substitute for a valid core player-versus-monster curve.
- **Existing owned rolls never change.** Recalibration changes future generated content and future encounters; stored item instances retain their persisted stats.

## Evidence: baseline audit, 2026-12-16

The backend's real `combat.EstimateMatchup` / `combat.SimulateSustainedMonsterEncounter` engine was used with 100 deterministic seeds per monster for zone/rank aggregates. The audit used canonical `monsters.json`, `weapon_stats.json`, `armour_stats.json`, and the default combat configuration.

### Scenario A — fresh character

Loadout: all attributes level 1, starter sword (+8 Flat Melee Attack), no armour, no healing.

| Hearthmeadow rank | Win rate | Average win duration | Average HP left on win |
|---|---:|---:|---:|
| Normal | 100% | 13.8s | 857 |
| Elite | 0% | — | — |
| Boss | 0% | — | — |

**Finding:** starter normal Farming works.

### Scenario B — intended first-boss neighbourhood

Loadout: Strength 19; Vitality 13, derived from the actual 75% weapon / 25% relic XP split at Strength 19; every other attribute level 1. Encounters start at full HP and use no healing, so this is more favorable than an exhausted sustained Farm.

| Gear profile | Normal win rate | Elite win rate | Boss win rate |
|---|---:|---:|---:|
| Starter sword | 100% | 0% | 0% |
| Full Tier-1 base lines | 100% | 0% | 0% |
| Full Tier-3 base lines | 100% | 23% | 0% |

Mossback and Bramblehorn remained at 0% with 3 or 10 × 450-HP potions. Both reached 100% only with 50 such potions.

**Finding:** this is an invalid consumable wall, not a boss-preparation check.

### Scenario C — deliberately generous endgame sanity check

Loadout: all seven attributes level 99, Tier-20 maximum base weapon/armour/accessory lines, no random modifiers and no food. This overstates realistic permanent attribute progression because a focused build cannot naturally train every attribute to 99 at the same time.

| Astral Wastes rank | Win rate |
|---|---:|
| Normal | 0% |
| Elite | 0% |
| Boss | 0% |

Representative Astral Wastes normal:

```text
Monster HP:                 396,313
Player expected DPS:            439.0
Monster expected DPS:        4,207.9
Player HP:                   4,120
Player kill time:              902.8 seconds
Player survival time:            0.98 seconds
Encounter timeout:            600 seconds
```

**Finding:** endgame is numerically impossible before considering boss mechanics. Random gear modifiers cannot bridge the survival deficit and timeout deficit together.

## Root-cause hypothesis

The current generated `combat_balance.json` compares raw gear bases to monster averages. It does not simulate a legal focused player build through the real encounter engine, monster ability effects, encounter timeout, healing plan, and Farm loss rule.

Monster HP and outgoing damage therefore scale independently of the player's real effective DPS and effective health. The first-region normal result masks the divergence because it starts near the intended point.

## Difficulty model adopted for recalibration

The model borrows incentives, not exact numbers, from established MMORPG endgame structures:

- **Readable entry floor:** Official Final Fantasy XIV Savage-duty material uses explicit level/item-level entry requirements and fixed encounter time limits. This supports transparent preparedness gates rather than hidden impossible scaling.
- **Challenge as a measurable execution check:** Blizzard's Mythic Keystone design increases enemy health/damage with difficulty and uses a timer as a completion gauge. This supports explicit, measurable difficulty rather than relying only on inflated base stats.
- **AetherDungeon translation:** normal/elite Farm reliability is the entry floor; bosses own the hard preparation/DPS/supply check; endgame difficulty comes from bounded boss mechanics, tight but feasible healing budgets, and build efficiency — not random Farm losses.

Research references: official Final Fantasy XIV Lodestone Savage-duty release notes and Blizzard's official Mythic Keystone preview. These are design references only; AetherDungeon is not copying their group-combat or reward systems.

## Initial target contract

These are implementation targets, to be encoded as a real-engine regression suite before tuning values.

| Content | Expected prepared state | Win target | Duration target | Failure meaning |
|---|---|---:|---:|---|
| Zone normal Farm | relevant-tier normal gear, focused attributes, normal food budget | ≥99% | 8–25s | player is under-tiered or has no sustainable healing |
| Zone elite Farm | relevant-tier elite/normal mixed gear, focused attributes, planned food | ≥97% | 25–75s | player entered before the elite-preparation threshold |
| Zone boss challenge | relevant-tier elite gear plus prior boss/target drops and planned food | 55–75% at entry; ≥90% when overgeared | 90–300s | gear/build/healing budget is insufficient, not arbitrary RNG |
| Final-zone normal | strong Tier-20 focused build | ≥99% | 15–35s | not a hard stop for a legal endgame build |
| Final-zone elite | strong Tier-20 focused build | ≥97% | 45–120s | meaningful sustain/build test, still Farm-safe |
| Final-zone boss | optimized Tier-20 build and bounded consumables | 45–65% at entry; ≥85% when progressed | 180–420s | final preparation test |

### Why Farm targets are high

A Farm terminates after defeat. If a randomly selected elite has a 70% win rate, its apparent difficulty compounds into routine long-run failure. Boss difficulty must therefore live in opt-in boss challenges, not in baseline Farm encounters.

## Implementation sequence and running ledger

| Step | Status | Evidence / next action |
|---|---|---|
| 1. Record baseline simulation failure | done | Results above were run against the real backend engine. |
| 2. Add a reusable real-engine balance-audit command | done | `ad-backend/cmd/balanceaudit` and `internal/balanceaudit` now derive legal focused builds from the actual 75% / 25% training split and execute the production encounter engine. Initial 100-seed run: Hearthmeadow normal 100%; Ironroot normal 7.08%; every normal from Tideglass Coast through Astral Wastes 0%; every elite and boss 0% at the corresponding full-base reference profile. Healing-use/Farm-sustain reporting is the next extension. |
| 3. Add a failing balance-contract regression suite | in progress | The transform now has two unit tests (rank multipliers and archetype-spread preservation). Scenario acceptance tests remain pending the sustained-Farm fixture. |
| 4. Replace raw anchor-only validation with scenario validation | planned | Generated catalogue validation must execute the same scenarios, not compare independent averages. |
| 5. Recalibrate one shared monster scaling model | in progress | First candidate is generated by `tools/calibrate_monsters.py`, never by hand-patching encounters. It remaps zone/rank means with geometric normal HP **862 → 11,000** and normal outgoing attack **16.8 → 30.0** across 12 zones; elite/boss HP multipliers are **2.7 / 5.0**, outgoing multipliers **1.20 / 1.45**. Per-monster HP/outgoing variance is retained but clamped to 0.70–1.35× of its original zone/rank average. Candidate audit restored 100% normal wins through Astral Wastes and elite safety through Obsidian Foundry, but later elites fell below Farm-safe rates (Verdant 92.5%, Crystal 82.25%, Voidborne/Astral 50%) and bosses remain under-tested without bounded healing. The candidate is therefore not applied to canonical content. |
| 6. Re-run first region, every zone, and endgame scenarios | planned | Publish the full matrix here and in `PROGRESS.md`. |
| 7. Reassess loot, food economy, and boss gates | planned | Only after combat win/duration/supply targets hold. |

## Guardrails for implementation

- Do not weaken all content indiscriminately. Preserve boss difficulty through explicit boss multipliers/abilities and bounded supply pressure after normal/elite Farm safety is restored.
- Do not tune 216 monsters by hand. One generated curve must drive rank HP, rank outgoing damage, and any zone scaling.
- Do not use an all-attributes-at-cap profile as the sole pass criterion. The regression suite must use legal focused training profiles based on the 75% weapon / 25% relic XP split.
- Do not use an unlimited potion stack as a pass condition. Every target specifies a bounded healing plan and reports consumption.
- Do not call a raw-stat table a balance test. A valid balance test executes combat resolution and includes the 600-second encounter limit.

## Candidate v1 results — not applied

`tools/calibrate_monsters.py` produced a temporary 216-monster candidate on 2026-12-16. The repeatable audit uses 100 deterministic seeds per monster and legal focused base-line gear at the zone's intended tier; it intentionally excludes random gear modifiers and food, so it is a conservative Farm baseline rather than an endgame-ready build.

| Zone band | Normal result | Elite result | Conclusion |
|---|---|---|---|
| Hearthmeadow → Obsidian Foundry | 100% wins; 13.84–22.66s | 99.25–100% wins; 42.96–76.00s | Normal/early-elite curve is viable. |
| Moonveil | 100%; 25.28s | 97.25%; 84.98s | At the minimum elite reliability edge and slower than the provisional target. |
| Verdant → Astral | 100%; 27.97–44.12s | 92.5%, 82.25%, 50%, 50% | Not Farm-safe: this must be fixed before activation. |
| Bosses | 80.5% in Hearthmeadow, then 39% or lower after Ironroot without healing | not an acceptance result | Requires the next bounded-healing and boss-gear scenarios; no boss curve decision is made from no-food probes. |

This candidate proves that the scaling defect can be corrected systemically. It does **not** yet prove the final endgame is correctly hard: that needs sustained HP/food, rolled gear, and boss-specific scenario contracts.

## Files expected to change

- `ad-backend/cmd/balanceaudit/` — reproducible real-engine scenario report.
- `ad-backend/internal/combat/` — balance-contract simulation tests and shared scenario helpers.
- `ad-system/tools/build_catalogue.py` — one generated monster scaling model.
- `ad-system/tools/validate_content.py` — structural checks plus generated scenario contract input validation.
- `ad-system/data/content/monsters.json` and `combat_balance.json` — regenerated canonical content and evidence.
- `ad-system/docs/gameplay/COMBAT_REBALANCE.md` and `PROGRESS.md` — step-by-step evidence ledger.
