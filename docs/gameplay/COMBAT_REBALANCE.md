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
| Zone Farm, normals and elites together (decision 86) | relevant-tier gear, focused attributes, enough food | every sampled 8-hour Farm finishes: no loss, no fight over 10 minutes | normal 8–25s, elite 25–75s | player is under-tiered; healing use is reported, not budgeted |
| Zone boss challenge | relevant-tier elite gear plus prior boss/target drops and planned food | 55–75% at entry; ≥90% when overgeared | 90–300s | gear/build/healing budget is insufficient, not arbitrary RNG |
| Final-zone Farm (decision 86) | strong Tier-20 focused build, enough food | every sampled 8-hour Farm finishes | normal 15–35s, elite 45–120s | not a hard stop for a legal endgame build |
| Final-zone boss | optimized Tier-20 build and bounded consumables | 45–65% at entry; ≥85% when progressed | 180–420s | final preparation test |

### Why Farm targets are high

A Farm terminates after defeat. If a randomly selected elite has a 70% win rate, its apparent difficulty compounds into routine long-run failure. Boss difficulty must therefore live in opt-in boss challenges, not in baseline Farm encounters.

## Implementation sequence and running ledger

| Step | Status | Evidence / next action |
|---|---|---|
| 1. Record baseline simulation failure | done | Results above were run against the real backend engine. |
| 2. Add a reusable real-engine balance-audit command | done | `ad-backend/cmd/balanceaudit` and `internal/balanceaudit` now derive legal focused builds from the actual 75% / 25% training split and execute the production encounter engine. Initial 100-seed run: Hearthmeadow normal 100%; Ironroot normal 7.08%; every normal from Tideglass Coast through Astral Wastes 0%; every elite and boss 0% at the corresponding full-base reference profile. Healing-use/Farm-sustain reporting is the next extension. |
| 2b. Add a sustained 8-hour Farm audit | done | `balanceaudit.SimulateFarm` drives the production `FarmPlan.AdvanceFromPlayerHP`; `balanceaudit -mode farm`. Results for live content are under *Sustained Farm audit* below. |
| 2c. Add a loadout evaluator | done | `balanceaudit -mode loadout` builds legal gear sets from real rolls (normal, elite, mixed, boss DPS, defensive, ceiling) for every weapon kind and emblem, then runs each through the decision 86 Farm check, a per-monster check and boss estimates. Results under *Loadout evaluator*. |
| 2d. Smooth the monster curve and set boss targets | done | Decisions 87–90. `balanceaudit -mode curve` measures kill times and `tools/smooth_monster_curve.py` sets normal and elite health from a smooth kill-time curve; `balanceaudit -mode boss` and `tools/set_boss_targets.py` give every boss its difficulty target. Auto-heal eats as soon as a serving is not wasted, and character health grows with combat level. Results under *Monster curve v4*. |
| 3. Add a failing balance-contract regression suite | in progress | The transform now has two unit tests (rank multipliers and archetype-spread preservation). The sustained-Farm fixture exists (step 2b) and the Farm target is decided (decision 86, checked by `MeetsFarmTarget` with enough food); per-zone acceptance tests can now be written against it. |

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

### Audit-fixture correction, 2026-12-16

The initial focused-base fixture omitted the second ring's base Max HP even though the equipment layout has two ring positions. The audit harness has been corrected to include both rings. This does not rehabilitate the original live curve or justify promoting candidate v1; all candidate results above must be re-run before any acceptance decision. This is exactly why a named, tested fixture is required rather than an ad hoc one-off script.

## Level-99 calibration bounds — candidate v1, not applied

The following matrix was re-run after the two-ring correction. Each cell is `win rate / mean winning duration`, with 100 deterministic seeds per monster aggregated by zone/rank. Both profiles use all seven attributes at level 99; no food, random modifier lines, temporary effects, or carried-Farm HP is included.

- **Naked 99** is a permanent-attribute ceiling without equipment. It is useful only for locating monster-curve scale; it is not a reachable intended endgame loadout.
- **Base-gear 99** adds maximum Tier-20 **base lines** in every slot, including two rings. It is still **not best equipment**: it excludes every random modifier and ignores which source-ranked templates can actually coexist.

