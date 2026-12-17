# Combat system specification (legacy history)

> **Superseded by [COMBAT_SYSTEM_DESIGN.md](COMBAT_SYSTEM_DESIGN.md), version 1.1 (2026-12-08).** The user supplied a newer attribute/progression contract after this document was written. This file is retained to explain the combat-first prototype and its save/UI assumptions; do not use its formulas for new Go services or content.

Version 1.0, 2026-12-08 (Asia/Singapore). This is the historical Python combat-first specification. It was supplied as authoritative at the time and superseded version 0.1 (2026-12-07), but the newer [COMBAT_SYSTEM_DESIGN.md](COMBAT_SYSTEM_DESIGN.md) now supersedes this file for all new work. Its formulas and prototype proposals are retained to explain the old save/UI implementation only.

All values live in [`data/balance/combat.json`](../../data/balance/combat.json). The engine is [`legacy/prototype/combat.py`](../../legacy/prototype/combat.py), and the tests are in [`legacy/tests/test_combat.py`](../../legacy/tests/test_combat.py).

## Corrections from version 0.1

1. Armor Penetration and Magic Penetration are percentages, not flat values.
2. Accuracy is separate from final hit chance.
3. Physical Attack and Magic Attack are the attack-power values. The generic Attack stat is removed.
4. Luck's second effect is a defined Equipment Proc Chance. It is not a general status-effect system.
5. Defense, penetration and damage reduction use one fixed calculation order.
6. Attribute bonuses are applied exactly once, on top of base values.

## 1. Primary attributes

All seven attributes start at 10. A percentage point is an absolute addition: 5% plus 1 point is 6%.

| Attribute | Effect 1 (per point) | Effect 2 (per point) |
|---|---|---|
| Strength | +2 Physical Attack | +0.1% Armor Penetration |
| Agility | +0.01 attacks/sec | +0.1% Evasion |
| Intelligence | +2 Magic Attack | +0.1% Magic Penetration |
| Vitality | +20 Maximum HP | +2 Defense |
| Dexterity | +0.2% Accuracy | +0.1% Critical Chance |
| Luck | +1% Critical Damage | +0.1% Equipment Proc Chance |
| Wisdom | +2 Magic Resistance | +0.1% Critical Resistance |

Luck's proc chance only affects equipment or passive effects explicitly designed to trigger at random.

## 2. Base values (before attributes)

| Stat | Base | Stat | Base |
|---|---|---|---|
| Physical Attack | 100 | Evasion | 5% |
| Magic Attack | 100 | Armor Penetration | 0% |
| Maximum HP | 1,000, +3.5% per combat level (decision 89) | Magic Penetration | 0% |
| Defense | 100 | Critical Resistance | 0% |
| Magic Resistance | 100 | Lifesteal | 0% |
| Attack Speed | 1.0/s | Boss Damage | 0% |
| Accuracy | 100% | Damage Reduction | 0% |
| Critical Chance | 5% | Cooldown Reduction | 0% |
| Critical Damage | 150% | Movement Speed | 100% |

Healing and HP regeneration are not included.

## 3. Independent secondary stats

These get no direct bonus from attributes. They come from equipment, accessories, passives and buffs: Boss Damage, Lifesteal, Damage Reduction, Cooldown Reduction, Movement Speed, Physical Damage Bonus and Magic Damage Bonus. The last two are percentage modifiers.

## 4. Level 1 character (all attributes 10)

Physical Attack 120, Magic Attack 120, Maximum HP 1,200, Defense 120, Magic Resistance 120, Attack Speed 1.10/s, Accuracy 102%, Critical Chance 6%, Critical Damage 160%, Evasion 6%, Armor and Magic Penetration 1%, Critical Resistance 1%, Equipment Proc Chance 1%. All other stats are 0% except Movement Speed, which is 100%.

The test `test_level_one_stats_match_specification` checks this table.

## 5. Formulas

- **Attack power.** PA = 100 + 2·STR + equipment PA. MA = 100 + 2·INT + equipment MA.
- **Hit chance.** HitChance = clamp(Accuracy − target Evasion, 5%, 100%). Accuracy may exceed 100%. A miss deals no damage and no lifesteal.
- **Critical chance.** CritChance = clamp(5% + 0.1%·DEX − target Critical Resistance, 0%, 75%).
- **Critical damage.** 150% + 1%·LUK. A critical hit multiplies damage by CritDamage/100.
- **Penetration.** Effective Defense = Defense × (1 − Armor Penetration). Effective Magic Resistance = Magic Resistance × (1 − Magic Penetration).
- **Mitigation.** Damage multiplier = 1000 / (1000 + effective Defense or Magic Resistance).
- **Damage reduction.** Applied after mitigation: × (1 − Damage Reduction).
- **Bonuses.** × (1 + Physical or Magic Damage Bonus), then × (1 + Boss Damage) against bosses only.
- **Final damage.** Attack power × skill coefficient × damage bonus × boss multiplier × crit multiplier × mitigation × (1 − Damage Reduction). The skill coefficient belongs to the attack or skill; a basic attack uses 1.0.
- **Lifesteal.** Healing = actual damage dealt × Lifesteal, using damage after mitigation and never above Maximum HP.
- **Attack speed.** 1.0 + 0.01·AGI attacks/sec. The attack interval is 1 / Attack Speed.
- **Cooldown reduction.** Final cooldown = base × (1 − CDR).
- **Movement speed.** Final = base × (1 + bonus).
- **Equipment proc chance.** Item base chance + 0.1%·LUK.

Use floating point for intermediate values. Round only final damage and HP changes. Use a seeded random number generator for hit, critical and proc rolls.

