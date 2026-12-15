# Weapon stat lines

**Status: decided and implemented (decision 68, 2026-12-15).** The numbers are a first balance pass, not final. The rules live in `data/content/weapon_stats.json`, which `tools/build_catalogue.py` generates. Armour and amulets roll the same way with defense lines: see [ARMOUR_STATS.md](ARMOUR_STATS.md) (decision 69).

## How a weapon works

Every weapon has three kinds of line:

1. **Base line.** Always there: flat attack of the weapon's channel (Flat Melee Attack for swords, axes and daggers, Flat Ranged Attack for bows, Flat Magic Attack for staves).
2. **Attribute lines.** "+N Strength" and similar. Each point works like one attribute level for every derived stat. It grants no XP and does not change the stored level.
3. **Offense lines.** Drawn from a weighted pool. A weapon never rolls a defense stat.

Naming: a "Flat" line adds a number; an "Attack" line adds a percentage.

What is fixed and what is random:

- **Fixed by tier:** how many attribute and offense lines a weapon has.
- **Random on every craft, drop or purchase:** which stat each line gets (weighted, never the same stat twice) and each line's value.
- **Final once rolled.** Each stored line keeps its range and roll band, so later balance changes never re-range or recolour an existing weapon.
- **Same rules for every source.** Bought, crafted, monster drops and hidden boss weapons all roll identically: no extra lines, no guaranteed Boss Damage, and crafting level does not change the odds.

## Lines per tier

| Tiers | Skill level | Attribute lines | Offense lines |
|---|---|---|---|
| 1–3 | 1–6 | 1 | 2 |
| 4–7 | 9–20 | 1 | 3 |
| 8–11 | 24–37 | 1 | 4 |
| 12–15 | 42–58 | 2 | 4 |
| 16–19 | 64–86 | 2 | 5 |
| 20 | 95 | 2 | 6 |

## Attribute lines

| Weapon | Own attribute (60%) | 20% | 20% |
|---|---|---|---|
| Sword, Axe | Strength | Agility | Luck |
| Dagger | Agility | Strength | Luck |
| Bow | Dexterity | Agility | Luck |
| Staff | Intelligence | Agility | Luck |

Two attribute lines on one weapon are always different attributes. Vitality and Wisdom never appear.

## Offense lines and their odds

| Stat | Weight | Rarity | What it adds |
|---|---|---|---|
| Flat Attack | 17 | Common | Flat attack to every channel, before percentages |
| Flat Melee/Ranged/Magic Attack | 17 | Common | Flat attack to the weapon's channel |
| Armour/Magic Penetration | 15 | Common | Percentage of the monster's Defense (or Magic Resistance) ignored |
| Accuracy | 13 | Common | Hit-chance points |
| Attack | 10 | Uncommon | Percentage of the weapon's channel attack |
| Physical/Magic Damage | 8 | Uncommon | Percentage more damage |
| Attack Speed | 7 | Rare | Percentage faster attacks |
| Crit Chance | 5 | Rare | Crit-chance points |
| Crit Damage | 4 | Rare | Crit-damage points |
| Lifesteal | 2 | Very rare | Percentage of damage healed |
| Boss Damage | 1 | Very rare | Percentage more damage against bosses |

Staves roll Magic Penetration and Magic Damage; every other weapon rolls Armour Penetration and Physical Damage.

- **Accuracy matters later.** Hit chance is 95% plus Accuracy minus the monster's Evasion. Evasion grows from about 10% in the first zone to about 52% in the last, where a character with no Accuracy bonus hits about 43% of the time; +20 Accuracy raises that to 63%.
- **Why Lifesteal and Boss Damage are rarest:** Lifesteal saves healing food in every idle run, and Boss Damage pays off where the best rewards are.

**Weapon type identity.** Each type shifts the weights and its base attack:

| Type | Base attack | Weight changes |
|---|---|---|
| Sword | ×1.00 | none |
| Axe | ×1.15 | Crit Damage ×2, Attack Speed ×0.5 |
| Dagger | ×0.85 | Attack Speed ×2, Crit Chance ×2 |
| Bow | ×1.00 | Accuracy ×1.5, Crit Chance ×1.5 |
| Staff | ×1.00 | Penetration ×1.5, Damage % ×1.5 |

## Rolling a value and its colour

1. Roll the line's quality band:

| Band | Colour | Chance | Part of the range |
|---|---|---|---|
| Grey | grey | 25% | bottom quarter |
| White | white | 60% | 25%–75% |
| Blue | blue | 12% | 75%–95% |
| Gold | gold | 3% | top 5% |

2. Roll a uniform position inside the band; value = min + (max − min) × position, rounded to a whole number (flat lines) or one decimal (percent lines).

Every line's range runs from 75% to 100% of its tier maximum, so a perfect line is one-third better than the worst. On low tiers a range can be only one or two numbers wide (2–3), so two lines can show the same value in different colours; the colour is the rolled band.

## Ranges per tier

Maxima grow geometrically from tier 1 to tier 20. Base attack is shown for swords (and bows and staves); axes are ×1.15 and daggers ×0.85.

| Tier | Level | Lines | Base attack (sword) | Attribute | Flat Attack | Flat weapon attack | Penetration | Accuracy | Attack % | Phys/Magic Dmg % | Attack Speed | Crit Chance | Crit Damage | Lifesteal | Boss Damage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 + 2 | 6–8 | 2–3 | 2–3 | 3–4 | 0.8–1.0% | 2–3 | 1.5–2.0% | 1.5–2.0% | 0.8–1.0% | 0.8–1.0% | 3.0–4.0% | 0.4–0.5% | 2.2–3.0% |
| 2 | 3 | 1 + 2 | 7–9 | 2–3 | 3–4 | 4–5 | 0.8–1.1% | 2–3 | 1.7–2.2% | 1.7–2.2% | 0.8–1.1% | 0.8–1.1% | 3.3–4.4% | 0.4–0.6% | 2.5–3.3% |
| 3 | 6 | 1 + 2 | 8–11 | 3–4 | 3–4 | 4–5 | 1.0–1.3% | 3–4 | 1.8–2.4% | 1.8–2.4% | 0.9–1.2% | 0.9–1.2% | 3.7–4.9% | 0.4–0.6% | 2.8–3.7% |
| 4 | 9 | 1 + 3 | 10–13 | 3–4 | 4–5 | 4–6 | 1.1–1.5% | 3–4 | 2.0–2.6% | 2.0–2.6% | 1.0–1.4% | 1.0–1.3% | 4.1–5.5% | 0.5–0.7% | 3.0–4.0% |
| 5 | 12 | 1 + 3 | 12–16 | 3–4 | 4–6 | 6–8 | 1.3–1.7% | 3–4 | 2.1–2.8% | 2.1–2.8% | 1.1–1.5% | 1.1–1.5% | 4.6–6.1% | 0.6–0.8% | 3.4–4.5% |
| 6 | 16 | 1 + 3 | 14–19 | 4–5 | 5–7 | 7–9 | 1.4–1.9% | 4–5 | 2.3–3.1% | 2.3–3.1% | 1.3–1.7% | 1.2–1.6% | 5.1–6.8% | 0.7–0.9% | 3.7–4.9% |
| 7 | 20 | 1 + 3 | 16–22 | 4–5 | 6–8 | 8–10 | 1.7–2.2% | 4–5 | 2.5–3.3% | 2.5–3.3% | 1.4–1.9% | 1.4–1.8% | 5.7–7.6% | 0.8–1.0% | 4.1–5.5% |
| 8 | 24 | 1 + 4 | 20–26 | 4–6 | 7–9 | 9–12 | 1.9–2.5% | 4–6 | 2.7–3.6% | 2.7–3.6% | 1.7–2.2% | 1.4–1.9% | 6.3–8.4% | 0.8–1.1% | 4.5–6.0% |
| 9 | 28 | 1 + 4 | 23–31 | 4–6 | 8–11 | 10–14 | 2.1–2.8% | 5–7 | 2.9–3.9% | 2.9–3.9% | 1.8–2.4% | 1.6–2.1% | 7.0–9.3% | 0.9–1.2% | 5.0–6.7% |
| 10 | 32 | 1 + 4 | 28–37 | 5–7 | 9–12 | 13–17 | 2.4–3.2% | 5–7 | 3.2–4.3% | 3.2–4.3% | 2.0–2.7% | 1.7–2.3% | 7.8–10.4% | 1.0–1.3% | 5.6–7.4% |
| 11 | 37 | 1 + 4 | 33–44 | 5–7 | 11–15 | 14–19 | 2.8–3.7% | 6–8 | 3.5–4.7% | 3.5–4.7% | 2.2–3.0% | 2.0–2.6% | 8.7–11.6% | 1.1–1.5% | 6.1–8.1% |
| 12 | 42 | 2 + 4 | 39–52 | 6–8 | 13–17 | 17–23 | 3.2–4.2% | 7–9 | 3.8–5.1% | 3.8–5.1% | 2.5–3.3% | 2.1–2.8% | 9.6–12.8% | 1.3–1.7% | 6.8–9.0% |
| 13 | 47 | 2 + 4 | 46–61 | 7–9 | 15–20 | 20–27 | 3.6–4.8% | 8–10 | 4.1–5.5% | 4.1–5.5% | 2.8–3.7% | 2.3–3.1% | 10.7–14.3% | 1.4–1.9% | 7.4–9.9% |
| 14 | 52 | 2 + 4 | 54–72 | 7–9 | 17–23 | 23–31 | 4.1–5.5% | 8–11 | 4.5–6.0% | 4.5–6.0% | 3.1–4.1% | 2.5–3.4% | 11.9–15.9% | 1.6–2.1% | 8.2–11.0% |
| 15 | 58 | 2 + 4 | 64–86 | 8–10 | 20–27 | 27–36 | 4.7–6.2% | 9–12 | 4.9–6.5% | 4.9–6.5% | 3.4–4.6% | 2.8–3.7% | 13.3–17.7% | 1.7–2.3% | 9.1–12.1% |
| 16 | 64 | 2 + 5 | 76–102 | 8–11 | 24–32 | 32–43 | 5.3–7.1% | 10–13 | 5.3–7.1% | 5.3–7.1% | 3.9–5.2% | 3.1–4.1% | 14.7–19.6% | 2.0–2.6% | 10.1–13.4% |
| 17 | 71 | 2 + 5 | 90–120 | 9–12 | 28–37 | 38–50 | 6.1–8.1% | 11–15 | 5.8–7.8% | 5.8–7.8% | 4.3–5.8% | 3.4–4.5% | 16.4–21.8% | 2.2–2.9% | 11.1–14.8% |
| 18 | 78 | 2 + 5 | 107–143 | 10–13 | 33–44 | 44–58 | 6.9–9.2% | 12–16 | 6.3–8.4% | 6.3–8.4% | 4.8–6.4% | 3.8–5.0% | 18.2–24.3% | 2.4–3.2% | 12.3–16.4% |
| 19 | 86 | 2 + 5 | 127–169 | 11–15 | 38–51 | 51–68 | 7.9–10.5% | 14–18 | 6.9–9.2% | 6.9–9.2% | 5.4–7.2% | 4.1–5.5% | 20.2–27.0% | 2.7–3.6% | 13.6–18.1% |
| 20 | 95 | 2 + 6 | 150–200 | 12–16 | 45–60 | 60–80 | 9.0–12.0% | 15–20 | 7.5–10.0% | 7.5–10.0% | 6.0–8.0% | 4.5–6.0% | 22.5–30.0% | 3.0–4.0% | 15.0–20.0% |