| Zone | Naked 99 normal / elite / boss | Base-gear 99 normal / elite / boss |
|---|---|---|
| Hearthmeadow | 100% / 3.27s · 100% / 9.56s · 100% / 18.46s | 100% / 1.99s · 100% / 5.37s · 100% / 10.13s |
| Ironroot Quarry | 100% / 3.99s · 100% / 12.18s · 100% / 24.80s | 100% / 2.44s · 100% / 7.10s · 100% / 13.99s |
| Tideglass Coast | 100% / 5.02s · 100% / 15.33s · 100% / 26.23s | 100% / 3.06s · 100% / 8.81s · 100% / 15.08s |
| Thornwatch Marsh | 100% / 6.23s · 100% / 20.13s · 100% / 40.79s | 100% / 3.74s · 100% / 11.20s · 100% / 22.46s |
| Sunken Archive | 100% / 7.87s · 100% / 25.42s · 100% / 42.37s | 100% / 4.52s · 100% / 14.20s · 100% / 24.03s |
| Stormpeak Range | 100% / 9.88s · 100% / 33.08s · 100% / 70.13s | 100% / 5.92s · 100% / 18.17s · 100% / 36.91s |
| Obsidian Foundry | 100% / 12.67s · 100% / 42.77s · 100% / 66.97s | 100% / 7.33s · 100% / 23.46s · 100% / 38.14s |
| Moonveil Necropolis | 100% / 15.95s · 100% / 55.82s · 100% / 85.16s | 100% / 9.28s · 100% / 30.01s · 100% / 48.31s |
| Verdant Expanse | 100% / 20.33s · 100% / 73.43s · 39.5% / 111.03s | 100% / 11.66s · 100% / 39.23s · 100% / 83.35s |
| Crystal Rift | 100% / 26.28s · 60.5% / 81.02s · 0% | 100% / 15.03s · 100% / 51.20s · 100% / 76.61s |
| Voidborne Citadel | 100% / 33.58s · 50% / 90.15s · 0% | 100% / 19.06s · 100% / 67.97s · 100% / 96.63s |
| Astral Wastes | 100% / 43.17s · 42.5% / 115.82s · 0% | 100% / 24.41s · 100% / 91.37s · 100% / 122.12s |

### What this does and does not establish

1. **The candidate's normal curve is scalable:** even naked all-99 survives final normals, while base-tier-20 gear makes final normals a 24-second clear.
2. **Equipment is mandatory for endgame elites and bosses:** naked all-99 is not enough after Verdant for bosses or after Moonveil for reliable elites; base Tier-20 lines restore 100% in this full-HP, no-food encounter probe.
3. **This does not demonstrate a valid hard endgame yet:** base gear clears the final boss in 122 seconds, below the provisional 180–420 second final-boss target. Conversely, the current test ignores sustained-Farm HP, food budgets and the exact target-farmed modifier set. A real final build may either shorten that kill excessively or require defensive substitutions. Both effects must be measured before tuning.

### “Best equipment” is target-specific, not one loadout

The current stat pipeline makes the apparent best line depend on the enemy and the rest of the loadout:

| Encounter objective | Lines that usually gain value | Why a universal best item does not exist |
|---|---|---|
| Normal/elite Farm speed | weapon flat attack, weapon/channel attack %, attack speed, physical damage, accuracy or penetration when relevant | `bossDamage` is zero here; extra defense beyond survival is slower than offense. |
| Boss kill time | boss damage, penetration, attack %, flat weapon attack, attack speed, critical package | Boss damage only applies against bosses. Critical value depends on crit chance, crit damage, caps, hit chance and fight duration. |
| Long Farm survival | flat/max HP %, defense/MR, damage reduction, evasion, healing received, lifesteal | A theoretically maximal DPS set can fail a multi-encounter Farm because carried HP and the shared food stock are the real constraints. |
| Specific monster family | the same categories after resistance, accuracy, ability cadence and physical/magic mix are known | Penetration can beat attack % against high defense; accuracy can beat crit when misses are material; no one line dominates without a defender. |

Therefore the next harness must calculate a **Pareto frontier**, not a single “best equipment” number: fastest viable normal Farm set, safest sustained Farm set, entry boss set, and optimized boss-kill set. It must only use templates that can coexist and roll outcomes that are actually obtainable from their source ranks.

## Candidate v2 — 7× elite HP / 10× boss HP, not applied

Per the revised direction, candidate v2 changes rank health multipliers to **elite 7.0×** and **boss 10.0×**. Its outgoing damage was deliberately kept lower than the former candidate — **elite 1.05×**, **boss 1.20×** of normal — because the longer fight duration itself is additional incoming-pressure and source-ranked gear is expected to create more player-output variation.

This is the best defensible first damage choice for the requested HP jump: it avoids compensating a large health gate with arbitrary one-shot pressure. It did **not** pass the actual engine audit.

