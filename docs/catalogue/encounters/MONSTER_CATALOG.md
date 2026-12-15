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
| Normal | Boar | beast | high_physical_defense | 869 | 55 | 5 | 234 | 105 | 92.0% | 1.8% | 0.0% | 0.720 | 20 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Sprite | elemental | high_evasion | 726 | 57 | 7 | 114 | 114 | 92.0% | 13.5% | 0.0% | 1.050 | 21 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Imp | demon | high_magic_resistance | 864 | 11 | 63 | 105 | 234 | 92.0% | 1.8% | 0.0% | 0.800 | 22 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Wolf | beast | physical_pressure | 1,030 | 65 | 7 | 131 | 114 | 92.0% | 1.8% | 0.0% | 0.820 | 23 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Beetle | insect | high_physical_defense | 1,021 | 57 | 5 | 234 | 105 | 92.0% | 1.8% | 0.0% | 0.720 | 24 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Moth | insect | high_evasion | 696 | 58 | 6 | 114 | 114 | 92.0% | 15.0% | 0.0% | 1.050 | 20 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Rootlurker | plant | physical_pressure | 950 | 65 | 7 | 131 | 114 | 92.0% | 1.8% | 0.0% | 0.820 | 21 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Toad | beast | magic_pressure | 792 | 7 | 74 | 96 | 166 | 92.0% | 1.8% | 0.0% | 0.840 | 22 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Hare | beast | moderate_evasion | 842 | 62 | 12 | 131 | 131 | 92.0% | 7.0% | 0.0% | 0.980 | 23 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Crow | beast | physical_pressure | 894 | 60 | 8 | 108 | 126 | 92.0% | 1.0% | 0.0% | 0.920 | 24 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Drakelet | dragonkin | mixed_damage | 795 | 43 | 47 | 126 | 144 | 92.0% | 1.8% | 0.0% | 0.820 | 20 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Snail | beast | temporary_shield | 864 | 45 | 27 | 158 | 158 | 92.0% | 1.8% | 0.0% | 0.700 | 21 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Elite | Smoldering Treant | plant | high_physical_defense, physical_pressure | 4,554 | 60 | 30 | 241 | 158 | 92.0% | 1.8% | 8.0% | 0.720 | 101 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Ashclaw Matriarch | beast | high_evasion, physical_pressure | 4,039 | 63 | 30 | 136 | 136 | 92.0% | 13.5% | 8.0% | 1.080 | 106 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Cinderhorn Charger | beast | mixed_defense, physical_pressure | 5,692 | 73 | 42 | 175 | 175 | 92.0% | 1.8% | 8.0% | 0.760 | 110 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Burning Grove Warden | elemental | high_magic_resistance, magic_pressure | 4,736 | 24 | 72 | 140 | 241 | 92.0% | 1.8% | 8.0% | 0.780 | 114 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Boss | The Ashen Tyrant | beast | mixed_pressure, phase_enrage | 14,076 | 66 | 69 | 175 | 193 | 92.0% | 0.8% | 12.0% | 0.760 | 364 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Rootbreaker | plant | very_high_physical_defense, physical_pressure | 13,954 | 73 | 37 | 248 | 166 | 92.0% | 1.8% | 12.0% | 0.720 | 380 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 2. Ironroot Quarry

**Theme:** industrial quarry  |  **Mitigation K:** 400  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Mole | beast | high_physical_defense | 2,026 | 109 | 10 | 375 | 168 | 92.6% | 2.2% | 0.0% | 0.726 | 36 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Harrier | construct | high_evasion | 1,691 | 112 | 13 | 182 | 182 | 92.6% | 17.0% | 0.0% | 1.056 | 38 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Driller | construct | high_magic_resistance | 2,013 | 22 | 124 | 168 | 375 | 92.6% | 2.2% | 0.0% | 0.806 | 40 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Gnawer | beast | physical_pressure | 2,399 | 128 | 13 | 210 | 182 | 92.6% | 2.2% | 0.0% | 0.826 | 41 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Lizard | beast | moderate_evasion | 2,039 | 119 | 24 | 210 | 210 | 92.6% | 8.8% | 0.0% | 0.986 | 43 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wasp | construct | physical_pressure | 1,775 | 125 | 15 | 174 | 202 | 92.6% | 1.2% | 0.0% | 0.926 | 36 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Golem | construct | temporary_shield | 2,013 | 85 | 54 | 252 | 252 | 92.6% | 2.2% | 0.0% | 0.706 | 38 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Spark | elemental | magic_pressure | 1,846 | 15 | 146 | 154 | 266 | 92.6% | 2.2% | 0.0% | 0.846 | 40 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Rat | beast | high_physical_defense | 2,290 | 115 | 10 | 375 | 168 | 92.6% | 2.2% | 0.0% | 0.726 | 41 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Mine | construct | mixed_damage | 2,174 | 83 | 91 | 202 | 230 | 92.6% | 2.2% | 0.0% | 0.826 | 43 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Bat | beast | high_evasion | 1,621 | 112 | 13 | 182 | 182 | 92.6% | 17.0% | 0.0% | 1.056 | 36 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Gremlin | humanoid | physical_pressure | 2,215 | 135 | 13 | 210 | 182 | 92.6% | 2.2% | 0.0% | 0.826 | 38 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Forge Warden | construct | high_physical_defense, physical_pressure | 10,612 | 119 | 58 | 386 | 252 | 92.6% | 2.2% | 8.3% | 0.726 | 182 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Quarry Siren | elemental | high_magic_resistance, magic_pressure | 10,188 | 49 | 146 | 224 | 386 | 92.6% | 2.2% | 8.3% | 0.786 | 190 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Razorwing Foreman | construct | high_evasion, physical_pressure | 9,805 | 127 | 57 | 218 | 218 | 92.6% | 18.5% | 8.3% | 1.086 | 198 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Molten Surveyor | construct | mixed_defense, physical_pressure | 13,796 | 138 | 84 | 280 | 280 | 92.6% | 2.2% | 8.3% | 0.766 | 206 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Quarry King | construct | mixed_pressure, phase_enrage | 32,802 | 130 | 136 | 280 | 308 | 92.6% | 1.0% | 12.4% | 0.766 | 656 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Deep Maw | beast | very_high_physical_defense, physical_pressure | 32,516 | 143 | 73 | 398 | 266 | 92.6% | 2.2% | 12.4% | 0.726 | 684 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 3. Tideglass Coast

