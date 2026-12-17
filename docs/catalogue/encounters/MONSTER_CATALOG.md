# Idle MMORPG Monster Catalog v2

**Generated data:** 216 monsters across 12 zones: 144 normal, 48 elite, and 24 bosses.

## Naming convention

- **Normals:** short, obvious names because players see them repeatedly in an 8-hour Farm: `Mossrat`, `Thornback Boar`, `Mole`, `Crab`, `Bat`, `Golem`.
- **Elites:** more distinct names because they are special encounters: `Thornroot Treant`, `Forge Warden`, `Eclipse Arbiter`.
- **Bosses:** oppressive, memorable names with `The` treatment: `Mossback the Pantry Thief`, `The Quarry King`, `The Astral Devourer`.

## Reading a monster row

- `P.ATK` and `M.ATK` are the monster attack sources for physical and magic abilities.
- `DEF` and `MR` are resolved by the same penetration and mitigation pipeline as player combat.
- `ACC`, `EVA`, `CRIT RES`, and `AS` are fractions in implementation data and shown here as player-facing percentages / attacks per second.
- `Skills` are deterministic ability records. Details live in the JSON/CSV catalog.
- All normals are solo-only. Every Elite and Boss is solo-ready and may additionally be attempted by an optional party of 2–6.

## Party scaling for Elites and Bosses

For party size `n` from 1–6:

```text
PartyHP = BaseHP × (1 + 0.60 × (n - 1))
PartyOutgoingDamage = BaseOutgoingDamage × (1 + 0.06 × (n - 1))
```

This makes group runs faster but not mandatory. The server applies the same scaling for every party; it never adds hidden mechanics for larger groups. Normal monsters are solo-only.

## 1. Hearthmeadow

**Theme:** meadow, pantry burrows and old wells  |  **Mitigation K:** 250  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Mossrat | beast | high_physical_defense | 869 | 22 | 2 | 234 | 105 | 92.0% | 1.8% | 0.0% | 0.720 | 12 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Thistle Sprite | elemental | high_evasion | 726 | 23 | 3 | 114 | 114 | 92.0% | 13.5% | 0.0% | 1.050 | 12.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Pantry Imp | demon | high_magic_resistance | 864 | 4 | 25 | 105 | 234 | 92.0% | 1.8% | 0.0% | 0.800 | 13.2 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Thornback Boar | beast | physical_pressure | 1,030 | 26 | 3 | 131 | 114 | 92.0% | 1.8% | 0.0% | 0.820 | 13.8 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Copper Beetle | insect | high_physical_defense | 1,021 | 23 | 2 | 234 | 105 | 92.0% | 1.8% | 0.0% | 0.720 | 14.4 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Lantern Moth | insect | high_evasion | 696 | 23 | 2 | 114 | 114 | 92.0% | 15.0% | 0.0% | 1.050 | 12 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Willow Rootlurker | plant | physical_pressure | 950 | 26 | 3 | 131 | 114 | 92.0% | 1.8% | 0.0% | 0.820 | 12.6 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Hollow Wisp | beast | magic_pressure | 792 | 3 | 30 | 96 | 166 | 92.0% | 1.8% | 0.0% | 0.840 | 13.2 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Meadow Hare | beast | moderate_evasion | 842 | 25 | 5 | 131 | 131 | 92.0% | 7.0% | 0.0% | 0.980 | 13.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Barrow Crow | beast | physical_pressure | 894 | 24 | 3 | 108 | 126 | 92.0% | 1.0% | 0.0% | 0.920 | 14.4 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Young Drakelet | dragonkin | mixed_damage | 795 | 17 | 19 | 126 | 144 | 92.0% | 1.8% | 0.0% | 0.820 | 12 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Bramble Warden | beast | temporary_shield | 864 | 18 | 11 | 158 | 158 | 92.0% | 1.8% | 0.0% | 0.700 | 12.6 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Elite | Thornroot Treant | plant | high_physical_defense, physical_pressure | 4,554 | 60 | 30 | 241 | 158 | 92.0% | 1.8% | 8.0% | 0.720 | 60.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Briarclaw Matriarch | beast | high_evasion, physical_pressure | 4,039 | 63 | 30 | 136 | 136 | 92.0% | 13.5% | 8.0% | 1.080 | 63.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Copperhorn Charger | beast | mixed_defense, physical_pressure | 5,692 | 73 | 42 | 175 | 175 | 92.0% | 1.8% | 8.0% | 0.760 | 66 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Old Well Warden | elemental | high_magic_resistance, magic_pressure | 4,736 | 24 | 72 | 140 | 241 | 92.0% | 1.8% | 8.0% | 0.780 | 68.4 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Boss | Mossback the Pantry Thief | beast | mixed_pressure, phase_enrage | 23,416 | 57 | 60 | 175 | 193 | 92.0% | 0.8% | 12.0% | 0.760 | 218.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | Bramblehorn | plant | very_high_physical_defense, physical_pressure | 12,289 | 74 | 37 | 248 | 210 | 92.0% | 1.8% | 12.0% | 0.720 | 228 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 2. Ironroot Quarry

