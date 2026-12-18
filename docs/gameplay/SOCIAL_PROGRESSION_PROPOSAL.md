# Aetherdungeon: friends, hunts and a shared world

Design proposal, not implemented or scheduled. The requested direction is a friends system and one personal regional Sigil per participant in a party zone-boss attempt. The pilot, settlement details, locations and rewards below are recommendations, not approved balance or new story canon.

## The experience

A friend leaves you an invitation before work. You come home, settle your Tideglass Farm, inspect the party estimate and commit your Sigil. Your friend need not log in again. Tomorrow both of you can read the same fight report, but each sees their own costs, trophy and equipment roll. Later you recognise a third name on the market: the cook who fulfilled your expedition's order. At endgame the three names appear together in a guild hall's expedition journal. The point of each system is to give players a reason to remember one another, not another daily task.

## Party boss flow (decision 111; design, not yet playable)

1. **Challenge → Solo or Party.** Opening the selector costs nothing. Solo keeps the existing personal challenge. Party offers Create or Join; friendship is not a prerequisite.
2. **Create / Join.** Create picks Public (listed under open parties for this boss) or Private (unlisted, join by code). Join offers the public list and a private-code field. Show the boss and occupied slots before joining. Personal zone and boss prerequisites still apply; lacking a Sigil prevents Ready, not lobby membership.
3. **Party lobby.** Create or join opens the Party page. A Party sidebar item returns to it without leaving the group; outside a group it opens the finder. Show leader, boss, roster and each member’s status: Not ready, Ready, or No [zone] Sigil. All members see a missing Sigil, not inventory quantities. The leader can kick before launch. Leave Party releases any reservation and returns that player to Solo / Party selection.
4. **Last Ready → fight.** Everyone, including the leader, must press Ready. Once the party meets its minimum size and all current members are ready, start once, spend one matching Sigil per member and take connected clients to the same fight. There is no extra leader Start button. Lock the roster; no kick, substitution or late join during the encounter. Each character deals and takes damage using their own stats, gear, health and healing against one shared boss HP pool. Reconnecting opens the current fight or its saved result.
5. **Fight → summary → same party.** Show the outcome, damage dealt/taken, healing used and personal rewards. Back to Party retains the group and clears Ready for every member. Recheck Sigils before the next attempt; spending the last one changes that member’s status to No Sigil. No automatic rematch or charge.

Recommended lobby safeguards: a join, leave, kick or target change clears existing Ready commitments; removing the last unready player must not launch a fight. Hide full/in-combat parties from the open list; never publish private codes. If the leader leaves a lobby, offer leadership to a remaining member or disband an empty party. Detailed targeting, party balance and progression credit still require separate acceptance.

## Suggested internal pilot: one Mossback duo, public and private

**Friends.** Add by character handle or shareable friend code, never by account email. Request, accept, decline, cancel, unfriend and block. In Sanctuary show accepted friends with two useful actions: *Invite to hunt* and *View last shared hunt*. Allow invitations while offline, expiry and opt-out. A block silently prevents search-by-code contact, pending requests and future invites. No exact last-seen timestamp, public inventory, unsolicited DMs, referral bonus, friend gifts or mandatory daily interactions. A hunter can just keep playing solo.

**Entry and consent.** A member needs a matching Sigil to ready, not to join. Show the food commitment, win estimate and contribution rule before Ready. Nobody can pay for a guest. Lobby membership is free and does not stop a Farm. Proposed: reserve the Sigil and agreed healing stock on Ready; release them on Unready, departure, kick or expiry. A changed roster requires fresh consent.

**Offline resolution.** Launch on the last Ready. Snapshot combat stats and saved health under the same server rules as a solo challenge; show what will invalidate an earlier Ready (changed equipment/health/supplies, new combat or another party). Recheck at launch; if the preview inputs changed, require reconfirmation rather than silently using worse odds. Allow ordinary noncombat skilling to continue. No second Farm, no automatic repeat, no online attendance requirement. An expired/cancelled lobby spends nothing. On actual start debit one reserved Sigil per hunter atomically. On a resolved loss or timeout everyone pays entry and used healing, not unused healing. Server interruption resumes or replays the same attempt; no second debit or reroll.

**Rewards and progression.** Use individual rolls capped at the solo reward and the catalogue's 60%-of-equal-share damage rule. Show eligibility in plain language before spending, and explain misses in the report; this is not a last-hit contest. Pilot recommendation: each qualifying winner gets the ordinary trophy, one personal equipment roll, personal pity update and ordinary clear credit, including prerequisite progress. A nonqualifying participant gets no loot, pity advance or progression credit. A party wipe is not a personal dry win. No party power bonus or exclusive progression gear. Start with the catalogue's party scaling as the candidate, not as validated multiplayer balance. Test the HP, Slam/Nova target policy, Wound, personal healing and damage share for each weapon style before extending beyond duos. Keep the accepted solo profiles untouched. Don't introduce a healer role under a damage-only eligibility rule.