**Theme:** coral wreck coast  |  **Mitigation K:** 650  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Crab | beast | high_physical_defense | 4,855 | 221 | 21 | 610 | 273 | 93.2% | 2.7% | 0.0% | 0.732 | 67 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Gull | beast | high_evasion | 4,053 | 226 | 27 | 296 | 296 | 93.2% | 20.5% | 0.0% | 1.062 | 70 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Nymph | elemental | high_magic_resistance | 4,825 | 45 | 251 | 273 | 610 | 93.2% | 2.7% | 0.0% | 0.812 | 73 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Stalker | plant | moderate_evasion | 4,704 | 235 | 47 | 341 | 341 | 93.2% | 11.6% | 0.0% | 0.992 | 76 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Eel | beast | magic_pressure | 4,776 | 29 | 295 | 250 | 432 | 93.2% | 2.7% | 0.0% | 0.852 | 78 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | beast | physical_pressure | 5,086 | 272 | 26 | 341 | 296 | 93.2% | 2.7% | 0.0% | 0.832 | 67 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Drone | construct | temporary_shield | 4,825 | 173 | 110 | 409 | 409 | 93.2% | 2.7% | 0.0% | 0.712 | 70 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Lurker | beast | physical_pressure | 4,624 | 246 | 32 | 282 | 328 | 93.2% | 1.5% | 0.0% | 0.932 | 73 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Wisp | elemental | high_evasion | 4,390 | 232 | 26 | 296 | 296 | 93.2% | 22.0% | 0.0% | 1.062 | 76 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Raider | undead | mixed_damage | 5,211 | 168 | 184 | 328 | 373 | 93.2% | 2.7% | 0.0% | 0.832 | 78 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Ray | beast | high_magic_resistance | 4,439 | 44 | 263 | 273 | 610 | 93.2% | 2.7% | 0.0% | 0.812 | 67 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Mimic | construct | high_physical_defense | 5,066 | 232 | 20 | 610 | 273 | 93.2% | 2.7% | 0.0% | 0.732 | 70 | Solo | basic_strike (physical, 1.00×, 0s) |
| Elite | Coral Bastion | construct | high_physical_defense, physical_pressure | 25,430 | 240 | 118 | 628 | 409 | 93.2% | 2.7% | 8.6% | 0.732 | 334 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Stormwake Siren | elemental | high_magic_resistance, magic_pressure | 24,413 | 98 | 295 | 364 | 628 | 93.2% | 2.7% | 8.6% | 0.792 | 349 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Riptide Stalker | beast | high_evasion, physical_pressure | 23,495 | 257 | 115 | 355 | 355 | 93.2% | 22.0% | 8.6% | 1.092 | 363 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Saltforged Captain | undead | mixed_defense, physical_pressure | 33,059 | 278 | 170 | 455 | 455 | 93.2% | 2.7% | 8.6% | 0.772 | 378 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Salt Leviathan | beast | mixed_pressure, phase_enrage | 78,602 | 264 | 275 | 455 | 500 | 93.2% | 1.2% | 12.8% | 0.772 | 1,203 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Glass Reaper | elemental | very_high_magic_resistance, magic_pressure | 77,918 | 135 | 322 | 387 | 646 | 93.2% | 2.7% | 12.8% | 0.752 | 1,255 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 4. Thornwatch Marsh

