# Equipment Positions and Monster-Drop Proposal

**Status:** proposed design — not yet an implementation commitment

## Decision boundary

The world has 10 resource regions containing 12 combat zones. Hearthmeadow is the starter identity for both systems. Monster equipment is a targeted drop system, not a reward from every monster.

Early crafting makes predictable low-stat fallback gear. Monster equipment is the usual wearable progression. Later crafting consumes rare boss recipes, boss components and high-tier materials to make endgame equipment.

## Equipment layout: 11 equipped positions

| Position | Item type | Current state | Role |
|---|---|---|---|
| Weapon | weapon | implemented | Defines combat channel and primary combat training attribute. |
| Offhand | shield | implemented | Defensive secondary slot; currently compatible with every weapon. |
| Helm | helm | implemented | Defensive armour. |
| Upper body | chest | implemented | Largest defensive armour contribution. |
| Lower body | legs | implemented | Major defensive armour contribution. |
| Gloves | gloves | proposed | Precision, attack-speed and modest defense. |
| Shoes | boots | implemented | Evasion, defense and future movement utility. |
| Amulet | amulet | implemented | Rare all-build offensive/utility accessory; `amulet` remains the player-facing label and stable identifier. |
| Ring 1 | ring | proposed | Rare all-build offensive/utility accessory. |
| Ring 2 | ring | proposed | Same item type as Ring 1; a ring can occupy either ring position. |
| Earring pair | earring | proposed | One item represents the pair; rare all-build offensive/utility accessory. |

There are **11 positions**, but only **10 item types** because both ring positions accept a `ring`. The system must never have separate item types such as `ring_1` and `ring_2`.

## Compatibility and duplication rules

- A ring fits either Ring 1 or Ring 2; an earring pair has one position.
- A player may equip two different ring instances.
- A named ring template is `unique-equipped`: the same named template cannot occupy both ring positions.
- Amulet, ring and earring templates are channel-neutral: their base and rolled lines must benefit melee, ranged and magic builds without requiring a weapon swap.
- Equipment changes remain blocked during every active activity; a Farm freezes its full loadout at start.

## Power budget

Physical armour owns survival. Accessories are rarer and slightly offense-oriented, but cannot become the dominant source of damage.

| Type | Intended primary contribution | Relative offensive budget | Relative defensive budget |
|---|---|---:|---:|
| Weapon | Channel attack and weapon attributes | 100 | 0 |
| Shield | Defense, HP, resistance | 10 | 80 |
| Helm | Defense, HP, resistance | 10 | 55 |
| Upper body | Defense and HP | 10 | 100 |
| Lower body | Defense, HP, evasion | 10 | 70 |
| Gloves | Accuracy, attack speed, modest defense | 25 | 35 |
| Shoes | Evasion, defense, future movement | 15 | 40 |
| Amulet | Universal offense / utility | 35 | 20 |
| Each ring | Universal offense / utility | 25 | 10 |
| Earring pair | Universal offense / utility | 20 | 15 |

These are relative balance weights, not literal stat values. Across a complete loadout, accessories must contribute no more than roughly **15% of final offensive output** before temporary buffs. That protects weapon choice as the main build identity.

### Accessory line pools

Accessories may roll only channel-neutral stats in the first version:

- Attack %
- Accuracy
- Critical Chance
- Critical Damage
- Attack Speed
- Luck, Agility or Dexterity
- Max HP %, Healing Received %, Magic Resistance or Crit Resistance at lower weight

They must not roll flat melee/ranged/magic attack, Strength-only, Intelligence-only, or channel-specific penetration in the first version. A future `universal penetration` stat needs an explicit combat-engine definition before it can enter this pool.

## Hearthmeadow drop catalogue: 19 templates

No more than three templates of any item type appear in one combat region. Accessories have one template each and are boss-only in Hearthmeadow.

**Tiers and required levels (decision 74).** Each template has a fixed required level and rolls its tier when it drops, the higher tier rarer: normal drops tier 1 (80%) or 2 (20%), required level 1–8; elite drops tier 2 (80%) or 3 (20%), level 8–18 (elite weapons level 12); boss drops tier 3 (80%) or 4 (20%), level 15–25. A weapon checks the attribute it trains; any other item checks the highest combat attribute. Per-item levels: Boarhide Leggings 1, Carapace Buckler 3, Rootlurker Grips 5, Drakelet Scale Cap 8; Thornroot Staff, Matriarch's Bow and Copperhorn Blade 12, Treantbark Coat 8, Briarstep Shoes 10, Chargerhide Gauntlets 15, Deepwell Boots 16, Wellwarden Bulwark 18; Mossback Hood 15, Stolen Apron 18, Pantry Thief's Locket and Mossback's Gilded Earrings 20, Bramblehorn Greaves 22, Antlered Ring and Heartbriar Charm 25.

### Normal targets — four templates

| Monster | Item | Type | Drop chance |
|---|---|---|---:|
| Thornback Boar | Boarhide Leggings | Lower body | 1.0% |
| Copper Beetle | Carapace Buckler | Shield | 1.0% |
| Willow Rootlurker | Rootlurker Grips | Gloves | 1.0% |
| Young Drakelet | Drakelet Scale Cap | Helm | 1.0% |

The other eight Hearthmeadow normal monsters are resource, gold, future-material and collection targets only.

### Elite targets — eight templates