| Profile | Result | Decision |
|---|---|---|
| Zone-appropriate focused base gear | Hearthmeadow elite 72.25%; Ironroot 44.75%; declines to 0% by Voidborne/Astral. All bosses 0%. | Fails Farm reliability immediately. The HP increase, not outgoing damage, is the primary failure. |
| Naked all-99 | Late elites/bosses fail from Obsidian/Moonveil onward. | Expected as a no-gear bound; confirms attributes alone do not erase endgame. |
| All-99 + Tier-20 base lines | Final elite 50%; final boss 0%. Crystal elite already takes 159.87s; Astral elite 166.63s on the wins. | Fails even the generous base-gear cap bound. It cannot be promoted as a normal/elite Farm curve. |

### Consequence of the 7× / 10× choice

The previous elite multiplier was 2.7×. Raising it to 7× is a **2.59×** further health increase. To retain the same elite clear time, the intended gear state must therefore deliver roughly **2.59× more effective DPS** than the old base-only audit profile. Current elite source rank grants more modifier capacity, but that has not yet been shown to produce that scale of attainable DPS after defense, hit, crit and attack-speed interactions.

So there are only three coherent ways to retain this direction:

1. **Make 7× elites opt-in encounters**, not random Farm eligibility. Then they can be genuine gear checks.
2. **Define and validate a much stronger obtainable elite-ready gear state** — including compatible high-roll modifier sets — and prove it reaches the 2.59× required output while ordinary Farm uses normals only.
3. **Reduce the rank HP gap for Farm elites** while retaining 7× for elite challenges/dungeons/boss-gate content.

Candidate v2 is retained as evidence and is not applied to canonical content. The next decision must choose one of these activity roles before changing further numbers.

### Candidate v3 — harder outgoing damage, not applied

The revised candidate retains **7× elite HP** and **10× boss HP**, and raises outgoing multipliers to **1.25× elite** and **1.50× boss**. This is the selected “reasonably harder” damage layer: elites deal 25% more than normals, bosses 50% more, while HP remains the larger preparation check.

It was tested against the corrected all-99/Tier-20-base bound. The result confirms that this makes the rank curve harder as intended, but is not Farm-safe or endgame-viable under the present equipment model: Crystal elite falls to **80.75%**, Astral elite to **33.25%**, Verdant boss to **50%**, and Voidborne/Astral bosses to **0%**. Candidate v3 therefore remains a documented probe, not canonical content.

## Sustained Farm audit — live content, 2026-12-16

The single-fight audit above starts every encounter at full health with no food. A real Farm is different: health carries between fights, one food stock is frozen at the start and shared by the whole run, and the first loss ends it. The sustained audit runs that real Farm code instead of a copy of it.

**What it runs.** `balanceaudit.SimulateFarm` builds a production `combat.FarmPlan` and calls `AdvanceFromPlayerHP` from full health to the deadline:
- 8 hours, 2-second respawn, 600-second fight limit;
- the live zone encounter weights (`combat.FarmEncounterWeight`: normal 9,900, elite 300 per monster; bosses never);
- the 10% rest after each win;
- auto-heal at the starter threshold of 50%;
- food is the zone tier's cooked dish `food_NN`, which heals 150 + 150 × tier.

Run *i* uses Farm seed `combat.FightSeed(seed, i)`, so the output is reproducible. The weights now live in `ad-backend/internal/combat/farm.go`; the server and the audit read the same constants.

```bash
cd ad-backend
go run ./cmd/balanceaudit -mode farm -zones hearthmeadow -runs 200 -primary-level 19 -food-stocks 0,30,100,300
go run ./cmd/balanceaudit -mode farm -runs 200                    # every zone, each tier's required level
go run ./cmd/balanceaudit -mode farm -runs 100 -profile base99 -food-stocks 0,100
```

**Fixture limits.** The player is a focused sword build with base lines only: no random modifier lines, no timed potions. It starts at full health, and food is one item type.

### Hearthmeadow: sword, tier-1 base gear, 200 runs per cell

Each cell shows: runs that reached 8 hours / median hours survived / food used per hour. Vitality follows the 75% / 25% training split.

| Strength (Vitality) | No food | 30 dishes | 100 dishes | 300 dishes | What ends runs |
|---|---|---|---|---|---|
| 1 (1) | 0% / 0.09 h | 0% / 0.66 h / 45 | 0% / 2.0 h / 50 | 0% / 5.8 h / 52 | normals and elites |
| 5 (3) | 0% / 0.13 h | 0% / 0.82 h / 36 | 0% / 2.5 h / 40 | 22.5% / 7.3 h / 41 | both |
| 10 (7) | 0% / 0.25 h | 0% / 1.4 h / 20 | 0.5% / 4.3 h / 23 | 99.5% / 8 h / 24 | mostly elites |
| 15 (11) | 0% / 0.25 h | 0% / 2.1 h / 14 | 19% / 6.6 h / 15 | 100% / 8 h / 16 | elites only |
| 19 (13) | 0% / 0.24 h | 0% / 2.3 h / 12 | 30.5% / 7.1 h / 14 | 100% / 8 h / 15 | elites only |
| 25 (18) | 0% / 0.29 h | 0% / 2.6 h / 11 | 47.5% / 7.9 h / 13 | 100% / 8 h / 13 | elites only |
| 30 (22) | 0% / 0.32 h | 0.5% / 2.8 h / 10 | 68.5% / 8 h / 11 | 100% / 8 h / 12 | elites only |