**Theme:** toxic fen  |  **Mitigation K:** 900  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Tortoise | beast | high_physical_defense | 8,721 | 354 | 34 | 844 | 378 | 93.8% | 3.1% | 0.0% | 0.738 | 100 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Gnat | insect | high_evasion | 7,280 | 362 | 43 | 410 | 410 | 93.8% | 24.0% | 0.0% | 1.068 | 105 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Hexer | humanoid | high_magic_resistance | 8,667 | 73 | 402 | 378 | 844 | 93.8% | 3.1% | 0.0% | 0.818 | 109 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Toad | beast | magic_pressure | 8,262 | 46 | 462 | 346 | 598 | 93.8% | 3.1% | 0.0% | 0.858 | 113 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Stalker | plant | moderate_evasion | 8,775 | 386 | 77 | 472 | 472 | 93.8% | 12.4% | 0.0% | 0.998 | 118 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Crocodile | beast | physical_pressure | 9,136 | 436 | 41 | 472 | 410 | 93.8% | 3.1% | 0.0% | 0.838 | 100 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Husk | undead | temporary_shield | 8,667 | 277 | 177 | 567 | 567 | 93.8% | 3.1% | 0.0% | 0.718 | 105 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Siltworm | beast | mixed_damage | 8,667 | 276 | 301 | 454 | 517 | 93.8% | 3.1% | 0.0% | 0.838 | 109 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Kite | beast | physical_pressure | 8,638 | 404 | 49 | 391 | 454 | 93.8% | 1.8% | 0.0% | 0.938 | 113 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Wisp | elemental | high_evasion | 8,190 | 354 | 42 | 410 | 410 | 93.8% | 22.5% | 0.0% | 1.068 | 118 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Ghoul | undead | high_physical_defense | 8,721 | 362 | 34 | 844 | 378 | 93.8% | 3.1% | 0.0% | 0.738 | 100 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Slime | ooze | high_magic_resistance | 8,320 | 73 | 402 | 378 | 844 | 93.8% | 3.1% | 0.0% | 0.818 | 105 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Rotfen Behemoth | beast | high_physical_defense, physical_pressure | 45,681 | 384 | 189 | 869 | 567 | 93.8% | 3.1% | 8.9% | 0.738 | 502 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Plagueglass Witch | humanoid | high_magic_resistance, magic_pressure | 43,854 | 158 | 474 | 504 | 869 | 93.8% | 3.1% | 8.9% | 0.798 | 524 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Needlewing Broodmother | insect | high_evasion, physical_pressure | 42,205 | 412 | 185 | 491 | 491 | 93.8% | 25.5% | 8.9% | 1.098 | 545 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Mirewatch Reaper | undead | mixed_defense, physical_pressure | 59,386 | 446 | 273 | 630 | 630 | 93.8% | 3.1% | 8.9% | 0.778 | 567 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Bog Hydra | beast | mixed_pressure, phase_enrage | 141,196 | 423 | 441 | 630 | 693 | 93.8% | 1.4% | 13.2% | 0.778 | 1,807 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Thorn King | plant | very_high_physical_defense, physical_pressure | 139,969 | 465 | 237 | 895 | 598 | 93.8% | 3.1% | 13.2% | 0.738 | 1,885 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 5. Sunken Archive

**Theme:** flooded arcane library  |  **Mitigation K:** 1,250  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Sentinel | construct | high_physical_defense | 15,753 | 569 | 54 | 1,172 | 525 | 94.4% | 3.6% | 0.0% | 0.744 | 151 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Familiar | construct | high_evasion | 13,150 | 584 | 69 | 569 | 569 | 94.4% | 27.5% | 0.0% | 1.074 | 158 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Curator | undead | high_magic_resistance | 15,655 | 117 | 647 | 525 | 1,172 | 94.4% | 3.6% | 0.0% | 0.824 | 164 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Gnawer | beast | moderate_evasion | 15,264 | 607 | 122 | 656 | 656 | 94.4% | 15.2% | 0.0% | 1.004 | 171 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Eel | elemental | magic_pressure | 15,499 | 76 | 763 | 481 | 831 | 94.4% | 3.6% | 0.0% | 0.864 | 178 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Golem | construct | physical_pressure | 16,503 | 702 | 66 | 656 | 569 | 94.4% | 3.6% | 0.0% | 0.844 | 151 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Mimic | construct | temporary_shield | 15,655 | 446 | 284 | 788 | 788 | 94.4% | 3.6% | 0.0% | 0.724 | 158 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Archer | undead | physical_pressure | 15,003 | 634 | 83 | 542 | 630 | 94.4% | 2.0% | 0.0% | 0.944 | 164 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Scholar | undead | mixed_damage | 16,281 | 455 | 462 | 630 | 718 | 94.4% | 3.6% | 0.0% | 0.844 | 171 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Wisp | elemental | high_evasion | 14,794 | 569 | 68 | 569 | 569 | 94.4% | 26.0% | 0.0% | 1.074 | 178 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 15,753 | 584 | 55 | 1,172 | 525 | 94.4% | 3.6% | 0.0% | 0.744 | 151 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Folio | construct | high_magic_resistance | 15,029 | 117 | 647 | 525 | 1,172 | 94.4% | 3.6% | 0.0% | 0.824 | 158 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Grand Indexer | construct | high_physical_defense, physical_pressure | 82,516 | 619 | 305 | 1,208 | 788 | 94.4% | 3.6% | 9.2% | 0.744 | 757 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Abyssal Lecturer | undead | high_magic_resistance, magic_pressure | 79,216 | 254 | 763 | 700 | 1,208 | 94.4% | 3.6% | 9.2% | 0.804 | 790 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Margin Stalker | construct | high_evasion, physical_pressure | 76,238 | 663 | 297 | 682 | 682 | 94.4% | 29.0% | 9.2% | 1.104 | 822 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Flooded Archivist | undead | mixed_defense, physical_pressure | 107,271 | 718 | 440 | 875 | 875 | 94.4% | 3.6% | 9.2% | 0.784 | 855 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Black Tome | construct | mixed_pressure, phase_enrage | 255,050 | 681 | 711 | 875 | 963 | 94.4% | 1.6% | 13.6% | 0.784 | 2,724 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Drowned Librarian | undead | very_high_magic_resistance, magic_pressure | 252,832 | 349 | 832 | 744 | 1,242 | 94.4% | 3.6% | 13.6% | 0.764 | 2,842 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 6. Stormpeak Range

