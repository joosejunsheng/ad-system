# Persistent Starweaving

Implemented 2026-12-20 (Asia/Singapore), decision 161. The nine-star system replaces the browser-only draft preview. Earlier draft trees and their gold/material Combat bonuses are historical. No preview XP is imported into saved characters.

## Delivered behaviour

- Nine independently studied stars: Fishing, Mining, Woodcutting, Herbalism, Cooking, Alchemy, Crafting training, Enhancing training and Combat. Every node has five purchasable ranks; all can eventually be bought and all benefits stay active together.
- Study occupies the ordinary one-action slot and settles completed 30-second cycles for at most eight hours. Each start snapshots study rates. Starting study replaces the prior idle activity/Farm through the existing settlement transaction.
- Study earns separate skill XP and spendable star XP. At skill level 99, study still earns star XP. A fully purchased star cannot start another study, and purchasing its final rank stops its current study after settlement.
- Rank level gates: 1, 15, 35, 60, 85. Second branch nodes additionally require level 15 and rank 1 in the predecessor. Initial costs per rank: 2,000 / 6,000 / 20,000 / 60,000 / 150,000 star XP. These are initial tuning values, not validated retention targets.
- Spendable star XP per cycle: 10 + floor(Starweaving level / 5). Skill XP: round(15.84 × 1.15^tierIndex), using the highest unlocked canonical tier milestone at run start. The two quantities never substitute for each other.
- Gathering max: 10% duration reduction, 5% guaranteed extra output plus 5% expected proc output, 10% guaranteed XP plus 5% expected proc XP. Mining's signature is a 2.5% chance for two extra base ore awards. Other gathering signatures give one extra base award at 5%.
- Cooking/Alchemy max: 10% duration reduction, 5% preservation chance, 5% extra-output chance, 10% XP plus 5% bonus-XP chance. Crafting/Enhancing training omit output bonuses. Preservation requires paying the full cycle inputs; it cannot fund an otherwise unaffordable cycle.
- Combat max: 10% weapon/relic XP plus independent 5% extra-base-XP chances; 5% outgoing damage before mitigation, across melee/ranged/magic. Damage multiplies the existing offensive damage result once; no gold/material bonus. Existing base-XP mastery/redirection behaviour is preserved, but Starweaving does not multiply a capped weapon's redirected share as relic bonus XP.
- Bonuses freeze in action rules or combat loadouts at start; purchases cannot rewrite active actions. Seeded bonus rolls are stable across retries and settlement chunking. Guaranteed fractions carry across runs. No extra output recursively awards XP or triggers bonus rolls.
- Herbalism and Enhancing stars can be studied, but do not unlock unavailable activity content. Instant Smelting and equipment crafting/enhancement remain unaffected. Study does not grant items, change the offline cap, or add another action slot.
- UI displays nine stars, three branches per star, five rank markers per node, costs, requirements and earned totals. Ascended and Completed Firmament labels derive from purchased ranks plus level 99. Profile cosmetics and Sanctuary ornaments remain future presentation work, not granted inventory items.

## Source and persistence

`tools/build_starweaving.py` owns the cumulative-tree seed and writes `data/content/starweaving_trees.json` and the byte-identical backend `internal/domain/starweaving_catalog.json`. This is separate from `tools/build_catalogue.py`'s legacy constellation data; do not regenerate the old catalogue to tune this system. A backend test checks canonical/embedded equality.

Framework table `character_starweaving` stores character-owned JSON progress (star XP, node ranks and fractional remainders), with a foreign key to characters. The existing character action-slot transaction serializes study settlement and purchases. Purchases require the expected current rank and an idempotency key; retries return the saved response without charging again. Completed action rewards continue through the existing settlement and inventory ledgers.

## HTTP contract

Authenticated routes:

- `GET /v1/game/starweaving`: settles eligible progress; returns `state`, `stars` (server-owned nodes), `rankLevels`, `rankCosts`, `serverNow`.
- `POST /v1/game/actions/start`: `{skillId:"starweaving", targetId:"fishing", requestId:...}`. Target is a star ID.
- `POST /v1/game/starweaving/buy`: `{starId, nodeId, expectedRank, requestId}`. Nodes use stable IDs such as `combat.might`.
- Existing stop/settle routes handle study. Failed purchases return structured errors; wrong rank, locked prerequisites and insufficient funds cannot mutate progress.

## Validation and rollout

Full backend Go test suite passed against disposable PostgreSQL, including the new HTTP persistence/retry/purchased-speed test. Domain tests cover all nine stars fully purchased, level-99 progression, eight-hour expiry, preservation affordability, retry/chunk invariance and canonical content equality. Combat tests cover the exact once-only damage factor on all three channels. Framework tests, including rerunnable migrations, passed using UTF-8 PostgreSQL. Backend vet/build and framework vet passed. Frontend production build and two focused render tests passed; mounted browser verification covered the nine-star sky and Combat branches.

After explicit founder approval, the configured Supabase migration completed and the local backend restarted on port 8787. Its new route responds with the expected 401 without credentials. Authentication/purchase behaviour was tested in disposable databases; no production character was granted study XP or ranks for testing. Startup used the existing workspace's combat-curve reconciliation and logged nine attribute-level recalculations without XP changes.

The full content validator is blocked by a pre-existing equipment tracker link to archived `svg/gear_sword_01.svg` (Python 3.12). The default Python is also too old for that validator's existing f-string syntax. Build warnings remain for the existing frontend bundle size/dynamic imports. A fresh complete 24-boss zero/max-Starweaving balance matrix and long-horizon economic/pacing simulation have not been run; +5% changes the combat ceiling and remains a tuning risk.
