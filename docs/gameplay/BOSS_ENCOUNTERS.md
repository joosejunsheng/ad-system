# Zone Boss Encounters

**Status:** built for Hearthmeadow (decision 76, 2026-12-15). Boss sizes and drop chances come from simulations with the real combat engine and remain proposals until playtest. Earlier revisions of this page were the proposal; the user's review set the rules below.

## What a zone boss is (and is not)

Each of the 12 combat zones has two named bosses. Hearthmeadow's are **Mossback the Pantry Thief** (first boss) and **Bramblehorn** (final boss). They are **personal encounters**: one player fights one boss, on demand, in a private fight. An optional party of 2–6 may come later.

| | Zone boss | World Boss ([WORLD_BOSS_SYSTEM](../catalogue/encounters/WORLD_BOSS_SYSTEM.md)) |
|---|---|---|
| Who | One player; optional party later | The whole realm, shared |
| When | Whenever the player holds a Boss Sigil | Scheduled public spawns |
| Fight | Short and private; the server works out the result at once | Long shared event with contribution |
| Rewards | Basic drops and a trophy, rarely the boss's equipment | World Boss rewards |
| Gate | Sigils dropped by that zone's elites | Schedule and eligibility |

This fills the "5-minute Boss Expedition" row of [MONSTER_SYSTEM §10](../catalogue/encounters/MONSTER_SYSTEM.md). All 12 zones are configured (`boss_challenges.json`; decision 120): each final boss opens the next zone, and The Last Star in Astral Wastes ends the chain.

## The loop: farm elites → earn Sigils → challenge bosses

1. **First Mossback entry, then Sigils.** A character's first won Hearthmeadow elite guarantees a **Hearthmeadow Boss Sigil** when that Farm settles, so the first Mossback attempt is not RNG-gated. The guarantee is owner-scoped and recorded atomically with the Farm settlement; a random Sigil from that same Farm satisfies it rather than adding a duplicate. After that first entry, each elite win has a **20%** Sigil chance in every challenge zone (decision 117; was 5%). At decision 73's elite rate that is about 4–8 later Sigils per 8-hour run, so the 5-per-zone cap can fill during one run. A character holds at most **5** per zone; drops beyond that are not created when the run settles.
2. **Challenge.** The Combat page lists the zone's bosses. A challenge spends one Sigil and the server works out the whole fight immediately, with the equipped gear and healing item and a fight seed it draws at that moment. The result window shows the outcome, both health bars, heals used and the rewards.
3. **Fight rules.**
   - At most **30 heals**, from the equipped healing item, at its heal threshold; heals used come out of the Inventory.
   - A **5-minute** limit; running out of time is a loss.
   - Health starts from saved Combat health, which recovers 4% of max Health per minute outside Combat (decision 77), and is saved afterwards. A challenge needs health above 0. There is no rest during the fight.
   - Gear, attribute levels and potion bonuses are those of the moment the challenge starts.
4. **Activity slot.** A challenge is refused while a Combat run is going; the panel offers **Stop Combat** instead. (The run's health and healing stock are only known once it settles, so this keeps the estimate exact.) Gathering and cooking keep running during a challenge.
5. **Losing.** The Sigil and the healing used are spent. Nothing is refunded and nothing else is lost.

## Authored pressure contract (decisions 92–93; accepted)

Decision 90's timeout-dominated target is superseded. A passing median over weapon styles is no longer accepted: every boss must give **each** legal entry style a meaningful but fail-able chance, and stronger legal gear must improve it. The complete 24-boss matrix and final Farm regression pass. Current values are in [Authored boss contracts](BOSS_PRESSURE_CONTRACTS.md), with evidence in [Boss-pressure acceptance](BOSS_PRESSURE_ACCEPTANCE.md); the historical figures below are not current tuning.

The replacement engine supports a per-boss, snapshotted `boss_pressure` contract. Landed Slam/Nova attacks add temporary Wound, refresh its expiry, and reduce food and lifesteal healing up to the authored cap (hard safety ceiling 80%). Misses and basic attacks do not add Wound; expiry clears it before an action at that timestamp. The hit that applies Wound reduces that hit's automatic heal. A killing blow is still death. Food retains Healing Received; lifesteal retains its existing base rules. There is no cross-encounter Wound, no normal/elite pressure, and no character-dependent boss scaling.

Authored enrage supplies a fixed HP threshold and outgoing-damage bonus. HP, physical/magic attack, Slam/Nova raw damage and readiness/cooldowns, enrage, and Wound are exposed directly from runtime content in the boss card. Raw damage is before mitigation, criticals, and enrage; ready abilities wait for the boss's next attack turn. Legacy snapshots without pressure keep their old rules.

The five-minute limit remains a safety bound, not the intended difficulty mechanism. Acceptance reports must separate wins, deaths and timeouts, check every style rather than aggregate medians, and preserve the Farm-speed frontier's full eight-hour reliability. Potential and pets remain unimplemented; their numeric budgets are deferred, especially where stronger builds are already nearly automatic.

## Historical boss size: damage-check model (superseded)

With 30 heals nobody runs out of healing before the 5 minutes are up, so a fight is decided by dealing enough damage in time. Boss stats are set in `monsters.json`:

| Boss | Max HP | Defense | Magic resistance | Change from the catalogue |
|---|---:|---:|---:|---|
| Mossback the Pantry Thief | 23,416 | 175 | 193 | HP ×1.79 (decision 79), then 25,225 → 23,416 and attack ×0.868 (decision 90) |
| Bramblehorn | 12,289 | 248 | 210 | HP ×0.88, magic resistance 166 → 210 (decision 79), then 12,335 → 12,289 and attack ×1.009 (decision 90) |

Raising Bramblehorn's magic resistance narrows its staff weakness, so swords, bows and staves need similar levels.

**Level where a win becomes likely (50%+)**, with the weapon's attribute as the only one raised (decision 79, measured before decisions 88–90 changed healing, character health and the bosses; the current targets are under *Every boss's difficulty target*):

