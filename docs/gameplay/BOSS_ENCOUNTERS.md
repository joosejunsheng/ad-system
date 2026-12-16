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

This fills the "5-minute Boss Expedition" row of [MONSTER_SYSTEM §10](../catalogue/encounters/MONSTER_SYSTEM.md). Only Hearthmeadow is configured (`boss_challenges.json`); other zones get Sigils and challenges when they go live.

## The loop: farm elites → earn Sigils → challenge bosses

1. **First Mossback entry, then Sigils.** A character's first won Hearthmeadow elite guarantees a **Hearthmeadow Boss Sigil** when that Farm settles, so the first Mossback attempt is not RNG-gated. The guarantee is owner-scoped and recorded atomically with the Farm settlement; a random Sigil from that same Farm satisfies it rather than adding a duplicate. After that first entry, each elite win has the normal **5%** Sigil chance. At decision 73's elite rate that is about 1–2 later Sigils per 8-hour run. A character holds at most **5** per zone; drops beyond that are not created when the run settles.
2. **Challenge.** The Combat page lists the zone's bosses. A challenge spends one Sigil and the server works out the whole fight immediately, with the equipped gear and healing item and a fight seed it draws at that moment. The result window shows the outcome, both health bars, heals used and the rewards.
3. **Fight rules.**
   - At most **30 heals**, from the equipped healing item, at its heal threshold; heals used come out of the Inventory.
   - A **5-minute** limit; running out of time is a loss.
   - Health starts from saved Combat health, which recovers 4% of max Health per minute outside Combat (decision 77), and is saved afterwards. A challenge needs health above 0. There is no rest during the fight.
   - Gear, attribute levels and potion bonuses are those of the moment the challenge starts.
4. **Activity slot.** A challenge is refused while a Combat run is going; the panel offers **Stop Combat** instead. (The run's health and healing stock are only known once it settles, so this keeps the estimate exact.) Gathering and cooking keep running during a challenge.
5. **Losing.** The Sigil and the healing used are spent. Nothing is refunded and nothing else is lost.

## Boss size: a damage check

With 30 heals nobody runs out of healing before the 5 minutes are up, so a fight is decided by dealing enough damage in time. Boss stats are set in `monsters.json`:

| Boss | Max HP | Defense | Magic resistance | Change from the catalogue |
|---|---:|---:|---:|---|
| Mossback the Pantry Thief | 25,225 | 175 | 193 | HP ×1.79 (decision 79) |
| Bramblehorn | 12,335 | 248 | 210 | HP ×0.88, magic resistance 166 → 210 (decision 79) |

Raising Bramblehorn's magic resistance narrows its staff weakness, so swords, bows and staves need similar levels.

**Level where a win becomes likely (50%+)**, with the weapon's attribute as the only one raised (decision 79):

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

## Rewards

Every win gives basic drops; equipment is rare.

- **Always:** 20–30 gold, 2–3 Pond Minnows, 2–3 tier-1 herbs, a 75% chance of 1–2 tier-2 herbs, and one **trophy**: "Pilfered Pantry Hoard" (Mossback) or "Bramblehorn Antler Shard" (Bramblehorn). Trophies only sell, for **30 gold** each.
- **Combat XP** as for any monster (218.4 and 228).
- **Equipment chance per win**, at the boss roll floor and decision 74's tier 3–4 range:

  | Boss | Item | Chance |
  |---|---|---:|
  | Mossback | Mossback Hood | 3% |
  | Mossback | Stolen Apron | 3% |
  | Mossback | Pantry Thief's Locket | 2% |
  | Mossback | Mossback's Gilded Earrings | 2% |
  | Mossback | **Any equipment** | **10%** |
  | Bramblehorn | Bramblehorn Greaves | 3% |
  | Bramblehorn | Antlered Ring | 2% |
  | Bramblehorn | Heartbriar Charm | 2% |
  | Bramblehorn | **Any equipment** | **7%** |

- **Bad-luck protection:** after **10 wins in a row** against the same boss with no equipment, the next win guarantees one of its items, chosen by the drop weights. Each boss keeps its own count, which resets when equipment drops. Losses don't count either way.
- **No first-kill bonus.**
- **Selling:** the shop now buys trophies (30 gold) and raw gathered materials (ore, logs, herbs, fish, gems, hides, fibre) at 2 gold × tier. The Inventory shows **Sell 1** and **Sell all** for those items.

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