## What it does to damage

Simulated against an average weapon of the same tier (character at the tier's unlock level, monster Evasion growing by zone):

| Tier | All lines at the bottom | All lines perfect | Perfect vs worst |
|---|---|---|---|
| 1 | ×0.98 | ×1.02 | ×1.04 |
| 12 | ×0.95 | ×1.07 | ×1.13 |
| 20 | ×0.88 | ×1.16 | ×1.32 |

Rolls barely matter early on; at the end a perfect weapon is about a third stronger than the worst.

## Implementation

- **Server.** `internal/content/weapons.go` loads the rules and the weapon templates (`equipment.json` rows with `stat_rules: weapon_stats`). `internal/gear` rolls a weapon, stores it in `equipment_instances.rolled_stats` (version 2: type, combat weapon, channel, tier, base, attributes, offense, each line with value, min, max and quality), validates stored rolls before trusting them, and turns lines into combat bonuses. The combat engine's gear bonuses gained attribute points, Accuracy, Crit Chance, Crit Damage, Armour and Magic Penetration, and Attack Speed.
- **Legacy weapons.** The +5 single-stat starter and shop weapons made before this decode as one fixed base line and keep working.
- **Client.** The Inventory and the shop show each line coloured by its band, with its range; a weapon's tile is tinted by its best line.
- **Not built yet:** crafting weapons, weapon drops, enhancement and rerolling. Weapons above tier 1 can only be rolled by the server today.