| Boss | Gear | Sword | Bow | Staff |
|---|---|---|---|---|
| Mossback | Starter weapon only | 19 | 18 | 22 |
| Mossback | Tier-1 shop set | 17 | 16 | 19 |
| Mossback | Region-1 elite drops | 10 | 10 | 14 |
| Bramblehorn | Tier-1 shop set | 29 | 27 | 23 |
| Bramblehorn | Region-1 elite drops | 21 | 20 | 15 |
| Bramblehorn | Elite and Mossback drops | 17 | 15 | 12 |

The user set the anchor: Mossback should take **about two days or more with the starter weapon**, and everything else scales from that. With the default Bulwark Emblem, Hearthmeadow Combat takes the weapon's attribute to level 17 in about 34 hours, 19 in about 49 (two days of back-to-back runs), 21 in about 70 and 29 in about 220 hours. So:

- **Mossback:** about two days on the starter sword; about a day and a half with the shop set; sooner for players lucky with elite drops.
- **Bramblehorn:** after Mossback. About three days with elite drops, a little sooner once Mossback's own drops are added, and about nine days of nonstop runs on the shop set alone, so region-1 drops are the intended route.

The weapon base curve's tier-20 maximum is 230 (decision 75); the low tiers it feeds are what region-1 gear rolls.

## Historical difficulty targets (decision 90; superseded by decision 92)

Each zone's **first boss becomes a likely win (50%) after about 8 hours of Combat in that zone, and its second after about 72 hours**, counted from the zone's entry level. Bosses are measured against the *elite* reference build: elite drops at top-quarter rolls, no boss drops, the Vitality Emblem, and the median win chance over swords, daggers, bows and staves, each at the level it reaches by then. A fight is a damage race: the boss is tuned so a full-length fight eats about **25 of the 30 heals**, so the 5-minute limit, not the heal cap, decides it.

The target comes from Hearthmeadow: under decision 79, elite drops made Mossback a likely win at about level 10 (about 8 hours) and Bramblehorn at about 21 (about 72 hours). Decisions 88 and 89 changed healing and character health since, so Hearthmeadow is solved like every other zone: Mossback moves from 25,225 to 23,416 health with 13% less attack, and Bramblehorn barely changes. Every boss is solved in the real fight code by `balanceaudit -mode boss -kinds elite -emblems vitality -boss-hours 8,72 -boss-heals 25`: first its attack (physical and magic scaled together) until a full-length fight eats 25 heals, counting a death as the whole cap, then its health until the build wins half the time. `tools/set_boss_targets.py` applies the committed result `tools/plans/boss_targets_2026_12_17.json`.

