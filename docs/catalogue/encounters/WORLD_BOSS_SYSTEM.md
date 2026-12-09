# World Boss System v3 — Public Raid Map

**Data file:** `Idle_MMO_World_Bosses_v1.json`  
**Scope:** One realm, two daily World Boss spawns, five boss tiers, a five-minute raid qualification step, shared boss HP, rank rewards, and one-hour flee timer.

---

## 1. The player flow

```text
30 minutes before spawn: the world map reveals the boss, tier, and map.

Spawn time: player travels to that map and presses [JOIN WORLD RAID].

First 5 minutes: the player attacks the boss shield.
- Deal at least 0.05% of that boss's starting HP = qualified.
- Qualified players automatically enter the raid phase.
- Players who fail qualification are removed from this World Boss event.

Next 55 minutes: all qualified players attack the same World Boss.
- Every point of damage reduces one shared World HP bar.
- Highest total damage ranks #1–#50 for extra quantities.

At 60 minutes:
- World HP = 0 → boss dies, rewards are sent.
- World HP > 0 → boss flees, qualified players receive a smaller Flee Cache.
```

This is not a queue where the player waits for a party. It is a **five-minute entry check**:

- prove that the character is actually participating;
- lock the player’s loadout and consumable budget;
- remove AFK or unsuitable entries before the main 55-minute raid begins.

Your proposed flow is correct with one refinement: a player should fail only for **insufficient shield damage, death without recovery, or a player-caused exit**. A verified server disconnect during the five-minute check should allow one immediate re-entry attempt. Otherwise a network issue would unfairly waste the event.

---

## 2. Two daily spawns and random selection

The realm has one World Boss event at each time:

| Spawn | Raid ends / boss flees |
|---:|---:|
| **00:00 UTC** | 01:00 UTC |
| **12:00 UTC** | 13:00 UTC |

For U.S. Eastern time, this is approximately **7/8 AM** and **7/8 PM**, depending on daylight saving time.

### Random boss and tier

Each event randomly rolls a boss and tier. The result is revealed 30 minutes before the event begins.

| Tier | Title | Size | World HP | Roll weight | Reward quality |
|---:|---|---|---:|---:|---|
| I | Threat | Large | 60,000,000 | 35% | Basic World Core / War Cache |
| II | Dread | Huge | 150,000,000 | 30% | Improved caches |
| III | Tyrant | Massive | 350,000,000 | 20% | High-value caches |
| IV | Cataclysm | Colossal | 700,000,000 | 10% | Very high-value caches |
| V | World Ender | Realm-scale | 1,200,000,000 | 5% | Best World Core / War Cache |

The highest HP events pay the best rewards. Tiers are not just larger models: each tier has larger HP, stronger fixed stats, more valuable caches, and higher World Token output.

### Which boss can roll which tier

| World Boss | Eligible tiers | Map |
|---|---|---|
| **The Ashen Tyrant** | I–III | Ashen Crater, Emberwood Fringe |
| **The Grave Sovereign** | II–IV | Kingsgrave Plaza, Moonveil Necropolis |
| **The Abyssal Maw** | III–V | Drowned Gate, Tideglass Coast |
| **The Worldbreaker** | IV–V | Siege Basin, Obsidian Foundry |

Two protection rules prevent bad randomness:

1. If ten consecutive events have no Tier IV or Tier V, the next event is guaranteed Tier IV or higher.
2. Tier V has a seven-day cooldown after it appears.

---

## 3. Specific public maps

A World Boss appears physically on its named map. Everyone goes to that map; no party is required.

| World Boss | Map | Combat identity |
|---|---|---|
| The Ashen Tyrant | Ashen Crater, Emberwood Fringe | Mixed damage, magic-heavy pressure |
| The Grave Sovereign | Kingsgrave Plaza, Moonveil Necropolis | Physical pressure and controlled anti-crit |
| The Abyssal Maw | Drowned Gate, Tideglass Coast | High MR, magic pressure |
| The Worldbreaker | Siege Basin, Obsidian Foundry | High Defense, physical pressure |

World Boss maps unlock after clearing **The Ashen Tyrant** or **The Rootbreaker** in Emberwood. This prevents a brand-new character with no combat loadout from being pushed into a public raid, but keeps the event broadly accessible.