**Theme:** storm-carved mountains  |  **Mitigation K:** 1,600  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Ram | beast | high_physical_defense | 24,567 | 815 | 77 | 1,501 | 672 | 95.0% | 4.0% | 0.0% | 0.750 | 206 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Roc | beast | high_evasion | 20,508 | 835 | 99 | 728 | 728 | 95.0% | 31.0% | 0.0% | 1.080 | 215 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wisp | elemental | high_magic_resistance | 24,414 | 167 | 925 | 672 | 1,501 | 95.0% | 4.0% | 0.0% | 0.830 | 224 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Lynx | beast | moderate_evasion | 23,804 | 868 | 174 | 840 | 840 | 95.0% | 17.0% | 0.0% | 1.010 | 233 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drake | dragonkin | magic_pressure | 24,170 | 109 | 1,091 | 616 | 1,064 | 95.0% | 4.0% | 0.0% | 0.870 | 242 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Yak | beast | physical_pressure | 25,736 | 1,004 | 94 | 840 | 728 | 95.0% | 4.0% | 0.0% | 0.850 | 206 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Golem | construct | temporary_shield | 24,414 | 637 | 407 | 1,008 | 1,008 | 95.0% | 4.0% | 0.0% | 0.730 | 215 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Stormhunter | humanoid | physical_pressure | 23,397 | 907 | 119 | 694 | 806 | 95.0% | 2.2% | 0.0% | 0.950 | 224 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 25,390 | 651 | 661 | 806 | 918 | 95.0% | 4.0% | 0.0% | 0.850 | 233 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 23,071 | 815 | 97 | 728 | 728 | 95.0% | 29.5% | 0.0% | 1.080 | 242 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Condor | beast | high_physical_defense | 24,567 | 835 | 79 | 1,501 | 672 | 95.0% | 4.0% | 0.0% | 0.750 | 206 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Ibex | beast | high_magic_resistance | 23,437 | 167 | 925 | 672 | 1,501 | 95.0% | 4.0% | 0.0% | 0.830 | 215 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Tempest Titan | construct | high_physical_defense, physical_pressure | 128,682 | 885 | 436 | 1,546 | 1,008 | 95.0% | 4.0% | 9.5% | 0.750 | 1,030 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Froststorm Oracle | humanoid | high_magic_resistance, magic_pressure | 123,534 | 363 | 1,091 | 896 | 1,546 | 95.0% | 4.0% | 9.5% | 0.810 | 1,075 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Skyfang Alpha | beast | high_evasion, physical_pressure | 118,891 | 948 | 425 | 874 | 874 | 95.0% | 32.5% | 9.5% | 1.110 | 1,120 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Thunderclad Champion | humanoid | mixed_defense, physical_pressure | 167,286 | 1,027 | 629 | 1,120 | 1,120 | 95.0% | 4.0% | 9.5% | 0.790 | 1,165 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Storm Crown | dragonkin | mixed_pressure, phase_enrage | 397,744 | 974 | 1,016 | 1,120 | 1,232 | 95.0% | 1.8% | 14.0% | 0.790 | 3,709 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The White Death | elemental | very_high_physical_defense, physical_pressure | 394,285 | 1,071 | 545 | 1,590 | 1,064 | 95.0% | 4.0% | 14.0% | 0.750 | 3,870 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 7. Obsidian Foundry

