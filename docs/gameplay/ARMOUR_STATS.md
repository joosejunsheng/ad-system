# Armour and amulet stat lines

**Status: decided and implemented (decisions 69 and 84, 2026-12-16).** The numbers are a first balance pass, not final. The rules live in `data/content/armour_stats.json`, which `tools/build_catalogue.py` generates. Weapons are covered in [WEAPON_STATS.md](WEAPON_STATS.md); armour and amulets reuse the same roll mechanics.

## How a piece works

A character wears up to seven items: a weapon, then five armour slots (shield, helm, chest, legs, boots) and an amulet. Every armour piece and amulet has:

1. **Base line.** Always there. Armour: Flat Defense, sized by slot (chest is largest, then shield, legs, helm and boots). Amulet: Flat Max HP.
2. **Attribute lines.** Armour rolls Vitality (60%), Agility (20%) or Wisdom (20%). An amulet can roll any of the seven attributes with equal odds. Each point works like one attribute level and grants no XP.
3. **Bonus lines.** Armour rolls only defense lines. An amulet draws from the defense pool and the weapon offense pool together, at half the weapon values; its offense lines apply to whichever weapon is equipped.

What is fixed and what is random is the same as for weapons:

- **Monster drop count:** source rank and rolled tier decide the number of modifiers after the base line.
- **Non-monster profiles:** Field Gear, legacy gear and shop gear use their separately defined profile.
- **Random on every craft, drop or purchase:** which stat each line gets (weighted, never the same stat twice) and each line's value.
- **Final once rolled.** Each stored line keeps its range and roll band.
- **Rank is visible power.** Elite and boss monster drops can have more modifiers than normal drops at the same tier. Rank chooses only the modifier budget, never a guaranteed individual stat.

## Monster-drop modifiers per tier

Every monster item has its base line plus this many random modifiers:

| Tier band | Normal | Elite | Boss |
|---|---:|---:|---:|
| 1–3 | 1 | 2 | 2 |
| 4–7 | 1 | 2 | 3 |
| 8–11 | 2 | 3 | 4 |
| 12–15 | 2 | 3 | 5 |
| 16–20 | 3 | 4 | 6 |

One modifier is a defense/utility line. At two to four modifiers, one is an attribute and the rest are defense/utility. At five or more, two are attributes and the rest are defense/utility. Amulets and accessories draw their utility lines from their mixed allowed pools.

## Tier capacity for non-monster profiles

| Tiers | Skill level | Armour: attribute + defense | Amulet: attribute + bonus |
|---|---|---|---|
| 1–3 | 1–6 | 1 + 1 | 1 + 2 |
| 4–11 | 9–37 | 1 + 2 | 1 + 3 |
| 12–15 | 42–58 | 2 + 2 | 2 + 3 |
| 16–19 | 64–86 | 2 + 3 | 2 + 4 |
| 20 | 95 | 2 + 3 | 2 + 5 |

Armour carries fewer lines than a weapon of the same tier because a character wears five pieces.

## Defense lines

Weights are out of 81. Each slot shifts the odds a little:

- **Shield:** Flat Defense and Damage Reduction ×1.5.
- **Helm:** Magic Resistance and Crit Resistance ×1.5.
- **Chest:** Flat Max HP and Max HP % ×1.5.
- **Legs:** Flat Max HP and Flat Defense ×1.3.
- **Boots:** Evasion ×2.

Ranges per tier (Max HP, Evasion, Crit Resistance, Healing Received and Damage Reduction are percentages):

| Stat | Weight | T1 | T4 | T8 | T12 | T16 | T20 |
|---|---|---|---|---|---|---|---|
| Flat Max HP | 18 | 15–20 | 26–34 | 52–70 | 107–143 | 220–293 | 450–600 |
| Flat Defense | 17 | 3–4 | 8–10 | 18–24 | 37–49 | 76–101 | 154–205 |
| Magic Resistance | 15 | 4–6 | 11–15 | 27–36 | 56–74 | 113–151 | 230–307 |
| Max HP | 10 | 1.5–2 | 2–2.6 | 2.7–3.6 | 3.8–5.1 | 5.3–7.1 | 7.5–10 |
| Evasion | 9 | 0.8–1 | 1–1.3 | 1.4–1.9 | 2.1–2.8 | 3.1–4.1 | 4.5–6 |
| Crit Resistance | 6 | 1.5–2 | 2–2.7 | 2.9–3.9 | 4.2–5.6 | 6.1–8.2 | 9–12 |
| Healing Received | 4 | 2.2–3 | 2.9–3.9 | 4.1–5.4 | 5.7–7.6 | 8–10.7 | 11.2–15 |
| Damage Reduction | 2 | 0.8–1 | 1–1.3 | 1.4–1.9 | 2.1–2.8 | 3.1–4.1 | 4.5–6 |

**Healing Received** is new with this decision. It raises every automatic heal during Combat (a 450 HP Elixir heals 495 at +10%). It does not change items used from the Inventory.

## Base line ranges

Armour's Flat Defense is sized so a full set of that tier cuts damage from the zone's monsters by roughly 8% at tier 1, rising to 16% at tier 20. The amulet's Max HP grows from 30 to 600, and every other line (Max HP, Max HP %, Evasion and the rest) uses the weapon lines' front-loaded curve (decision 75); armour Flat Defense keeps its zone-matched curve.

| Tier | Level | Shield | Helm | Chest | Legs | Boots | Amulet (Max HP) |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 6–8 | 3–4 | 7–9 | 4–6 | 3–4 | 22–30 |
| 4 | 9 | 14–19 | 8–10 | 16–21 | 10–14 | 8–10 | 74–99 |
| 8 | 24 | 35–47 | 17–23 | 40–53 | 26–35 | 17–23 | 139–185 |
| 12 | 42 | 73–97 | 36–48 | 82–109 | 55–73 | 36–48 | 220–293 |
| 16 | 64 | 148–198 | 74–99 | 166–222 | 111–148 | 74–99 | 322–430 |
| 20 | 95 | 301–401 | 151–201 | 338–451 | 226–301 | 151–201 | 450–600 |

## Rolls and colours

Identical to weapons: each line rolls between 75% and 100% of its tier maximum, and its colour shows where the roll landed: grey (bottom quarter, 25% of rolls), white (60%), blue (12%) and gold (top 5%, 3%).

## What a set does

Simulated with the real combat engine, a level-1 character in the first zone, one hour, average rolls:

| Setup | Elixirs used per hour |
|---|---|
| No armour | 206 |
| Full tier-1 set | 181 (−12%) |
| Full tier-3 set | 160 (−22%) |

Armour helps sustain but does not solve healing on its own; food balance is still open.

## Not decided or not built yet

- Armour crafting and drops. Tier-1 pieces are sold in Hearthmeadow Supply: helm 30, chest 50, legs 40, boots 30 and shield 40 gold; the Quartz Amulet 60 gold.
- Equip level requirements are not enforced.
- A shield can be worn with any weapon; there is no two-handed rule.
- Late-game defense still falls behind monster scaling in the last zones and needs a balance pass.