Findings:

1. **From Strength 15, normals cost nothing and elites cost everything.** With no food, not one run lost to a normal: the 10% rest after each win covers normal damage. Every run ended at the first elite, about 15 minutes in (elites are about 1% of fights, roughly 2.75 per hour). A single elite costs about 4–5 dishes at Strength 19–30, so food is spent almost entirely on elites.
2. **Food, not gear, decides whether a Farm lasts 8 hours.** A full run needs about 100–200 dishes; 300 makes it safe from Strength 10. The starter kit's 30 Elixirs last 2–3 hours. Below Strength 10, normals also drain health faster than the rest restores it, and even 300 dishes do not reach 8 hours at Strength 1.
3. **Elite win rate inside a fed Farm is 96–100%,** far above the single-fight 0–23% in Scenario B, because food is used mid-fight. Whether elites belong in Farms is therefore a food-budget question: they are survivable when the player brings roughly 5 dishes per expected elite.

### Every zone: each tier's required level, zone-tier base gear, 200 runs

Every zone from Ironroot Quarry to Astral Wastes reached **0%** completion at every food stock. Median survival was under 0.7 hours even with 300 dishes; food use was 400–3,000 dishes per hour, and runs were lost to normals. The fixture's levels are low (Ironroot uses Strength 3, the tier-2 required level), but the all-99 bound below shows the failure is not only the level.

### All attributes 99 with tier-20 base lines, 100 runs

| Zone | No food | 100 dishes |
|---|---|---|
| Hearthmeadow, Ironroot Quarry | 100% complete, no food used | 100% complete |
| Tideglass Coast | 0% / 0.11 h | 0% / 2.2 h, 47 dishes per hour |
| Thornwatch Marsh → Astral Wastes | 0% / ≤ 0.01 h | 0% / 0.03–0.4 h, 250–2,800 dishes per hour |

This confirms Scenario C on sustained Farms: **live content past Ironroot Quarry cannot be farmed by any legal build**, so calibration must happen before those zones are activated. It also shows candidate v1's single-fight 100% normal result has to be re-checked here, since sustained runs fail through accumulated damage that single fights from full health never see.

### Consequence for the target contract

The earlier per-fight targets (normals ≥99%, elites ≥97%) could not describe an 8-hour Farm: at 97% per elite, about half of all runs with 24 elites end early (0.97²⁴ ≈ 48%). **Decided 2026-12-17 (decision 86):** if the player brings enough food, every sampled 8-hour Farm at the zone's prepared profile must finish, with no loss and no 10-minute fight timeout. There is no fixed food budget; the audit reports food used per hour. Results below.

## Decision 86 target check — live content, 2026-12-17

**Command.** `go run ./cmd/balanceaudit -mode farm -runs 200 -food-stocks unlimited` (add `-profile base99` for the strongest legal build). "Enough food" is modelled as a stock of the zone tier's cooked dish (`food_NN`, 50% threshold) that never runs out, so only the fights can end a run. `meetsFarmTarget` in the output is `balanceaudit.MeetsFarmTarget`: every run completes.

**Terms.** *Runs finished* is the share of the 200 simulated 8-hour Farms that reached the 8-hour mark. *Timeout* is a fight that reaches the 10-minute fight limit with both sides alive; it ends the Farm just like a loss.

**Rule in force.** A hit that takes health to zero is death; auto-heal fires only after hits the character survives (decision 86). These results are after that fix.

### Intended profile: each tier's required level, zone-tier base gear, sword, 200 runs

| Zone (tier, level) | Runs finished | What ended the other runs | Food per hour |
|---|---:|---|---:|
| Hearthmeadow (1, L1) | **100%** | — | 53 |
| Ironroot Quarry (2, L3) | **100%** | — | 450 |
| Tideglass Coast (4, L9) | 32.5% | 135 elite timeouts | 661 |
| Thornwatch Marsh (6, L16) | 46% | 108 elite timeouts | 902 |
| Sunken Archive (8, L24) | 7.5% | 112 elite timeouts, 42 deaths to normals, 31 to elites | 1,279 |
| Stormpeak Range (10, L32) | 0% | mostly deaths to normals (173) | 1,361 |
| Obsidian Foundry (12, L42) | 0% | mostly deaths to normals (175) | 1,835 |
| Moonveil Necropolis → Crystal Rift (14–18, L52–78) | 0% | deaths to normals plus timeouts | 2,750–2,980 |
| Voidborne Citadel, Astral Wastes (19–20, L86–95) | 0% | killed in the first fight, almost always by a normal | 818 and 0 |