**Theme:** volcanic war forge  |  **Mitigation K:** 2,100  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Hound | construct | high_physical_defense | 40,080 | 1,208 | 115 | 1,970 | 882 | 95.6% | 4.5% | 0.0% | 0.756 | 289 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Drone | construct | high_evasion | 33,458 | 1,238 | 147 | 956 | 956 | 95.6% | 34.5% | 0.0% | 1.086 | 302 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wisp | elemental | high_magic_resistance | 39,831 | 248 | 1,373 | 882 | 1,970 | 95.6% | 4.5% | 0.0% | 0.836 | 315 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Skitterer | beast | moderate_evasion | 38,835 | 1,287 | 258 | 1,102 | 1,102 | 95.6% | 18.8% | 0.0% | 1.016 | 327 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Serpent | beast | magic_pressure | 39,432 | 162 | 1,618 | 809 | 1,396 | 95.6% | 4.5% | 0.0% | 0.876 | 340 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | construct | physical_pressure | 41,988 | 1,489 | 140 | 1,102 | 956 | 95.6% | 4.5% | 0.0% | 0.856 | 289 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | construct | temporary_shield | 39,831 | 946 | 603 | 1,323 | 1,323 | 95.6% | 4.5% | 0.0% | 0.736 | 302 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Rifleman | humanoid | physical_pressure | 38,171 | 1,346 | 177 | 911 | 1,058 | 95.6% | 2.5% | 0.0% | 0.956 | 315 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 41,424 | 965 | 981 | 1,058 | 1,205 | 95.6% | 4.5% | 0.0% | 0.856 | 327 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Spark | elemental | high_evasion | 37,640 | 1,208 | 144 | 956 | 956 | 95.6% | 33.0% | 0.0% | 1.086 | 340 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Beetle | insect | high_physical_defense | 40,080 | 1,238 | 118 | 1,970 | 882 | 95.6% | 4.5% | 0.0% | 0.756 | 289 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Shade | undead | high_magic_resistance | 38,237 | 248 | 1,373 | 882 | 1,970 | 95.6% | 4.5% | 0.0% | 0.836 | 302 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Obsidian Juggernaut | construct | high_physical_defense, physical_pressure | 209,940 | 1,313 | 646 | 2,029 | 1,323 | 95.6% | 4.5% | 9.8% | 0.756 | 1,447 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Crucible Seer | elemental | high_magic_resistance, magic_pressure | 201,543 | 538 | 1,618 | 1,176 | 2,029 | 95.6% | 4.5% | 9.8% | 0.816 | 1,510 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Sootstep Executioner | humanoid | high_evasion, physical_pressure | 193,967 | 1,407 | 630 | 1,147 | 1,147 | 95.6% | 36.0% | 9.8% | 1.116 | 1,573 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Forgeheart Marshal | construct | mixed_defense, physical_pressure | 272,922 | 1,523 | 933 | 1,470 | 1,470 | 95.6% | 4.5% | 9.8% | 0.796 | 1,636 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The World Anvil | construct | mixed_pressure, phase_enrage | 648,906 | 1,445 | 1,508 | 1,470 | 1,617 | 95.6% | 2.0% | 14.4% | 0.796 | 5,210 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Cinder Emperor | elemental | very_high_magic_resistance, magic_pressure | 643,264 | 740 | 1,765 | 1,250 | 2,087 | 95.6% | 4.5% | 14.4% | 0.776 | 5,436 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 8. Moonveil Necropolis

**Theme:** moonlit tomb city  |  **Mitigation K:** 2,700  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Revenant | undead | high_physical_defense | 63,006 | 1,739 | 165 | 2,533 | 1,134 | 96.2% | 5.0% | 0.0% | 0.762 | 396 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Moonbat | beast | high_evasion | 52,596 | 1,783 | 212 | 1,228 | 1,228 | 96.2% | 38.0% | 0.0% | 1.092 | 413 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Specter | undead | high_magic_resistance | 62,615 | 357 | 1,976 | 1,134 | 2,533 | 96.2% | 5.0% | 0.0% | 0.842 | 431 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Skulker | undead | moderate_evasion | 61,049 | 1,853 | 372 | 1,417 | 1,417 | 96.2% | 20.6% | 0.0% | 1.022 | 448 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Soulflame | elemental | magic_pressure | 61,989 | 233 | 2,329 | 1,040 | 1,795 | 96.2% | 5.0% | 0.0% | 0.882 | 465 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Tombbreaker | undead | physical_pressure | 66,006 | 2,144 | 202 | 1,417 | 1,228 | 96.2% | 5.0% | 0.0% | 0.862 | 396 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Mimic | construct | temporary_shield | 62,615 | 1,361 | 868 | 1,701 | 1,701 | 96.2% | 5.0% | 0.0% | 0.742 | 413 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Archer | undead | physical_pressure | 60,006 | 1,938 | 254 | 1,172 | 1,361 | 96.2% | 2.8% | 0.0% | 0.962 | 431 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Shade | undead | mixed_damage | 65,119 | 1,390 | 1,412 | 1,361 | 1,550 | 96.2% | 5.0% | 0.0% | 0.862 | 448 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Wisp | elemental | high_evasion | 59,171 | 1,739 | 207 | 1,228 | 1,228 | 96.2% | 36.5% | 0.0% | 1.092 | 465 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 63,006 | 1,783 | 169 | 2,533 | 1,134 | 96.2% | 5.0% | 0.0% | 0.762 | 396 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Priest | undead | high_magic_resistance | 60,110 | 357 | 1,976 | 1,134 | 2,533 | 96.2% | 5.0% | 0.0% | 0.842 | 413 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Mausoleum Guardian | construct | high_physical_defense, physical_pressure | 330,032 | 1,891 | 930 | 2,608 | 1,701 | 96.2% | 5.0% | 10.1% | 0.762 | 1,981 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Moonveil Necromancer | undead | high_magic_resistance, magic_pressure | 316,831 | 775 | 2,329 | 1,512 | 2,608 | 96.2% | 5.0% | 10.1% | 0.822 | 2,067 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Gravewind Assassin | undead | high_evasion, physical_pressure | 304,921 | 2,025 | 908 | 1,474 | 1,474 | 96.2% | 39.5% | 10.1% | 1.122 | 2,154 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Crypt Lord | undead | mixed_defense, physical_pressure | 429,041 | 2,193 | 1,344 | 1,890 | 1,890 | 96.2% | 5.0% | 10.1% | 0.802 | 2,240 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Pale Regent | undead | mixed_pressure, phase_enrage | 1,020,098 | 2,080 | 2,170 | 1,890 | 2,079 | 96.2% | 2.2% | 14.8% | 0.802 | 7,133 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Moon Eater | aberration | very_high_magic_resistance, magic_pressure | 1,011,228 | 1,066 | 2,541 | 1,606 | 2,684 | 96.2% | 5.0% | 14.8% | 0.782 | 7,443 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 9. Verdant Expanse

