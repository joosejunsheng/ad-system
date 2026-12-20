# Equipment Crafting

**Status:** tiers 1–20 existing crafted equipment, specialist/masterwork acquisition and salvage are implemented locally. Recrafting remains future work. The first-playtest region scope is unchanged.

## Decision

Equipment crafting must support the Farm-first progression loop rather than replace it.

```text
Farm monsters → obtain equipment, hides/Quartz, materials and duplicates
Gather and smelt materials → make predictable fallback gear and train production
Kill elites/bosses → obtain patterns, blueprints and rare components
Craft late projects → make strong, directed equipment
Farm again → chase superior boss uniques and salvage duplicates
```

Crafting is **not** a second shop that prints best-in-slot gear at every tier.

## Source hierarchy

| Source | Early game | Midgame | Endgame |
|---|---|---|---|
| Field-crafted gear | Reliable missing-slot / weapon fallback | Catch-up only | Obsolete |
| Normal monster gear | Main early upgrade | Materials and salvage | Mostly salvage/material input |
| Elite gear | Strong repeatable upgrade | Main repeatable upgrade | Valuable material and line source |
| Boss gear | Early chase item | Strong build item | Recipe, component and unique source |
| Specialist craft | Not available | Directed but bounded upgrade | Transitional project |
| Masterwork craft | Not available | Not available | Reliable high-end targeted project |
| Perfect boss unique | Rare jackpot | Strong specialty | Highest specialized chase reward |

**Rule:** early crafted gear must be useful but must not outperform an average same-tier monster drop. Late crafting becomes valuable because it is directed and reliable, while bosses remain necessary for recipes, components and unique chase items.

## Craft profiles

Profiles are explicit, player-visible source rules. They never add undisclosed stat lines or exceed the same tier's absolute caps.

| Profile | Acquisition | Result | Intended power |
|---|---|---|---|
| `field` | Basic Crafting recipe + common regional materials | Durable equipment instance with a fixed low-quality base line and predictable limited lines | Better than an empty slot; lower than normal-drop average |
| `specialist` | Elite pattern + materials + salvaged essence | Player chooses item and one line family; remaining allowed lines still roll | Reliable good item; lower than strong boss roll |
| `masterwork` | Boss blueprint + boss components + high-tier materials + essence | High disclosed floor; player chooses item and one line family | Reliable late-game project; does not copy boss uniques |
| `recraft` | Existing item + essence/catalyst | Preserve item identity while improving a bounded part of its roll | Late-game duplicate sink; no item destruction |

## Field Gear — first implementation slice

Field Gear covers the current earliest content window only: equipment templates with `tier <= 6` and source type `recipe`.

| Property | Contract |
|---|---|
| Crafting method | Instant; it grants no Crafting XP. Idle Crafting training remains separate. |
| Recipe knowledge | Automatically known at the recipe's required Crafting level; no Field Gear recipe-drop item exists. |
| Recipe authority | Client submits recipe ID, quantity, owner-scoped request ID and an optional compatible primary attribute. Server loads all inputs, output, profile and roll rules. |
| Output | One owned, durable `equipment_instance` per requested item. Gear is never credited as a stack inventory item. |
| Profile | `field` rules create a disclosed, deterministic low-end roll. No hidden bonus or quality boost. Exact stat previews and equip requirements are returned for each compatible attribute. |
| Comparison | A same-tier normal monster drop keeps its existing 75% floor and normal line package, so it normally beats Field Gear. Elite/boss items are stronger still. |
| Locking | Crafting is rejected during a Farm or manual battle, matching other frozen-loadout mutations. |
| Transaction | Lock character action/combat slots, verify all inputs and Crafting level, debit ingredients through the immutable inventory ledger, create every equipment instance, and write idempotency response in one transaction. |
| Replay | Same owner and request ID returns the original crafted equipment response without a second debit or another instance. |
| Existing items | Never reroll, replace or migrate existing owned equipment. |

### Field roll policy

The field profile is intentionally simple and deterministic:

- tier is the recipe template's base tier;
- base line is the template's disclosed `initial_min`;
- tiers 1–2 keep their deterministic primary attribute; tiers 3–6 let the player select one primary attribute from the template’s compatible pool, at the same fixed minimum value;
- weapon Field Gear adds no offense bonus line; armour and accessories add exactly one lowest-quality valid defensive bonus line so the durable instance remains valid equipment;
- every stored line records its own min/max and `grey` quality;
- an item remains valid gear and can be equipped, sold or salvaged later.

