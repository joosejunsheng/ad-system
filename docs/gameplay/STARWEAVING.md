# Starweaving

**Current implementation:** [Persistent nine-star system](STARWEAVING_IMPLEMENTATION.md) (decision 161). The draft sections below are historical; the server-backed ranked trees now replace the browser preview.

Written 2026-12-05 (Asia/Singapore). Confirmed parts are recorded as decision 25 in [DECISIONS.md](../DECISIONS.md). Names and numbers are proposals; the generated table is [catalogue/constellations.md](../catalogue/tables/constellations.md).

## Confirmed (user, 2026-12-05)

- Starweaving is a new skill, levelled 1–99 independently like every other skill.
- It trains like mining, woodcutting or fishing: studying a constellation is an ordinary idle action in the one action slot, with the same eight-hour limit and restart.
- Levelling Starweaving unlocks new constellations. Constellations give **permanent** bonuses to other skills that are trained by idling (e.g. efficiency or XP gain for mining, woodcutting, fishing).
- Starweaving is part of the first external playtest.

The original pitch described switching between constellations to customise bonuses. The user's later answer ("passive permanent") supersedes that: bonuses are kept, not swapped.

## Proposed rules (implemented in the prototype)

- **Study:** pick an unlocked constellation and study it. Each completed cycle gives Starweaving XP and charts one cycle of that constellation. No materials are used and nothing is produced.
- **Ranks:** every `cycles_per_rank` completed cycles of one constellation earns a rank, up to 5. Each rank permanently adds that constellation's `per_rank_percent` to its target skill. Progress is never lost.
- **Effects:**
  - `yield`: extra output per gathering cycle. It is paid out deterministically from the cumulative total (5% means 1 extra item per 20 cycles), so there is no randomness and retries cannot duplicate it.
  - `speed`: shorter cycles (seconds × (1 − bonus)).
  - `xp`: more XP per cycle (XP × (1 + bonus)), with fractions carried the same way.
- **Cap:** the total bonus for any one skill and effect is capped at 25%. The validator rejects content that could exceed it.
- **Snapshot:** a running action keeps the bonuses it started with. New ranks apply from the next start, which keeps settlement deterministic.
- **What it never touches:** instant crafting and enhancing rolls, item caps, enhancement attempts, success probabilities, and the eight-hour limit. Crafting and enhancing constellations speed up only their idle training. This keeps decisions 9, 10 and 16 intact.

## Proposed content

- 22 constellations: three at Starweaving level 1 (mining yield, woodcutting speed, fishing XP), then one at each later milestone (3, 6, 9, … 95). The six constellations of the removed tiers were dropped (decision 67).
- Targets cycle through herbalism, cooking, alchemy, crafting, enhancing, combat, mining, woodcutting and fishing.
- Higher constellations give more per rank (1.0% rising to 3.2%) and need more cycles per rank (120 rising to 1,120).
- Study cycles take 30–105 seconds and give 24–324 XP.
- The prototype loads the first two tiers: the three level-1 constellations and The Dewdrop Hare (herbalism yield, level 6).
- Proposed place name: Stargazer's Knoll.

## Open questions

- **Combat:** the pitch mentioned combat damage. The proposal gives combat XP and speed instead, because combat formulas are undecided and a damage bonus raises the power ceiling. Confirm or change this when combat is designed.
- **Stacking with the subscription:** stacking with the +5% XP and +5% speed subscription boost is multiplicative under this proposal. The combined effect should be modelled with the subscription numbers.
- **Balance:** cap size, rank count, cycles per rank and per-rank values are untested.
- **Selling the output:** whether Starweaving should also produce a tradable item (e.g. star charts) for the marketplace.

## Cumulative benefits proposal (2026-12-20)

The founder explicitly confirmed that every node can eventually be maxed and all earned bonuses accumulate permanently (decision 158). See [ranked benefits and full-completion totals](STARWEAVING_BENEFITS.md) for the proposed replacement benefit package, level-99 handling and completion rewards. Its numbers and gates remain unapproved; draft 2 above and the browser preview have not been rebuilt.

### Combat revision (2026-12-20)

The founder requested damage in place of Combat gold/material buffs (decision 160). The [current benefits proposal](STARWEAVING_BENEFITS.md#combat-experience-and-damage) now uses Weapon XP, Relic XP and Might branches. Earlier Spoils and no-combat-power text above is superseded in direction; +5% damage is proposed balance only. The browser preview remains unchanged.