**Theme:** overgrown primal jungle  |  **Mitigation K:** 3,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Gorilla | beast | high_physical_defense | 100,519 | 2,534 | 241 | 3,283 | 1,470 | 96.8% | 5.4% | 0.0% | 0.768 | 548 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Mantis | insect | high_evasion | 83,912 | 2,597 | 308 | 1,592 | 1,592 | 96.8% | 41.5% | 0.0% | 1.098 | 572 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Oracle | plant | high_magic_resistance | 99,895 | 521 | 2,879 | 1,470 | 3,283 | 96.8% | 5.4% | 0.0% | 0.848 | 596 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Thorncat | beast | moderate_evasion | 97,398 | 2,699 | 542 | 1,838 | 1,838 | 96.8% | 22.4% | 0.0% | 1.028 | 620 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Sunspore | plant | magic_pressure | 98,896 | 339 | 3,393 | 1,348 | 2,328 | 96.8% | 5.4% | 0.0% | 0.888 | 643 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | beast | physical_pressure | 105,306 | 3,124 | 294 | 1,838 | 1,592 | 96.8% | 5.4% | 0.0% | 0.868 | 548 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | plant | temporary_shield | 99,895 | 1,983 | 1,265 | 2,205 | 2,205 | 96.8% | 5.4% | 0.0% | 0.748 | 572 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Stalker | humanoid | physical_pressure | 95,733 | 2,823 | 370 | 1,519 | 1,764 | 96.8% | 3.0% | 0.0% | 0.968 | 596 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 103,891 | 2,025 | 2,057 | 1,764 | 2,009 | 96.8% | 5.4% | 0.0% | 0.868 | 620 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 94,401 | 2,534 | 301 | 1,592 | 1,592 | 96.8% | 40.0% | 0.0% | 1.098 | 643 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Beetle | insect | high_physical_defense | 100,519 | 2,597 | 247 | 3,283 | 1,470 | 96.8% | 5.4% | 0.0% | 0.768 | 548 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Slime | ooze | high_magic_resistance | 95,899 | 521 | 2,879 | 1,470 | 3,283 | 96.8% | 5.4% | 0.0% | 0.848 | 572 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Elder Ironbark | plant | high_physical_defense, physical_pressure | 526,530 | 2,754 | 1,355 | 3,381 | 2,205 | 96.8% | 5.4% | 10.4% | 0.768 | 2,741 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Venom Bloom Seer | plant | high_magic_resistance, magic_pressure | 505,469 | 1,129 | 3,393 | 1,960 | 3,381 | 96.8% | 5.4% | 10.4% | 0.828 | 2,860 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Razorvine Panther | beast | high_evasion, physical_pressure | 486,468 | 2,950 | 1,322 | 1,911 | 1,911 | 96.8% | 43.0% | 10.4% | 1.128 | 2,979 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Primal Warchief | humanoid | mixed_defense, physical_pressure | 684,490 | 3,195 | 1,958 | 2,450 | 2,450 | 96.8% | 5.4% | 10.4% | 0.808 | 3,098 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Root King | plant | mixed_pressure, phase_enrage | 1,627,458 | 3,030 | 3,162 | 2,450 | 2,695 | 96.8% | 2.4% | 15.2% | 0.808 | 9,866 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Verdant Maw | beast | very_high_physical_defense, physical_pressure | 1,613,306 | 3,332 | 1,697 | 3,479 | 2,328 | 96.8% | 5.4% | 15.2% | 0.768 | 10,295 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); short_barrier (magic, 0.00×, 14s); phase_enrage (physical, 0.00×, 0s) |

## 10. Crystal Rift