| Monster | Item | Type | Drop chance |
|---|---|---|---:|
| Thornroot Treant | Thornroot Staff | Weapon | 4.0% |
| Thornroot Treant | Treantbark Coat | Upper body | 4.0% |
| Briarclaw Matriarch | Matriarch's Bow | Weapon | 4.0% |
| Briarclaw Matriarch | Briarstep Shoes | Shoes | 4.0% |
| Copperhorn Charger | Copperhorn Blade | Weapon | 4.0% |
| Copperhorn Charger | Chargerhide Gauntlets | Gloves | 4.0% |
| Old Well Warden | Wellwarden Bulwark | Shield | 4.0% |
| Old Well Warden | Deepwell Boots | Shoes | 4.0% |

### Boss targets — seven templates

| Boss | Item | Type | Drop chance |
|---|---|---|---:|
| Mossback the Pantry Thief | Mossback Hood | Helm | 10.0% |
| Mossback the Pantry Thief | Stolen Apron | Upper body | 10.0% |
| Mossback the Pantry Thief | Pantry Thief's Locket | Amulet | 5.0% |
| Mossback the Pantry Thief | Mossback's Gilded Earrings | Earring pair | 5.0% |
| Bramblehorn | Bramblehorn Greaves | Lower body | 10.0% |
| Bramblehorn | Antlered Ring | Ring | 5.0% |
| Bramblehorn | Heartbriar Charm | Amulet | 5.0% |

This yields 19 initial templates: 4 normal, 8 elite and 7 boss. Bosses carry the accessories because accessories are rarer, are weapon-agnostic and have build-wide value.

## Full 12-zone tier catalogue and roll floors

The generator applies the same **4 normal / 8 elite / 7 boss** template shape to every combat zone (228 monster-exclusive templates total). The supplied catalog's shared non-Hearthmeadow rank profiles intentionally represent a **zone/rank pool**, not a misleading claim that a single monster owns every template. Every generated template uses a stable `EQ-T…` equipment code and a placeholder name until narrative naming is approved.

| Source rank | Per-template base chance | Roll floor | Role |
|---|---:|---:|---|
| Normal | 1% | 75% | Optional gap-fill gear; most normals remain material/gold targets. |
| Elite | 4–8% | 82% | Primary repeatable upgrade path. |
| Boss | 10–20% (accessories half) | 88–90% | Rarer completion and accessory path. |
| Tier 19–20 boss weapon unique | Boss rate | 94% | Endgame strong floor, with normal tier line count/caps. |

Zones map to tier bands 1; 2; 3–4; 5–6; 7–8; 9–10; 11–12; 13–14; 15–16; 17–18; 19; and 19–20. The higher floor narrows the disclosed rolled range while preserving the template cap and the same stat-line rules. It does not add hidden lines or reroll existing equipment.

The generated `combat_balance.json` and `tables/combat_balance.md` bind each zone's intended high tier to its supplied normal/elite/boss HP and outgoing-attack averages. Validation requires rank difficulty ordering and non-decreasing reference weapon/armour bases. These are proposed balance safeguards, not production-tuned guarantees.

See [equipment catalogue content migration](../architecture/EQUIPMENT_CATALOGUE_MIGRATION.md) for deployment, active-Farm compatibility and rollback rules.

## Acquisition rules

- Normal equipment is optional, low-chance and not required to progress.
- Elites are the main target-farming source for armour and weapon upgrades.
- Bosses provide the rarest accessories and named defensive pieces; they are not entered automatically by Farm.
- Every roll is server-owned, deterministic from the frozen Farm/battle seed, and creates a unique equipment instance only on successful settlement.
- The actual rolled stats use canonical slot/tier rules. Source never grants hidden extra lines.
- Early crafted gear has a lower fixed baseline and fills missing slots. It is not intended to beat a good monster roll.
- Endgame crafting requires a boss recipe plus boss components and high-tier materials; it is a targetable project, not the default low-level gear source.

## Measured rates (simulation, 2026-12-15)

Before decision 73, a zone Farm drew each normal at weight 9,900 and each elite at 100, and never entered bosses. Simulated with the real Farm engine (Hearthmeadow, 8-hour runs, ample healing), that makes about 0.3% of fights elites: a level-1 character meets about 6 elites per run and gets about 0.5 elite items, against about 6 normal-monster items. A specific elite item takes about 17 runs. Raising the elite weight to 300 gives about 21 elites and 1.2 elite items per run; 500 gives about 29 and 2.9. With healing, a level-1 character wins every elite fight. Full table in PROGRESS.md (2026-12-15 entry). **Applied (decision 73):** elites now use weight 300, and a fixed single-monster Farm accepts only normals.

## Implementation sequence

1. Add `gloves`, `ring_1`, `ring_2`, and `earring` equipment positions to shared equipment-slot validation, persistence, API contracts and Inventory UI.
2. Keep `amulet` as the stable database/API and player-facing label.
3. Add `ring` and `earring` template types and compatibility validation; enforce unique-equipped named ring templates.
4. Add ring/earring roll pools and tests before generating their drops.
5. Replace the current 36 Hearthmeadow drop templates with this 19-template catalogue.
6. Validate every region: at most three templates of a type, no unknown source monster, accessory count lower than armour count, and no active Farm snapshot regression.

## Reference patterns

- A conventional action-RPG layout uses weapon/offhand, helm, body, gloves, boots, amulet and two rings.
- Guild Wars 2 demonstrates multiple jewellery positions: one amulet, two rings and two accessories; it also treats those trinkets as a meaningful but bounded share of total gear benefit.
- MapleStory supports multiple accessory categories and multiple rings, demonstrating the collection/target-farming value of accessory variety.

Aether Dungeon intentionally uses only one earring-pair position and no belt, face, eye, shoulder or cosmetic-stat positions in this first model to prevent equipment-screen bloat.