**Theme:** industrial quarry  |  **Mitigation K:** 400  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Mole | beast | high_physical_defense | 2,026 | 109 | 10 | 375 | 168 | 92.6% | 2.2% | 0.0% | 0.726 | 21.6 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Harrier | construct | high_evasion | 1,691 | 112 | 13 | 182 | 182 | 92.6% | 17.0% | 0.0% | 1.056 | 22.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Driller | construct | high_magic_resistance | 2,013 | 22 | 124 | 168 | 375 | 92.6% | 2.2% | 0.0% | 0.806 | 24 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Gnawer | beast | physical_pressure | 2,399 | 128 | 13 | 210 | 182 | 92.6% | 2.2% | 0.0% | 0.826 | 24.6 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Lizard | beast | moderate_evasion | 2,039 | 119 | 24 | 210 | 210 | 92.6% | 8.8% | 0.0% | 0.986 | 25.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wasp | construct | physical_pressure | 1,775 | 125 | 15 | 174 | 202 | 92.6% | 1.2% | 0.0% | 0.926 | 21.6 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Golem | construct | temporary_shield | 2,013 | 85 | 54 | 252 | 252 | 92.6% | 2.2% | 0.0% | 0.706 | 22.8 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Spark | elemental | magic_pressure | 1,846 | 15 | 146 | 154 | 266 | 92.6% | 2.2% | 0.0% | 0.846 | 24 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Rat | beast | high_physical_defense | 2,290 | 115 | 10 | 375 | 168 | 92.6% | 2.2% | 0.0% | 0.726 | 24.6 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Mine | construct | mixed_damage | 2,174 | 83 | 91 | 202 | 230 | 92.6% | 2.2% | 0.0% | 0.826 | 25.8 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Bat | beast | high_evasion | 1,621 | 112 | 13 | 182 | 182 | 92.6% | 17.0% | 0.0% | 1.056 | 21.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Gremlin | humanoid | physical_pressure | 2,215 | 135 | 13 | 210 | 182 | 92.6% | 2.2% | 0.0% | 0.826 | 22.8 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Forge Warden | construct | high_physical_defense, physical_pressure | 10,612 | 119 | 58 | 386 | 252 | 92.6% | 2.2% | 8.3% | 0.726 | 109.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Quarry Siren | elemental | high_magic_resistance, magic_pressure | 10,188 | 49 | 146 | 224 | 386 | 92.6% | 2.2% | 8.3% | 0.786 | 114 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Razorwing Foreman | construct | high_evasion, physical_pressure | 9,805 | 127 | 57 | 218 | 218 | 92.6% | 18.5% | 8.3% | 1.086 | 118.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Molten Surveyor | construct | mixed_defense, physical_pressure | 13,796 | 138 | 84 | 280 | 280 | 92.6% | 2.2% | 8.3% | 0.766 | 123.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Quarry King | construct | mixed_pressure, phase_enrage | 24,830 | 73 | 76 | 280 | 308 | 92.6% | 1.0% | 12.4% | 0.766 | 393.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Deep Maw | beast | very_high_physical_defense, physical_pressure | 12,157 | 91 | 46 | 398 | 266 | 92.6% | 2.2% | 12.4% | 0.726 | 410.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 3. Tideglass Coast

**Theme:** coral wreck coast  |  **Mitigation K:** 650  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Crab | beast | high_physical_defense | 4,324 | 221 | 21 | 610 | 273 | 93.2% | 2.7% | 0.0% | 0.732 | 35.8 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Gull | beast | high_evasion | 3,621 | 226 | 27 | 296 | 296 | 93.2% | 20.5% | 0.0% | 1.062 | 37.5 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Nymph | elemental | high_magic_resistance | 5,421 | 45 | 251 | 273 | 610 | 93.2% | 2.7% | 0.0% | 0.812 | 49.2 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Stalker | plant | moderate_evasion | 4,499 | 235 | 47 | 341 | 341 | 93.2% | 11.6% | 0.0% | 0.992 | 43.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Eel | beast | magic_pressure | 5,511 | 29 | 295 | 250 | 432 | 93.2% | 2.7% | 0.0% | 0.852 | 54 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | beast | physical_pressure | 5,492 | 272 | 26 | 341 | 296 | 93.2% | 2.7% | 0.0% | 0.832 | 43.4 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Drone | construct | temporary_shield | 4,091 | 173 | 110 | 409 | 409 | 93.2% | 2.7% | 0.0% | 0.712 | 35.6 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Lurker | beast | physical_pressure | 5,220 | 246 | 32 | 282 | 328 | 93.2% | 1.5% | 0.0% | 0.932 | 49.4 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Wisp | elemental | high_evasion | 3,843 | 232 | 26 | 296 | 296 | 93.2% | 22.0% | 0.0% | 1.062 | 39.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Raider | undead | mixed_damage | 5,534 | 168 | 184 | 328 | 373 | 93.2% | 2.7% | 0.0% | 0.832 | 49.7 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Ray | beast | high_magic_resistance | 4,987 | 44 | 263 | 273 | 610 | 93.2% | 2.7% | 0.0% | 0.812 | 45.2 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Mimic | construct | high_physical_defense | 4,512 | 232 | 20 | 610 | 273 | 93.2% | 2.7% | 0.0% | 0.732 | 37.4 | Solo | basic_strike (physical, 1.00×, 0s) |
| Elite | Coral Bastion | construct | high_physical_defense, physical_pressure | 21,374 | 240 | 118 | 628 | 409 | 93.2% | 2.7% | 8.6% | 0.732 | 168.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Stormwake Siren | elemental | high_magic_resistance, magic_pressure | 23,761 | 98 | 295 | 364 | 628 | 93.2% | 2.7% | 8.6% | 0.792 | 203.8 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Riptide Stalker | beast | high_evasion, physical_pressure | 18,455 | 257 | 115 | 355 | 355 | 93.2% | 22.0% | 8.6% | 1.092 | 171.1 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Saltforged Captain | undead | mixed_defense, physical_pressure | 14,162 | 278 | 170 | 455 | 455 | 93.2% | 2.7% | 8.6% | 0.772 | 97.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Salt Leviathan | beast | mixed_pressure, phase_enrage | 27,584 | 105 | 109 | 455 | 500 | 93.2% | 1.2% | 12.8% | 0.772 | 721.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Glass Reaper | elemental | very_high_magic_resistance, magic_pressure | 31,129 | 48 | 114 | 387 | 646 | 93.2% | 2.7% | 12.8% | 0.752 | 753 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 4. Thornwatch Marsh