| Zone | Boss | Target | Level then | Health | Attack | Heals in a full fight | Win at target |
|---|---|---:|---:|---:|---:|---:|---:|
| Hearthmeadow | Mossback the Pantry Thief | 8 h | 11 | 25,225 → 23,416 | ×0.868 | 25.0 | 52% |
| Hearthmeadow | Bramblehorn | 72 h | 22 | 12,335 → 12,289 | ×1.009 | 24.8 | 53% |
| Ironroot Quarry | The Quarry King | 8 h | 11 | 32,802 → 24,830 | ×0.561 | 25.0 | 50% |
| Ironroot Quarry | The Deep Maw | 72 h | 21 | 32,516 → 12,157 | ×0.635 | 24.8 | 50% |
| Tideglass Coast | The Salt Leviathan | 8 h | 12 | 78,602 → 27,584 | ×0.398 | 24.8 | 50% |
| Tideglass Coast | The Glass Reaper | 72 h | 21 | 77,918 → 31,129 | ×0.353 | 25.0 | 50% |
| Thornwatch Marsh | The Bog Hydra | 8 h | 17 | 141,196 → 32,642 | ×0.326 | 24.8 | 50% |
| Thornwatch Marsh | The Thorn King | 72 h | 22 | 139,969 → 14,514 | ×0.368 | 24.9 | 51% |
| Sunken Archive | The Black Tome | 8 h | 24 | 255,050 → 40,396 | ×0.247 | 24.8 | 51% |
| Sunken Archive | The Drowned Librarian | 72 h | 27 | 252,832 → 42,207 | ×0.222 | 25.0 | 50% |
| Stormpeak Range | The Storm Crown | 8 h | 32 | 397,744 → 47,371 | ×0.206 | 25.0 | 60% |
| Stormpeak Range | The White Death | 72 h | 33 | 394,285 → 19,580 | ×0.228 | 25.0 | 73% |
| Obsidian Foundry | The World Anvil | 8 h | 42 | 648,906 → 56,043 | ×0.159 | 25.0 | 50% |
| Obsidian Foundry | The Cinder Emperor | 72 h | 43 | 643,264 → 57,562 | ×0.143 | 25.1 | 50% |
| Moonveil Necropolis | The Pale Regent | 8 h | 52 | 1,020,098 → 65,899 | ×0.152 | 25.0 | 52% |
| Moonveil Necropolis | The Moon Eater | 72 h | 52 | 1,011,228 → 67,559 | ×0.129 | 24.9 | 50% |
| Verdant Expanse | The Root King | 8 h | 64 | 1,627,458 → 83,282 | ×0.095 | 25.1 | 52% |
| Verdant Expanse | The Verdant Maw | 72 h | 64 | 1,613,306 → 33,379 | ×0.104 | 24.9 | 73% |
| Crystal Rift | The Crystal King | 8 h | 78 | 2,558,408 → 100,032 | ×0.072 | 25.0 | 68% |
| Crystal Rift | The Rift Sovereign | 72 h | 78 | 2,536,161 → 105,047 | ×0.065 | 25.1 | 50% |
| Voidborne Citadel | The Null Commander | 8 h | 86 | 4,039,779 → 106,553 | ×0.051 | 24.9 | 53% |
| Voidborne Citadel | The Void Herald | 72 h | 86 | 4,004,651 → 113,677 | ×0.046 | 24.9 | 50% |
| Astral Wastes | The Astral Devourer | 8 h | 95 | 6,416,490 → 117,604 | ×0.036 | 24.8 | 70% |
| Astral Wastes | The Last Star | 72 h | 95 | 6,360,694 → 122,919 | ×0.033 | 24.9 | 51% |

- **Combat levels slow down a lot in later zones,** so from Verdant Expanse on, 72 hours in the zone adds no level: both bosses are fought at the entry level, and the second is harder only through its own design.
- **A boss with a barrier has less health for the same difficulty** (Bramblehorn, The Thorn King, The White Death, The Verdant Maw): the barrier restores health during the fight.
- **"50%" means half the weapon kinds win.** A fight against the clock is nearly all-or-nothing for each weapon: at its target, two weapon kinds beat a boss almost every time and the other two almost never, usually daggers and, depending on the boss's magic resistance, staves. The emblem changes nothing. Some results land above 50% (up to 73%) because the median of four weapons jumps between steps.
- **Late bosses can have less health than the zone's elites.** Elites are fought without a time limit; a boss must fall within 5 minutes at the entry level. Their difficulty comes from damage and the clock instead.

## Rewards

Every win gives basic drops; equipment is rare.

- **Always:** 20–30 gold, 2–3 Pond Minnows, 2–3 tier-1 herbs, a 75% chance of 1–2 tier-2 herbs, and one **trophy**: "Pilfered Pantry Hoard" (Mossback) or "Bramblehorn Antler Shard" (Bramblehorn). Trophies only sell, for **30 gold** each.
- **Combat XP** as for any monster (218.4 and 228).
- **Equipment chance per win**, at the boss roll floor and decision 74's tier 3–4 range:

  | Boss | Item | Chance |
  |---|---|---:|
  | Mossback | Mossback Hood | 17% |
  | Mossback | Stolen Apron | 17% |
  | Mossback | Pantry Thief's Locket | 8.5% |
  | Mossback | Mossback's Gilded Earrings | 8.5% |
  | Mossback | **Any equipment** | **42.3%** |
  | Bramblehorn | Bramblehorn Greaves | 25% |
  | Bramblehorn | Antlered Ring | 12.5% |
  | Bramblehorn | Heartbriar Charm | 12.5% |
  | Bramblehorn | **Any equipment** | **42.6%** |

  Decision 117 put these on the same per-win curve as Ironroot (45%) and Tideglass (49%); they were 10% and 7%. Every item rolls separately, so a win can give more than one.