### Strongest legal build: all attributes 99, tier-20 base lines, 200 runs

Hearthmeadow to Sunken Archive finish 100%. Stormpeak Range (26.5%) and Obsidian Foundry (32%) fail on elite timeouts. Moonveil Necropolis to Astral Wastes finish 0%, mostly dying to normals.

### Findings

1. **Hearthmeadow and Ironroot Quarry already meet the target.** Ironroot uses about 450 dishes an hour at level 3; there is no food budget, but that is heavy.
2. **Tideglass Coast and Thornwatch Marsh fail on kill speed:** elites outlast the 10-minute limit. From Sunken Archive on, monsters also hit hard enough to kill through healing. Calibration v4 must fix both: elites must die within the limit, and no zone's hits may outpace healing at its intended profile.
3. **The killing-blow fix changed only zones that were already failing.** Before it, a heal could undo a killing blow, so with enough food no run was ever lost to damage and every failure showed as a timeout. Hearthmeadow, Ironroot, Tideglass and Thornwatch are unchanged. The Mossback and Bramblehorn win chances are also unchanged (same results at Strength 10–30, 2,000 seeds), because boss challenges are decided by the time limit.

## Loadout evaluator — live content, 2026-12-17

**What it does.** `go run ./cmd/balanceaudit -mode loadout` (flags `-zones`, `-weapons`, `-emblems`, `-kinds`, `-primary-level`, `-rolls`, `-runs`, `-boss-seeds`).

- **Gear it can use:** every monster-drop template (`zone_rank_drop`, `monster_drop`) from the zone and every earlier zone, plus the tier-1/2 Field Gear the server can craft. World boss drops and uncraftable recipe templates are left out.
- **Rolls:** each template is rolled 200 times with the server's own code (`gear.RollWeapon`/`RollArmour` on the same seeded PCG as `NewGearWithSeed`, tier ranges included). Each loadout kind takes one roll per template at a set luck percentile.
- **Legality** (`GearPool.CheckLegal`, tested): one item per position, two different ring templates, a weapon of the build's kind, every item's required level met, only sources the kind allows and only zones reached.
- **Character:** the weapon attribute at the zone's entry level (the tier's required level); the emblem's attribute gets the 25% relic share of that XP; everything else is 1.
- **Checks per loadout:** an 8-hour Farm with enough food (decision 86, 100 runs); every Farm monster fought alone 100 times with enough food; each zone boss under the boss challenge rules (30 heals of the zone dish, 5 minutes, 400 seeds).

| Kind | Sources and roll luck | Built for |
|---|---|---|
| normal | normal drops at median rolls, Field Gear | Farm |
| elite | adds elite drops at top-quarter rolls | Farm |
| mixed | adds boss drops at top-10% rolls | Farm (a realistic progressed player) |
| boss_dps | every source, top-10% rolls | damage against the zone's bosses |
| defensive | every source, top-10% rolls | survival against the zone's elites |
| ceiling | every source, best of 200 rolls | Farm (the legal upper bound) |

The Farm goal ranks gear with the engine's expected-attack maths against the zone's hardest Farm monster. It counts shields (6% max HP every 14 s) and penalises any hit bigger than half the character's health or one dish's heal. It only ranks gear; the verdicts come from the real fights.

**Why "runs finished" misleads here.** When one Farm monster can never be beaten, the share of runs that finish depends only on how often that monster appears. A faster loadout fights more often in 8 hours, so it meets that monster more and finishes *fewer* runs. The per-monster check is the useful measure.

### Which zones a loadout can pass (all four weapon kinds, best emblem)

| Zone (entry level) | Every Farm monster beaten every time by… | Monsters no loadout beats |
|---|---|---|
| Hearthmeadow (1), Ironroot Quarry (3) | every kind, even Field Gear only | — |
| Tideglass Coast (9) | only `ceiling` (all weapons) and `boss_dps` for 2 of 4 weapons | — (the shield elite Saltforge Captain needs near-best rolls) |
| Thornwatch Marsh (16) | none | elite_04 Mirewatch Reaper (timeouts) |
| Sunken Archive (24) | none | elite_04 Flooded Archivist (timeouts) |
| Stormpeak Range (32) | none | elite_04 Thunderclad Champion. Every other monster can be beaten, but no single loadout does both: damage sets die to normals, defensive sets time out on elites |
| Obsidian Foundry (42) | none | elite_04 Forgeheart Marshal (timeouts) |
| Moonveil Necropolis (52) | none | 3 of 4 elites (deaths) |
| Verdant Expanse (64) | none | all 4 elites (deaths) |
| Crystal Rift (78) | none | all 4 elites and 4 normals (deaths) |
| Voidborne Citadel (86), Astral Wastes (95) | none | all but one monster / every monster (deaths) |