**Theme:** toxic fen  |  **Mitigation K:** 900  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Tortoise | beast | high_physical_defense | 5,748 | 354 | 34 | 844 | 378 | 93.8% | 3.1% | 0.0% | 0.738 | 39.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Gnat | insect | high_evasion | 4,741 | 362 | 43 | 410 | 410 | 93.8% | 24.0% | 0.0% | 1.068 | 41 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Hexer | humanoid | high_magic_resistance | 7,136 | 73 | 402 | 378 | 844 | 93.8% | 3.1% | 0.0% | 0.818 | 53.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Toad | beast | magic_pressure | 6,979 | 46 | 462 | 346 | 598 | 93.8% | 3.1% | 0.0% | 0.858 | 57.3 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Stalker | plant | moderate_evasion | 6,255 | 386 | 77 | 472 | 472 | 93.8% | 12.4% | 0.0% | 0.998 | 50.5 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Crocodile | beast | physical_pressure | 7,359 | 436 | 41 | 472 | 410 | 93.8% | 3.1% | 0.0% | 0.838 | 48.3 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Husk | undead | temporary_shield | 5,446 | 277 | 177 | 567 | 567 | 93.8% | 3.1% | 0.0% | 0.718 | 39.6 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Siltworm | beast | mixed_damage | 6,769 | 276 | 301 | 454 | 517 | 93.8% | 3.1% | 0.0% | 0.838 | 51.1 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Kite | beast | physical_pressure | 7,115 | 404 | 49 | 391 | 454 | 93.8% | 1.8% | 0.0% | 0.938 | 55.8 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Wisp | elemental | high_evasion | 5,438 | 354 | 42 | 410 | 410 | 93.8% | 22.5% | 0.0% | 1.068 | 47 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Ghoul | undead | high_physical_defense | 5,748 | 362 | 34 | 844 | 378 | 93.8% | 3.1% | 0.0% | 0.738 | 39.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Slime | ooze | high_magic_resistance | 6,850 | 73 | 402 | 378 | 844 | 93.8% | 3.1% | 0.0% | 0.818 | 51.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Rotfen Behemoth | beast | high_physical_defense, physical_pressure | 28,287 | 384 | 189 | 869 | 567 | 93.8% | 3.1% | 8.9% | 0.738 | 186.5 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Plagueglass Witch | humanoid | high_magic_resistance, magic_pressure | 31,085 | 158 | 474 | 504 | 869 | 93.8% | 3.1% | 8.9% | 0.798 | 222.9 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Needlewing Broodmother | insect | high_evasion, physical_pressure | 24,068 | 412 | 185 | 491 | 491 | 93.8% | 25.5% | 8.9% | 1.098 | 186.5 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Mirewatch Reaper | undead | mixed_defense, physical_pressure | 18,615 | 446 | 273 | 630 | 630 | 93.8% | 3.1% | 8.9% | 0.778 | 106.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Bog Hydra | beast | mixed_pressure, phase_enrage | 32,642 | 138 | 144 | 630 | 693 | 93.8% | 1.4% | 13.2% | 0.778 | 1,084.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Thorn King | plant | very_high_physical_defense, physical_pressure | 14,514 | 171 | 87 | 895 | 598 | 93.8% | 3.1% | 13.2% | 0.738 | 1,131 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 5. Sunken Archive