## 6. Caps

| Stat | Cap | Stat | Cap |
|---|---|---|---|
| Critical Chance | 75% | Damage Reduction | 60% |
| Evasion | 50% | Cooldown Reduction | 40% |
| Armor Penetration | 50% | Lifesteal | 20% |
| Magic Penetration | 50% | Equipment Proc Chance | 50% |
| Critical Resistance | 50% | Final hit chance | 100% |

Critical Damage, Attack Speed, Boss Damage and Movement Speed should use configurable or soft limits rather than early hard caps.

## 7. Calculation order

1. Determine the attack type (physical or magic) and the target.
2. Roll hit or miss from Accuracy against Evasion.
3. Base damage = attack power × skill coefficient.
4. Apply the physical or magic damage bonus, then Boss Damage if applicable.
5. Roll a critical hit after Critical Resistance, and apply Critical Damage on success.
6. Apply penetration to the target's Defense or Magic Resistance.
7. Apply defensive mitigation.
8. Apply Damage Reduction.
9. Subtract HP and check for death.
10. Apply Lifesteal and process eligible proc effects.

## 8. Stacking rules

Flat Attack, HP and Defense are additive. Physical Damage Bonus, Magic Damage Bonus and Boss Damage are each additive within their own category. Critical Chance, Critical Damage and both penetrations are additive percentage points. Damage Reduction, Cooldown Reduction and Lifesteal are additive percentage points, then capped.

Different categories multiply together. For example, Physical Damage Bonus 20% and Boss Damage 30% give 1.2 × 1.3 = 1.56 against a boss.

## 9. Deliberately excluded

The current design has none of the following:

- Shields
- Damage over time
- Multi-hit
- Block
- Counterattack
- Execute damage
- Stun
- Mana or energy
- HP regeneration
- Healing effectiveness
- A generic damage bonus
- A skill damage bonus

## 10. Architecture

The engine has four layers:

1. Base attributes, stored in character data.
2. Derived stats: base value plus attributes.
3. Independent bonuses from equipment, skills and buffs, then caps.
4. Runtime combat calculation.

Every base value, conversion rate, cap and constant is configuration data, not hard-coded logic.

## 11. Validation still owed

The user asked for simulations on four questions:

- Attribute progression at 50, 100 and 500 points.
- Whether equipment matters without making attributes irrelevant.
- Whether high Vitality becomes unkillable.
- Whether physical, magic and hybrid builds stay competitive.

Early observation from the prototype simulation (2026-12-08): at low levels the 1,000 mitigation constant dwarfs the base Defense of about 120. That makes Defense and Magic Resistance from Vitality and Wisdom weak compared with Maximum HP. For example, 33 points in Vitality cut incoming physical damage by only about 5.6%, but add 55% HP. This is a balance question for the user, not a change.

## Runtime rules carried forward

- Each combat attribute is an independent 1–99 track on the shared XP curve (decision 67). There are no classes; equipment and attributes define style.
- Automatic encounters use selected gear and food. Defeat stops the hunt without equipment loss.

## Prototype proposals (not confirmed)

Added on 2026-12-08 to make idle combat playable. Each is marked under `proposed` in the balance file.

- **Attribute points.** 3 points per combat level above 1, freely allocated. Returning all points is free in the prototype.
- **Snapshot.** Stats, monster and food are snapshotted when a hunt starts. Allocation or equipment changes apply from the next hunt.
- **Attack style.** The player picks Physical strike (PA vs Defense) or Magic bolt (MA vs Magic Resistance) per hunt until weapons define the attack type.
- **Encounters.** One monster at a time. Both sides attack at multiples of their attack interval, and the player acts first on ties. After a victory there is a 3-second respawn delay. Starweaving combat "speed" shortens this delay; combat "XP" multiplies XP per kill.
- **HP between encounters.** HP carries over between fights. There is no regeneration, so food and lifesteal are the only healing. HP is full at the start of every hunt.
- **Food.** Auto-eats one food at or below 50% HP, at the start of a fight and after each surviving hit. Food healing was rescaled to the new HP scale: tier t heals 150 + 150·t, so Pond Minnow Broth heals 300.
- **Minimum damage.** 1 per landed hit, so every fight ends.
- **Rounding.** Final damage and lifesteal round half up.
- **Defeat.** Ends the hunt. The interrupted fight gives no reward.
- **Eight-hour limit.** An encounter must finish before the deadline to count.
- **Determinism.** Each encounter is seeded from a secret per-hunt seed (never sent to the client) and the encounter number. Loot uses a separate seeded stream. A split settlement equals one long settlement.
- **Hearthmeadow monsters.** These numbers come from simulations aiming at roughly 5–25% HP lost per fight at the recommended level.

  | Monster | Level | HP | Attack | Defense / MR | XP | Gold | Drops |
  |---|---|---|---|---|---|---|---|
  | Mossrat | 1 | 450 | PA 35 | 20 / 20 | 6 | 1 | 15% hide |
  | Thornback Boar | 4 | 1,000 | PA 42 | 70 / 40 | 16 | 1–2 | 30% hide |
  | Hollow Wisp | 8 | 800 | MA 45 (magic) | 170 / 40 | 28 | 2–3 | 8% quartz |
  | Bramble Warden | 12 | 2,000 | PA 55 | 150 / 90 | 60 | 4–6 | 20% quartz, 40% hide |

  The Hollow Wisp resists physical damage, so Intelligence builds have a reason to exist.
- **Food in the combat-only slice.** Food comes only from the dev-tools grant (+20 broth) or broth already cooked in the save, because the other skills are hidden. A real source (re-enabling fishing and cooking, or a shop) is an open decision.
