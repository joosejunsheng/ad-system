# Authored zone-boss contracts

Generated from `data/content/monsters.json`. No player-dependent scaling.

Slam/Nova damage is raw non-critical damage before mitigation, critical hits, and enrage. Each move shows damage / cooldown / first-ready time (casts wait for an attack turn). Enrage is a one-time outgoing-damage increase below the stated boss HP threshold. Wound stacks only on landed Slam/Nova; each hit refreshes its duration, expires completely, and reduces food and lifesteal healing. Normals and Farm elites never apply it.

| Zone | Boss | HP | Physical attack | Magic attack | Basic / cadence | Crit chance / damage | Slam | Nova | Enrage | Wound per hit / cap / duration |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| Hearthmeadow | Mossback the Pantry Thief | 6,909 | 133.34 | 154.73 | 85.3376 raw / 0.76 attacks/s | 13.57% / 146.36% | 289.348 / 7.88s / 3.13s | 406.94 / 10.11s / 6.2s | below 30.56%: +22.2% | 24.44% / 61% / 33.13s |
| Hearthmeadow | Bramblehorn | 4,130 | 259.19 | 236.27 | 82.9408 raw / 0.72 attacks/s | 25% / 160% | 1021.21 / 15.56s / 3.31s | 663.919 / 18.41s / 9.4s | below 45.37%: +41.4% | 55% / 77% / 25s |
| Ironroot Quarry | The Quarry King | 6,346 | 171.02 | 168.26 | 118.004 raw / 0.77 attacks/s | 9.4% / 140% | 367.693 / 8.48s / 4.14s | 612.466 / 7.64s / 7.57s | below 30.45%: +30.41% | 31.36% / 67.84% / 35s |
| Ironroot Quarry | The Deep Maw | 4,567 | 354.91 | 298.85 | 188.102 raw / 0.73 attacks/s | 10.71% / 140.91% | 1004.4 / 14.6s / 2.38s | 561.838 / 13.22s / 9s | below 36.11%: +39% | 28.89% / 75% / 24.38s |
| Tideglass Coast | The Salt Leviathan | 6,018 | 352.17 | 286.51 | 176.085 raw / 1.04 attacks/s | 20% / 160% | 841.686 / 21.27s / 2.28s | 509.988 / 14.37s / 9.8s | below 32.41%: +43.8% | 40% / 79% / 25s |
| Tideglass Coast | The Glass Reaper | 7,248 | 451.75 | 306.7 | 162.551 raw / 0.69 attacks/s | 11.5% / 140% | 1278.45 / 12.82s / 1.38s | 576.596 / 11.6s / 8s | below 36.11%: +39% | 19.44% / 75% / 32.16s |
| Thornwatch Marsh | The Bog Hydra | 13,123 | 198.54 | 178.43 | 63.5328 raw / 1.05 attacks/s | 25% / 180% | 782.248 / 14.29s / 3.31s | 501.388 / 16.91s / 9.4s | below 45.37%: +41.4% | 55% / 77% / 25s |
| Thornwatch Marsh | The Thorn King | 11,736 | 301.95 | 179.52 | 147.956 raw / 0.39 attacks/s | 20.86% / 202.88% | 972.279 / 6.48s / 4.41s | 701.923 / 14.28s / 5.76s | below 39.3%: +19.56% | 58.8% / 58.8% / 19.11s |
| Sunken Archive | The Black Tome | 24,665 | 265.57 | 128.27 | 84.9824 raw / 0.5 attacks/s | 19.87% / 185.57% | 1046.35 / 8.58s / 3.31s | 360.439 / 10.15s / 9.4s | below 45.37%: +41.4% | 30.29% / 77% / 32.45s |
| Sunken Archive | The Drowned Librarian | 14,653 | 270.06 | 633.09 | 259.567 raw / 0.64 attacks/s | 5% / 140% | 945.21 / 6.04s / 2.75s | 1424.45 / 10.07s / 7s | below 41.67%: +27% | 21.09% / 73% / 20.69s |
| Stormpeak Range | The Storm Crown | 17,213 | 590.63 | 239.48 | 389.816 raw / 0.78 attacks/s | 25% / 191.8% | 1387.98 / 10.32s / 3.9s | 814.232 / 6.98s / 9.68s | below 32.1%: +43.08% | 15.6% / 78.4% / 35s |
| Stormpeak Range | The White Death | 11,763 | 317.97 | 364.3 | 168.524 raw / 0.63 attacks/s | 25% / 169.61% | 1068.38 / 4.45s / 6.73s | 1540.99 / 9.3s / 8.05s | below 40.53%: +21.29% | 50.38% / 60.24% / 19.99s |
| Obsidian Foundry | The World Anvil | 32,395 | 670.98 | 622.7 | 456.266 raw / 0.69 attacks/s | 21.75% / 140% | 2670.5 / 6.71s / 4.73s | 2011.32 / 13.94s / 7.64s | below 45.68%: +24.84% | 22.38% / 63.2% / 12.95s |
| Obsidian Foundry | The Cinder Emperor | 22,004 | 1023.08 | 912.48 | 346.742 raw / 0.72 attacks/s | 7.04% / 130.5% | 3130.62 / 11.72s / 3.22s | 2481.95 / 14.26s / 7.8s | below 37.96%: +31.8% | 30.37% / 73% / 34.22s |
| Moonveil Necropolis | The Pale Regent | 31,151 | 945.84 | 1066.82 | 302.669 raw / 0.94 attacks/s | 5.5% / 149.86% | 4237.36 / 8.48s / 3.56s | 3264.47 / 20.88s / 6.45s | below 49.79%: +23.69% | 39.84% / 62.24% / 38.18s |
| Moonveil Necropolis | The Moon Eater | 29,017 | 1497.35 | 1258.98 | 453.233 raw / 0.55 attacks/s | 6.43% / 132.73% | 3743.38 / 7.91s / 3.5s | 3776.94 / 12.47s / 6s | below 33.33%: +21% | 26.67% / 60% / 37.5s |
| Verdant Expanse | The Root King | 30,480 | 2398.41 | 2019.71 | 1271.16 raw / 0.81 attacks/s | 10.71% / 140.91% | 6787.5 / 14.6s / 2.38s | 3797.05 / 13.22s / 9s | below 36.11%: +39% | 28.89% / 75% / 24.38s |
| Verdant Expanse | The Verdant Maw | 20,247 | 2343.76 | 2494.28 | 1007.82 raw / 0.7 attacks/s | 22.33% / 140% | 7687.53 / 10.87s / 2.09s | 3965.91 / 18.83s / 6.6s | below 39.81%: +24.6% | 54.38% / 63% / 13.17s |
| Crystal Rift | The Crystal King | 54,020 | 2785.79 | 2683.12 | 835.737 raw / 0.57 attacks/s | 5.03% / 144.63% | 8608.09 / 18.6s / 3.64s | 8425 / 16.15s / 9.84s | below 38.27%: +44.04% | 30.62% / 79.2% / 39.14s |
| Crystal Rift | The Rift Sovereign | 39,235 | 3234.49 | 2695.81 | 1159.2 raw / 0.85 attacks/s | 8.27% / 143.88% | 10609.1 / 7.64s / 2.09s | 4286.34 / 13.23s / 6.6s | below 39.81%: +24.6% | 31.85% / 63% / 21.09s |
| Voidborne Citadel | The Null Commander | 43,754 | 4492.43 | 2852.2 | 1931.74 raw / 0.75 attacks/s | 7.99% / 170.18% | 14735.2 / 9.25s / 2.09s | 4535 / 16.02s / 6.6s | below 39.81%: +24.6% | 44.93% / 63% / 8s |
| Voidborne Citadel | The Void Herald | 37,032 | 4821.33 | 5344.14 | 2297.98 raw / 0.8 attacks/s | 8.27% / 143.88% | 15814 / 8.84s / 2.09s | 8497.18 / 15.3s / 6.6s | below 39.81%: +24.6% | 31.85% / 63% / 21.09s |
| Astral Wastes | The Astral Devourer | 76,659 | 5740 | 5740 | 2353.4 raw / 0.7 attacks/s | 24.17% / 140% | 20090 / 9.91s / 2.75s | 12915 / 16.51s / 7s | below 41.67%: +27% | 18.12% / 65% / 8s |
| Astral Wastes | The Last Star | 56,503 | 5674.41 | 5483.12 | 2083.59 raw / 0.81 attacks/s | 7.04% / 130.5% | 17363.7 / 11.72s / 3.22s | 14914.1 / 14.26s / 7.8s | below 37.96%: +31.8% | 30.37% / 69% / 34.22s |