- **Bad-luck protection:** after **10 wins in a row** against the same boss with no equipment, the next win guarantees one of its items, chosen by the drop weights. Each boss keeps its own count, which resets when equipment drops. Losses don't count either way.
- **No first-kill bonus.**
- **Selling:** the shop now buys trophies (30 gold) and raw gathered materials (ore, logs, herbs, fish, gems, hides, fibre) at 2 gold × tier. The Inventory shows **Sell 1** and **Sell all** for those items.
- **Selling (decision 127):** the shop now buys everything except Emblems. Trophies scale with the zone: 30 and 40 gold in Hearthmeadow, up to 400 and 600 in Astral Wastes; Sigils sell for the zone's elite gold. See decision 127 for every price rule.

## Accurate win-chance estimate

Each boss card shows the chance of winning **with the current setup**, as a true probability.

- **Same fight, same inputs.** The estimate and the challenge build their inputs from one shared function and run the same fight code: gear rolls, attribute levels, potion bonuses, saved health, the equipped healing item with its available heals (the smaller of 30 and the number owned) and threshold, the boss and the time limit.
- **The only unknown is the fight seed,** which the challenge draws at random when it starts. So the true chance is the share of all seeds that win; the estimate measures it over **10,000 seeds** and shows it with its 95% range, for example "52% (51–53%)". Below 0.5% it reads "under 1%", above 99.5% "over 99%".
- **Stable and honest.** The estimate's seeds are derived from a hash of its inputs, so a refresh shows the same number, and any change (gear, levels, health, potions, healing stock, content version) gives a fresh estimate. The real fight seed is never shown in advance, so a player can't search for a winning one. Results are cached per input set.
- **Speed:** 10,000 fights take about 0.15 s across the server's cores.
- **Calibration test:** `TestBossWinEstimateIsCalibrated` sets up fights at about 25%, 50% and 75% and resolves 20,000 real random-seed fights for each. Estimated 21.0% / 52.5% / 72.8%, observed 21.6% / 52.4% / 72.8%, each inside its range.

## Zone unlocks

**Ironroot Quarry unlocks for a character after its first Bramblehorn win.** Each later zone will unlock the same way from the previous zone's final boss (`unlocks_zone_id`). A Farm start in a locked zone is refused with `battle_zone_locked`. The unlock is read from the character's won boss battles, so no new table was needed.

Combat XP is not rescaled: zone 2 with tier-1 gear still pays less XP per hour than Hearthmeadow and costs far more healing, so gear, not XP, decides when a player moves on.

## How it is built

- **Content (ad-system):** `boss_challenges.json` (rules, the Hearthmeadow Sigil and trophies, sell prices), the Sigil in each Hearthmeadow elite loot table, trophies and lowered equipment chances in the boss loot tables, the boss stat changes in `monsters.json`. The generator writes them and the validator checks them.
- **Server (ad-backend):**
  - `GET /v1/api/battle/bosses` lists each boss with Sigils held, wins, the bad-luck count, equipment chances and the win estimate (null while Combat runs).
  - `POST /v1/api/battle/bosses/challenge {monsterId}` (idempotent by request id) spends the Sigil and healing and credits gold, items, equipment, XP and health in one transaction.
  - `POST /v1/api/shop/sell {itemId, quantity}`; the shop catalogue also returns `sellPrices`.
  - Boss fights are stored as battles with a `boss:` request prefix and never occupy the one-off fight slot. Wins and the bad-luck count are read from them.
- **Client (ad-frontend):** a Zone bosses panel on the Combat page and its result window; Sell buttons in the Inventory.

## Later

- An animated replay of the fight (the events are already returned).
- Auto-challenge inside a Farm.
- Parties of 2–6 with the [co-op scaling and anti-carry rules](../catalogue/encounters/MONSTER_SYSTEM.md#6-elite-and-boss-co-op-model).
- Dungeons whose final room is a zone boss.
- Sigils and bosses for the other zones as they go live.

**Side finding, still open:** Combat only trains the equipped weapon's attribute, so Vitality, Wisdom, Luck and Agility (except for daggers) never level from Combat.
