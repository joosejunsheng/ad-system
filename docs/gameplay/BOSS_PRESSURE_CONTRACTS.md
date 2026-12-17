# Authored zone-boss contracts

Generated from `data/content/monsters.json`. No player-dependent scaling.

Slam/Nova damage is raw non-critical damage before mitigation, critical hits, and enrage. Each move shows damage / cooldown / first-ready time (casts wait for an attack turn). Enrage is a one-time outgoing-damage increase below the stated boss HP threshold. Wound stacks only on landed Slam/Nova; each hit refreshes its duration, expires completely, and reduces food and lifesteal healing. Normals and Farm elites never apply it.

| Zone | Boss | HP | Physical attack | Magic attack | Basic / cadence | Crit chance / damage | Slam | Nova | Enrage | Wound per hit / cap / duration |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| Hearthmeadow | Mossback the Pantry Thief | 6,909 | 133.34 | 154.73 | 85.3376 raw / 0.76 attacks/s | 13.57% / 146.36% | 289.348 / 7.88s / 3.13s | 406.94 / 10.11s / 6.2s | below 30.56%: +22.2% | 24.44% / 61% / 33.13s |
| Hearthmeadow | Bramblehorn | 4,130 | 292 | 266.18 | 93.44 raw / 0.72 attacks/s | 5.41% / 138.43% | 1150.48 / 15.56s / 3.31s | 747.966 / 18.41s / 9.4s | below 45.37%: +41.4% | 36.3% / 77% / 35.31s |
| Ironroot Quarry | The Quarry King | 8,167 | 124.21 | 123.25 | 85.7049 raw / 0.766 attacks/s | 14.71% / 148.87% | 267.051 / 11.16s / 4.14s | 448.63 / 10.05s / 7.57s | below 30.45%: +30.41% | 24.36% / 67.84% / 45.02s |
| Ironroot Quarry | The Deep Maw | 5,136 | 302.44 | 254.67 | 160.293 raw / 0.73 attacks/s | 10.71% / 140.91% | 855.905 / 14.6s / 2.38s | 478.78 / 13.22s / 9s | below 36.11%: +39% | 28.89% / 75% / 24.38s |
| Tideglass Coast | The Salt Leviathan | 6,214 | 422.06 | 254.13 | 211.03 raw / 0.74 attacks/s | 9.9% / 135.95% | 1008.72 / 19.27s / 2.28s | 452.351 / 13.01s / 9.8s | below 32.41%: +43.8% | 25.93% / 79% / 23.28s |
| Tideglass Coast | The Glass Reaper | 6,866 | 444.21 | 374.07 | 198.257 raw / 0.75 attacks/s | 10.71% / 140.91% | 1257.11 / 14.6s / 1.38s | 703.252 / 13.22s / 8s | below 36.11%: +39% | 28.89% / 75% / 24.38s |
| Thornwatch Marsh | The Bog Hydra | 13,123 | 217.42 | 195.4 | 69.5744 raw / 1.05 attacks/s | 13.13% / 172.98% | 856.635 / 13.7s / 3.31s | 549.074 / 16.21s / 9.4s | below 45.37%: +41.4% | 21.6% / 77% / 17.5s |
| Thornwatch Marsh | The Thorn King | 9,524 | 245.79 | 187.88 | 120.437 raw / 0.52 attacks/s | 13.3% / 205.86% | 791.444 / 5.14s / 4.41s | 734.611 / 11.32s / 5.76s | below 39.3%: +19.56% | 39.07% / 58.8% / 35s |
| Sunken Archive | The Black Tome | 16,824 | 382.32 | 225.87 | 122.342 raw / 0.69 attacks/s | 21.72% / 140% | 1506.34 / 11.51s / 3.31s | 634.695 / 13.62s / 9.4s | below 45.37%: +41.4% | 30.83% / 77% / 18.49s |
| Sunken Archive | The Drowned Librarian | 14,379 | 540.13 | 571.9 | 234.479 raw / 0.76 attacks/s | 7.86% / 135.45% | 1890.45 / 9.8s / 2.75s | 1286.77 / 16.33s / 7s | below 41.67%: +27% | 33.33% / 69% / 28.75s |
| Stormpeak Range | The Storm Crown | 22,500 | 461.34 | 359.14 | 304.484 raw / 0.79 attacks/s | 14.01% / 139.67% | 1084.15 / 16.23s / 3.9s | 1221.08 / 10.98s / 9.68s | below 32.1%: +43.08% | 25.68% / 78.4% / 42.15s |
| Stormpeak Range | The White Death | 16,558 | 322.47 | 380.84 | 170.909 raw / 0.75 attacks/s | 25% / 160% | 1083.5 / 7.52s / 6.73s | 1610.95 / 15.7s / 8.05s | below 40.53%: +21.29% | 55% / 60.24% / 16s |
| Obsidian Foundry | The World Anvil | 29,372 | 678.33 | 602.22 | 461.264 raw / 0.77 attacks/s | 14.59% / 152.56% | 2699.75 / 7.37s / 4.73s | 1945.17 / 15.32s / 7.64s | below 45.68%: +24.84% | 36.54% / 63.2% / 40.23s |
| Obsidian Foundry | The Cinder Emperor | 22,848 | 1073.83 | 957.74 | 363.941 raw / 0.75 attacks/s | 7.04% / 130.5% | 3285.92 / 11.72s / 3.22s | 2605.05 / 14.26s / 7.8s | below 37.96%: +31.8% | 30.37% / 69% / 34.22s |
| Moonveil Necropolis | The Pale Regent | 31,151 | 945.84 | 1066.82 | 302.669 raw / 0.94 attacks/s | 5.5% / 149.86% | 4237.36 / 8.48s / 3.56s | 3264.47 / 20.88s / 6.45s | below 49.79%: +23.69% | 39.84% / 62.24% / 38.18s |
| Moonveil Necropolis | The Moon Eater | 29,017 | 1497.35 | 1258.98 | 453.233 raw / 0.55 attacks/s | 6.43% / 132.73% | 3743.38 / 7.91s / 3.5s | 3776.94 / 12.47s / 6s | below 33.33%: +21% | 26.67% / 60% / 37.5s |
| Verdant Expanse | The Root King | 30,480 | 2398.41 | 2019.71 | 1271.16 raw / 0.81 attacks/s | 10.71% / 140.91% | 6787.5 / 14.6s / 2.38s | 3797.05 / 13.22s / 9s | below 36.11%: +39% | 28.89% / 75% / 24.38s |
| Verdant Expanse | The Verdant Maw | 20,247 | 2343.76 | 2494.28 | 1007.82 raw / 0.7 attacks/s | 22.33% / 140% | 7687.53 / 10.87s / 2.09s | 3965.91 / 18.83s / 6.6s | below 39.81%: +24.6% | 54.38% / 63% / 13.17s |
| Crystal Rift | The Crystal King | 54,020 | 2785.79 | 2683.12 | 835.737 raw / 0.57 attacks/s | 5.03% / 144.63% | 8608.09 / 18.6s / 3.64s | 8425 / 16.15s / 9.84s | below 38.27%: +44.04% | 30.62% / 79.2% / 39.14s |
| Crystal Rift | The Rift Sovereign | 39,235 | 3234.49 | 2695.81 | 1159.2 raw / 0.85 attacks/s | 8.27% / 143.88% | 10609.1 / 7.64s / 2.09s | 4286.34 / 13.23s / 6.6s | below 39.81%: +24.6% | 31.85% / 63% / 21.09s |
| Voidborne Citadel | The Null Commander | 37,368 | 4655.49 | 5160.3 | 2001.86 raw / 0.82 attacks/s | 8.27% / 143.88% | 15270 / 8.84s / 2.09s | 8204.88 / 15.3s / 6.6s | below 39.81%: +24.6% | 31.85% / 63% / 21.09s |
| Voidborne Citadel | The Void Herald | 37,032 | 4821.33 | 5344.14 | 2297.98 raw / 0.8 attacks/s | 8.27% / 143.88% | 15814 / 8.84s / 2.09s | 8497.18 / 15.3s / 6.6s | below 39.81%: +24.6% | 31.85% / 63% / 21.09s |
| Astral Wastes | The Astral Devourer | 76,659 | 5740 | 5740 | 2353.4 raw / 0.7 attacks/s | 24.17% / 140% | 20090 / 9.91s / 2.75s | 12915 / 16.51s / 7s | below 41.67%: +27% | 18.12% / 65% / 8s |
| Astral Wastes | The Last Star | 56,503 | 5674.41 | 5483.12 | 2083.59 raw / 0.81 attacks/s | 7.04% / 130.5% | 17363.7 / 11.72s / 3.22s | 14914.1 / 14.26s / 7.8s | below 37.96%: +31.8% | 30.37% / 69% / 34.22s |