Normal Farms never auto-transfer a character to a World Boss. The player must explicitly leave a Farm or start from town, travel to the map, and press **Join World Raid**.

Guild Wars 2 provides a useful reference pattern: scheduled world-boss events gather players on shared maps around a collective objective with a clear success/failure outcome.[1] This design keeps that shared-map structure but uses deterministic idle combat and a visible five-minute qualification step.

---

## 4. Simple definitions

### World HP

**World HP is one shared boss health bar.**

Example for a Tier III event:

```text
The Abyssal Maw starts with 350,000,000 World HP.

Player A deals 1,000,000 damage.
Player B deals 2,000,000 damage.
Player C deals 500,000 damage.

World HP becomes 346,500,000.
```

Every player sees that same remaining number.

### Qualification damage

Qualification damage is the damage the player must deal during the first five minutes to enter the main raid.

```text
Qualification requirement = 0.05% of starting World HP
```

Examples:

| Tier | Starting World HP | Damage needed in first 5 minutes | Approximate minimum farm readiness |
|---:|---:|---:|---|
| I | 60,000,000 | 30,000 | Ironroot Quarry-focused build |
| II | 150,000,000 | 75,000 | Tideglass Coast-focused build |
| III | 350,000,000 | 175,000 | Thornwatch Marsh-focused build |
| IV | 700,000,000 | 350,000 | Stormpeak Range-focused build |
| V | 1,200,000,000 | 600,000 | Obsidian Foundry-focused build |

The first five minutes attack the boss’s **Rally Shield**. Rally Shield damage is recorded for qualification but does not reduce World HP. At minute five, qualified players automatically begin attacking the real World Boss.

**Necessary trade-off:** with one fixed boss stat sheet and no personal scaling, a very weak character cannot reasonably qualify for a Tier V event. Players may travel to any World Boss map, but the UI must show the readiness recommendation before they commit. Making every progression level qualify for every tier would require bringing back personal scaling, which this version deliberately removes.

### Main raid contribution

After qualification:

```text
Your main-raid contribution = total real damage dealt to World HP.
```

Main-raid contribution decides leaderboard position. It is not normalized, hidden, or converted into another score.

---

## 5. World Boss combat rules

Each tier has fixed combat stats. Everyone fights the same version of that event; there is no personal scaling.

| Tier | Boss stat multiplier | Ability pressure | Intended result |
|---:|---:|---|---|
| I | 1.00× | Standard World Boss kit | Broad participation |
| II | 1.20× | Faster cadence | Requires a prepared loadout |
| III | 1.45× | Stronger main mechanic | Serious realm target |
| IV | 1.75× | Stronger phase pressure | High coordination target |
| V | 2.10× | Full oppressive kit | Rare server-wide objective |

Fixed safety rules:

- No healing, reflect damage, lifesteal, permanent stacking, infinite summons, or max-HP percentage damage.
- Direct-hit coefficients do not exceed `1.55×`.
- Debuffs are non-stacking and last at most 6 seconds.
- Evasion never exceeds 8%; Critical Resistance never exceeds 20%.
- The boss changes only one thing at each phase: cadence/channel at 75%, small defense change at 50%, and +12% outgoing damage at 25%.
- Players who die may return after a short recovery timer if their selected consumable budget permits it. Their recorded contribution remains.

A World Boss is oppressive because its HP, tier, public visibility, timer, and entire realm participation make it important—not because it uses unreadable or exploit-prone mechanics.

---

## 6. Rewards: guaranteed base, diminishing rank bonus

Every player who clears qualification and remains valid through the raid receives the base event reward if the boss dies.

### Base reward for all qualified players

| Event result | All qualified players receive |
|---|---|
| Boss killed | Tier-and-boss-specific **World Core Cache** + **War Cache** + World Tokens + guild contribution |
| Boss flees | Tier-and-boss-specific **Flee Cache** + small World Token amount + guild contribution |

The World Core Cache and War Cache depend on both boss and tier:

| Boss | Core Cache family | Example special material |
|---|---|---|
| The Ashen Tyrant | Ashen Core Cache | Ember Core |
| The Grave Sovereign | Grave Core Cache | Sovereign Bone |
| The Abyssal Maw | Abyss Core Cache | Abyss Pearl |
| The Worldbreaker | Siege Core Cache | Worldbreaker Gear |

