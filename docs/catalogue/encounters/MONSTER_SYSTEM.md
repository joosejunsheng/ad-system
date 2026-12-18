# Idle MMORPG Monster System Handbook v1

**Deliverables linked to this handbook**

- `Idle_MMO_Monster_Catalog_Overview_v1.md` — human-readable roster of every monster.
- `Idle_MMO_Monster_Catalog_v1.json` — implementation-ready complete data.
- `Idle_MMO_Monster_Catalog_v1.csv` — spreadsheet-friendly complete data.
- `Idle_MMO_Monster_Catalog_Validation_v1.json` — machine validation result.

**Catalog size:** 216 monsters across 12 zones.

```text
144 normal monsters  → solo-only farm content
 48 elite monsters   → solo-ready; optional party of 2–6
 24 bosses           → solo-ready; optional party of 2–6
```

---

## 1. Design position

The goal is not to copy another MMORPG’s monster mechanics. It is to keep the incentives that work and remove mechanics that become unfair or exploitable in an idle game whose actions run for up to 8 hours.

- RuneScape’s independently advancing skill model supports permanent, action-linked progression rather than a generic character-level stat dump.[1]
- Guild Wars demonstrates deliberate, restricted skill selection; this game translates that into a six-slot deterministic tactical bar rather than a manual action rotation.[2]
- Old School RuneScape’s Slayer assignments demonstrate target-focused progression; this game uses optional long-form Contracts rather than permission gates.[3]
- WoW Classic’s raid progression provides a reference for named elite/boss advancement moments; this game keeps those moments short, solo-ready, and asynchronous-friendly.[4]

The resulting rule is simple:

> **Normal monsters create reliable farming variety. Elites test preparation. Bosses test readiness. None may require live reaction speed, exploit loops, or a mandatory party.**

---

## 2. Combat-world structure: 12 zones × 18 monsters

The encounter catalogue contains **12 combat zones**, separate from the economy catalogue's **10 resource regions**. Hearthmeadow is the shared starter identity: it is combat zone 1 and the home of resource tiers 1–2, but the two taxonomies are not a one-to-one map.

Each combat zone contains exactly:

```text
12 normals
 4 elites
 2 bosses
──────────
18 monsters
```

| # | Zone | K | Theme | Farm identity |
|---:|---|---:|---|---|
| 1 | Hearthmeadow | 250 | Meadow, pantry burrows and old wells | Low-risk starter Farm; shared starter identity with the resource catalogue. |
| 2 | Ironroot Quarry | 400 | Industrial quarry | Construct-material Farm; favored by Armor Penetration setups. |
| 3 | Tideglass Coast | 650 | Coral wreck coast | Elemental and coastal-material Farm; balanced physical/magic prey. |
| 4 | Thornwatch Marsh | 900 | Toxic fen | Reagent Farm with sustained-damage enemies and marsh family Contracts. |
| 5 | Sunken Archive | 1,250 | Flooded arcane library | Arcane component Farm; high value for magic-defense and ward materials. |
| 6 | Stormpeak Range | 1,600 | Storm mountains | Weapon-upgrade material Farm with burstier encounter variance. |
| 7 | Obsidian Foundry | 2,100 | Volcanic forge | Metal/catalyst Farm; valuable to physical and crafting progression. |
| 8 | Moonveil Necropolis | 2,700 | Tomb city | Undead collection Farm; Crit Resistance and ward-item material source. |
| 9 | Verdant Expanse | 3,500 | Primal jungle | High-volume beast/plant material Farm with varied route weights. |
| 10 | Crystal Rift | 4,500 | Crystal caverns | Crystal refinement Farm with valuable utility-component drops. |
| 11 | Voidborne Citadel | 5,800 | Void fortress | Endgame void-material Farm; high risk and high Contract token yield. |
| 12 | Astral Wastes | 7,500 | Astral desert | Highest current Farm tier; Astral cores, Mastery collections, rare crafting. |

`K` is the zone mitigation constant used by the existing diminishing-returns Defense and Magic Resistance formula. It is stored in balance data, not combat code.

---

## 3. Difficulty model

### 3.1 Reference player curve

The monster numbers were generated against a reference focused build with current-zone equipment. These are **simulation anchors**, not player-facing power score gates.