This provides a real usable item while keeping monster drops better because their normal tier roll package has additional permitted lines and can reach higher disclosed values.

## Smelting and direct material rules

- **Smelting** is a standalone independent skill. A bar is an instant Smelting recipe, not a Crafting output, and grants Smelting XP.
- Every bar consumes exactly **three pieces of the same-tier ore**. There are no alloys or mixed-tier ore recipes.
- Smelting gains XP directly through the ore-to-bar conversion; Crafting training consumes bars directly; Enhancing training consumes herbs directly.
- There is **no tanning, weaving or assembly stage**. Leather, cloth and practice-assembly resources are not part of the canonical catalogue.
- Equipment uses direct same-tier hides where a hide material is relevant and direct same-tier fibre for bows/staves. Jewellery uses its same-tier gem and bar.
- The generator must create each equipment tier with all of its same-tier resource prerequisites. Content validation follows every recipe chain (including a bar back to ore) and rejects omitted, cross-tier or mixed-ore dependencies.

## Early material access

Resource regions deliberately overlap. **Hearthmeadow contains material tiers 1–3; Ironroot Quarry contains tiers 2–5.** A region's Field Gear must be craftable from resources available in that region or an earlier region; no Field Gear recipe may refer to a material first available beyond its regional band.

Hearthmeadow's random Farm has distinct monster material identities rather than a universal drop table: hide-bearing creatures yield Mossrat Hide, Copper Beetles feed ore, Wisps feed Quartz, Rootlurkers feed wood and elites concentrate tier-2 hide/gem access. The Farm remains zone-random—there is no fixed-monster Farm option. Bosses give larger and higher-tier bundles, but tier-1/tier-2 Field Gear remains accessible from gathering plus normal/elite play.

Validation must prove every active Field Gear input is available in its region or below, and must reject a universal normal-material table that erases those monster identities.

## Future gates

### Specialist Crafting — tiers 7–14

- Requires elite pattern fragments and regional materials.
- Adds salvage essence from duplicate equipment.
- Allows the player to select an allowed line family, not exact perfect lines.
- Does not produce a stronger item than a well-rolled same-tier boss item.

### Masterwork Crafting — tiers 15–20

- Requires high Crafting level, a named boss blueprint, boss components, high-tier materials and essence.
- Guarantees a high disclosed floor and permits one chosen line family.
- Remaining allowed lines and values stay variable.
- A boss unique remains uncraftable and retains a separate target-farming identity.

### Recrafting

- Uses an existing owned item and late-game materials.
- Can preserve base identity while rerolling a bounded non-base part of the item.
- Never destroys the item or resets its tier beyond legal caps.
- Never allows a fully hand-selected perfect item.

## Salvage requirement

Before Specialist Crafting ships, duplicates must have a server-owned salvage path to essence. Normal, elite, boss and late-game duplicates should produce progressively more useful essence/catalysts. This turns non-upgrade drops into progress without making every drop automatically valuable as equipped gear.

## Player-facing language

- **Field-crafted:** “Reliable starter gear. Monster gear can roll stronger.”
- **Specialist-crafted:** “Choose a build direction; remaining lines vary.”
- **Masterwork-crafted:** “A boss-enabled project with a high quality floor.”
- **Boss unique:** “A named monster reward; cannot be copied by crafting.”

## Validation and release requirements

1. Gear recipe output must be a unique equipment instance, never a stack.
2. A craft must be atomic: insufficient ingredients leave no debit and no instance.
3. Idempotent replay must not duplicate an item or debit ingredients again.
4. Crafting must reject active Combat/Farm overlap.
5. Field output must be equip-compatible and decode through the normal gear engine.
6. Field output must not exceed the template's legal tier/range/caps.
7. Existing item rolls and frozen combat snapshots must remain untouched.
8. Frontend must use the server result and refresh server inventory; it must not fabricate a local gear roll.
9. Before enabling tiers beyond the active starter content, run progression/economy simulations and PostgreSQL integration tests against a disposable database.

## Tier 3–6 activation (2026-12-20)

Approved scope: activate the 56 existing tier 3–6 recipes and compatible primary-attribute selection. There are now 84 active equipment recipes. All unlock automatically at their existing Crafting levels; obsolete proposed boss-blueprint gates for these recipes are removed. Tiers 7+ remain inactive. Recipe materials and quantities are unchanged; no gathering-time claim is made.