### Findings

1. **Gear variation cannot carry the current curve, let alone 7× elites.** Elites today have about 5.6× normal health in every zone (bosses 16.5×, Hearthmeadow 21.8×). From Thornwatch Marsh no legal loadout, even best-of-200 rolls, beats every elite. Candidate v2's 7× elite health would widen that gap, so Farm elites need a smaller health gap or 7× elites must become opt-in content. That is the decision calibration v4 needs.
2. **The elite_04 "shield" archetype is the first wall.** In Thornwatch to Obsidian it has the most health (about 1.3× the zone's other elites) and re-shields for 6% of max health every 14 seconds. Characters at entry level cannot out-damage that within 10 minutes.
3. **Tideglass Coast is passable only with exceptional luck;** typical gear (normal, elite, mixed) times out on its shield elite.
4. **From Moonveil Necropolis, monsters kill through any amount of food:** single hits exceed what one dish heals, so health drains however much food there is.
5. **Emblems barely matter at entry levels.** Bulwark (Vitality) is best or tied almost everywhere; Ward and Fortune differ by a few points at most until Stormpeak Range.
6. **Daggers lag.** Dagger builds reach about 60–90% of the other weapons' attack power with the same gear and win boss fights later (Hearthmeadow: sword, bow and staff beat both bosses at level 20 with mixed gear; dagger needs boss_dps or ceiling gear).
7. **Bosses are 0% at every zone's entry level with every loadout,** which is intended: they are fought later. In Hearthmeadow with mixed gear, which includes Mossback's own drops, sword, bow and staff beat Mossback 100% from level 15 and Bramblehorn 100% from level 20. Decision 79 aimed for Mossback at 50% on level 19 with the starter sword, so drop gear makes the region-1 bosses far easier than those targets.

## Monster curve v4 — decisions 87–90, 2026-12-17

**Why not per-monster cuts.** A first pass (never committed) cut individual monsters' health until mixed gear beat them. It fixed Farms through Obsidian Foundry but left the rank gaps uneven: elites went from 5.5 times a normal's health to 2.3 and back to 5.6, and bosses from 16.5 to 6.8 and back. The cause was zone-to-zone health growing faster than gear, so the fix is the curve itself.

**Order of the work.**

1. **Auto-heal (decision 88)** eats as soon as the health lost covers one serving, so dishes are never wasted and big hits are healed before the next one.
2. **Character health (decision 89)** grows 3.5% per combat level, so a level-95 character starts from about 25,400 instead of 1,000.
3. **Normal and elite health (decision 87)** is set from kill time against mixed gear at each zone's entry level: `balanceaudit -mode curve -kinds mixed` measured the committed monsters (`tools/plans/monster_curve_2026_12_17.json`), and `tools/smooth_monster_curve.py` applied 38 seconds per normal from Tideglass Coast, +2% per zone, elites 5.5 times as long, barriers counted. XP per kill scales with health.
4. **Bosses (decision 90)** were then solved against that content: `balanceaudit -mode boss -kinds elite -emblems vitality -boss-hours 8,72 -boss-heals 25` (`tools/plans/boss_targets_2026_12_17.json`), applied by `tools/set_boss_targets.py`. The table is in [BOSS_ENCOUNTERS.md](BOSS_ENCOUNTERS.md).

**Resulting health** (zone means):

| Zone | Normal | Elite | Elite ÷ normal | Boss |
|---|---:|---:|---:|---:|
| Hearthmeadow | 862 | 4,755 | 5.5 | 17,852 |
| Ironroot Quarry | 2,008 | 11,100 | 5.5 | 18,494 |
| Tideglass Coast | 4,755 | 19,438 | 4.1 | 29,356 |
| Thornwatch Marsh | 6,299 | 25,514 | 4.1 | 23,578 |
| Sunken Archive | 8,226 | 33,043 | 4.0 | 41,302 |
| Stormpeak Range | 10,148 | 40,611 | 4.0 | 33,476 |
| Obsidian Foundry | 13,986 | 55,527 | 4.0 | 56,802 |
| Moonveil Necropolis | 17,841 | 69,726 | 3.9 | 66,729 |
| Verdant Expanse | 24,385 | 95,292 | 3.9 | 58,330 |
| Crystal Rift | 30,353 | 117,279 | 3.9 | 102,540 |
| Voidborne Citadel | 35,209 | 134,834 | 3.8 | 110,115 |
| Astral Wastes | 39,189 | 149,152 | 3.8 | 120,262 |

**Verification** (`balanceaudit -mode loadout -kinds normal,elite,mixed,ceiling`, 50% threshold, 12 builds per kind: four weapon kinds × three emblems at each zone's entry level, 100 eight-hour Farms each). A cell counts builds that beat every Farm monster in every fight *and* finish every Farm with enough food:

| Zone | normal | elite | mixed | ceiling | Mixed dishes per hour |
|---|---|---|---|---|---:|
| Hearthmeadow | 12/12 | 12/12 | 12/12 | 12/12 | 27–33 |
| Ironroot Quarry | 12/12 | 12/12 | 12/12 | 12/12 | 400–420 |
| Tideglass Coast | 12/12 | 12/12 | 12/12 | 12/12 | 590–610 |
| Thornwatch Marsh | 9/12 | 12/12 | 12/12 | 12/12 | 670–710 |
| Sunken Archive | 0/12 | 12/12 | 12/12 | 12/12 | 850–900 |
| Stormpeak Range | 0/12 | 12/12 | 12/12 | 12/12 | 980–1,070 |
| Obsidian Foundry | 0/12 | 12/12 | 12/12 | 12/12 | 1,170–1,310 |
| Moonveil Necropolis | 0/12 | 9/12 | 12/12 | 12/12 | 1,250–1,420 |
| Verdant Expanse | 0/12 | 0/12 | 12/12 | 12/12 | 1,510–1,620 |
| Crystal Rift | 0/12 | 0/12 | 5/12 | 0/12 | 1,830–2,060 |
| Voidborne Citadel | 0/12 | 0/12 | 0/12 | 0/12 | 2,180–2,460 |
| Astral Wastes | 0/12 | 0/12 | 0/12 | 0/12 | 2,390–2,570 |

**Findings.**

- **The target, mixed gear, meets decision 86 through Verdant Expanse.** Every failure was a timeout before; now no Farm monster in any zone times out.
- **From Crystal Rift, characters die through any amount of food:** 1 monster in Crystal Rift (Choir of Shards), 5 in Voidborne Citadel and 14 in Astral Wastes. A hit lands before the dish heals. The dish heal would need to be about 1.3 times today's in Voidborne Citadel (about 3,950 instead of 3,000) and 1.8 times in Astral Wastes (about 5,550 instead of 3,150). Better late food is the planned fix (user direction); lowering health would only flatten those monsters out of the curve.
- **Food per hour grows from about 30 to 2,500 dishes.** There is no fixed food budget (decision 86), but Cooking and Fishing would have to keep up with this from mid-game on.
- **Elite drops are enough through Obsidian Foundry,** a few levels above entry from Moonveil Necropolis. Normal drops alone fall behind from Thornwatch Marsh.
- **Boss wins are nearly all-or-nothing per weapon.** At a boss's target, two weapon kinds win almost every fight and the other two almost never, usually daggers (decision 85's weakest weapon) and, depending on the boss's magic resistance, staves. So "50%" means half the weapon kinds win, not a coin flip for everyone. The emblem changes nothing. A dagger pass would narrow this.

## Loadout frontier — live content, 2026-12-17

`balanceaudit -mode frontier` replaces the sampled loadout kinds with the
legal roll space itself and asks two questions: can the best attainable
builds farm every zone at its entry level, and do decision 90's boss targets
hold against them?

**How it works**

1. **Roll space.** Every template a character can own is rolled 200 times
   with the game's own gear code (Field Gear has its one fixed roll).
   - On arrival: Field Gear, normal and elite drops from this and earlier
     zones, and boss drops from earlier zones.
   - For a zone's second boss, the first boss's drops are added too.
   - Required levels, weapon kind, the two-different-rings rule and one
     item per position all apply, as in `CheckLegal`.
2. **Exact pruning.** A roll is dropped when another roll of the same slot
   is at least as good on every stat that changes the character's derived
   stats, and better on one (rings only within a template). Every fight sees
   gear only through derived stats, so nothing that could win is lost. This
   leaves 22 rolls in Hearthmeadow and 5,345 in Astral Wastes, or 10^4 to
   10^30 legal loadouts.
3. **Four objectives** from the engine's expected-attack maths, all
   higher-is-better: Farm kills per hour, Farm hours per dish (damage taken
   less lifesteal), boss health removed per second, and seconds to die
   without healing against the zone's hardest hitter.
4. **Search.** 20 weightings of the objectives (every split in thirds), each
   searched slot by slot from the best Field Gear set and again from the best
   build any weighting found. The Pareto filter then keeps the builds no other
   build beats on all four. That gives 2–25 builds per zone, weapon kind and
   emblem.
5. **Seeded checks.** Each frontier build fights every Farm monster 400
   times with enough food. For each boss and weapon kind, the best build of
   any emblem is found at the boss's target level, then bisected down to the
   earliest level where it wins at least half of 400 challenges.

The verdicts compare that earliest level's hours in the zone (from the
committed `tools/plans/boss_targets_2026_12_17.json`) with the boss's target:

