# Starweaving: comparative research and lifetime design

2026-12-20 (Asia/Singapore). Product design recommendation, **not approved balance or implementation**. Read alongside [Starweaving draft 2](../gameplay/STARWEAVING.md) and decision 157. Existing preview and canonical data are unchanged.

## Recommendation

Keep the star trees: invest idle time, permanently light nodes, and eventually complete every branch. Make the order of investment meaningful. Give early study a useful return, put a finite ceiling on economic acceleration, and use later mastery for collections, identity and new activities rather than endlessly multiplying stats.

The product promise is: **“Study tonight; become permanently better at the things you enjoy.”** Passive describes the benefit, not a second training slot. Study still occupies the one primary action and stops after eight hours.

## What comparable games actually do

These systems are related but not interchangeable. Research below describes specific systems, not every edition or mode of each game. Recommendations are design inferences, not proven retention effects.

| Game / system | Observed model | Transfer to Aetherdungeon | Limit |
|---|---|---|---|
| Melvor Idle / reworked Astrology | Studying supports constellation progression; Stardust upgrades fixed modifiers that remain permanently active. | Closest reference for investing idle time into lasting cross-skill benefits. Fixed purchases make progress legible. | Do not copy old reroll guides or add redundant dust currencies when star XP already pays for nodes. |
| RuneScape 3 / Archaeology relic powers | Relics unlock passive powers; only three can be active, constrained by monolith energy, with a switching cost. | Thematic discoveries and useful milestone rewards. | Permanent ownership is different from every bonus being permanently active. Its loadout restriction conflicts with our confirmed direction. This is RS3, not Old School RuneScape. |
| WoW Classic / original level-60 talents | Three class trees, 51 points earned from levels 10–60, with paid resets. | Readable branches, prerequisites and notable nodes create anticipation. | Scarce talent points create exclusive builds. Our eventual completion creates priorities; do not promise permanent build diversity. Classic is not offline study training. |
| EVE Online / skill training | Skills train in real time while offline; prerequisites and training estimates support planning. | Clear duration, prerequisites and progress that survives logout. | Do not import its long queue or concurrent play/training model into our one-slot, eight-hour contract. |
| Guild Wars 2 / Masteries | Post-level-cap tracks give lasting account-wide capabilities, supported by experience and content achievements. | Best endgame reference: unlock new interactions and goals without repeatedly raising basic stats. | Our progress remains character-scoped; account-wide unlocks and active exploration mechanics are not implicit requirements. |