**Theme:** flooded arcane library  |  **Mitigation K:** 1,250  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Sentinel | construct | high_physical_defense | 7,384 | 569 | 54 | 1,172 | 525 | 94.4% | 3.6% | 0.0% | 0.744 | 42.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Familiar | construct | high_evasion | 6,154 | 584 | 69 | 569 | 569 | 94.4% | 27.5% | 0.0% | 1.074 | 44.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Curator | undead | high_magic_resistance | 9,422 | 117 | 647 | 525 | 1,172 | 94.4% | 3.6% | 0.0% | 0.824 | 59.2 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Gnawer | beast | moderate_evasion | 7,920 | 607 | 122 | 656 | 656 | 94.4% | 15.2% | 0.0% | 1.004 | 53.2 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Eel | elemental | magic_pressure | 9,569 | 76 | 763 | 481 | 831 | 94.4% | 3.6% | 0.0% | 0.864 | 65.9 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Golem | construct | physical_pressure | 9,513 | 702 | 66 | 656 | 569 | 94.4% | 3.6% | 0.0% | 0.844 | 52.2 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Mimic | construct | temporary_shield | 7,059 | 446 | 284 | 788 | 788 | 94.4% | 3.6% | 0.0% | 0.724 | 42.7 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Archer | undead | physical_pressure | 8,935 | 634 | 83 | 542 | 630 | 94.4% | 2.0% | 0.0% | 0.944 | 58.6 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Scholar | undead | mixed_damage | 9,264 | 455 | 462 | 630 | 718 | 94.4% | 3.6% | 0.0% | 0.844 | 58.4 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Wisp | elemental | high_evasion | 7,058 | 569 | 68 | 569 | 569 | 94.4% | 26.0% | 0.0% | 1.074 | 51 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 7,384 | 584 | 55 | 1,172 | 525 | 94.4% | 3.6% | 0.0% | 0.744 | 42.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Folio | construct | high_magic_resistance | 9,045 | 117 | 647 | 525 | 1,172 | 94.4% | 3.6% | 0.0% | 0.824 | 57.1 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Grand Indexer | construct | high_physical_defense, physical_pressure | 35,923 | 619 | 305 | 1,208 | 788 | 94.4% | 3.6% | 9.2% | 0.744 | 197.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Abyssal Lecturer | undead | high_magic_resistance, magic_pressure | 41,297 | 254 | 763 | 700 | 1,208 | 94.4% | 3.6% | 9.2% | 0.804 | 247.1 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Margin Stalker | construct | high_evasion, physical_pressure | 31,181 | 663 | 297 | 682 | 682 | 94.4% | 29.0% | 9.2% | 1.104 | 201.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Flooded Archivist | undead | mixed_defense, physical_pressure | 23,770 | 718 | 440 | 875 | 875 | 94.4% | 3.6% | 9.2% | 0.784 | 113.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Black Tome | construct | mixed_pressure, phase_enrage | 40,396 | 168 | 176 | 875 | 963 | 94.4% | 1.6% | 13.6% | 0.784 | 1,634.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Drowned Librarian | undead | very_high_magic_resistance, magic_pressure | 42,207 | 77 | 185 | 744 | 1,242 | 94.4% | 3.6% | 13.6% | 0.764 | 1,705.2 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 6. Stormpeak Range

**Theme:** storm-carved mountains  |  **Mitigation K:** 1,600  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Ram | beast | high_physical_defense | 8,986 | 815 | 77 | 1,501 | 672 | 95.0% | 4.0% | 0.0% | 0.750 | 45.2 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Roc | beast | high_evasion | 7,763 | 835 | 99 | 728 | 728 | 95.0% | 31.0% | 0.0% | 1.080 | 48.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wisp | elemental | high_magic_resistance | 11,546 | 167 | 925 | 672 | 1,501 | 95.0% | 4.0% | 0.0% | 0.830 | 63.6 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Lynx | beast | moderate_evasion | 10,016 | 868 | 174 | 840 | 840 | 95.0% | 17.0% | 0.0% | 1.010 | 58.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drake | dragonkin | magic_pressure | 11,699 | 109 | 1,091 | 616 | 1,064 | 95.0% | 4.0% | 0.0% | 0.870 | 70.3 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Yak | beast | physical_pressure | 11,801 | 1,004 | 94 | 840 | 728 | 95.0% | 4.0% | 0.0% | 0.850 | 56.7 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Golem | construct | temporary_shield | 8,701 | 637 | 407 | 1,008 | 1,008 | 95.0% | 4.0% | 0.0% | 0.730 | 46 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Stormhunter | humanoid | physical_pressure | 10,961 | 907 | 119 | 694 | 806 | 95.0% | 2.2% | 0.0% | 0.950 | 63 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 11,342 | 651 | 661 | 806 | 918 | 95.0% | 4.0% | 0.0% | 0.850 | 62.5 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 8,897 | 815 | 97 | 728 | 728 | 95.0% | 29.5% | 0.0% | 1.080 | 56 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Condor | beast | high_physical_defense | 8,986 | 835 | 79 | 1,501 | 672 | 95.0% | 4.0% | 0.0% | 0.750 | 45.2 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Ibex | beast | high_magic_resistance | 11,084 | 167 | 925 | 672 | 1,501 | 95.0% | 4.0% | 0.0% | 0.830 | 61 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Tempest Titan | construct | high_physical_defense, physical_pressure | 43,986 | 885 | 436 | 1,546 | 1,008 | 95.0% | 4.0% | 9.5% | 0.750 | 211.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Froststorm Oracle | humanoid | high_magic_resistance, magic_pressure | 50,060 | 363 | 1,091 | 896 | 1,546 | 95.0% | 4.0% | 9.5% | 0.810 | 261.4 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Skyfang Alpha | beast | high_evasion, physical_pressure | 39,228 | 948 | 425 | 874 | 874 | 95.0% | 32.5% | 9.5% | 1.110 | 221.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Thunderclad Champion | humanoid | mixed_defense, physical_pressure | 29,170 | 1,027 | 629 | 1,120 | 1,120 | 95.0% | 4.0% | 9.5% | 0.790 | 121.9 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Storm Crown | dragonkin | mixed_pressure, phase_enrage | 47,371 | 201 | 209 | 1,120 | 1,232 | 95.0% | 1.8% | 14.0% | 0.790 | 2,225.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The White Death | elemental | very_high_physical_defense, physical_pressure | 19,580 | 244 | 124 | 1,590 | 1,064 | 95.0% | 4.0% | 14.0% | 0.750 | 2,322 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 7. Obsidian Foundry