## What grows with the player

| Stage | Activity | A concrete reason to return |
|---|---|---|
| Early: Hearthmeadow | Find a friend, take on Mossback together, save the hunt in a Sanctuary journal. | The journal shows the first win together, not just the last loot drop. No attendance streak to lose. |
| Middle: Ironroot and Tideglass | Add private rematches and regional **Field Notes**. A page might need an Ironroot ore sample, a cooked ration and a Quarry King observation. Each can finish a page alone; friends can reveal optional lore or decorate a shared page together. | A miner, cook and fighter have different things to offer without inventing fixed classes. Use normal actions; no free second activity or early zone access. |
| Late: established market and specialists | **Expedition orders.** A party posts a shopping list before its next hunt. Start with links to ordinary tradable market listings. Once commissions exist, a customer can supply materials and a fee for a permitted craft with disclosed outcome ranges. | A trusted crafter gets repeat customers. Keep this off the friends pilot: no gifts as a shortcut around binding, no commission XP merely for clicking craft. |
| Late: guilds | **Restore the Tideglass beacon.** Gatherers supply timber and ore, smelters refine fittings, hunters record sightings. Leaders open a contribution window; the finished landmark adds a guild map, expedition records and visual upgrades. | Someone who logs in after the fighters still sees where their contribution went. Use separate renewable objectives, not confiscated boss trophies or compulsory donations for a permanent stat buff. |
| Endgame: mastered builds | **Expedition chapters.** A guild chooses a route such as quarry survey → coastal resupply → optional guild boss. Members take separate legs at different times. Veterans can return to early zones under an optional gear cap for a commemorative journal seal. | Different routes reveal permanent lore, hall pieces, heraldry or titles. Completing a collection or leading a first clear matters without level 100, a new best weapon each season or an expiring story. |

Keep three encounter types legible: **zone boss** = on demand, solo or a fixed party recruited publicly or privately, with personal regional Sigils; **guild expedition** = member-organised project/window; **World Boss** = the separate public event under the existing UTC schedule. A public party listing does not turn a zone boss into a World Boss.

## Build order and release gates

1. **Parties before friend integration:** prove boss selection, public listing versus private code, sidebar navigation, visible missing Sigils, leader removal, and leaving back to solo selection. Add friend invitations as a shortcut, not a dependency. No chat or automatic matchmaking needed.
2. **One duo behind an internal flag:** Mossback only. Accept the feature only after two accounts can ready at different times, settle one encounter and read it after reconnect; cancellation returns all reservations, parallel joins cannot spend the same Sigil, ineligible members do not bypass progression, replay duplicates nothing, and solo results are unchanged.
3. **Prove the group balance:** compare solo versus duo by weapon, mixed builds, lopsided gear and food consumption. Inspect who misses eligibility and why. Track second hunts with the same friend, abandoned invites and rewards per Sigil; a higher raw kill count alone is not success. If the design is only a cheaper farming strategy or constantly denies weaker friends credit, fix it before rollout. Then extend to other active bosses, finally larger parties up to the catalogue ceiling of six. Do not activate new regions through a social feature.
4. **Add one noncombat reason to cooperate:** prototype a Field Notes page, then market-linked orders after the marketplace exists. Look for voluntary repeat collaborations between gatherers, crafters and fighters before investing in guild infrastructure.
5. **Guild projects before raids; one permanent expedition before a season.** Prove that contributors in different time zones can help and be recognised. No guild bank, global chat, PvP or weekly mandatory lockouts in the first slice. These proposals do not add a dependency to the one-region external playtest.

**First design decision to ratify:** should a contribution-qualified party victory grant the same regional progression credit as a solo victory? Recommendation: yes. Charging each player their own Sigil and then requiring an identical solo clear would make the shared win feel unofficial. Players who want proof of solo mastery can earn a separate cosmetic journal mark.

### Existing design anchors
- [Product requirements: idle actions, economy, multiplayer](../PRD.md)
- [Encounter catalogue: normal/elite/boss scope, party scaling and personal eligibility (§6)](../catalogue/encounters/MONSTER_SYSTEM.md)
- [Solo challenge, Sigil, heal, pity and unlock rules](BOSS_ENCOUNTERS.md)
- [Current activation and tested scope](../../PROGRESS.md) and [decisions 38, 76, 109–110](../DECISIONS.md)