Sources: Melvor's [v1.1 release-note mirror](https://www.tuxdb.com/game/8765%26gamenews%3D1%26bdate%3D1666069258) describes the Astrology rework; its [current community database](https://melvoridle.wiki/skills/astrology) lists progression. The original wiki was inaccessible during research, so no exact current Melvor balance values are adopted. RuneScape's [relic power reference](https://runescape.wiki/w/Relic_powers) documents slots and energy. Blizzard's [Classic primer](https://worldofwarcraft.blizzard.com/en-us/news/23090134/wow-classic-primer-for-new-players) documents talent allocation and resets. CCP's [skill training](https://support.eveonline.com/hc/en-us/articles/203217062-Skill-Training) and [requirements](https://support.eveonline.com/hc/en-us/articles/203280421-Skill-Requirements) explain offline training and estimates. ArenaNet's [Mastery design article](https://www.guildwars2.com/en/news/reimagining-progression-the-mastery-system/) establishes the endgame philosophy; the [current Mastery reference](https://wiki.guildwars2.com/wiki/Mastery_tracks) describes training and permanent acquisition. The ArenaNet article is historical design context, not current release instructions.

## Problems to resolve in draft 2

1. **Most of the skill lacks a reward plan.** The last ring unlocks at 50, while 99 is approximately 6,061 study hours under the best-tier baseline. At eight earned hours per day that is roughly 758 days; at sixteen it is 379 days. Other activities compete for those hours. These are illustrations, not a simulation of the proposed stars: fixed 30-second actions and their XP rates still need a precise mapping to the shared curve. The draft's 1,300-hour tree total and level-50 timing cannot establish the real completion date.
2. **Speed and output compound.** A 16% duration reduction means 19.05% more cycles/hour. With 10% extra output, throughput is approximately 1.10 / 0.84 = 1.3095, or 31% higher before finds and capstones. The 25% per-effect cap is not a 25% economic cap. “Faster” must distinguish action rate from duration reduction; subscription wording currently needs reconciliation too.
3. **XP branches expire at mastery.** XP stops at 99. A combat tree dominated by XP loses most of its purpose after the trained attributes are mastered. Extra XP must not secretly become stats, gold, or uncapped levels.
4. **Next-tier finds can bypass progression.** Heron and Heartwood need target-skill level, region and active-content checks, plus an explicit top-tier fallback. Prefer same-tier bonuses initially.
5. **Starward creates feedback.** Awarding Starweaving XP from boosted target-skill XP can accelerate the accelerator. Defer it in the first playable version; if retained later, define eligible base XP, stop at 99, exclude recursively awarded XP, and simulate its effect.
6. **Sixteen near-identical nodes may feel like bookkeeping.** Every star needs a distinct notable effect and clear payoff. More nodes are not automatically more depth.

## Proposed lifetime structure

| Stage | Player goal | Recommended reward design |
|---|---|---|
| First session | Understand the exchange of study time for lasting benefit | First small node within 1–2 study hours; at least one understandable improvement during the first eight-hour session. Show the next session's expected gain. These are experience targets to tune, not final prices. |
| Early / middle game | Improve a favourite activity, then diversify | Keep Swiftness, Bounty and Insight. Early nodes are efficient; successive purchases have diminishing marginal returns. Unlock depth through Starweaving plus relevant target-skill progress so studying alone cannot prepare every future tier. |
| Advanced progression | Complete a recognisable skill identity | Let level 50 represent a first completed constellation, with later optional mastery chapters at proposed levels 65, 80 and 95. Reserve their rewards for bounded utility and collections. Avoid moving an already-earned capstone behind a new gate. |
| Level 99 | Celebrate a finished skill | A visible mastered sky, title and Sanctuary ornament; retain all purchased benefits. Finalise any gameplay mastery buff separately against the shared power budget. Never imply that the existing placeholder already provides one. |
| After 99 / expansions | Discover new permanent goals | Add finite regional study projects tied to permanent stories, with their own capped progress and cosmetic/lore rewards. Skill XP remains capped; completed projects cannot bank currency for unreleased trees. No reset or recurring attendance requirement. |

Keep existing capstones available at a useful midgame horizon rather than pushing all satisfaction to a multi-year endpoint. Level 99 is a completion goal, not the first time the skill becomes useful. The four-star preview remains the initial implementation slice; later stars do not expand the first region or activate future tiers.

For target skills at 99, retain XP nodes as earned history and show them as complete. Proposed endgame extensions add independent collection milestones; they do not convert discarded XP into tradable output. For Combat, a mastered attribute receives no overflow redistribution. A character can still benefit when training another unmastered attribute. When all attributes are mastered, Combat's long-term rewards become existing bounded spoils plus cosmetic feats and permanent encounter lore. No damage, defence or combat-speed nodes are introduced.

## Balance contract to test

Use an initial **candidate** gathering budget of at most 10% duration reduction and 10% expected extra ordinary output across the completed base tree, including proc and capstone output. Together these imply about 22.2% more ordinary output/hour. This is a test candidate, not a replacement for approved rules. XP gets a separate budget; bonus gems and gold need value-weighted accounting beyond item counts. Calculate every combination with subscriptions, equipment, mastery and future pets before adopting a final cap.

Prefer deterministic core gains with one memorable chance effect per star. Chance cards show probability and average value. Define whether double/triple effects add or multiply and what they apply to; an initial additive extra-base-reward rule avoids accidental multiplicative jackpots. Resource refunds never refund more than the inputs actually consumed.

Study must compete with using the skill. If study takes S hours and grants relative throughput gain b, the incremental benefit repays the forgone base output after roughly S/b hours of subsequent use. Eight study hours buying 5% gives a 160-hour payback, ignoring unlocks and other rewards. This makes a small-looking bonus meaningful but also exposes why “finish all study before playing” can become an optimal, dull opening. Compare each marginal node to the next useful activity rather than judging only full-tree totals.

Protect existing boundaries: no instant craft/enhance roll improvements, item-cap increases, extra enhancement attempts, gear-drop changes, sigil/trophy bonuses, automatic restarts or longer offline limits. Smelting's instant production stays outside this system; any future idle training bonus applies only to an explicitly implemented training action. Cooking, Alchemy and Crafting training should be evaluated separately because saved ingredients change material demand.

## Product and delivery requirements

The sky overview should answer: which activity benefits, how much progress is saved, and what is affordable next? A node card shows prerequisites, study-time estimate, exact benefit and when it activates. Label spendable star XP distinctly from unspent skill progression. Show the effect on a normal eight-hour run, with estimates clearly marked. The away summary groups bonus output and XP; it should not replay thousands of proc animations.

1. **Specify and simulate:** define exact study XP rates, node stacking, level gates, top-tier fallbacks and all mastery behaviour. Compare no study, study-first, one-star focus and mixed play at 8/16/24 earned hours per day, including subscription cases. Measure calendar time, ordinary output, gold, ingredient consumption and level-99 dead ends. No simulation has been run in this research task.
2. **Build one vertical slice:** server-persisted Fishing study, purchases, restart/snapshot behaviour and offline settlement. Verify retries, concurrent purchases, insufficient currency, eight-hour boundary, XP cap, capped stars, inactive tiers and no bonus duplication. Browser preview state is not progression to migrate as earned rewards.
3. **Expand the initial four stars:** after the slice passes, add Mining, Woodcutting and Combat using the same rules. Verify attribute split, no-relic behaviour and mastered attributes. Keep baseline boss accessibility independent of mandatory Starweaving investment.
4. **Evaluate playtest:** measure first purchase time, study share, branch order, mixed-play return, comprehension and reported regret. Inspect whether players abandon their preferred activity to study exclusively. Set numeric acceptance targets after obtaining a baseline; do not claim retention gains from competitor features alone.
5. **Extend only with evidence:** production stars, later mastery chapters and permanent regional projects follow economy and progression checks. Give every expansion an explicit finite reward budget; preserve previous purchases and disclose balance revisions with migration/compensation rules.

The next decision is the base-tree reward budget and desired first-capstone horizon. Exact costs should follow simulation of that experience. This report does not change the existing development milestone, decision 157, generated content or runtime.