**Theme:** volcanic war forge  |  **Mitigation K:** 2,100  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Hound | construct | high_physical_defense | 12,547 | 1,208 | 115 | 1,970 | 882 | 95.6% | 4.5% | 0.0% | 0.756 | 54.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Drone | construct | high_evasion | 10,530 | 1,238 | 147 | 956 | 956 | 95.6% | 34.5% | 0.0% | 1.086 | 57 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wisp | elemental | high_magic_resistance | 16,012 | 248 | 1,373 | 882 | 1,970 | 95.6% | 4.5% | 0.0% | 0.836 | 76 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Skitterer | beast | moderate_evasion | 13,935 | 1,287 | 258 | 1,102 | 1,102 | 95.6% | 18.8% | 0.0% | 1.016 | 70.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Serpent | beast | magic_pressure | 16,226 | 162 | 1,618 | 809 | 1,396 | 95.6% | 4.5% | 0.0% | 0.876 | 83.9 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | construct | physical_pressure | 15,760 | 1,489 | 140 | 1,102 | 956 | 95.6% | 4.5% | 0.0% | 0.856 | 65.1 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | construct | temporary_shield | 11,871 | 946 | 603 | 1,323 | 1,323 | 95.6% | 4.5% | 0.0% | 0.736 | 54 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Rifleman | humanoid | physical_pressure | 15,208 | 1,346 | 177 | 911 | 1,058 | 95.6% | 2.5% | 0.0% | 0.956 | 75.3 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 15,757 | 965 | 981 | 1,058 | 1,205 | 95.6% | 4.5% | 0.0% | 0.856 | 74.6 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Spark | elemental | high_evasion | 12,064 | 1,208 | 144 | 956 | 956 | 95.6% | 33.0% | 0.0% | 1.086 | 65.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Beetle | insect | high_physical_defense | 12,547 | 1,238 | 118 | 1,970 | 882 | 95.6% | 4.5% | 0.0% | 0.756 | 54.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Shade | undead | high_magic_resistance | 15,372 | 248 | 1,373 | 882 | 1,970 | 95.6% | 4.5% | 0.0% | 0.836 | 72.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Obsidian Juggernaut | construct | high_physical_defense, physical_pressure | 60,270 | 1,313 | 646 | 2,029 | 1,323 | 95.6% | 4.5% | 9.8% | 0.756 | 249.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Crucible Seer | elemental | high_magic_resistance, magic_pressure | 69,867 | 538 | 1,618 | 1,176 | 2,029 | 95.6% | 4.5% | 9.8% | 0.816 | 314.1 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Sootstep Executioner | humanoid | high_evasion, physical_pressure | 52,526 | 1,407 | 630 | 1,147 | 1,147 | 95.6% | 36.0% | 9.8% | 1.116 | 255.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Forgeheart Marshal | construct | mixed_defense, physical_pressure | 39,445 | 1,523 | 933 | 1,470 | 1,470 | 95.6% | 4.5% | 9.8% | 0.796 | 141.9 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The World Anvil | construct | mixed_pressure, phase_enrage | 56,043 | 230 | 240 | 1,470 | 1,617 | 95.6% | 2.0% | 14.4% | 0.796 | 3,126 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Cinder Emperor | elemental | very_high_magic_resistance, magic_pressure | 57,562 | 106 | 252 | 1,250 | 2,087 | 95.6% | 4.5% | 14.4% | 0.776 | 3,261.6 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 8. Moonveil Necropolis

