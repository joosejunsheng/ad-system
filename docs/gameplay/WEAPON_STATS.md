# Weapon stat lines

**Status: decided and implemented (decisions 68 and 84, 2026-12-16).** The numbers are a first balance pass, not final. The rules live in `data/content/weapon_stats.json`, which `tools/build_catalogue.py` generates. Armour and amulets roll the same way with defense lines: see [ARMOUR_STATS.md](ARMOUR_STATS.md) (decision 69).

## How a weapon works

Every weapon has three kinds of line:

1. **Base line.** Always there: flat attack of the weapon's channel (Flat Melee Attack for swords, axes and daggers, Flat Ranged Attack for bows, Flat Magic Attack for staves).
2. **Attribute lines.** "+N Strength" and similar. Each point works like one attribute level for every derived stat. It grants no XP and does not change the stored level.
3. **Offense lines.** Drawn from a weighted pool. A weapon never rolls a defense stat.

Naming: a "Flat" line adds a number; an "Attack" line adds a percentage.

What is fixed and what is random:

- **Monster drop count:** source rank and rolled tier decide the number of modifiers after the base line.
- **Non-monster profiles:** Field Gear, legacy gear and shop gear use their explicitly defined profile rather than silently inheriting monster rank rules.
- **Random on every craft, drop or purchase:** which stat each line gets (weighted, never the same stat twice) and each line's value.
- **Final once rolled.** Each stored line keeps its range and roll band, so later balance changes never re-range or recolour an existing weapon.
- **Rank is visible power.** Elite and boss monster drops can have more modifiers than normal drops at the same tier. Rank never guarantees a particular stat such as Boss Damage; it only sets the modifier budget.

## Monster-drop modifiers per tier

Every monster item has its base line plus this many random modifiers:

| Tier band | Normal | Elite | Boss |
|---|---:|---:|---:|
| 1–3 | 1 | 2 | 2 |
| 4–7 | 1 | 2 | 3 |
| 8–11 | 2 | 3 | 4 |
| 12–15 | 2 | 3 | 5 |
| 16–20 | 3 | 4 | 6 |

One modifier rolls as an offense line. At two to four modifiers, one is an attribute and the rest are offense. At five or more, two are attributes and the rest are offense.

## Tier capacity for non-monster profiles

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

Maxima run from the tier-1 to the tier-20 value along a curve that is steep in the low tiers and flatter later (decision 75): each line's maximum is tier-1 × (tier-20 / tier-1)^(((tier − 1) / 19)^0.5). Base attack is shown for swords (and bows and staves); axes are ×1.15 and daggers ×0.85.