| Zone | K | Reference typed ATK | Reference APS | Reference HP | Reference DEF/MR | Neutral normal TTK, before hit/crit |
|---|---:|---:|---:|---:|---:|---:|
| Hearthmeadow | 250 | 120 | 1.050 | 1,300 | 140 | 12.1s |
| Ironroot Quarry | 400 | 261 | 1.075 | 2,546 | 283 | 12.7s |
| Tideglass Coast | 650 | 581 | 1.100 | 5,097 | 587 | 13.4s |
| Thornwatch Marsh | 900 | 993 | 1.125 | 8,118 | 956 | 13.7s |
| Sunken Archive | 1,250 | 1,708 | 1.150 | 12,986 | 1,565 | 14.1s |
| Stormpeak Range | 1,600 | 2,567 | 1.175 | 18,483 | 2,267 | 14.3s |
| Obsidian Foundry | 2,100 | 4,020 | 1.200 | 27,269 | 3,408 | 14.6s |
| Moonveil Necropolis | 2,700 | 6,086 | 1.225 | 39,061 | 4,969 | 14.9s |
| Verdant Expanse | 3,500 | 9,339 | 1.250 | 56,612 | 7,334 | 15.2s |
| Crystal Rift | 4,500 | 14,138 | 1.275 | 81,093 | 10,691 | 15.4s |
| Voidborne Citadel | 5,800 | 21,490 | 1.300 | 116,571 | 15,644 | 15.7s |
| Astral Wastes | 7,500 | 32,842 | 1.325 | 168,355 | 23,004 | 16.0s |

The progression goal is not that every normal dies at the same speed. Armor, wards, and evasion create relative performance changes. The reference target makes neutral normals remain in a roughly 12–16 second band as absolute numbers grow.

### 3.2 Rank rules

| Rank | Activity placement | Fight target | Counter budget | Skill limit |
|---|---|---|---|---:|
| Normal | 8-hour Open-Zone and Contract Farms | ~12–40 seconds | One pressure | 2 |
| Elite | Optional Farm event; Elite Delve; Dungeon | ~50–120 seconds solo | Two pressures | 3 |
| Boss | Boss Expedition; Dungeon final; rare Contract objective | Up to 5 minutes solo | Two pressures + one phase rule | 4 |

A **pressure** is one meaningful demand on the player: high physical Defense, high MR, high Evasion, physical damage, magic damage, a temporary shield, or controlled anti-crit. Monsters do not combine every pressure.

---

## 4. Naming hierarchy

The player sees normal enemies thousands of times across 8-hour Farms (one Farm is roughly 700–2,400 fights at 12–40 seconds each). Their names must communicate what they are immediately.

| Rank | Naming rule | Examples |
|---|---|---|
| Normal | One obvious noun; zone context supplies the flavor | `Boar`, `Imp`, `Mole`, `Crab`, `Bat`, `Golem` |
| Elite | Distinct descriptive title | `Smoldering Treant`, `Forge Warden`, `Eclipse Arbiter` |
| Boss | Oppressive unique name, usually prefixed with `The` | `The Ashen Tyrant`, `The Quarry King`, `The Astral Devourer` |

## 5. Normal monster design

Normals are solo-only. They exist to make an 8-hour Farm interesting without making it unsafe or opaque.

| Archetype | What it tests | What it must not do |
|---|---|---|
| Armored | STR / Armor Penetration relative advantage | Also have extreme MR or Evasion. |
| Warded | INT / Magic Penetration relative advantage | Become immune to magic. |
| Evasive | DEX / Accuracy relative advantage | Exceed 65% Evasion or have high Defense too. |
| Brawler / Ranger | VIT and physical survival pressure | Use stacking Defense reduction. |
| Caster | WIS and magic survival pressure | Use unavoidable one-shots. |
| Barrier | Sustained DPS check via a short capped shield | Heal indefinitely. |
| Mixed | Generalist loadout check | Become a boss in normal content. |

All normals are solo-only because they populate the long Farm loop. Partying normal content creates carry/alt-account incentives without adding meaningful gameplay.

> **Superseded for Farms by decision 121 (2026-12-18; design, not implemented):** 2–6 players may run one shared 8-hour Farm with monster HP ×(party size), attack +10% per extra member split across members and reduced by each member's own stats, XP +10% per extra member, solo gold, one loot roll per member to a random eligible member, a 40% equal-share eligibility rule, and disbanding into solo Farms for the remaining time on a death or leave. See `docs/DECISIONS.md` decision 121.

---

## 6. Elite and boss co-op model

> Decision 121 replaces this section's Farm rules (no party XP multiplier, normals solo-only). Whether party boss challenges move to decision 121's rules is still open; until then the boss rules below stand.

Every Elite and Boss is tuned to be **solo-ready** at the appropriate zone readiness. A party makes the same encounter faster; it does not unlock a separate harder version with exclusive permanent power.

## 6.1 Party size and scaling

Only parties of 2–6 are supported.

```text
PartyHP(n) = BaseHP × (1 + 0.60 × (n - 1))
PartyOutgoingDamage(n) = BaseOutgoingDamage × (1 + 0.06 × (n - 1))
```