**Theme:** moonlit tomb city  |  **Mitigation K:** 2,700  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Revenant | undead | high_physical_defense | 16,214 | 1,739 | 165 | 2,533 | 1,134 | 96.2% | 5.0% | 0.0% | 0.762 | 61.1 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Moonbat | beast | high_evasion | 12,901 | 1,783 | 212 | 1,228 | 1,228 | 96.2% | 38.0% | 0.0% | 1.092 | 60.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Specter | undead | high_magic_resistance | 20,452 | 357 | 1,976 | 1,134 | 2,533 | 96.2% | 5.0% | 0.0% | 0.842 | 84.5 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Skulker | undead | moderate_evasion | 17,846 | 1,853 | 372 | 1,417 | 1,417 | 96.2% | 20.6% | 0.0% | 1.022 | 78.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Soulflame | elemental | magic_pressure | 20,753 | 233 | 2,329 | 1,040 | 1,795 | 96.2% | 5.0% | 0.0% | 0.882 | 93.4 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Tombbreaker | undead | physical_pressure | 20,693 | 2,144 | 202 | 1,417 | 1,228 | 96.2% | 5.0% | 0.0% | 0.862 | 74.5 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Mimic | construct | temporary_shield | 15,098 | 1,361 | 868 | 1,701 | 1,701 | 96.2% | 5.0% | 0.0% | 0.742 | 59.8 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Archer | undead | physical_pressure | 19,381 | 1,938 | 254 | 1,172 | 1,361 | 96.2% | 2.8% | 0.0% | 0.962 | 83.5 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Shade | undead | mixed_damage | 20,085 | 1,390 | 1,412 | 1,361 | 1,550 | 96.2% | 5.0% | 0.0% | 0.862 | 82.9 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Wisp | elemental | high_evasion | 14,822 | 1,739 | 207 | 1,228 | 1,228 | 96.2% | 36.5% | 0.0% | 1.092 | 69.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 16,214 | 1,783 | 169 | 2,533 | 1,134 | 96.2% | 5.0% | 0.0% | 0.762 | 61.1 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Priest | undead | high_magic_resistance | 19,634 | 357 | 1,976 | 1,134 | 2,533 | 96.2% | 5.0% | 0.0% | 0.842 | 80.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Mausoleum Guardian | construct | high_physical_defense, physical_pressure | 76,940 | 1,891 | 930 | 2,608 | 1,701 | 96.2% | 5.0% | 10.1% | 0.762 | 277.1 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Moonveil Necromancer | undead | high_magic_resistance, magic_pressure | 89,202 | 775 | 2,329 | 1,512 | 2,608 | 96.2% | 5.0% | 10.1% | 0.822 | 349.2 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Gravewind Assassin | undead | high_evasion, physical_pressure | 62,894 | 2,025 | 908 | 1,474 | 1,474 | 96.2% | 39.5% | 10.1% | 1.122 | 266.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Crypt Lord | undead | mixed_defense, physical_pressure | 49,868 | 2,193 | 1,344 | 1,890 | 1,890 | 96.2% | 5.0% | 10.1% | 0.802 | 156.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Pale Regent | undead | mixed_pressure, phase_enrage | 65,899 | 316 | 330 | 1,890 | 2,079 | 96.2% | 2.2% | 14.8% | 0.802 | 4,279.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Moon Eater | aberration | very_high_magic_resistance, magic_pressure | 67,559 | 138 | 328 | 1,606 | 2,684 | 96.2% | 5.0% | 14.8% | 0.782 | 4,465.8 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 9. Verdant Expanse

**Theme:** overgrown primal jungle  |  **Mitigation K:** 3,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Gorilla | beast | high_physical_defense | 21,806 | 2,534 | 241 | 3,283 | 1,470 | 96.8% | 5.4% | 0.0% | 0.768 | 71.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Mantis | insect | high_evasion | 18,314 | 2,597 | 308 | 1,592 | 1,592 | 96.8% | 41.5% | 0.0% | 1.098 | 74.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Oracle | plant | high_magic_resistance | 27,887 | 521 | 2,879 | 1,470 | 3,283 | 96.8% | 5.4% | 0.0% | 0.848 | 99.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Thorncat | beast | moderate_evasion | 24,501 | 2,699 | 542 | 1,838 | 1,838 | 96.8% | 22.4% | 0.0% | 1.028 | 93.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Sunspore | plant | magic_pressure | 28,234 | 339 | 3,393 | 1,348 | 2,328 | 96.8% | 5.4% | 0.0% | 0.888 | 110.1 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | beast | physical_pressure | 27,626 | 3,124 | 294 | 1,838 | 1,592 | 96.8% | 5.4% | 0.0% | 0.868 | 86.3 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | plant | temporary_shield | 20,687 | 1,983 | 1,265 | 2,205 | 2,205 | 96.8% | 5.4% | 0.0% | 0.748 | 71.1 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Stalker | humanoid | physical_pressure | 26,485 | 2,823 | 370 | 1,519 | 1,764 | 96.8% | 3.0% | 0.0% | 0.968 | 98.9 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 27,498 | 2,025 | 2,057 | 1,764 | 2,009 | 96.8% | 5.4% | 0.0% | 0.868 | 98.5 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 21,007 | 2,534 | 301 | 1,592 | 1,592 | 96.8% | 40.0% | 0.0% | 1.098 | 85.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Beetle | insect | high_physical_defense | 21,806 | 2,597 | 247 | 3,283 | 1,470 | 96.8% | 5.4% | 0.0% | 0.768 | 71.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Slime | ooze | high_magic_resistance | 26,771 | 521 | 2,879 | 1,470 | 3,283 | 96.8% | 5.4% | 0.0% | 0.848 | 95.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Elder Ironbark | plant | high_physical_defense, physical_pressure | 102,586 | 2,754 | 1,355 | 3,381 | 2,205 | 96.8% | 5.4% | 10.4% | 0.768 | 320.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Venom Bloom Seer | plant | high_magic_resistance, magic_pressure | 121,186 | 1,129 | 3,393 | 1,960 | 3,381 | 96.8% | 5.4% | 10.4% | 0.828 | 411.4 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Razorvine Panther | beast | high_evasion, physical_pressure | 90,266 | 2,950 | 1,322 | 1,911 | 1,911 | 96.8% | 43.0% | 10.4% | 1.128 | 331.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Primal Warchief | humanoid | mixed_defense, physical_pressure | 67,130 | 3,195 | 1,958 | 2,450 | 2,450 | 96.8% | 5.4% | 10.4% | 0.808 | 182.3 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Root King | plant | mixed_pressure, phase_enrage | 83,282 | 288 | 300 | 2,450 | 2,695 | 96.8% | 2.4% | 15.2% | 0.808 | 5,919.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Verdant Maw | beast | very_high_physical_defense, physical_pressure | 33,379 | 347 | 176 | 3,479 | 2,328 | 96.8% | 5.4% | 15.2% | 0.768 | 6,177 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 10. Crystal Rift