| Tier | Level | Lines | Base attack (sword) | Attribute | Flat Attack | Flat weapon attack | Penetration | Accuracy | Attack % | Phys/Magic Dmg % | Attack Speed | Crit Chance | Crit Damage | Lifesteal | Boss Damage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 + 2 | 6–8 | 2–3 | 2–3 | 3–4 | 0.8–1.0% | 2–3 | 1.5–2.0% | 1.5–2.0% | 0.8–1.0% | 0.8–1.0% | 3.0–4.0% | 0.4–0.5% | 2.2–3.0% |
| 2 | 3 | 1 + 2 | 13–17 | 3–4 | 4–6 | 6–8 | 1.4–1.8% | 4–5 | 2.2–2.9% | 2.2–2.9% | 1.2–1.6% | 1.1–1.5% | 4.8–6.4% | 0.6–0.8% | 3.4–4.6% |
| 3 | 6 | 1 + 2 | 18–24 | 4–5 | 6–8 | 8–11 | 1.7–2.2% | 4–6 | 2.5–3.4% | 2.5–3.4% | 1.5–2.0% | 1.4–1.8% | 5.8–7.7% | 0.8–1.0% | 4.2–5.6% |
| 4 | 9 | 1 + 3 | 22–30 | 4–6 | 8–10 | 10–13 | 2.0–2.7% | 4–6 | 2.8–3.8% | 2.8–3.8% | 1.7–2.3% | 1.5–2.0% | 6.7–8.9% | 0.8–1.1% | 4.8–6.4% |
| 5 | 12 | 1 + 3 | 28–37 | 4–6 | 9–12 | 12–16 | 2.3–3.1% | 5–7 | 3.2–4.2% | 3.2–4.2% | 2.0–2.6% | 1.7–2.3% | 7.6–10.1% | 1.0–1.3% | 5.4–7.2% |
| 6 | 16 | 1 + 3 | 34–45 | 5–7 | 10–14 | 14–19 | 2.7–3.6% | 6–8 | 3.4–4.6% | 3.4–4.6% | 2.2–2.9% | 1.9–2.5% | 8.4–11.2% | 1.1–1.5% | 5.9–7.9% |
| 7 | 20 | 1 + 3 | 40–53 | 6–8 | 12–16 | 16–22 | 3.0–4.0% | 7–9 | 3.7–4.9% | 3.7–4.9% | 2.4–3.2% | 2.0–2.7% | 9.3–12.4% | 1.2–1.6% | 6.5–8.7% |
| 8 | 24 | 1 + 4 | 46–61 | 6–8 | 14–18 | 19–25 | 3.4–4.5% | 7–9 | 4.0–5.3% | 4.0–5.3% | 2.6–3.5% | 2.2–3.0% | 10.2–13.6% | 1.4–1.8% | 7.1–9.5% |
| 9 | 28 | 1 + 4 | 53–71 | 7–9 | 16–21 | 21–28 | 3.8–5.0% | 8–10 | 4.3–5.7% | 4.3–5.7% | 2.9–3.9% | 2.4–3.2% | 11.1–14.8% | 1.4–1.9% | 7.7–10.3% |
| 10 | 32 | 1 + 4 | 61–81 | 7–9 | 18–24 | 23–31 | 4.1–5.5% | 8–11 | 4.6–6.1% | 4.6–6.1% | 3.2–4.2% | 2.5–3.4% | 12.0–16.0% | 1.6–2.1% | 8.3–11.1% |
| 11 | 37 | 1 + 4 | 68–91 | 8–10 | 20–26 | 26–35 | 4.6–6.1% | 9–12 | 4.8–6.4% | 4.8–6.4% | 3.4–4.5% | 2.8–3.7% | 13.0–17.3% | 1.7–2.3% | 8.9–11.9% |
| 12 | 42 | 2 + 4 | 77–103 | 8–11 | 22–29 | 29–39 | 4.9–6.6% | 10–13 | 5.1–6.8% | 5.1–6.8% | 3.7–4.9% | 2.9–3.9% | 13.9–18.5% | 1.8–2.4% | 9.5–12.7% |
| 13 | 47 | 2 + 4 | 86–115 | 8–11 | 24–32 | 32–43 | 5.4–7.2% | 10–14 | 5.4–7.2% | 5.4–7.2% | 3.9–5.2% | 3.2–4.2% | 14.9–19.8% | 2.0–2.6% | 10.1–13.5% |
| 14 | 52 | 2 + 4 | 97–129 | 9–12 | 27–36 | 36–48 | 5.8–7.8% | 10–14 | 5.7–7.6% | 5.7–7.6% | 4.2–5.6% | 3.3–4.4% | 15.9–21.2% | 2.1–2.8% | 10.8–14.4% |
| 15 | 58 | 2 + 4 | 107–143 | 10–13 | 29–39 | 39–52 | 6.3–8.4% | 11–15 | 6.0–8.0% | 6.0–8.0% | 4.5–6.0% | 3.5–4.7% | 17.0–22.6% | 2.2–3.0% | 11.5–15.3% |
| 16 | 64 | 2 + 5 | 118–158 | 10–13 | 32–43 | 43–57 | 6.8–9.1% | 12–16 | 6.3–8.4% | 6.3–8.4% | 4.7–6.3% | 3.7–4.9% | 18.0–24.0% | 2.4–3.2% | 12.1–16.2% |
| 17 | 71 | 2 + 5 | 130–174 | 10–14 | 35–47 | 47–63 | 7.4–9.8% | 13–17 | 6.6–8.8% | 6.6–8.8% | 5.0–6.7% | 3.9–5.2% | 19.0–25.4% | 2.5–3.4% | 12.8–17.1% |
| 18 | 78 | 2 + 5 | 144–192 | 11–15 | 38–51 | 51–68 | 7.9–10.5% | 14–18 | 6.9–9.2% | 6.9–9.2% | 5.3–7.1% | 4.1–5.4% | 20.2–26.9% | 2.7–3.6% | 13.5–18.0% |
| 19 | 86 | 2 + 5 | 158–210 | 11–15 | 41–55 | 56–74 | 8.4–11.2% | 14–19 | 7.2–9.6% | 7.2–9.6% | 5.7–7.6% | 4.3–5.7% | 21.3–28.4% | 2.8–3.8% | 14.2–19.0% |
| 20 | 95 | 2 + 6 | 172–230 | 12–16 | 45–60 | 60–80 | 9.0–12.0% | 15–20 | 7.5–10.0% | 7.5–10.0% | 6.0–8.0% | 4.5–6.0% | 22.5–30.0% | 3.0–4.0% | 15.0–20.0% |

## What it does to damage

Simulated against an average weapon of the same tier (character at the tier's unlock level, monster Evasion growing by zone). Measured on the earlier geometric curve; tiers 1 and 20 are unchanged by decision 75:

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
