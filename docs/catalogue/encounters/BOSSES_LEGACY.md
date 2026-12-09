# World bosses and guild encounters

## Confirmed scope

World bosses should spawn more than 30 times per day, at different levels, and have hidden weapon drops. Guild bosses and eventually leader-set schedules are also desired. World bosses and guild raids are separate systems; do not treat a public daily rotation as the guild scheduling feature.

## Proposed public rotation

36 global spawns every day at UTC 00:00, 00:40, 01:20, continuing through 23:20. This is 36 total encounters, not 36 spawns of every boss. There are 26 unique bosses spanning combat levels 1–150; 10 appear a second time on a given day. All bosses appear at least once daily.

For slot index `s` in 0–35 and UTC calendar-day offset `d` from 2026-12-05, choose boss index `((s + d) % 26) + 1`. This rotates both extra appearances and time assignments over 26 days. The epoch is only a rotation anchor, not a launch date. Store UTC and display the player's timezone; Singapore display is UTC+08:00.

Suggested encounter timeline: spawn announcement at minute 0, enrolment through minute 20, automatic resolution at minute 25. These are design placeholders. Aggregate simulation/HP scaling and success thresholds are not yet defined.

## Idle-first participation proposal

Permit a player to enrol or pre-register a loadout and food allocation for an eligible upcoming encounter. The boss automatically resolves the contribution. Snapshot equipment and reserve supplies when participation is committed; later trades or equipment changes cannot rewrite the snapshot. Registration must respect combat-level requirements.

This is proposed as a separate asynchronous encounter feature rather than a second primary skilling action. Its time/resource cost and maximum concurrent enrolments remain open. Do not implement unlimited automatic participation without explicitly resolving those limits. No active clicking or attendance at an exact second should be required.

Server records encounter ID, registration, contribution, eligibility, and issued rewards. Rewards are issued once per eligible successful clear. Boss scaling should permit low-population cohorts to participate without requiring hidden-drop gear. Ordinary combat must also supply progression materials so missing a world boss does not halt the core solo path.

## Drops and visibility

Each boss grants a proposed ordinary cache of its tier's gem, hide, and ore on an eligible clear. Selected bosses can drop a crafting blueprint. Each boss also has one original named hidden weapon, with proposed 0.5% chance per eligible successful clear. Drops are independent per player, not a single shared item awarded to the largest contributor.

At p=0.005, the expected waiting count is 200 eligible clears; this is not a guarantee. The probability of at least one drop after n clears is `1 - (1 - p)^n`. At 200 clears it is about 63.3%. The design has no adopted pity rule; introduce and specify one if this acquisition pace is unacceptable. A weapon must never be required for its own boss or mandatory story progression.

“Hidden” means undiscovered names/lore can be concealed until discovery. Any paid transfer item must still disclose its actual function and the instance's known stats/caps. The JSON contains full designer-facing drop information. Reveal policy and discovery announcements remain open.

## Guild expansion

Guild bosses initially favour asynchronous participation. Later leaders can select a schedule with an enrolment window; exact lead time, timezone display, notification defaults, and rescheduling rules remain open. Shared resource-funded construction is also planned. Do not assume either guild activity requires live attendance. Order of guild bosses versus construction needs one later product decision.