**Theme:** resonant crystal caverns  |  **Mitigation K:** 4,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Golem | construct | high_physical_defense | 27,396 | 3,648 | 347 | 4,221 | 1,890 | 97.4% | 5.9% | 0.0% | 0.774 | 78 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Shardwing | beast | high_evasion | 20,743 | 3,739 | 444 | 2,048 | 2,048 | 97.4% | 45.0% | 0.0% | 1.104 | 73.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wisp | elemental | high_magic_resistance | 35,256 | 749 | 4,145 | 1,890 | 4,221 | 97.4% | 5.9% | 0.0% | 0.854 | 109.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Stalker | beast | moderate_evasion | 29,940 | 3,886 | 780 | 2,362 | 2,362 | 97.4% | 24.2% | 0.0% | 1.034 | 99.5 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Crystal | construct | magic_pressure | 35,658 | 488 | 4,885 | 1,733 | 2,992 | 97.4% | 5.9% | 0.0% | 0.894 | 121.2 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | construct | physical_pressure | 35,155 | 4,497 | 423 | 2,362 | 2,048 | 97.4% | 5.9% | 0.0% | 0.874 | 95.6 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | construct | temporary_shield | 26,368 | 2,855 | 1,821 | 2,835 | 2,835 | 97.4% | 5.9% | 0.0% | 0.754 | 78.9 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Marksman | humanoid | physical_pressure | 33,627 | 4,065 | 533 | 1,953 | 2,268 | 97.4% | 3.2% | 0.0% | 0.974 | 109.4 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 35,014 | 2,915 | 2,961 | 2,268 | 2,583 | 97.4% | 5.9% | 0.0% | 0.874 | 109.1 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 23,839 | 3,648 | 434 | 2,048 | 2,048 | 97.4% | 43.5% | 0.0% | 1.104 | 84.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 27,396 | 3,739 | 355 | 4,221 | 1,890 | 97.4% | 5.9% | 0.0% | 0.774 | 78 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Ooze | ooze | high_magic_resistance | 33,845 | 749 | 4,145 | 1,890 | 4,221 | 97.4% | 5.9% | 0.0% | 0.854 | 105.5 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Prismatic Bulwark | construct | high_physical_defense, physical_pressure | 130,809 | 3,965 | 1,951 | 4,347 | 2,835 | 97.4% | 5.9% | 10.7% | 0.774 | 355.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Choir of Shards | elemental | high_magic_resistance, magic_pressure | 151,835 | 1,626 | 4,885 | 2,520 | 4,347 | 97.4% | 5.9% | 10.7% | 0.834 | 448.8 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Riftclaw Prowler | beast | high_evasion, physical_pressure | 103,241 | 4,247 | 1,903 | 2,457 | 2,457 | 97.4% | 46.5% | 10.7% | 1.134 | 330.3 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Crystal Warden | construct | mixed_defense, physical_pressure | 83,231 | 4,600 | 2,818 | 3,150 | 3,150 | 97.4% | 5.9% | 10.7% | 0.814 | 196.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Crystal King | construct | mixed_pressure, phase_enrage | 100,032 | 314 | 328 | 3,150 | 3,465 | 97.4% | 2.6% | 15.6% | 0.814 | 8,104.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Rift Sovereign | aberration | very_high_magic_resistance, magic_pressure | 105,047 | 145 | 346 | 2,678 | 4,473 | 97.4% | 5.9% | 15.6% | 0.794 | 8,457 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 11. Voidborne Citadel

