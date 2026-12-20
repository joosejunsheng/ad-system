# Idle fantasy MMO product requirements

Current consolidated requirements, 2026-12-21 (Asia/Singapore). Confirmed behaviour is distinguished from future scope and implementation tuning in the current decisions and contracts.

## Vision and audience

A persistent fantasy RPG for players who want meaningful progress without continuous attention. Players choose one action, leave for up to eight hours, return to inspect rewards, manage equipment or trading, read a conversation, and choose their next action. Deep interconnected skills and a player economy are the first priority; story and cooperative activities follow together.

RuneScape inspires skill connections and long-term goals; Genshin inspires characters and regional mysteries; IdleMMO inspires the idle interface and asynchronous experience. Use original names, lore, and assets.

## Platforms and production

Desktop web browser first, mobile later. One creator with AI assistance, including generated graphics. No fixed budget or date. Catalogue volume is not launch scope. Prefer reusable content tools and a small, complete playable loop before broad implementation.

## Independent progression

Mining, woodcutting, fishing, cooking, herbalism, alchemy, smelting, crafting, enhancing and starweaving each independently span levels 1–99. Smelting refines a bar from a few pieces of the same-tier ore; it has no alloy recipes. The latest combat design uses seven independent primary-attribute skill tracks (Strength, Agility, Dexterity, Intelligence, Vitality, Wisdom and Luck), also 1–99; these are not a shared character level. Non-combat skills use the skilling XP curve; combat attributes use the separate faster combat curve. Trained XP stops at the corresponding level-99 threshold. Starweaving (added 2026-12-05) trains like gathering and grants permanent, capped bonuses to other idle-trained skills; see [gameplay/STARWEAVING.md](gameplay/STARWEAVING.md). Characters can eventually learn everything. There is no fixed class; equipment selects combat style. Every content requirement names its skill, rather than using an ambiguous player level.

Newcomers follow the same progression as veterans without special catch-up bonuses. Permanent chapters and a stable power ceiling allow eventual access to the same content. Additional regions should not automatically raise that ceiling.

## Idle actions

Exactly one repeatable primary action runs at a time, for no more than eight hours per explicit start. Browser closure does not stop eligible progress. Reconnect does not reset the allowance. Supplies, defeat, or the elapsed limit can stop an action. A stopped session does not bank unused time for a future action. No multi-activity queue in the first playtest.

Server time and stored action state govern rewards. Replayed requests cannot duplicate rewards or inventory changes. Report rewards, costs, elapsed time, and why the action stopped.

## Combat

Automatic repeated encounters (combat Farms) use selected gear and food and follow the same eight-hour limit as every other action. Defeat stops combat without equipment loss. The latest authoritative contract is [gameplay/COMBAT_SYSTEM_DESIGN.md](gameplay/COMBAT_SYSTEM_DESIGN.md): seven independent attribute tracks start at level 1 and currently cap at 99; Melee, Ranged and Magic are the only damage channels; weapon affinity trains one attribute and relics train Vitality/Wisdom/Luck. The Go package derives stats, resolves seeded attacks and simulates deterministic PvE encounters, with all balance values configurable. The Go backend persists character equipment, health, healing supplies, catalog loot and attribute XP. Hunts draw deterministic zone encounters from frozen run rules; defeat ends the hunt. All twelve combat zones have internal progression-gated activation. The final supplied monster catalog and World Boss contract live in [catalogue/encounters/README.md](catalogue/encounters/README.md); only explicitly activated content appears in a playtest.

## Crafting and enhancing

Equipment crafting is instant and consumes materials. Tiers 1–6 use fixed fallback profiles; tiers 7–20 use disclosed specialist/masterwork ranges and compatible attribute selection. Existing recipe and equipment IDs are retained. See [equipment crafting](gameplay/EQUIPMENT_CRAFTING.md). Crafting skill raises the floor and improves odds while respecting the template's absolute caps.

Enhancing is instant, consumes materials, and uses a limited item attempt. Failures also use an attempt and never destroy equipment. Higher enhancing skill improves success and gains within the same absolute caps. An exhausted item may remain below its maximum.

Only material-consuming idle training awards crafting/enhancing XP. Instant item production and enhancement grant no XP for these skills. This prevents instant bulk production from bypassing their idle progression.

Display material costs, skill requirements, current possible rolls, absolute caps, remaining attempts, and enhancement probability before commitment. Exact distributions are proposed in the progression document, not production-balanced values.

## Resources and recipes

Each family has 20 milestone entries in the initial catalogue. Each entry has a stable ID, level, location, output/use, and action or recipe reference.

Some equipment recipes are known automatically at the required crafting level; others need an acquired blueprint. Recipes must be obtainable without already owning their own output. Hidden boss weapons have boss-drop sources and are not ordinary crafts.

## Economy

First playtest: player marketplace with listings for gold. Later: direct trades and crafting commissions. A commission customer provides materials and a negotiated fee, sees the crafter's possible outcomes, and accepts random output. Reserve all inputs; deliver output and fee atomically. Expiry, cancellation, fees, and binding checks must be explicit.

Some strong gear begins bound and requires a cash-purchased special item to become tradable. The proposed Trade Writ permits one completed transfer and rebinds afterward. This is an economic access feature, not merely cosmetic; retain it as an explicit exception to the earlier monetisation policy. Prices and paid acquisition are out of the first playtest.

## Story

Conversations and quests in cosy high fantasy with growing mysteries, monsters, and original deities. Ordinary skilling and combat advance objectives. Three-year narrative architecture supports approximately 78 fortnightly releases and further sagas. All chapters remain accessible. A journal, recaps, and prerequisite tracking support players at different stages.

Final storyline, named gods, and chapter scripts are not yet approved. Content names in the catalogue are world-building proposals, not locked canon.

## Multiplayer

Shared economy and persistent identity create the initial MMO connection. Core story is solo-friendly; selected advanced goals can benefit from or require cooperation. Guild bosses and member-funded construction follow the first playtest. Leader-scheduled guild activity is an eventual requirement; an idle-friendly enrolment/contribution window is proposed.

The final supplied World Boss contract uses two public-map events per UTC day (`00:00` and `12:00`), five weighted tiers and four named bosses. World Boss gameplay is not implemented. Worldbreaker is intended to be the strongest World Boss. Hidden equipment drops encourage discovery without making a rare drop a mandatory story gate.

## Presentation

Readable IdleMMO-inspired panels with original, more polished/cooler graphics. Prioritise item silhouettes, region illustrations, NPC portraits, and coherent monster art. AI assets need a shared art guide and review. No cinematics or full voice acting in scope.

Home defaults to Sanctuary, with Now, Next Goal and an explicitly in-development World Boss card. Satchel and equipment management belong in a separate Inventory view, rather than permanent home panels . Skill activities are reached through Explore or skill navigation. The running activity remains visible across views.

## Monetisation

Cosmetics; optional subscription with provisional +5% XP and +5% action speed; paid trade-unlock consumables for designated powerful gear. Same eight-hour cap, stat caps, attempt counts, and equal-skill crafting/enhancing probabilities for subscribers and free players.

If both boosts multiply, XP per hour can rise by 10.25%, not 5%. Model this combined effect. Trade Writs must not add stats, reroll outcomes, restore attempts, or bypass equip-level requirements under the proposal.

## Milestones

1. Internal proof: persistent action, gathering/consumption, combat, equipment, and one conversation.
2. External playtest: one region, ten non-combat skills (including Smelting and Starweaving) plus combat with a narrow tier selection, quest chain, instant crafting/enhancing, and marketplace.
3. Economy expansion: direct trades, commissions, resource sinks, anti-duplication controls.
4. Social expansion: guilds, bosses, projects, broader world-boss rollout.
5. Release readiness: onboarding, support tools, economy simulation, content reserve, and validated production speed.
6. Live service: permanent fortnightly story releases and gradual catalogue activation.

## Success and acceptance

Primary signals are voluntary return over a week and curiosity about the next story chapter. Track next-day/seven-day return, action restarts, quest completion, chapter continuation, and qualitative reasons for leaving. Targets require a defined playtest cohort.

Acceptance requirements:
- Every skill independently supports levels 1–99 with its own XP.
- No action exceeds eight hours without an explicit restart.
- Retry/reconnect cannot duplicate rewards, crafts, trades, or attempts.
- Insufficient supplies/defeat stop actions correctly.
- Item rolls and enhancements never exceed caps.
- Every attempted enhancement decrements one remaining slot.
- Instant crafting/enhancing grants no corresponding training XP.
- Required recipes and skill levels are checked on the server.
- Bound items cannot be listed, transferred, or commissioned to another owner without an authorised binding path.
- Boss loot eligibility and per-encounter rewards are recorded exactly once.
- Story survives reconnect and remains available after newer releases.
- Generated content references resolve and all progression requirements fit 1–99.