Tier increases the quantity and quality inside both caches. Tier V gives the best materials, most tokens, and highest chance of rare crafting components.

### Damage-rank bonus

The top 50 players by **main-raid damage** receive additional War Caches. These bonuses contain more of the same reward types; they never contain exclusive gear, unique boss kills, or permanent stat items.

| Damage rank | Extra reward on top of base World Core Cache + War Cache |
|---:|---|
| #1 | +12 War Caches |
| #2–#5 | +8 War Caches |
| #6–#10 | +5 War Caches |
| #11–#25 | +3 War Caches |
| #26–#50 | +2 War Caches |
| #51+ | +1 Consolation War Cache |

This does what you asked:

- Top 5 and top 10 matter significantly.
- Rewards diminish steadily after that.
- Players outside the top 50 still receive a meaningful identical consolation reward.
- Strong players gain **more quantity**, not exclusive items that weaker or non-paying players can never obtain.
- Every qualified player can still earn the World Core Cache, so the core progression path is not permanently owned by the top damage players.

### Daily limits

- A player may receive **one World Core Cache per UTC day**.
- They can still join the second daily event and earn the normal War Cache, rank bonus, Tokens, and guild contribution.
- This keeps both spawns relevant without making two hours of daily attendance mandatory.

---

## 7. What happens when qualification fails

Your idea is correct:

```text
Join map → five-minute qualification → succeed → auto-enter raid
                                   → fail → auto-stop and miss that World Boss raid
```

That is acceptable because it prevents AFK players from sitting on the map for rewards. The safeguards are:

- qualification damage is shown live as a progress bar;
- the required amount is visible before joining;
- the player cannot accidentally enter with a hidden requirement;
- verified server disconnects get one immediate re-entry attempt during the five-minute period;
- there is another World Boss spawn twelve hours later.

The system should never silently let a failed qualifier remain in the damage rankings.

---

## 8. Parties, guilds, and server operation

- Normal monsters: solo only.
- Elite, Dungeon, and ordinary Boss content: solo or party of **2–6**.
- World Boss: unlimited public participation; parties are optional social groups only.
- A six-player party can travel together, but each player’s qualification, damage, ranking, and reward are individual.
- The game has **one realm**. If technical map copies are required for performance, they all write combat damage to the same realm-wide World HP bar.
- Each qualified participant also adds a fixed amount to the active Guild Campaign.

---

## 9. UI example

```text
WORLD BOSS — 00:00 UTC
The Abyssal Maw — Tier III: Tyrant
Location: Drowned Gate, Tideglass Coast
Starts in: 18:22
World HP: 350,000,000
Qualification requirement: 175,000 Rally Shield damage in 5 minutes

[TRAVEL TO DROWNED GATE]
```

During qualification:

```text
RALLY PHASE — 02:14 REMAINING
Rally Shield damage: 121,000 / 175,000
Status: Not yet qualified
```

During the main raid:

```text
THE ABYSSAL MAW — 37:16 REMAINING
World HP: 192,450,000 / 350,000,000
Your main-raid damage: 4,820,000
Current damage rank: #37
Status: Qualified
```

The player only needs to understand:

1. Which boss and tier spawned?
2. Which map do I go to?
3. How much damage do I need in five minutes to qualify?
4. How much World HP remains?
5. What is my current rank and reward band?

---

## 10. Anti-exploit rules

1. The server owns Rally Shield damage, World HP, damage rankings, and all reward claims.
2. Qualification records only server-verified damage during the first five minutes.
3. Players who fail qualification cannot damage World HP or receive event rewards.
4. Gear, skills, relic, party membership, and consumable budget lock when joining the World Raid.
5. Ranking uses main-raid damage only; Rally Shield damage never boosts leaderboard position.
6. A player receives one World Core Cache per UTC day; duplicate claims are blocked by unique transaction IDs.
7. AFK map presence gives no qualification, no damage rank, and no reward.
8. World HP never rises when players join or leave.
9. The boss flees exactly at 60 minutes if World HP is above zero; late packets cannot change a flee into a kill.
10. The event uses the balance version captured at spawn time.

## Sources

[1] https://www.guildwars2.com/en-gb/news/the-megaserver-system-world-bosses-and-events — Guild Wars 2: The Megaserver System, World Bosses and Events