| Party size | HP multiplier | Outgoing damage multiplier | Intent |
|---:|---:|---:|---|
| 1 | 1.00× | 1.00× | The baseline solo experience. |
| 2 | 1.60× | 1.06× | Faster, but not double-reward efficient. |
| 3 | 2.20× | 1.12× | Good social acceleration. |
| 4 | 2.80× | 1.18× | Faster clear without deleting the encounter. |
| 5 | 3.40× | 1.24× | Strong social acceleration; no extra mechanics. |
| 6 | 4.00× | 1.30× | Maximum party; quicker clear but never mandatory. |

### 6.2 Co-op reward and anti-carry rule

- Every eligible player receives their own personal reward roll. Loot is not divided by party size.
- An eligible player must contribute at least **60% of equal-share damage**:

```text
ContributionRatio = PlayerDamage / (PartyTotalDamage / PartySize)
Eligible if ContributionRatio >= 0.60
```

- Eligible player rewards are capped at the solo per-player reward. A stronger player cannot gain more by carrying three alts.
- An ineligible participant receives no boss/elite XP, no boss core, and no Contract credit.
- There is no party XP multiplier and no AFK follow reward.
- Party roster is locked when the activity starts. Leaving, joining, swapping gear, or swapping loadout is forbidden until the activity resolves.

This model is intentionally strict because the current game has no dedicated healer/support class. If a true support system is later introduced, contribution must become a separately designed mix of damage, prevention, shielding, healing, and objective actions—never a simple “was present” test.

---

## 7. Ability library: bounded and auditable

Every one of the 216 monsters uses only the following launch ability records. Skills are defined in the catalog as data.

| Skill | Channel | Coefficient | Cooldown | Effect | Safety rule |
|---|---|---:|---:|---|---|
| `basic_strike` | Physical | 1.00× | 0s | None | Standard basic attack. |
| `basic_bolt` | Magic | 0.95× | 0s | None | Standard magic basic attack. |
| `armor_sunder` | Physical | 0.70× | 10s | Player Defense −12% for 6s | Non-stacking. |
| `ward_pulse` | Magic | 1.25× | 11s | Monster MR +15% for 6s | Non-stacking. |
| `flicker_strike` | Physical | 1.15× | 9s | Monster Evasion +10% for 5s | Total Evasion capped at 65%. |
| `corrosive_spit` | Magic | 0.55× | 12s | Four fixed DoT ticks, total 1.20× attack | DoT creates no XP event. |
| `piercing_volley` | Physical | 1.30× | 10s | None | No multi-target implementation in v1. |
| `short_barrier` | Magic | 0.00× | 14s | 6% Max HP shield for 8s | Replaces existing shield; does not stack. |
| `arc_burst` | Magic | 1.45× | 12s | None | Controlled periodic magic spike. |
| `crushing_blow` | Physical | 1.40× | 12s | None | Controlled periodic physical spike. |
| `phase_guard` | Magic | 0.00× | 18s | Crit Resistance +12% for 8s | Non-stacking. |
| `boss_slam` | Physical | 1.50× | 10s | None | Boss pressure, not a one-shot. |
| `boss_nova` | Magic | 1.60× | 14s | None | Highest permitted direct-hit coefficient. |
| `phase_enrage` | Physical | 0.00× | Phase trigger | Below 35% HP: outgoing damage +12% | One phase modifier; non-stacking. |
| `phase_ward` | Magic | 0.00× | Phase trigger | At 70% HP: MR +15% until end | One phase modifier; not an immunity. |

### Explicitly forbidden launch monster mechanics

The catalog validator rejects these effects:

```text
self-heal or infinite regeneration
reflect damage
summons or add spawning
life steal
percentage-of-player-max-HP damage
permanent stacking buffs/debuffs
uncapped attack-speed increases
unbounded Evasion
hard damage-type immunity
random immediate one-shot effects
```

These are excluded because they either create exploit loops, make an idle loss unreadable, or undermine the value of the core attribute system.

---

## 8. Anti-exploit rules built into the data

| Risk | Rule that prevents it |
|---|---|
| Attack-speed build farms more XP per hit | XP awards once per defeated enemy. |
| DoT/proc loop farms XP | DoT/procs contribute to a defeat but never generate XP events. |
| Evasion makes targets impossible | Evasion is capped at 65%; global player hit floor remains 5%. |
| Boss self-healing creates unwinnable runs | No monster self-heal exists in v1. |
| Barrier loops stall an 8-hour Farm | Barrier is capped at 6% Max HP, lasts 8 seconds, and replaces itself. |
| Defense shred stacks forever | `armor_sunder` is −12%, 6 seconds, non-stacking. |
| Crit build is deleted by bosses | Boss Critical Resistance is capped at 25%; catalog maximum is 16.4%. |
| Party carries alts | 60% of equal-share damage threshold; no AFK reward. |
| Offline retry loop wastes the whole 8-hour run | Farm checkpoint/safety rules stop after repeated deaths. |
| Old zones become best XP forever | Challenge multiplier reduces trivial-enemy reward efficiency. |
| Client manipulates rewards | Server owns seed, session state, combat resolution, and idempotent reward ledger. |