**Theme:** resonant crystal caverns  |  **Mitigation K:** 4,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Golem | construct | high_physical_defense | 158,019 | 3,648 | 347 | 4,221 | 1,890 | 97.4% | 5.9% | 0.0% | 0.774 | 750 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Shardwing | beast | high_evasion | 131,912 | 3,739 | 444 | 2,048 | 2,048 | 97.4% | 45.0% | 0.0% | 1.104 | 783 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wisp | elemental | high_magic_resistance | 157,038 | 749 | 4,145 | 1,890 | 4,221 | 97.4% | 5.9% | 0.0% | 0.854 | 816 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Stalker | beast | moderate_evasion | 153,112 | 3,886 | 780 | 2,362 | 2,362 | 97.4% | 24.2% | 0.0% | 1.034 | 848 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Crystal | construct | magic_pressure | 155,467 | 488 | 4,885 | 1,733 | 2,992 | 97.4% | 5.9% | 0.0% | 0.894 | 881 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | construct | physical_pressure | 165,544 | 4,497 | 423 | 2,362 | 2,048 | 97.4% | 5.9% | 0.0% | 0.874 | 750 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | construct | temporary_shield | 157,038 | 2,855 | 1,821 | 2,835 | 2,835 | 97.4% | 5.9% | 0.0% | 0.754 | 783 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Marksman | humanoid | physical_pressure | 150,495 | 4,065 | 533 | 1,953 | 2,268 | 97.4% | 3.2% | 0.0% | 0.974 | 816 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Husk | undead | mixed_damage | 163,319 | 2,915 | 2,961 | 2,268 | 2,583 | 97.4% | 5.9% | 0.0% | 0.874 | 848 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 148,401 | 3,648 | 434 | 2,048 | 2,048 | 97.4% | 43.5% | 0.0% | 1.104 | 881 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 158,019 | 3,739 | 355 | 4,221 | 1,890 | 97.4% | 5.9% | 0.0% | 0.774 | 750 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Ooze | ooze | high_magic_resistance | 150,756 | 749 | 4,145 | 1,890 | 4,221 | 97.4% | 5.9% | 0.0% | 0.854 | 783 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Prismatic Bulwark | construct | high_physical_defense, physical_pressure | 827,720 | 3,965 | 1,951 | 4,347 | 2,835 | 97.4% | 5.9% | 10.7% | 0.774 | 3,752 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Choir of Shards | elemental | high_magic_resistance, magic_pressure | 794,611 | 1,626 | 4,885 | 2,520 | 4,347 | 97.4% | 5.9% | 10.7% | 0.834 | 3,915 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Riftclaw Prowler | beast | high_evasion, physical_pressure | 764,741 | 4,247 | 1,903 | 2,457 | 2,457 | 97.4% | 46.5% | 10.7% | 1.134 | 4,078 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Crystal Warden | construct | mixed_defense, physical_pressure | 1,076,036 | 4,600 | 2,818 | 3,150 | 3,150 | 97.4% | 5.9% | 10.7% | 0.814 | 4,241 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Crystal King | construct | mixed_pressure, phase_enrage | 2,558,408 | 4,362 | 4,552 | 3,150 | 3,465 | 97.4% | 2.6% | 15.6% | 0.814 | 13,507 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Rift Sovereign | aberration | very_high_magic_resistance, magic_pressure | 2,536,161 | 2,236 | 5,330 | 2,678 | 4,473 | 97.4% | 5.9% | 15.6% | 0.794 | 14,095 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 11. Voidborne Citadel

**Theme:** void-corrupted fortress  |  **Mitigation K:** 5,800  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Sentinel | construct | high_physical_defense | 249,516 | 5,271 | 501 | 5,440 | 2,436 | 98.0% | 6.3% | 0.0% | 0.780 | 1,031 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Imp | demon | high_evasion | 208,291 | 5,403 | 642 | 2,639 | 2,639 | 98.0% | 48.5% | 0.0% | 1.110 | 1,075 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Adept | humanoid | high_magic_resistance | 247,966 | 1,083 | 5,989 | 2,436 | 5,440 | 98.0% | 6.3% | 0.0% | 0.860 | 1,120 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Hound | beast | moderate_evasion | 241,767 | 5,615 | 1,128 | 3,045 | 3,045 | 98.0% | 26.0% | 0.0% | 1.040 | 1,165 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Spark | elemental | magic_pressure | 245,486 | 705 | 7,059 | 2,233 | 3,857 | 98.0% | 6.3% | 0.0% | 0.900 | 1,210 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | aberration | physical_pressure | 261,397 | 6,497 | 611 | 3,045 | 2,639 | 98.0% | 6.3% | 0.0% | 0.880 | 1,031 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Guardian | construct | temporary_shield | 247,966 | 4,125 | 2,631 | 3,654 | 3,654 | 98.0% | 6.3% | 0.0% | 0.760 | 1,075 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Cultist | humanoid | physical_pressure | 237,634 | 5,873 | 770 | 2,517 | 2,923 | 98.0% | 3.5% | 0.0% | 0.980 | 1,120 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Legionnaire | undead | mixed_damage | 257,885 | 4,211 | 4,278 | 2,923 | 3,329 | 98.0% | 6.3% | 0.0% | 0.880 | 1,165 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Wisp | elemental | high_evasion | 234,328 | 5,271 | 626 | 2,639 | 2,639 | 98.0% | 47.0% | 0.0% | 1.110 | 1,210 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 249,516 | 5,403 | 513 | 5,440 | 2,436 | 98.0% | 6.3% | 0.0% | 0.780 | 1,031 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Slime | ooze | high_magic_resistance | 238,047 | 1,083 | 5,989 | 2,436 | 5,440 | 98.0% | 6.3% | 0.0% | 0.860 | 1,075 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Citadel Bulwark | construct | high_physical_defense, physical_pressure | 1,306,987 | 5,729 | 2,819 | 5,603 | 3,654 | 98.0% | 6.3% | 11.0% | 0.780 | 5,153 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Void Cantor | humanoid | high_magic_resistance, magic_pressure | 1,254,708 | 2,349 | 7,059 | 3,248 | 5,603 | 98.0% | 6.3% | 11.0% | 0.840 | 5,377 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Night Riftstalker | beast | high_evasion, physical_pressure | 1,207,543 | 6,136 | 2,750 | 3,167 | 3,167 | 98.0% | 50.0% | 11.0% | 1.140 | 5,601 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Dread Marshal | undead | mixed_defense, physical_pressure | 1,699,084 | 6,646 | 4,072 | 4,060 | 4,060 | 98.0% | 6.3% | 11.0% | 0.820 | 5,825 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Null Commander | undead | mixed_pressure, phase_enrage | 4,039,779 | 6,302 | 6,577 | 4,060 | 4,466 | 98.0% | 2.8% | 16.0% | 0.820 | 18,550 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Void Herald | aberration | very_high_magic_resistance, magic_pressure | 4,004,651 | 3,230 | 7,700 | 3,451 | 5,765 | 98.0% | 6.3% | 16.0% | 0.800 | 19,356 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |

## 12. Astral Wastes

**Theme:** astral endgame desert  |  **Mitigation K:** 7,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Carapace | construct | high_physical_defense | 396,313 | 7,652 | 727 | 7,035 | 3,150 | 98.6% | 6.8% | 0.0% | 0.786 | 1,421 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Wisp | elemental | high_evasion | 330,835 | 7,843 | 932 | 3,412 | 3,412 | 98.6% | 52.0% | 0.0% | 1.116 | 1,483 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Acolyte | humanoid | high_magic_resistance | 393,851 | 1,572 | 8,694 | 3,150 | 7,035 | 98.6% | 6.8% | 0.0% | 0.866 | 1,545 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Riftstalker | beast | moderate_evasion | 384,005 | 8,151 | 1,637 | 3,938 | 3,938 | 98.6% | 27.8% | 0.0% | 1.046 | 1,606 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drake | dragonkin | magic_pressure | 389,913 | 1,023 | 10,247 | 2,888 | 4,988 | 98.6% | 6.8% | 0.0% | 0.906 | 1,668 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Brute | aberration | physical_pressure | 415,185 | 9,432 | 887 | 3,938 | 3,412 | 98.6% | 6.8% | 0.0% | 0.886 | 1,421 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Sentinel | construct | temporary_shield | 393,851 | 5,988 | 3,819 | 4,725 | 4,725 | 98.6% | 6.8% | 0.0% | 0.766 | 1,483 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Ranger | humanoid | physical_pressure | 377,441 | 8,525 | 1,118 | 3,255 | 3,780 | 98.6% | 3.8% | 0.0% | 0.986 | 1,545 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Constellation | undead | mixed_damage | 409,605 | 6,113 | 6,210 | 3,780 | 4,305 | 98.6% | 6.8% | 0.0% | 0.886 | 1,606 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sprite | elemental | high_evasion | 372,189 | 7,652 | 909 | 3,412 | 3,412 | 98.6% | 50.5% | 0.0% | 1.116 | 1,668 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Scarab | insect | high_physical_defense | 396,313 | 7,843 | 745 | 7,035 | 3,150 | 98.6% | 6.8% | 0.0% | 0.786 | 1,421 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Ooze | ooze | high_magic_resistance | 378,097 | 1,572 | 8,694 | 3,150 | 7,035 | 98.6% | 6.8% | 0.0% | 0.866 | 1,483 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Eclipse Arbiter | construct | high_physical_defense, physical_pressure | 2,075,923 | 8,317 | 4,092 | 7,245 | 4,725 | 98.6% | 6.8% | 11.3% | 0.786 | 7,105 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Astral Seer | humanoid | high_magic_resistance, magic_pressure | 1,992,886 | 3,410 | 10,247 | 4,200 | 7,245 | 98.6% | 6.8% | 11.3% | 0.846 | 7,414 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Phaseclaw Alpha | beast | high_evasion, physical_pressure | 1,917,973 | 8,908 | 3,992 | 4,095 | 4,095 | 98.6% | 53.5% | 11.3% | 1.146 | 7,723 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Starforged Executioner | construct | mixed_defense, physical_pressure | 2,698,700 | 9,648 | 5,911 | 5,250 | 5,250 | 98.6% | 6.8% | 11.3% | 0.826 | 8,032 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Astral Devourer | aberration | mixed_pressure, phase_enrage | 6,416,490 | 9,149 | 9,548 | 5,250 | 5,775 | 98.6% | 3.0% | 16.4% | 0.826 | 25,579 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); boss_slam (physical, 1.50×, 10s); boss_nova (magic, 1.60×, 14s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Last Star | elemental | very_high_magic_resistance, magic_pressure | 6,360,694 | 4,689 | 11,178 | 4,462 | 7,455 | 98.6% | 6.8% | 16.4% | 0.806 | 26,691 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); boss_nova (magic, 1.60×, 14s); phase_ward (magic, 0.00×, 0s); phase_enrage (physical, 0.00×, 0s) |