**Theme:** void-corrupted fortress  |  **Mitigation K:** 5,800  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Sentinel | construct | high_physical_defense | 30,869 | 5,271 | 501 | 5,440 | 2,436 | 98.0% | 6.3% | 0.0% | 0.780 | 76.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Imp | demon | high_evasion | 26,814 | 5,403 | 642 | 2,639 | 2,639 | 98.0% | 48.5% | 0.0% | 1.110 | 83 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Adept | humanoid | high_magic_resistance | 40,194 | 1,083 | 5,989 | 2,436 | 5,440 | 98.0% | 6.3% | 0.0% | 0.860 | 108.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Hound | beast | moderate_evasion | 36,613 | 5,615 | 1,128 | 3,045 | 3,045 | 98.0% | 26.0% | 0.0% | 1.040 | 105.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Spark | elemental | magic_pressure | 40,711 | 705 | 7,059 | 2,233 | 3,857 | 98.0% | 6.3% | 0.0% | 0.900 | 120.4 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | aberration | physical_pressure | 39,710 | 6,497 | 611 | 3,045 | 2,639 | 98.0% | 6.3% | 0.0% | 0.880 | 94 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | construct | temporary_shield | 29,606 | 4,125 | 2,631 | 3,654 | 3,654 | 98.0% | 6.3% | 0.0% | 0.760 | 77 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Cultist | humanoid | physical_pressure | 38,165 | 5,873 | 770 | 2,517 | 2,923 | 98.0% | 3.5% | 0.0% | 0.980 | 107.9 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Legionnaire | undead | mixed_damage | 39,635 | 4,211 | 4,278 | 2,923 | 3,329 | 98.0% | 6.3% | 0.0% | 0.880 | 107.4 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Wisp | elemental | high_evasion | 30,734 | 5,271 | 626 | 2,639 | 2,639 | 98.0% | 47.0% | 0.0% | 1.110 | 95.2 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 30,869 | 5,403 | 513 | 5,440 | 2,436 | 98.0% | 6.3% | 0.0% | 0.780 | 76.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Slime | ooze | high_magic_resistance | 38,586 | 1,083 | 5,989 | 2,436 | 5,440 | 98.0% | 6.3% | 0.0% | 0.860 | 104.6 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Citadel Bulwark | construct | high_physical_defense, physical_pressure | 146,713 | 5,729 | 2,819 | 5,603 | 3,654 | 98.0% | 6.3% | 11.0% | 0.780 | 347.1 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Void Cantor | humanoid | high_magic_resistance, magic_pressure | 171,522 | 2,349 | 7,059 | 3,248 | 5,603 | 98.0% | 6.3% | 11.0% | 0.840 | 441 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Night Riftstalker | beast | high_evasion, physical_pressure | 127,978 | 6,136 | 2,750 | 3,167 | 3,167 | 98.0% | 50.0% | 11.0% | 1.140 | 356.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Dread Marshal | undead | mixed_defense, physical_pressure | 93,122 | 6,646 | 4,072 | 4,060 | 4,060 | 98.0% | 6.3% | 11.0% | 0.820 | 191.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Null Commander | undead | mixed_pressure, phase_enrage | 106,553 | 321 | 335 | 4,060 | 4,466 | 98.0% | 2.8% | 16.0% | 0.820 | 11,130 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Void Herald | aberration | very_high_magic_resistance, magic_pressure | 113,677 | 149 | 354 | 3,451 | 5,765 | 98.0% | 6.3% | 16.0% | 0.800 | 11,613.6 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 12. Astral Wastes

**Theme:** astral endgame desert  |  **Mitigation K:** 7,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Carapace | construct | high_physical_defense | 35,491 | 7,652 | 727 | 7,035 | 3,150 | 98.6% | 6.8% | 0.0% | 0.786 | 76.4 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Wisp | elemental | high_evasion | 25,820 | 7,843 | 932 | 3,412 | 3,412 | 98.6% | 52.0% | 0.0% | 1.116 | 69.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Acolyte | humanoid | high_magic_resistance | 45,842 | 1,572 | 8,694 | 3,150 | 7,035 | 98.6% | 6.8% | 0.0% | 0.866 | 107.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Riftstalker | beast | moderate_evasion | 38,685 | 8,151 | 1,637 | 3,938 | 3,938 | 98.6% | 27.8% | 0.0% | 1.046 | 97.1 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drake | dragonkin | magic_pressure | 46,339 | 1,023 | 10,247 | 2,888 | 4,988 | 98.6% | 6.8% | 0.0% | 0.906 | 118.9 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | aberration | physical_pressure | 45,813 | 9,432 | 887 | 3,938 | 3,412 | 98.6% | 6.8% | 0.0% | 0.886 | 94.1 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Sentinel | construct | temporary_shield | 34,080 | 5,988 | 3,819 | 4,725 | 4,725 | 98.6% | 6.8% | 0.0% | 0.766 | 77 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Ranger | humanoid | physical_pressure | 43,594 | 8,525 | 1,118 | 3,255 | 3,780 | 98.6% | 3.8% | 0.0% | 0.986 | 107.1 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Constellation | undead | mixed_damage | 45,437 | 6,113 | 6,210 | 3,780 | 4,305 | 98.6% | 6.8% | 0.0% | 0.886 | 106.9 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 29,667 | 7,652 | 909 | 3,412 | 3,412 | 98.6% | 50.5% | 0.0% | 1.116 | 79.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 35,491 | 7,843 | 745 | 7,035 | 3,150 | 98.6% | 6.8% | 0.0% | 0.786 | 76.4 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Ooze | ooze | high_magic_resistance | 44,008 | 1,572 | 8,694 | 3,150 | 7,035 | 98.6% | 6.8% | 0.0% | 0.866 | 103.6 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Eclipse Arbiter | construct | high_physical_defense, physical_pressure | 169,103 | 8,317 | 4,092 | 7,245 | 4,725 | 98.6% | 6.8% | 11.3% | 0.786 | 347.3 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Astral Seer | humanoid | high_magic_resistance, magic_pressure | 194,724 | 3,410 | 10,247 | 4,200 | 7,245 | 98.6% | 6.8% | 11.3% | 0.846 | 434.7 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Phaseclaw Alpha | beast | high_evasion, physical_pressure | 128,188 | 8,908 | 3,992 | 4,095 | 4,095 | 98.6% | 53.5% | 11.3% | 1.146 | 309.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Starforged Executioner | construct | mixed_defense, physical_pressure | 104,594 | 9,648 | 5,911 | 5,250 | 5,250 | 98.6% | 6.8% | 11.3% | 0.826 | 186.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Astral Devourer | aberration | mixed_pressure, phase_enrage | 117,604 | 329 | 344 | 5,250 | 5,775 | 98.6% | 3.0% | 16.4% | 0.826 | 15,347.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Last Star | elemental | very_high_magic_resistance, magic_pressure | 122,919 | 155 | 369 | 4,462 | 7,455 | 98.6% | 6.8% | 16.4% | 0.806 | 16,014.6 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |
