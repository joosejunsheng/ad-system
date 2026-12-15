# Combat Sustain and Economy

**Status:** built (decision 77, 2026-12-15). The numbers are simulations with the real Farm engine and content; they remain proposals until playtest.

## The problem it fixes

Before this change a Hearthmeadow Farm was not sustainable:

- Health carried from fight to fight with no recovery, and a normal fight cost a new character about 40% of max Health (fights last about 14 seconds).
- A new character's 3 starter Elixirs lasted about 1.6 minutes; without healing it fell in under a minute.
- Healing cost about 2,000 gold an hour in Elixirs against about 700 gold earned, so every run lost gold, even with the shop armour set and at Strength 30.

## The rules

1. **Rest after each win.** After every Farm win the character recovers **10% of max Health** before the next fight (`RestRecoveryPercent`). A defeated character does not rest. Boss challenges are a single fight, so they don't rest.
2. **Recovery outside Combat.** Saved Health recovers **4% of max Health per minute** outside Combat (`RecoveryPercentPerMinute`): from 0 to full in 25 minutes. It applies while idle, gathering or cooking, and is worked out from the time the Health was saved, so nothing has to run in the background. It does not apply while a Combat run is going: the run starts from the recovered value, which stays fixed until the run settles. A defeated character is never stuck: Health comes back on its own, or a healing item brings it back at once.
3. **Hearthmeadow's normal monsters hit at 40% of their catalogue attack** (both physical and magic). Elites and bosses keep their full attack, so they are where healing is spent. Other zones are unchanged until they go live.
4. **New characters start with 30 Meadowleaf Elixirs** (was 3), still equipped at 50%.

The two recovery numbers are combat rules in the server (`combat.Config`, version `combat-system-design-2026-12-15-sustain`). Each Farm freezes its rules when it starts, so runs started before this change keep the old behaviour.

## Results

Hearthmeadow zone Farm, sword with the weapon's attribute as the only one raised, Meadowleaf Elixir (450 Health, 10 gold) at 50%, 10 runs per row. "Set" is the tier-1 shop armour set and amulet.

| Character | Elixirs / hour (gold) | Gold / hour | Net gold / hour | Elixirs per 8-hour run | Gold per 8-hour run | Lasts with no healing | Lasts with 30 Elixirs |
|---|---:|---:|---:|---:|---:|---:|---:|
| Level 1, sword only | 44 (440) | 694 | +254 | 352 | 5,553 | 4 min | 45 min |
| Level 1, sword + set | 22 (218) | 708 | +490 | 174 | 5,666 | 12 min | 84 min |
| Level 10, sword + set | 14 (140) | 802 | +662 | 112 | 6,418 | 16 min | 2.3 h |
| Level 20, sword + set | 12 (117) | 897 | +780 | 94 | 7,180 | 15 min | 2.8 h |
| Level 30, sword + set | 10 (103) | 991 | +888 | 82 | 7,929 | 13 min | 3.1 h |

With enough healing, none of the 8-hour runs ended in defeat.

**What a new player's first day looks like**

- The first run (30 Elixirs, no armour) lasts about 45 minutes and earns about 500 gold. With the 150 starting gold that buys the shop armour set (250 gold) and a stock of Elixirs.
- With the set, a full 8-hour run needs about 170 Elixirs (about 1,700 gold) and earns about 5,700. Healing costs about 30% of income at level 1, falling to about 10% by level 30.
- Without healing a character still falls within 4–16 minutes, so healing stays necessary; with armour most of it goes on elites.

**Fishing and cooking instead of gold.** A Pond Minnow Broth heals 300 and takes 25 seconds to make (10 s fishing, 15 s cooking). A level-10 character's 8-hour run, about 50,000 Health of healing, is about 170 Broths: roughly 70 minutes of fishing and cooking.

**Boss challenges** are unchanged: the bosses keep their stats, and the fight has no rest. They now start from recovered Health, so a loss no longer needs an Elixir before the next try; the win estimate always uses the current recovered Health.

## Later

- Give each zone's normal monsters a sustain check like this before the zone goes live. Ironroot Quarry with tier-1 gear needed about 25 times Hearthmeadow's healing before this change.
- Combat still only trains the weapon's attribute, so Max HP grows only from gear. Vitality from Combat would make sustain improve with level.
