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
| Boss | Mossback the Pantry Thief | beast | mixed_pressure, phase_enrage | 6,909 | 133.3 | 154.7 | 175 | 170.2 | 92.0% | 0.8% | 12.0% | 0.760 | 218.4 | Solo or party 2–6 | basic_strike (physical, 0.64×, 0s); boss_slam (physical, 2.17×, 7.88s); boss_nova (magic, 2.63×, 10.11s); phase_enrage (physical, 0.00×, 0s) |
| Boss | Bramblehorn | plant | very_high_physical_defense, physical_pressure | 4,130 | 259.2 | 236.3 | 208.8 | 242.2 | 92.0% | 1.8% | 12.0% | 0.720 | 228 | Solo or party 2–6 | basic_strike (physical, 0.32×, 0s); short_barrier (magic, 0.00×, 14s); boss_slam (physical, 3.94×, 15.56s); boss_nova (magic, 2.81×, 18.41s); phase_enrage (physical, 0.00×, 0s) |

## 2. Ironroot Quarry

**Theme:** industrial quarry  |  **Mitigation K:** 400  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Quarry Mole | beast | high_physical_defense | 2,026 | 109 | 10 | 375 | 168 | 92.6% | 2.2% | 0.0% | 0.726 | 21.6 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Clockwork Harrier | construct | high_evasion | 1,691 | 112 | 13 | 182 | 182 | 92.6% | 17.0% | 0.0% | 1.056 | 22.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drill Automaton | construct | high_magic_resistance | 2,013 | 22 | 124 | 168 | 375 | 92.6% | 2.2% | 0.0% | 0.806 | 24 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Ore Gnawer | beast | physical_pressure | 2,399 | 128 | 13 | 210 | 182 | 92.6% | 2.2% | 0.0% | 0.826 | 24.6 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Slag Lizard | beast | moderate_evasion | 2,039 | 119 | 24 | 210 | 210 | 92.6% | 8.8% | 0.0% | 0.986 | 25.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Brass Wasp | construct | physical_pressure | 1,775 | 125 | 15 | 174 | 202 | 92.6% | 1.2% | 0.0% | 0.926 | 21.6 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Rubble Golem | construct | temporary_shield | 2,013 | 85 | 54 | 252 | 252 | 92.6% | 2.2% | 0.0% | 0.706 | 22.8 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Fuse Spark | elemental | magic_pressure | 1,846 | 15 | 146 | 154 | 266 | 92.6% | 2.2% | 0.0% | 0.846 | 24 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Tunnel Rat | beast | high_physical_defense | 2,290 | 115 | 10 | 375 | 168 | 92.6% | 2.2% | 0.0% | 0.726 | 24.6 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Wandering Mine | construct | mixed_damage | 2,174 | 83 | 91 | 202 | 230 | 92.6% | 2.2% | 0.0% | 0.826 | 25.8 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Shaft Bat | beast | high_evasion | 1,621 | 112 | 13 | 182 | 182 | 92.6% | 17.0% | 0.0% | 1.056 | 21.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Cart Gremlin | humanoid | physical_pressure | 2,215 | 135 | 13 | 210 | 182 | 92.6% | 2.2% | 0.0% | 0.826 | 22.8 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Forge Warden | construct | high_physical_defense, physical_pressure | 10,612 | 119 | 58 | 386 | 252 | 92.6% | 2.2% | 8.3% | 0.726 | 109.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Quarry Siren | elemental | high_magic_resistance, magic_pressure | 10,188 | 49 | 146 | 224 | 386 | 92.6% | 2.2% | 8.3% | 0.786 | 114 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Razorwing Foreman | construct | high_evasion, physical_pressure | 9,805 | 127 | 57 | 218 | 218 | 92.6% | 18.5% | 8.3% | 1.086 | 118.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Molten Surveyor | construct | mixed_defense, physical_pressure | 13,796 | 138 | 84 | 280 | 280 | 92.6% | 2.2% | 8.3% | 0.766 | 123.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Quarry King | construct | mixed_pressure, phase_enrage | 6,346 | 171.0 | 168.3 | 218.9 | 222.6 | 90.2% | 1.0% | 12.4% | 0.770 | 393.6 | Solo or party 2–6 | basic_strike (physical, 0.69×, 0s); boss_slam (physical, 2.15×, 8.48s); boss_nova (magic, 3.64×, 7.64s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Deep Maw | beast | very_high_physical_defense, physical_pressure | 4,567 | 354.9 | 298.9 | 398 | 351.0 | 92.0% | 2.2% | 12.4% | 0.730 | 410.4 | Solo or party 2–6 | basic_strike (physical, 0.53×, 0s); short_barrier (magic, 0.00×, 14s); boss_slam (physical, 2.83×, 14.6s); boss_nova (magic, 1.88×, 13.22s); phase_enrage (physical, 0.00×, 0s) |

## 3. Tideglass Coast

**Theme:** coral wreck coast  |  **Mitigation K:** 650  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Glassback Crab | beast | high_physical_defense | 4,324 | 221 | 21 | 610 | 273 | 93.2% | 2.7% | 0.0% | 0.732 | 35.8 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Brine Gull | beast | high_evasion | 3,621 | 226 | 27 | 296 | 296 | 93.2% | 20.5% | 0.0% | 1.062 | 37.5 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Tide Nymph | elemental | high_magic_resistance | 5,421 | 45 | 251 | 273 | 610 | 93.2% | 2.7% | 0.0% | 0.812 | 49.2 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Kelp Stalker | plant | moderate_evasion | 4,499 | 235 | 47 | 341 | 341 | 93.2% | 11.6% | 0.0% | 0.992 | 43.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Lantern Eel | beast | magic_pressure | 5,511 | 29 | 295 | 250 | 432 | 93.2% | 2.7% | 0.0% | 0.852 | 54 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Barnacle Brute | beast | physical_pressure | 5,492 | 272 | 26 | 341 | 296 | 93.2% | 2.7% | 0.0% | 0.832 | 43.4 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Glasswork Drone | construct | temporary_shield | 4,091 | 173 | 110 | 409 | 409 | 93.2% | 2.7% | 0.0% | 0.712 | 35.6 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Tidepool Lurker | beast | physical_pressure | 5,220 | 246 | 32 | 282 | 328 | 93.2% | 1.5% | 0.0% | 0.932 | 49.4 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Foam Wisp | elemental | high_evasion | 3,843 | 232 | 26 | 296 | 296 | 93.2% | 22.0% | 0.0% | 1.062 | 39.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drowned Raider | undead | mixed_damage | 5,534 | 168 | 184 | 328 | 373 | 93.2% | 2.7% | 0.0% | 0.832 | 49.7 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Glass Ray | beast | high_magic_resistance | 4,987 | 44 | 263 | 273 | 610 | 93.2% | 2.7% | 0.0% | 0.812 | 45.2 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Shell Mimic | construct | high_physical_defense | 4,512 | 232 | 20 | 610 | 273 | 93.2% | 2.7% | 0.0% | 0.732 | 37.4 | Solo | basic_strike (physical, 1.00×, 0s) |
| Elite | Coral Bastion | construct | high_physical_defense, physical_pressure | 21,374 | 240 | 118 | 628 | 409 | 93.2% | 2.7% | 8.6% | 0.732 | 168.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Stormwake Siren | elemental | high_magic_resistance, magic_pressure | 23,761 | 98 | 295 | 364 | 628 | 93.2% | 2.7% | 8.6% | 0.792 | 203.8 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Riptide Stalker | beast | high_evasion, physical_pressure | 18,455 | 257 | 115 | 355 | 355 | 93.2% | 22.0% | 8.6% | 1.092 | 171.1 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Saltforged Captain | undead | mixed_defense, physical_pressure | 14,162 | 278 | 170 | 455 | 455 | 93.2% | 2.7% | 8.6% | 0.772 | 97.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Salt Leviathan | beast | mixed_pressure, phase_enrage | 6,018 | 352.2 | 286.5 | 532.7 | 508.3 | 90.9% | 1.2% | 12.8% | 1.040 | 721.8 | Solo or party 2–6 | basic_strike (physical, 0.50×, 0s); boss_slam (physical, 2.39×, 21.27s); boss_nova (magic, 1.78×, 14.37s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Glass Reaper | elemental | very_high_magic_resistance, magic_pressure | 7,248 | 451.8 | 306.7 | 762.0 | 433.6 | 92.7% | 2.7% | 12.8% | 0.690 | 753 | Solo or party 2–6 | basic_bolt (magic, 0.53×, 0s); phase_ward (magic, 0.00×, 0s); boss_slam (physical, 2.83×, 12.82s); boss_nova (magic, 1.88×, 11.6s); phase_enrage (physical, 0.00×, 0s) |

## 4. Thornwatch Marsh

**Theme:** toxic fen  |  **Mitigation K:** 900  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Bogshell Tortoise | beast | high_physical_defense | 5,748 | 354 | 34 | 844 | 378 | 93.8% | 3.1% | 0.0% | 0.738 | 39.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Mire Gnat | insect | high_evasion | 4,741 | 362 | 43 | 410 | 410 | 93.8% | 24.0% | 0.0% | 1.068 | 41 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Fen Hexer | humanoid | high_magic_resistance | 7,136 | 73 | 402 | 378 | 844 | 93.8% | 3.1% | 0.0% | 0.818 | 53.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Bile Toad | beast | magic_pressure | 6,979 | 46 | 462 | 346 | 598 | 93.8% | 3.1% | 0.0% | 0.858 | 57.3 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Reed Stalker | plant | moderate_evasion | 6,255 | 386 | 77 | 472 | 472 | 93.8% | 12.4% | 0.0% | 0.998 | 50.5 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Marsh Crocodile | beast | physical_pressure | 7,359 | 436 | 41 | 472 | 410 | 93.8% | 3.1% | 0.0% | 0.838 | 48.3 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Bog Husk | undead | temporary_shield | 5,446 | 277 | 177 | 567 | 567 | 93.8% | 3.1% | 0.0% | 0.718 | 39.6 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Giant Siltworm | beast | mixed_damage | 6,769 | 276 | 301 | 454 | 517 | 93.8% | 3.1% | 0.0% | 0.838 | 51.1 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Fen Kite | beast | physical_pressure | 7,115 | 404 | 49 | 391 | 454 | 93.8% | 1.8% | 0.0% | 0.938 | 55.8 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Fenlight Wisp | elemental | high_evasion | 5,438 | 354 | 42 | 410 | 410 | 93.8% | 22.5% | 0.0% | 1.068 | 47 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Mire Ghoul | undead | high_physical_defense | 5,748 | 362 | 34 | 844 | 378 | 93.8% | 3.1% | 0.0% | 0.738 | 39.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Peat Slime | ooze | high_magic_resistance | 6,850 | 73 | 402 | 378 | 844 | 93.8% | 3.1% | 0.0% | 0.818 | 51.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Rotfen Behemoth | beast | high_physical_defense, physical_pressure | 28,287 | 384 | 189 | 869 | 567 | 93.8% | 3.1% | 8.9% | 0.738 | 186.5 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Plagueglass Witch | humanoid | high_magic_resistance, magic_pressure | 31,085 | 158 | 474 | 504 | 869 | 93.8% | 3.1% | 8.9% | 0.798 | 222.9 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Needlewing Broodmother | insect | high_evasion, physical_pressure | 24,068 | 412 | 185 | 491 | 491 | 93.8% | 25.5% | 8.9% | 1.098 | 186.5 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Mirewatch Reaper | undead | mixed_defense, physical_pressure | 18,615 | 446 | 273 | 630 | 630 | 93.8% | 3.1% | 8.9% | 0.778 | 106.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Bog Hydra | beast | mixed_pressure, phase_enrage | 13,123 | 198.5 | 178.4 | 996.1 | 809.0 | 93.7% | 1.4% | 13.2% | 1.050 | 1,084.2 | Solo or party 2–6 | basic_strike (physical, 0.32×, 0s); boss_slam (physical, 3.94×, 14.29s); boss_nova (magic, 2.81×, 16.91s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Thorn King | plant | very_high_physical_defense, physical_pressure | 11,736 | 301.9 | 179.5 | 444.4 | 691.0 | 96.3% | 3.1% | 13.2% | 0.390 | 1,131 | Solo or party 2–6 | basic_strike (physical, 0.49×, 0s); short_barrier (magic, 0.00×, 13.32s); boss_slam (physical, 3.22×, 6.48s); boss_nova (magic, 3.91×, 14.28s); phase_enrage (physical, 0.00×, 0s) |

## 5. Sunken Archive

**Theme:** flooded arcane library  |  **Mitigation K:** 1,250  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Stacks Sentinel | construct | high_physical_defense | 7,384 | 569 | 54 | 1,172 | 525 | 94.4% | 3.6% | 0.0% | 0.744 | 42.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Paper Familiar | construct | high_evasion | 6,154 | 584 | 69 | 569 | 569 | 94.4% | 27.5% | 0.0% | 1.074 | 44.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drowned Curator | undead | high_magic_resistance | 9,422 | 117 | 647 | 525 | 1,172 | 94.4% | 3.6% | 0.0% | 0.824 | 59.2 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Vellum Gnawer | beast | moderate_evasion | 7,920 | 607 | 122 | 656 | 656 | 94.4% | 15.2% | 0.0% | 1.004 | 53.2 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Ink Eel | elemental | magic_pressure | 9,569 | 76 | 763 | 481 | 831 | 94.4% | 3.6% | 0.0% | 0.864 | 65.9 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Shelf Golem | construct | physical_pressure | 9,513 | 702 | 66 | 656 | 569 | 94.4% | 3.6% | 0.0% | 0.844 | 52.2 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Tome Mimic | construct | temporary_shield | 7,059 | 446 | 284 | 788 | 788 | 94.4% | 3.6% | 0.0% | 0.724 | 42.7 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Sunken Archer | undead | physical_pressure | 8,935 | 634 | 83 | 542 | 630 | 94.4% | 2.0% | 0.0% | 0.944 | 58.6 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Hollow Scholar | undead | mixed_damage | 9,264 | 455 | 462 | 630 | 718 | 94.4% | 3.6% | 0.0% | 0.844 | 58.4 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Candle Wisp | elemental | high_evasion | 7,058 | 569 | 68 | 569 | 569 | 94.4% | 26.0% | 0.0% | 1.074 | 51 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Gilt Scarab | insect | high_physical_defense | 7,384 | 584 | 55 | 1,172 | 525 | 94.4% | 3.6% | 0.0% | 0.744 | 42.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Living Folio | construct | high_magic_resistance | 9,045 | 117 | 647 | 525 | 1,172 | 94.4% | 3.6% | 0.0% | 0.824 | 57.1 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Grand Indexer | construct | high_physical_defense, physical_pressure | 35,923 | 619 | 305 | 1,208 | 788 | 94.4% | 3.6% | 9.2% | 0.744 | 197.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Abyssal Lecturer | undead | high_magic_resistance, magic_pressure | 41,297 | 254 | 763 | 700 | 1,208 | 94.4% | 3.6% | 9.2% | 0.804 | 247.1 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Margin Stalker | construct | high_evasion, physical_pressure | 31,181 | 663 | 297 | 682 | 682 | 94.4% | 29.0% | 9.2% | 1.104 | 201.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Flooded Archivist | undead | mixed_defense, physical_pressure | 23,770 | 718 | 440 | 875 | 875 | 94.4% | 3.6% | 9.2% | 0.784 | 113.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Black Tome | construct | mixed_pressure, phase_enrage | 24,665 | 265.6 | 128.3 | 678.2 | 534.9 | 94.6% | 1.6% | 13.6% | 0.500 | 1,634.4 | Solo or party 2–6 | basic_strike (physical, 0.32×, 0s); boss_slam (physical, 3.94×, 8.58s); boss_nova (magic, 2.81×, 10.15s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Drowned Librarian | undead | very_high_magic_resistance, magic_pressure | 14,653 | 270.1 | 633.1 | 632.1 | 579.4 | 91.2% | 3.6% | 13.6% | 0.640 | 1,705.2 | Solo or party 2–6 | basic_bolt (magic, 0.41×, 0s); phase_ward (magic, 0.00×, 0s); boss_slam (physical, 3.50×, 6.04s); boss_nova (magic, 2.25×, 10.07s); phase_enrage (physical, 0.00×, 0s) |

## 6. Stormpeak Range

**Theme:** storm-carved mountains  |  **Mitigation K:** 1,600  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Thunder Ram | beast | high_physical_defense | 8,986 | 815 | 77 | 1,501 | 672 | 95.0% | 4.0% | 0.0% | 0.750 | 45.2 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Storm Roc | beast | high_evasion | 7,763 | 835 | 99 | 728 | 728 | 95.0% | 31.0% | 0.0% | 1.080 | 48.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Static Wisp | elemental | high_magic_resistance | 11,546 | 167 | 925 | 672 | 1,501 | 95.0% | 4.0% | 0.0% | 0.830 | 63.6 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Snow Lynx | beast | moderate_evasion | 10,016 | 868 | 174 | 840 | 840 | 95.0% | 17.0% | 0.0% | 1.010 | 58.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Squall Drake | dragonkin | magic_pressure | 11,699 | 109 | 1,091 | 616 | 1,064 | 95.0% | 4.0% | 0.0% | 0.870 | 70.3 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Highland Yak | beast | physical_pressure | 11,801 | 1,004 | 94 | 840 | 728 | 95.0% | 4.0% | 0.0% | 0.850 | 56.7 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Granite Golem | construct | temporary_shield | 8,701 | 637 | 407 | 1,008 | 1,008 | 95.0% | 4.0% | 0.0% | 0.730 | 46 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Ridge Stormhunter | humanoid | physical_pressure | 10,961 | 907 | 119 | 694 | 806 | 95.0% | 2.2% | 0.0% | 0.950 | 63 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Frozen Husk | undead | mixed_damage | 11,342 | 651 | 661 | 806 | 918 | 95.0% | 4.0% | 0.0% | 0.850 | 62.5 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Sleet Sprite | elemental | high_evasion | 8,897 | 815 | 97 | 728 | 728 | 95.0% | 29.5% | 0.0% | 1.080 | 56 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Crag Condor | beast | high_physical_defense | 8,986 | 835 | 79 | 1,501 | 672 | 95.0% | 4.0% | 0.0% | 0.750 | 45.2 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Cliff Ibex | beast | high_magic_resistance | 11,084 | 167 | 925 | 672 | 1,501 | 95.0% | 4.0% | 0.0% | 0.830 | 61 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Tempest Titan | construct | high_physical_defense, physical_pressure | 43,986 | 885 | 436 | 1,546 | 1,008 | 95.0% | 4.0% | 9.5% | 0.750 | 211.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Froststorm Oracle | humanoid | high_magic_resistance, magic_pressure | 50,060 | 363 | 1,091 | 896 | 1,546 | 95.0% | 4.0% | 9.5% | 0.810 | 261.4 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Skyfang Alpha | beast | high_evasion, physical_pressure | 39,228 | 948 | 425 | 874 | 874 | 95.0% | 32.5% | 9.5% | 1.110 | 221.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Thunderclad Champion | humanoid | mixed_defense, physical_pressure | 29,170 | 1,027 | 629 | 1,120 | 1,120 | 95.0% | 4.0% | 9.5% | 0.790 | 121.9 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Storm Crown | dragonkin | mixed_pressure, phase_enrage | 17,213 | 590.6 | 239.5 | 562.1 | 984.3 | 91.6% | 1.8% | 14.0% | 0.780 | 2,225.4 | Solo or party 2–6 | basic_strike (physical, 0.66×, 0s); boss_slam (physical, 2.35×, 10.32s); boss_nova (magic, 3.40×, 6.98s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The White Death | elemental | very_high_physical_defense, physical_pressure | 11,763 | 318.0 | 364.3 | 2,024.6 | 1,970.6 | 92.5% | 4.0% | 14.0% | 0.630 | 2,322 | Solo or party 2–6 | basic_strike (physical, 0.53×, 0s); short_barrier (magic, 0.00×, 8.29s); boss_slam (physical, 3.36×, 4.45s); boss_nova (magic, 4.23×, 9.3s); phase_enrage (physical, 0.00×, 0s) |

## 7. Obsidian Foundry

**Theme:** volcanic war forge  |  **Mitigation K:** 2,100  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Furnace Hound | construct | high_physical_defense | 12,547 | 1,208 | 115 | 1,970 | 882 | 95.6% | 4.5% | 0.0% | 0.756 | 54.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Bellows Drone | construct | high_evasion | 10,530 | 1,238 | 147 | 956 | 956 | 95.6% | 34.5% | 0.0% | 1.086 | 57 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Ember Wisp | elemental | high_magic_resistance | 16,012 | 248 | 1,373 | 882 | 1,970 | 95.6% | 4.5% | 0.0% | 0.836 | 76 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Slag Skitterer | beast | moderate_evasion | 13,935 | 1,287 | 258 | 1,102 | 1,102 | 95.6% | 18.8% | 0.0% | 1.016 | 70.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Magma Serpent | beast | magic_pressure | 16,226 | 162 | 1,618 | 809 | 1,396 | 95.6% | 4.5% | 0.0% | 0.876 | 83.9 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Anvil Brute | construct | physical_pressure | 15,760 | 1,489 | 140 | 1,102 | 956 | 95.6% | 4.5% | 0.0% | 0.856 | 65.1 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Foundry Guardian | construct | temporary_shield | 11,871 | 946 | 603 | 1,323 | 1,323 | 95.6% | 4.5% | 0.0% | 0.736 | 54 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Soot Rifleman | humanoid | physical_pressure | 15,208 | 1,346 | 177 | 911 | 1,058 | 95.6% | 2.5% | 0.0% | 0.956 | 75.3 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Cinder Husk | undead | mixed_damage | 15,757 | 965 | 981 | 1,058 | 1,205 | 95.6% | 4.5% | 0.0% | 0.856 | 74.6 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Forge Spark | elemental | high_evasion | 12,064 | 1,208 | 144 | 956 | 956 | 95.6% | 33.0% | 0.0% | 1.086 | 65.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Obsidian Beetle | insect | high_physical_defense | 12,547 | 1,238 | 118 | 1,970 | 882 | 95.6% | 4.5% | 0.0% | 0.756 | 54.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Smoke Shade | undead | high_magic_resistance | 15,372 | 248 | 1,373 | 882 | 1,970 | 95.6% | 4.5% | 0.0% | 0.836 | 72.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Obsidian Juggernaut | construct | high_physical_defense, physical_pressure | 60,270 | 1,313 | 646 | 2,029 | 1,323 | 95.6% | 4.5% | 9.8% | 0.756 | 249.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Crucible Seer | elemental | high_magic_resistance, magic_pressure | 69,867 | 538 | 1,618 | 1,176 | 2,029 | 95.6% | 4.5% | 9.8% | 0.816 | 314.1 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Sootstep Executioner | humanoid | high_evasion, physical_pressure | 52,526 | 1,407 | 630 | 1,147 | 1,147 | 95.6% | 36.0% | 9.8% | 1.116 | 255.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Forgeheart Marshal | construct | mixed_defense, physical_pressure | 39,445 | 1,523 | 933 | 1,470 | 1,470 | 95.6% | 4.5% | 9.8% | 0.796 | 141.9 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The World Anvil | construct | mixed_pressure, phase_enrage | 32,395 | 671.0 | 622.7 | 1,098.5 | 914.2 | 90.0% | 2.0% | 14.4% | 0.690 | 3,126 | Solo or party 2–6 | basic_strike (physical, 0.68×, 0s); boss_slam (physical, 3.98×, 6.71s); boss_nova (magic, 3.23×, 13.94s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Cinder Emperor | elemental | very_high_magic_resistance, magic_pressure | 22,004 | 1,023.1 | 912.5 | 1,570.1 | 1,028.9 | 93.3% | 4.5% | 14.4% | 0.720 | 3,261.6 | Solo or party 2–6 | basic_bolt (magic, 0.38×, 0s); phase_ward (magic, 0.00×, 0s); boss_slam (physical, 3.06×, 11.72s); boss_nova (magic, 2.72×, 14.26s); phase_enrage (physical, 0.00×, 0s) |

## 8. Moonveil Necropolis

**Theme:** moonlit tomb city  |  **Mitigation K:** 2,700  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Gravebound Revenant | undead | high_physical_defense | 16,214 | 1,565 | 148 | 2,533 | 1,134 | 96.2% | 5.0% | 0.0% | 0.762 | 61.1 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Silver Moonbat | beast | high_evasion | 12,901 | 1,605 | 191 | 1,228 | 1,228 | 96.2% | 38.0% | 0.0% | 1.092 | 60.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Wailing Specter | undead | high_magic_resistance | 20,452 | 321 | 1,778 | 1,134 | 2,533 | 96.2% | 5.0% | 0.0% | 0.842 | 84.5 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Crypt Skulker | undead | moderate_evasion | 17,846 | 1,668 | 335 | 1,417 | 1,417 | 96.2% | 20.6% | 0.0% | 1.022 | 78.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Pale Soulflame | elemental | magic_pressure | 20,753 | 210 | 2,096 | 1,040 | 1,795 | 96.2% | 5.0% | 0.0% | 0.882 | 93.4 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Bone Tombbreaker | undead | physical_pressure | 20,693 | 1,930 | 182 | 1,417 | 1,228 | 96.2% | 5.0% | 0.0% | 0.862 | 74.5 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Coffin Mimic | construct | temporary_shield | 15,098 | 1,225 | 781 | 1,701 | 1,701 | 96.2% | 5.0% | 0.0% | 0.742 | 59.8 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Skeletal Archer | undead | physical_pressure | 19,381 | 1,744 | 229 | 1,172 | 1,361 | 96.2% | 2.8% | 0.0% | 0.962 | 83.5 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Grave Shade | undead | mixed_damage | 20,085 | 1,251 | 1,271 | 1,361 | 1,550 | 96.2% | 5.0% | 0.0% | 0.862 | 82.9 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Moonlit Wisp | elemental | high_evasion | 14,822 | 1,565 | 186 | 1,228 | 1,228 | 96.2% | 36.5% | 0.0% | 1.092 | 69.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Tomb Scarab | insect | high_physical_defense | 16,214 | 1,605 | 152 | 2,533 | 1,134 | 96.2% | 5.0% | 0.0% | 0.762 | 61.1 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Ossuary Priest | undead | high_magic_resistance | 19,634 | 321 | 1,778 | 1,134 | 2,533 | 96.2% | 5.0% | 0.0% | 0.842 | 80.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Mausoleum Guardian | construct | high_physical_defense, physical_pressure | 76,940 | 1,702 | 837 | 2,608 | 1,701 | 96.2% | 5.0% | 10.1% | 0.762 | 277.1 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Moonveil Necromancer | undead | high_magic_resistance, magic_pressure | 89,202 | 698 | 2,096 | 1,512 | 2,608 | 96.2% | 5.0% | 10.1% | 0.822 | 349.2 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Gravewind Assassin | undead | high_evasion, physical_pressure | 62,894 | 1,822 | 817 | 1,474 | 1,474 | 96.2% | 39.5% | 10.1% | 1.122 | 266.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Crypt Lord | undead | mixed_defense, physical_pressure | 49,868 | 1,974 | 1,210 | 1,890 | 1,890 | 96.2% | 5.0% | 10.1% | 0.802 | 156.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Pale Regent | undead | mixed_pressure, phase_enrage | 31,151 | 945.8 | 1,066.8 | 2,819.6 | 2,041.8 | 95.0% | 2.2% | 14.8% | 0.940 | 4,279.8 | Solo or party 2–6 | basic_strike (physical, 0.32×, 0s); boss_slam (physical, 4.48×, 8.48s); boss_nova (magic, 3.06×, 20.88s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Moon Eater | aberration | very_high_magic_resistance, magic_pressure | 29,017 | 1,497.3 | 1,259.0 | 2,669.5 | 1,075.0 | 92.1% | 5.0% | 14.8% | 0.550 | 4,465.8 | Solo or party 2–6 | basic_bolt (magic, 0.36×, 0s); phase_ward (magic, 0.00×, 0s); boss_slam (physical, 2.50×, 7.91s); boss_nova (magic, 3.00×, 12.47s); phase_enrage (physical, 0.00×, 0s) |

## 9. Verdant Expanse

**Theme:** overgrown primal jungle  |  **Mitigation K:** 3,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Canopy Gorilla | beast | high_physical_defense | 21,806 | 2,027 | 193 | 3,283 | 1,470 | 96.8% | 5.4% | 0.0% | 0.768 | 71.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Jade Mantis | insect | high_evasion | 18,314 | 2,078 | 246 | 1,592 | 1,592 | 96.8% | 41.5% | 0.0% | 1.098 | 74.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Bloom Oracle | plant | high_magic_resistance | 27,887 | 417 | 2,303 | 1,470 | 3,283 | 96.8% | 5.4% | 0.0% | 0.848 | 99.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Striped Thorncat | beast | moderate_evasion | 24,501 | 2,159 | 434 | 1,838 | 1,838 | 96.8% | 22.4% | 0.0% | 1.028 | 93.6 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Drifting Sunspore | plant | magic_pressure | 28,234 | 271 | 2,714 | 1,348 | 2,328 | 96.8% | 5.4% | 0.0% | 0.888 | 110.1 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Jungle Brute | beast | physical_pressure | 27,626 | 2,499 | 235 | 1,838 | 1,592 | 96.8% | 5.4% | 0.0% | 0.868 | 86.3 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Bark Guardian | plant | temporary_shield | 20,687 | 1,586 | 1,012 | 2,205 | 2,205 | 96.8% | 5.4% | 0.0% | 0.748 | 71.1 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Vine Stalker | humanoid | physical_pressure | 26,485 | 2,258 | 296 | 1,519 | 1,764 | 96.8% | 3.0% | 0.0% | 0.968 | 98.9 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Overgrown Husk | undead | mixed_damage | 27,498 | 1,620 | 1,646 | 1,764 | 2,009 | 96.8% | 5.4% | 0.0% | 0.868 | 98.5 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Pollen Sprite | elemental | high_evasion | 21,007 | 2,027 | 241 | 1,592 | 1,592 | 96.8% | 40.0% | 0.0% | 1.098 | 85.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Emerald Beetle | insect | high_physical_defense | 21,806 | 2,078 | 198 | 3,283 | 1,470 | 96.8% | 5.4% | 0.0% | 0.768 | 71.3 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Moss Slime | ooze | high_magic_resistance | 26,771 | 417 | 2,303 | 1,470 | 3,283 | 96.8% | 5.4% | 0.0% | 0.848 | 95.8 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Elder Ironbark | plant | high_physical_defense, physical_pressure | 102,586 | 2,203 | 1,084 | 3,381 | 2,205 | 96.8% | 5.4% | 10.4% | 0.768 | 320.4 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Venom Bloom Seer | plant | high_magic_resistance, magic_pressure | 121,186 | 903 | 2,714 | 1,960 | 3,381 | 96.8% | 5.4% | 10.4% | 0.828 | 411.4 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Razorvine Panther | beast | high_evasion, physical_pressure | 90,266 | 2,360 | 1,058 | 1,911 | 1,911 | 96.8% | 43.0% | 10.4% | 1.128 | 331.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Primal Warchief | humanoid | mixed_defense, physical_pressure | 67,130 | 2,556 | 1,566 | 2,450 | 2,450 | 96.8% | 5.4% | 10.4% | 0.808 | 182.3 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Root King | plant | mixed_pressure, phase_enrage | 30,480 | 2,398.4 | 2,019.7 | 2,450 | 2,510.8 | 96.8% | 2.4% | 15.2% | 0.810 | 5,919.6 | Solo or party 2–6 | basic_strike (physical, 0.53×, 0s); boss_slam (physical, 2.83×, 14.6s); boss_nova (magic, 1.88×, 13.22s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Verdant Maw | beast | very_high_physical_defense, physical_pressure | 20,247 | 2,343.8 | 2,494.3 | 4,905.2 | 5,084.4 | 91.2% | 5.4% | 15.2% | 0.700 | 6,177 | Solo or party 2–6 | basic_strike (physical, 0.43×, 0s); short_barrier (magic, 0.00×, 17.23s); boss_slam (physical, 3.28×, 10.87s); boss_nova (magic, 1.59×, 18.83s); phase_enrage (physical, 0.00×, 0s) |

## 10. Crystal Rift

**Theme:** resonant crystal caverns  |  **Mitigation K:** 4,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Quartz Golem | construct | high_physical_defense | 27,396 | 2,043 | 195 | 4,221 | 1,890 | 97.4% | 5.9% | 0.0% | 0.774 | 78 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Prism Shardwing | beast | high_evasion | 20,743 | 2,094 | 248 | 2,048 | 2,048 | 97.4% | 45.0% | 0.0% | 1.104 | 73.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Refracted Wisp | elemental | high_magic_resistance | 35,256 | 419 | 2,321 | 1,890 | 4,221 | 97.4% | 5.9% | 0.0% | 0.854 | 109.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Glint Stalker | beast | moderate_evasion | 29,940 | 2,176 | 437 | 2,362 | 2,362 | 97.4% | 24.2% | 0.0% | 1.034 | 99.5 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Singing Crystal | construct | magic_pressure | 35,658 | 273 | 2,736 | 1,733 | 2,992 | 97.4% | 5.9% | 0.0% | 0.894 | 121.2 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Geode Brute | construct | physical_pressure | 35,155 | 2,519 | 237 | 2,362 | 2,048 | 97.4% | 5.9% | 0.0% | 0.874 | 95.6 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Facet Guardian | construct | temporary_shield | 26,368 | 1,599 | 1,020 | 2,835 | 2,835 | 97.4% | 5.9% | 0.0% | 0.754 | 78.9 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Shard Marksman | humanoid | physical_pressure | 33,627 | 2,276 | 298 | 1,953 | 2,268 | 97.4% | 3.2% | 0.0% | 0.974 | 109.4 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Crystallized Husk | undead | mixed_damage | 35,014 | 1,632 | 1,658 | 2,268 | 2,583 | 97.4% | 5.9% | 0.0% | 0.874 | 109.1 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Glimmer Sprite | elemental | high_evasion | 23,839 | 2,043 | 243 | 2,048 | 2,048 | 97.4% | 43.5% | 0.0% | 1.104 | 84.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Crystal Scarab | insect | high_physical_defense | 27,396 | 2,094 | 199 | 4,221 | 1,890 | 97.4% | 5.9% | 0.0% | 0.774 | 78 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Rift Ooze | ooze | high_magic_resistance | 33,845 | 419 | 2,321 | 1,890 | 4,221 | 97.4% | 5.9% | 0.0% | 0.854 | 105.5 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Prismatic Bulwark | construct | high_physical_defense, physical_pressure | 130,809 | 2,220 | 1,093 | 4,347 | 2,835 | 97.4% | 5.9% | 10.7% | 0.774 | 355.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Choir of Shards | elemental | high_magic_resistance, magic_pressure | 151,835 | 911 | 2,736 | 2,520 | 4,347 | 97.4% | 5.9% | 10.7% | 0.834 | 448.8 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Riftclaw Prowler | beast | high_evasion, physical_pressure | 103,241 | 2,379 | 1,065 | 2,457 | 2,457 | 97.4% | 46.5% | 10.7% | 1.134 | 330.3 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Crystal Warden | construct | mixed_defense, physical_pressure | 83,231 | 2,576 | 1,578 | 3,150 | 3,150 | 97.4% | 5.9% | 10.7% | 0.814 | 196.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Crystal King | construct | mixed_pressure, phase_enrage | 54,020 | 2,785.8 | 2,683.1 | 5,342.1 | 2,406.4 | 90.0% | 2.6% | 15.6% | 0.570 | 8,104.2 | Solo or party 2–6 | basic_strike (physical, 0.30×, 0s); boss_slam (physical, 3.09×, 18.6s); boss_nova (magic, 3.14×, 16.15s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Rift Sovereign | aberration | very_high_magic_resistance, magic_pressure | 39,235 | 3,234.5 | 2,695.8 | 4,002.3 | 2,679.2 | 91.5% | 5.9% | 15.6% | 0.850 | 8,457 | Solo or party 2–6 | basic_bolt (magic, 0.43×, 0s); phase_ward (magic, 0.00×, 0s); boss_slam (physical, 3.28×, 7.64s); boss_nova (magic, 1.59×, 13.23s); phase_enrage (physical, 0.00×, 0s) |

## 11. Voidborne Citadel

**Theme:** void-corrupted fortress  |  **Mitigation K:** 5,800  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Void Sentinel | construct | high_physical_defense | 30,869 | 1,582 | 150 | 5,440 | 2,436 | 98.0% | 6.3% | 0.0% | 0.780 | 76.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Nether Imp | demon | high_evasion | 26,814 | 1,621 | 192 | 2,639 | 2,639 | 98.0% | 48.5% | 0.0% | 1.110 | 83 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Shadow Adept | humanoid | high_magic_resistance | 40,194 | 325 | 1,796 | 2,436 | 5,440 | 98.0% | 6.3% | 0.0% | 0.860 | 108.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Citadel Hound | beast | moderate_evasion | 36,613 | 1,684 | 338 | 3,045 | 3,045 | 98.0% | 26.0% | 0.0% | 1.040 | 105.9 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Null Spark | elemental | magic_pressure | 40,711 | 212 | 2,118 | 2,233 | 3,857 | 98.0% | 6.3% | 0.0% | 0.900 | 120.4 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Warped Brute | aberration | physical_pressure | 39,710 | 1,949 | 184 | 3,045 | 2,639 | 98.0% | 6.3% | 0.0% | 0.880 | 94 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Gate Guardian | construct | temporary_shield | 29,606 | 1,238 | 790 | 3,654 | 3,654 | 98.0% | 6.3% | 0.0% | 0.760 | 77 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Void Cultist | humanoid | physical_pressure | 38,165 | 1,762 | 231 | 2,517 | 2,923 | 98.0% | 3.5% | 0.0% | 0.980 | 107.9 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Fallen Legionnaire | undead | mixed_damage | 39,635 | 1,264 | 1,284 | 2,923 | 3,329 | 98.0% | 6.3% | 0.0% | 0.880 | 107.4 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Umbral Wisp | elemental | high_evasion | 30,734 | 1,582 | 188 | 2,639 | 2,639 | 98.0% | 47.0% | 0.0% | 1.110 | 95.2 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Abyss Scarab | insect | high_physical_defense | 30,869 | 1,621 | 154 | 5,440 | 2,436 | 98.0% | 6.3% | 0.0% | 0.780 | 76.5 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Void Slime | ooze | high_magic_resistance | 38,586 | 325 | 1,796 | 2,436 | 5,440 | 98.0% | 6.3% | 0.0% | 0.860 | 104.6 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Citadel Bulwark | construct | high_physical_defense, physical_pressure | 146,713 | 1,718 | 846 | 5,603 | 3,654 | 98.0% | 6.3% | 11.0% | 0.780 | 347.1 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Void Cantor | humanoid | high_magic_resistance, magic_pressure | 171,522 | 704 | 2,118 | 3,248 | 5,603 | 98.0% | 6.3% | 11.0% | 0.840 | 441 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Night Riftstalker | beast | high_evasion, physical_pressure | 127,978 | 1,841 | 825 | 3,167 | 3,167 | 98.0% | 50.0% | 11.0% | 1.140 | 356.2 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Dread Marshal | undead | mixed_defense, physical_pressure | 93,122 | 1,994 | 1,222 | 4,060 | 4,060 | 98.0% | 6.3% | 11.0% | 0.820 | 191.6 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Null Commander | undead | mixed_pressure, phase_enrage | 43,754 | 4,492.4 | 2,852.2 | 6,130.8 | 2,357.8 | 106.4% | 2.8% | 16.0% | 0.750 | 11,130 | Solo or party 2–6 | basic_strike (physical, 0.43×, 0s); boss_slam (physical, 3.28×, 9.25s); boss_nova (magic, 1.59×, 16.02s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Void Herald | aberration | very_high_magic_resistance, magic_pressure | 37,032 | 4,821.3 | 5,344.1 | 3,451 | 3,214.3 | 98.0% | 6.3% | 16.0% | 0.800 | 11,613.6 | Solo or party 2–6 | basic_bolt (magic, 0.43×, 0s); phase_ward (magic, 0.00×, 0s); boss_slam (physical, 3.28×, 8.84s); boss_nova (magic, 1.59×, 15.3s); phase_enrage (physical, 0.00×, 0s) |

## 12. Astral Wastes

**Theme:** astral endgame desert  |  **Mitigation K:** 7,500  |  **Roster:** 12 normal, 4 elite, 2 boss

| Rank | Monster | Family | Tags | HP | P.ATK | M.ATK | DEF | MR | ACC | EVA | Crit Res | AS | XP | Solo / Co-op | Skills |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Normal | Star Carapace | construct | high_physical_defense | 35,491 | 1,071 | 102 | 7,035 | 3,150 | 98.6% | 6.8% | 0.0% | 0.786 | 76.4 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Astral Wisp | elemental | high_evasion | 25,820 | 1,098 | 131 | 3,412 | 3,412 | 98.6% | 52.0% | 0.0% | 1.116 | 69.4 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Starfall Acolyte | humanoid | high_magic_resistance | 45,842 | 220 | 1,217 | 3,150 | 7,035 | 98.6% | 6.8% | 0.0% | 0.866 | 107.9 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Normal | Dune Riftstalker | beast | moderate_evasion | 38,685 | 1,141 | 229 | 3,938 | 3,938 | 98.6% | 27.8% | 0.0% | 1.046 | 97.1 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Comet Drake | dragonkin | magic_pressure | 46,339 | 143 | 1,435 | 2,888 | 4,988 | 98.6% | 6.8% | 0.0% | 0.906 | 118.9 | Solo | basic_bolt (magic, 0.95×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Hollowstar Brute | aberration | physical_pressure | 45,813 | 1,321 | 124 | 3,938 | 3,412 | 98.6% | 6.8% | 0.0% | 0.886 | 94.1 | Solo | basic_strike (physical, 1.00×, 0s); crushing_blow (physical, 1.40×, 12s) |
| Normal | Orbit Sentinel | construct | temporary_shield | 34,080 | 838 | 535 | 4,725 | 4,725 | 98.6% | 6.8% | 0.0% | 0.766 | 77 | Solo | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s) |
| Normal | Wasteland Ranger | humanoid | physical_pressure | 43,594 | 1,194 | 156 | 3,255 | 3,780 | 98.6% | 3.8% | 0.0% | 0.986 | 107.1 | Solo | basic_strike (physical, 1.00×, 0s); piercing_volley (physical, 1.30×, 10s) |
| Normal | Fallen Constellation | undead | mixed_damage | 45,437 | 856 | 869 | 3,780 | 4,305 | 98.6% | 6.8% | 0.0% | 0.886 | 106.9 | Solo | basic_strike (physical, 1.00×, 0s); arc_burst (magic, 1.45×, 12s) |
| Normal | Stardust Sprite | elemental | high_evasion | 29,667 | 1,071 | 127 | 3,412 | 3,412 | 98.6% | 50.5% | 0.0% | 1.116 | 79.8 | Solo | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s) |
| Normal | Meteor Scarab | insect | high_physical_defense | 35,491 | 1,098 | 104 | 7,035 | 3,150 | 98.6% | 6.8% | 0.0% | 0.786 | 76.4 | Solo | basic_strike (physical, 1.00×, 0s) |
| Normal | Nebula Ooze | ooze | high_magic_resistance | 44,008 | 220 | 1,217 | 3,150 | 7,035 | 98.6% | 6.8% | 0.0% | 0.866 | 103.6 | Solo | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s) |
| Elite | Eclipse Arbiter | construct | high_physical_defense, physical_pressure | 169,103 | 1,164 | 573 | 7,245 | 4,725 | 98.6% | 6.8% | 11.3% | 0.786 | 347.3 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); armor_sunder (physical, 0.70×, 10s); crushing_blow (physical, 1.40×, 12s) |
| Elite | Astral Seer | humanoid | high_magic_resistance, magic_pressure | 194,724 | 477 | 1,435 | 4,200 | 7,245 | 98.6% | 6.8% | 11.3% | 0.846 | 434.7 | Solo or party 2–6 | basic_bolt (magic, 0.95×, 0s); ward_pulse (magic, 1.25×, 11s); arc_burst (magic, 1.45×, 12s) |
| Elite | Phaseclaw Alpha | beast | high_evasion, physical_pressure | 128,188 | 1,247 | 559 | 4,095 | 4,095 | 98.6% | 53.5% | 11.3% | 1.146 | 309.7 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); flicker_strike (physical, 1.15×, 9s); piercing_volley (physical, 1.30×, 10s) |
| Elite | Starforged Executioner | construct | mixed_defense, physical_pressure | 104,594 | 1,351 | 827 | 5,250 | 5,250 | 98.6% | 6.8% | 11.3% | 0.826 | 186.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s); short_barrier (magic, 0.00×, 14s); crushing_blow (physical, 1.40×, 12s) |
| Boss | The Astral Devourer | aberration | mixed_pressure, phase_enrage | 76,659 | 5,740 | 5,740 | 5,231.0 | 2,090.2 | 94.9% | 3.0% | 16.4% | 0.700 | 15,347.4 | Solo or party 2–6 | basic_strike (physical, 0.41×, 0s); boss_slam (physical, 3.50×, 9.91s); boss_nova (magic, 2.25×, 16.51s); phase_enrage (physical, 0.00×, 0s) |
| Boss | The Last Star | elemental | very_high_magic_resistance, magic_pressure | 56,503 | 5,674.4 | 5,483.1 | 3,358.7 | 3,160.3 | 98.6% | 6.8% | 16.4% | 0.810 | 16,014.6 | Solo or party 2–6 | basic_bolt (magic, 0.38×, 0s); phase_ward (magic, 0.00×, 0s); boss_slam (physical, 3.06×, 11.72s); boss_nova (magic, 2.72×, 14.26s); phase_enrage (physical, 0.00×, 0s) |