---

## 9. Catalog data schema

Every JSON entry includes:

```text
monster_id
name
zone_id
zone_name
zone_k
rank
family
counter_tags
max_hp
physical_attack
magic_attack
defense
magic_resistance
accuracy
evasion
crit_chance
crit_damage
crit_resistance
attack_speed
base_xp
solo_ready
coop_allowed
party_hp_multiplier_per_extra_member
party_outgoing_damage_multiplier_per_extra_member
skills[]
loot_profile
balance_version
```

### Example: early boss

```json
{
  "monster_id": "hearthmeadow_boss_01_mossback_the_pantry_thief",
  "name": "Fireheart Stag",
  "rank": "boss",
  "counter_tags": ["mixed_pressure", "phase_enrage"],
  "max_hp": 14076,
  "physical_attack": 66,
  "magic_attack": 69,
  "defense": 175,
  "magic_resistance": 193,
  "evasion": 0.008,
  "crit_resistance": 0.12,
  "attack_speed": 0.76,
  "base_xp": 364,
  "solo_ready": true,
  "coop_allowed": true
}
```

Its full skills are in the JSON catalog:

```text
basic_strike → boss_slam every 10s → boss_nova every 14s
→ phase_enrage below 35% HP
```

This boss has mixed incoming pressure and a controlled phase, but it has neither a heal, reflect, summon, immunity, nor mandatory reaction check.

---

## 10. How the catalog connects to activities

| Activity | Monster selection rule |
|---|---|
| 8-hour Open-Zone Farm | Selects zone normals by configured weights; may offer eligible elites according to the player’s elite policy; never enters bosses. |
| 8-hour Contract Farm | Raises the weight of the selected family; awards Contract tokens; may create named elite milestones; never makes non-contract monsters inaccessible. |
| 10-minute Elite Delve | Selects 3–5 elites from the zone or a themed subset, then one mini-boss profile. |
| 30-minute Dungeon | Selects curated normal packs, 2–4 elites, and a final zone boss or dungeon-specific boss. |
| 5-minute Boss Expedition | Starts one named catalog boss; solo by default, optional party 2–6. |

A monster’s `loot_profile` is a table lookup, not hard-coded drop logic. Loot entries use canonical resource IDs so combat rewards can feed server-authoritative inventory and recipes. Every activity and monster uses the same encounter reward pipeline; the currently active Hearthmeadow normal and elite profiles are required to resolve at backend start-up.

---

## 11. Validation already run

The generated catalog passes these machine checks:

```text
PASS: 216 total monsters
PASS: 144 normal / 48 elite / 24 boss
PASS: 18 monsters in each of 12 zones
PASS: unique IDs and unique monster names inside each zone
PASS: all normals solo-only
PASS: all elites and bosses solo-ready and optional 2–6 player co-op
PASS: Evasion <= 65%
PASS: Critical Resistance <= 25%
PASS: Attack Speed <= 1.20 attacks/second
PASS: normal <= 2 skills; elite <= 3; boss <= 4
PASS: no heal, reflect, summon, life steal, percent-max-HP, or infinite effect
PASS: normal pressure budget <= 1; elite pressure budget <= 2
PASS: direct skill coefficient <= 1.60×
```

This is data validation, not complete balance validation. Before release, run combat simulations for every listed monster against Warrior, Archer, Mage, Assassin, and hybrid builds at undergeared, intended-gear, and overgeared bands.

## Sources

[1] https://www.runescape.com/game-guide/skills — RuneScape Skills Guide
[2] https://wiki.guildwars.com/wiki/Skill — Guild Wars Wiki: Skill
[3] https://oldschool.runescape.wiki/w/Slayer_assignment — OSRS Wiki: Slayer Assignment
[4] https://worldofwarcraft.blizzard.com/en-us/news/23302788/wow-classic-%D1%81%D0%BF%D1%83%D1%81%D1%82%D0%B8%D1%82%D0%B5%D1%81%D1%8C-%D0%B2-%D0%B3%D0%BB%D1%83%D0%B1%D0%B8%D0%BD%D1%8B-%D0%BB%D0%BE%D0%B3%D0%BE%D0%B2%D0%B0-%D0%BA%D1%80%D1%8B%D0%BB%D0%B0-%D1%82%D1%8C%D0%BC%D1%8B — WoW Classic: Blackwing Lair