- **holds:** at least a quarter of the target's hours (a proposed cut-off);
- **early:** sooner than that, but not on arrival;
- **at entry:** already 50% on arrival;
- **gear only:** the target level is the entry level, because levels barely
  move in late zones, so the target can only be about gear.

### Farm: every zone, weapon kind and emblem has a passing build

Entry level, 12 specs per zone (4 weapon kinds × Vitality, Wisdom, Luck):

| Zone | Frontier builds | Beat every Farm monster, committed v4 | With the uncommitted late damage cut |
|---|---:|---:|---:|
| Hearthmeadow → Obsidian Foundry | 24–223 | all | all |
| Moonveil Necropolis | 241 | 188 | 188 |
| Verdant Expanse | 259 | 177 | 177 |
| Crystal Rift | 231 | 117 | 172 |
| Voidborne Citadel | 236 | 14 | 218 |
| Astral Wastes | 238 | **0** | 238 |

- On committed v4 every spec through Voidborne Citadel has at least one
  build that beats every Farm monster, so decision 86 holds for a well-built
  character there. In Astral Wastes the best build beats only three
  quarters of the Farm monsters.
- With the uncommitted late damage cut (Crystal Rift ×0.8, Voidborne ×0.6,
  Astral ×0.4 Farm damage), every spec in every zone has a passing build.