| Tier | Crafting level | Combat equip level |
|---|---:|---:|
| 3 | 6 | 24 |
| 4 | 9 | 28 |
| 5 | 12 | 32 |
| 6 | 16 | 37 |

These separate requirements are intentional. The old proposed equip levels (6/9/12/16) gave early bosses gear well above their tuning assumptions; initial simulations made Mossback a 100% win across all five weapon styles. The implementation therefore changes only the newly activated recipe templates' equip requirements. Tier 1–2 output, monster drops and boss stats remain unchanged. Weapons check their training attribute; other slots use the existing highest-combat-attribute rule.

Selection is limited to tiers 3–6: extending it to tiers 1–2 also changed early boss pressure materially. Omitted selection retains the existing deterministic default for compatibility. Invalid attributes are rejected before material debit. The normal instant-craft transaction, no-XP rule, combat lock and replay behavior remain in force; no schema migration or existing-item reroll is introduced.

Verification and limitations: [crafting balance report](CRAFTING_BALANCE_2026_12_20.md). These crafts fill equipment gaps after starter progression; they are not intended to replace elite/boss sets. Specialist/masterwork and salvage remain future work.


## Existing tiers 7–20 completed — 2026-12-21

All 196 remaining recipes produce their original equipment IDs, names and artwork. The original raw-material ingredients remain; advanced materials are added. No owned gear is rerolled. These are initial implementation values, subject to acquisition-time playtesting.

| Profile | Tiers | Added cost per item | Knowledge |
|---|---|---|---|
| Specialist | 7–14 | 10 same-tier essence + 2 pattern fragments | Crafting level |
| Masterwork | 15–20 | 20 same-tier essence + 2 boss cores | Crafting level + one retained same-tier blueprint |

Fragments drop independently at 25% per elite win in the paired source zone. The first named boss in each masterwork source zone drops one blueprint and one core per win. Source mapping: 7–8 Sunken Archive, 9–10 Stormpeak, 11–12 Obsidian, 13–14 Moonveil, 15–16 Verdant, 17–18 Crystal, 19 Voidborne, 20 Astral. See [material catalogue](../catalogue/tables/crafting_materials.md). Registering these drops does not activate a zone.

The player selects one compatible primary attribute. Other lines are distinct weighted rolls from existing slot pools. Specialists use the elite modifier budget (tier 7: one attribute + one bonus; 8–14: one + two). Masterworks use two fewer modifiers than boss drops (tier 15: one + two; 16–20: one + three).

Advanced line caps are 80% of the existing same-tier drop caps, including the base. Stored enhancement caps use this same ceiling. The minimum is the greater of 80% of the original minimum and the profile floor times the new cap. Specialist floor starts at 75%; masterwork at 85%. Skill progress from recipe unlock to Crafting 99 adds up to five percentage points. The API and UI disclose actual ranges before spending. These conservative ceilings retain boss-drop value; crafting fills specific missing slots rather than replacing a farmed boss set.

| Tier | Crafting | Equip level |
|---:|---:|---:|
| 7 | 20 | 38 |
| 8 | 24 | 42 |
| 9 | 28 | 46 |
| 10 | 32 | 50 |
| 11 | 37 | 54 |
| 12 | 42 | 58 |
| 13 | 47 | 62 |
| 14 | 52 | 66 |
| 15 | 58 | 74 |
| 16 | 64 | 78 |
| 17 | 71 | 82 |
| 18 | 78 | 86 |
| 19 | 86 | 90 |
| 20 | 95 | 99 |

Crafting remains instant, atomic, owner-scoped and replayable, with no XP and no mutation during Farm/manual combat. A blueprint is checked but never consumed. Quantities are bounded to 100 per request. Advanced results use the template's enhancement-attempt progression.

### Salvage

`GET /v1/api/character/recipes/equipment/salvage` lists owned unequipped valid gear and its exact yield. `POST` accepts `equipmentInstanceId` and `requestId`, permanently consumes the item and credits same-tier bound essence atomically. The UI requires an explicit destruction checkbox. Crafted/other gear yields 1, normal drops 2, elites 4 and bosses 6. Persisted rolled tier determines the essence tier. Equipped items, other players' items, emblems and combat-time changes are rejected. Request replay cannot duplicate essence; a credit failure restores the item. No XP or enhancement refund is granted. Crafting consumes more essence than salvaging its output returns.

Recrafting and acquisition-time/economy tuning remain separate future work. No schema migration is required. [Balance evidence](ADVANCED_CRAFTING_BALANCE_2026_12_21.md) records the tested scope and limitations.
