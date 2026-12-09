# Skill progression and item economy

## Independent level caps

Every skill has its own XP counter and levels 1–150: mining, woodcutting, fishing, cooking, herbalism, alchemy, crafting, enhancing, and combat. A character may be mining 150 and crafting 12. No total-level budget limits either skill. Combat is also independently capped at 150 in this proposal.

The 26 content milestones are levels 1, 6, 12, 18, …, 144, 150. Intermediate levels still exist and can improve skill outcomes even when they do not unlock a new material. Each resource has an explicit skill requirement. Equipment requires combat level to equip; recipes require crafting level; enhancement requires enhancing level. Ownership alone does not satisfy those requirements.

`data/content/xp_curve.json` contains all 150 cumulative thresholds. The provisional curve is `round(100 * (level - 1)^2.4)`, independently applied to each skill. It is intentionally labelled unbalanced: action XP and costs must be simulated before committing to time-to-level. It is not a promise that reaching 150 takes a particular number of days. No prestige or levels above 150 are currently planned.

## Action sources

Mining yields ore; woodcutting yields logs; fishing yields fish; herbalism yields herbs or fibres. Cooking and alchemy are proposed timed primary actions that convert ingredients to food/potions and grant their own XP. Refining bars, tanning leather, weaving cloth, preparing practice materials, making equipment, and applying enhancements are proposed instant inventory transactions. Only separate idle practice grants crafting/enhancing XP.

Gems and hides initially come from boss material caches; add ordinary-enemy sources before making world-boss scheduling the only practical way to progress. This is an explicit unresolved distribution task. Gems, hides, fibres, bars, leather, and cloth are resource families, not additional independent skills. If new skills are added later, each must also cap at 150 under the user's rule.

Practice materials are made from readily gathered ore, wood, and herbs. They require no boss gem, preventing a boss-dependent training loop. Every practice action consumes one material. No current recipe takes its own output as an input.

## Proposed item math

All quantities are integer stat units; their effect on combat is not yet balanced. Every equipment template defines baseline initial minimum `a`, initial maximum `b`, absolute cap `c`, and an attempt allowance. Always `1 <= a <= b <= c`.

For crafting level `L`, define `u = (L - 1) / 149`, in [0,1]. Check recipe eligibility first. The adjusted minimum is `floor(a + 0.5*u*(b-a))`. Sample a uniform integer from that minimum through `b`; with probability `u`, sample twice and use the higher result. Thus higher crafting skill improves the floor and distribution but never exceeds `b`. The absolute cap `c` includes all enhancements; it is not added on top of the roll.

For enhancement, check required enhancing level, remaining attempts, materials, ownership, and any improvable stats before accepting. Proposed success probability is `0.55 + 0.40*u` using enhancing level. On success, choose an integer gain between `max(1,floor(0.02*c))` and `max(1,floor((0.04+0.04*u)*c))`; clamp the result to `c`. Both successes and failures consume one attempt and the stated materials. These numbers are placeholders, not confirmed odds.

Normal gear has 3–7 attempts by tier; hidden weapons have 4–8. No reset item exists in the initial design. Item caps prevent enhancement from escalating indefinitely. A high initial roll can still fall below the cap after all attempts. A fully capped single-stat item cannot accept a meaningless paid/material-consuming attempt.

## Consumables

Food restores a proposed fixed amount of health; battle timing and automatic thresholds remain open. Potions alternate attack, defence, gathering yield, and healing effects by tier. Only the highest active bonus of a given effect applies; different effects and subscription stacking need explicit final rules. Potions do not change equipment's permanent recorded stats or caps. Runtime validation must prevent consumption duplication.

## Recipe acquisition

Basic recipes unlock at the required skill level. Some tier-4+ staves/amulets and selected equipment tiers require boss blueprints. A blueprint comes from the preceding-tier boss, so the crafted equipment is not needed to acquire its own recipe. A boss has a proposed 5% chance of one blueprint, selected uniformly from its pool—not an independent 5% roll for every recipe. Hidden weapons cannot be crafted. Whether blueprints are tradable is still open; do not assume it from the output's policy.

## Binding and cash trade permissions

Confirmed: selected strong weapons/equipment are untradable unless a special cash-purchased item makes them tradable. Proposed scope: tier-21+ crafted gear and every hidden weapon are initially bound but eligible for a Trade Writ. Earlier crafted gear is freely tradable. There is no confirmed permanently bound item category yet.

Proposed Trade Writ lifecycle:
1. Purchase a nontradable Trade Writ through a future payment system; no price is set.
2. Consume it on one eligible owned item to mark that item as allowed one completed transfer.
3. List, directly trade, or transfer that instance through a commission delivery. An item cannot be simultaneously reserved in multiple systems.
4. An actual ownership transfer consumes permission and binds the item to the recipient. A cancelled or expired listing leaves permission on the same item.
5. Another transfer requires another writ. Writs never change stats, restore attempts, or waive equip requirements.

For a commissioned bound craft, the proposal requires the customer to supply the writ before execution; it is consumed in the atomic delivery and the result binds to the customer. Do not create an output in a crafter's inventory that bypasses this rule. Refunds, chargebacks, and failed payment fulfilment require transactional handling before implementation; no actual payments are part of these files.

This is a proposed one-transfer policy, not a confirmed interpretation of permanent unlock. If permanent tradability is selected later, update this lifecycle and the data together.

## Monetisation effects

The optional subscription is provisionally +5% XP and +5% action speed, identical eight-hour limits, and identical probabilities at equal skills. Combined XP per hour can be 1.05 × 1.05 = 1.1025 of baseline. Paid trade permission introduces an additional economic advantage/access channel and must not be described as cosmetics-only monetisation. Price, supply, eligibility breadth, and any free acquisition route remain open. The user's requested paid mechanic is recorded; no alternative acquisition route is assumed.

## Content staging

The catalogue's 13 regions and 26 tiers support long-term expansion. Proposed playtest activation: first region and tiers 1–2, with nearby gathering locations and sufficient starter materials. Runtime level caps remain 150 per skill, but higher-tier content is not presumed active. The initial test is a loop validation, not a promise that all mastery tiers are playable.