- From Moonveil Necropolis some frontier builds lose a Farm monster. The
  four objectives do not predict which: in Moonveil no failing build is the
  slowest or the least defensive of its spec. Expected-attack maths misses
  monster abilities and fight-to-fight variance, which is why every frontier
  build is also checked with seeded fights.
- The slowest win is 582 s (Verdant Expanse), close to the 600 s limit.

### Bosses: the targets do not hold against attainable gear

96 checks (24 bosses × 4 weapon kinds). Both content versions give the same
verdicts: boss health and target levels are the same in both.

| Verdict | Checks | Where |
|---|---:|---|
| holds | 4 | Mossback (sword L8 2.4 h, bow L9 3.5 h, staff L10 5.1 h of 8 h); Bramblehorn with dagger (L20, 52.7 h of 72 h) |
| early | 5 | Bramblehorn sword, bow, staff (L12, 9.4 h of 72 h); Quarry King staff; Deep Maw sword |
| at entry | 34 | the rest of Ironroot Quarry, and Tideglass Coast → Obsidian Foundry second bosses |
| gear only | 52 | Sunken Archive onward; the best build wins 100% for every weapon kind |
| unreachable | 1 | Mossback with dagger: 0% even at level 11 |

**Why.**

- **The reference gear is far below attainable gear.** Decision 90 solved
  each boss for a 50% win with elite-kind gear: normal drops at median rolls,
  elite drops at the top quarter, no boss drops. Even one roll of each
  obtainable template, best combination chosen, beats the Salt Leviathan
  every time at level 9 with sword or bow. Earlier zones' boss drops alone
  take the bow from 74% to 100%. By zone two the best combination of what a
  player has seen once already clears the zone's bosses on arrival.
- **"50%" is a median over weapon kinds.** At most target levels two weapon
  kinds win almost always and two almost never, so the median sits on a
  cliff. Daggers lose to Mossback even with the best gear.
- **From Sunken Archive the level targets mean nothing.** 8 or 72 hours in
  the zone add no level, so both bosses' targets fall on the entry level and
  the 8 h / 72 h split disappears.

**Needed before boss targets are used again.**

- Set the reference build from what a player has after the target hours of
  drops (best of N rolls), not a fixed percentile.
- Give each weapon kind its own target, or fix the weapon gap first.
- In late zones, set targets in hours of drops rather than levels.

## Files expected to change

- `ad-backend/cmd/balanceaudit/` — reproducible real-engine scenario report.
- `ad-backend/internal/combat/` — balance-contract simulation tests and shared scenario helpers.
- `ad-system/tools/build_catalogue.py` — one generated monster scaling model.
- `ad-system/tools/validate_content.py` — structural checks plus generated scenario contract input validation.
- `ad-system/data/content/monsters.json` and `combat_balance.json` — regenerated canonical content and evidence.
- `ad-system/docs/gameplay/COMBAT_REBALANCE.md` and `PROGRESS.md` — step-by-step evidence ledger.
