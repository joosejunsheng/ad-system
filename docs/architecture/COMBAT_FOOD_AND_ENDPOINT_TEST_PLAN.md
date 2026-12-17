# Combat, food, and HTTP endpoint regression plan

Status: executable regression plan for the current backend slice. Updated 2026-12-10 (Asia/Singapore).

This is a **test plan**, not a claim that software can be proven bug-free. It defines the server contracts that must be exercised against a disposable PostgreSQL database before release. Every mutation case asserts both the HTTP response and the durable database/ledger result.

## Test environment

- Run unit tests without PostgreSQL for pure content parsing, combat simulation, configuration, error formatting and request parsing.
- Run PostgreSQL integration tests with `AETHERDUNGEON_TEST_POSTGRES_DSN` selecting a non-`postgres` placeholder database. The test harness connects to `postgres` only to create a UUID-named `aetherdungeon_test_*` database and drops that generated database with `FORCE` at cleanup.
- Never point the integration variable at a shared player database.
- Do not seed wallet or inventory projection rows with raw SQL. Grant test balances through the ledger-backed repository mutation.
- Run migrations twice in every database test and run the migration-concurrency test. A test is evidence only when its target did not skip.

## Combat model

### Start-time inputs and authority

The server owns combat input selection. At fight/Farm start it resolves the character's equipped weapon inside the combat lock, validates the explicit template-to-combat mapping, derives stats, selects the monster/encounter and seed, then stores a snapshot. A request body can remain decode-compatible with old `weapon` or `relic` fields, but those fields do not override the equipped server-owned loadout.

The currently implemented mapping is a bound common Copper Sword (`gear_sword_01`) in the `weapon` slot. Its validated `+8 meleeAttack` roll resolves to `heavy_melee`. Characters without that persistent starter record use the explicit unarmed heavy-melee fallback. Relic equipment is not live in this slice, so combat XP currently goes entirely to Strength for the Copper Sword loadout.

### Derived stats and damage

Combat has seven independent tracks: Strength, Agility, Dexterity, Intelligence, Vitality, Wisdom and Luck. Their levels contribute to typed attacks, HP, defenses, speed, hit chance, evasion, critical chance/damage and penetration. Character `info` reports base-plus-attribute stats; combat `profile` additionally reports equipped gear contributions and an additive source breakdown.

For each attack, the deterministic engine:

1. calculates hit chance from Accuracy minus Evasion, subject to configured bounds;
2. selects the physical or magic attack channel;
3. applies skill coefficient, flat damage and specialization;
4. applies physical/magic/boss bonuses;
5. rolls critical chance after critical resistance;
6. applies penetration to Defense or Magic Resistance;
7. applies mitigation `K / (K + effective defense)` and damage reduction;
8. rounds/clamps final damage and computes lifesteal from post-mitigation damage.

Both actors attack on their own attack-speed schedule. Identical config, player snapshot, monster, seed, food plan and maximum duration produce identical events, outcome, HP and food consumption. A player attack resolves ties. Outcomes are `won`, `lost` or `timeout`.

Monster abilities are catalog-validated at startup and simulated in the same deterministic loop. Timed monster effects include evasion, magic-resistance, defense reduction, shields and phase rules. Unknown or mismatched declared ability effects fail content loading instead of silently doing nothing.

### Preview, manual fight, replay and XP

`POST /v1/api/battle/preview` writes nothing. It produces analytic per-attack odds and a fixed-seed 200-run simulation. Manual fight selects an eligible monster from the requested active zone, persists the selected monster/seed/snapshots, and blocks another manual fight until the simulated finish time.

A manual win allocates monster XP to the equipped weapon attribute; any future equipped relic may receive its configured share. The allocation respects caps and routes unavailable capped-track XP to the remaining eligible track or Mastery XP. A loss or timeout awards no XP. A repeated request ID returns the stored result and cannot debit food or award XP twice.

### Food auto-heal

Food is a persisted, explicit character loadout: `foodItemId` plus `autoHealThresholdPercent` in `(0, 100]`. The selected item must be canonical direct-healing food content; potions are deliberately not part of this feature.

At manual-fight start, the server snapshots food ID, healing amount, threshold and currently available stock. The engine checks auto-heal only **after a damaging monster hit the player survives**: it consumes one item, if stock remains, when the health lost is at least what one item heals or HP is at or below the threshold (decision 88), and heals up to maximum HP. Misses/zero damage do not consume food. A hit that takes HP to zero is a loss and consumes nothing (decision 86). Reported consumption is debited through the inventory ledger in the same transaction as the battle/event/XP. Replay uses the stored consumable snapshot and never debits again.

### Farm

A Farm is a server-timestamp-settled, up-to-eight-hour action. Start snapshots derived stats/loadout, frozen combat config and monster tuning, XP thresholds, weighted encounter table, loot, seed, respawn time, deadline and food plan. Later balance changes, equipped-item changes and food-loadout changes affect only future actions.

At Farm start, all stock of the equipped food is reserved by one negative inventory-ledger delta. Each deterministic encounter starts at full HP. It receives a per-index seed, chooses one eligible weighted encounter, and carries remaining reserved food to the next completed encounter. Only an encounter that finishes by the requested/deadline time is credited; incomplete encounters do not consume reserved food, grant XP or add loot. A loss or timeout ends the Farm.

Status keeps a compact aggregate and the newest 64 presentation events on the active action. It does not write wallet/inventory/attribute rewards while active. Finalization (stop, deadline, defeat, replacement) applies aggregate rewards exactly once, appends the settlement batch, and returns unused reserved food through the ledger. The final inventory equals original reserved stock minus deterministic consumption.

## Endpoint regression matrix

All protected-route cases include: missing bearer token, malformed/unknown token, an active session, a logged-out session, and a suspended-account session where applicable. All JSON body routes include: malformed JSON, trailing JSON, unknown field, empty required field, and request-size boundary cases unless the route has no body.

| Endpoint | Success cases | Required rejection / edge cases | Durable assertions |
|---|---|---|---|
| `GET /healthz` | 200 without database; body identifies healthy process | unsupported method | no database access required |
| `GET /readyz` | 200 after database connection/migration | 503 when database unavailable; unsupported method | no state mutation |
| `POST /v1/api/account/check_email` | normalized absent/present email lookup | invalid email; malformed/trailing/unknown JSON; rate limit; DB unavailable | no account/session created |
| `POST /v1/api/account/register` | normalized email, active account, fresh Bearer session | invalid email/password; duplicate case-insensitive email; parser errors; rate limit; DB unavailable | account + bcrypt credential + hashed session only |
| `POST /v1/api/account/login` | correct password gets a fresh session | unknown email/wrong password same response; suspended account only after correct password; parser/rate/availability errors | a new hashed session; no status disclosure on wrong password |
| `POST /v1/api/account/logout` | revoke exactly supplied session | missing/invalid/revoked token; DB unavailable | other active sessions remain usable |
| `GET /v1/api/account/profile` | returns active account | missing/invalid/logout/suspended token; DB unavailable | read only |
| `POST /v1/api/character/create` | trimmed valid name, valid visage, starter grants and seven tracks | auth; invalid name/visage; second character; parser/availability errors | starter wallet/inventory ledger entries, attributes, bound Copper Sword + weapon slot |
| `GET /v1/api/character/info` | character/attributes/base-derived stats/version | auth; no-character; unavailable DB | read only; info excludes gear bonus by design |
| `POST /v1/api/character/profile` | server-owned loadout and gear-inclusive source breakdown | auth/no-character; parser errors; compatibility weapon/relic values cannot override gear | read only; source values sum to reported stat |
| `GET /v1/api/character/equipment` | list owned starter item and equipped slot | auth/no-character/unavailable DB | read only; no foreign owner item disclosed |
| `POST /v1/api/character/equipment/equip` | equip owned approved Copper Sword in `weapon` slot | auth/no-character; invalid slot; malformed UUID; unowned item; unsupported template; parser errors | slot belongs to character; later fight snapshots exact loadout |
| `POST /v1/api/character/equipment/unequip` | clears supported slot | auth/no-character; invalid slot; parser errors | item remains owned; active Farm/fight snapshot unchanged |
| `GET /v1/api/character/food-loadout` | empty default; persisted read-after-write | auth/no-character/unavailable DB | read only |
| `PUT /v1/api/character/food-loadout` | canonical food + threshold; empty food disables selection | thresholds 0, negative, >100; potion/unknown item; auth/no-character/parser errors | one owner-scoped loadout row; locks against combat start |
| `GET /v1/api/battle/zones` | complete catalog and active flags | auth/invalid token/unavailable DB | read only |
| `POST /v1/api/battle/monsters` | active zone returns its profiles | empty/unknown/inactive zone; auth/parser/availability errors | read only |
| `POST /v1/api/battle/preview` | normal and boss preview; deterministic same request; zero writes | no character; unknown monster; auth/parser errors | no battle/event/ledger rows |
| `POST /v1/api/battle/fight` | zone-selected fight; replay; win/loss/timeout; post-finish next fight | no character; invalid/overlong ID; unknown/inactive zone; in-progress fight; Farm active; request-ID conflict; auth/parser errors | one battle + one event; XP/food debit once; replay no mutation |
| `GET /v1/api/battle/history` | newest-first populated and empty history | auth/no-character/unavailable DB | read only |
| `POST /v1/api/battle/farm/start` | start zone Farm; replaces idle action; request replay; food reservation | no character; invalid zone/legacy monster; overlong ID; manual battle active; auth/parser errors | frozen rules/loadout/food/seed; reservation ledger exactly once |
| `POST /v1/api/battle/farm/status` | no Farm; active deterministic progress; finished/defeated status; cursor feed | no character; invalid cursor; stale cursor `truncated`; auth/parser errors | no reward projections until finalization; 64-event retention |
| `POST /v1/api/battle/farm/stop` | settle completed fights, final aggregate, unused food return and replay | no Farm; no character; invalid/overlong ID; auth/parser errors | final ledger/projections/batch exactly once |
| `GET /v1/game/state` | starter state and read-triggered idle settlement | auth/no character/invalid token/DB unavailable | exactly one active action at most |
| `POST /v1/game/actions/start` | start/replace action; body ID and header-ID replay; concurrent same-ID retry | auth/no character; unknown skill; overlong ID; parser/availability errors | one run/action; no duplicate ledger/settlement |
| `POST /v1/game/actions/stop` | settle then stop; body/header ID replay | auth/no character; no active action; overlong ID; parser errors | terminal run and one final interval only |
| `POST /v1/game/actions/settle` | elapsed cycles; replay; concurrent distinct IDs do not double credit | auth/no character; no active action; overlong ID; parser errors | batches contiguous/non-overlapping; ledgers reconcile projections |
| `PATCH /v1/profile/visage` | valid change; body/header ID replay | auth/no character; invalid visage; overlong ID; parser errors | persisted once; no unrelated state change |

## High-risk regression cases

1. **Farm aggregation:** process multiple status polls, stop the Farm, and assert total XP equals the sum of per-poll XP exactly once. This catches double aggregation.
2. **Incomplete encounter boundary:** advance a food-enabled Farm to one millisecond before an encounter ends. Assert zero fights, zero food consumed, no loot, no XP and unchanged next checkpoint.
3. **Food accounting:** grant food through the ledger, start Farm, consume some food, stop, and assert `reservation + return = -consumed` and final stack is original minus response `foodConsumed`.
4. **Manual food replay:** a food-consuming manual fight replay must not add another negative inventory ledger row or change the stack.
5. **Snapshot isolation:** start a Farm, then change food loadout/equipment/content inputs. The active Farm response/final result must keep its start-time configuration; a new Farm must use the new configuration.
6. **Cursor retention:** produce more than 64 Farm events; test stale, boundary and next-event cursors for exact event order and `truncated` semantics.
7. **Migration/RLS:** migration twice plus two concurrent migrations; reject case-variant emails, foreign-owned equipment/settlement rows, negative balances, ledger rewrite/delete, settlement duplicate sequence and unauthenticated Data API role reads/writes.

## Release command pattern

Use a generated base database only as connection settings; do not store its DSN in source control:

```sh
# Set AETHERDUNGEON_TEST_POSTGRES_DSN to a non-postgres placeholder URL.
# pgtest creates and drops aetherdungeon_test_<uuid> databases.
cd ad-framework && go test -count=1 -p 1 ./...
cd ../ad-backend && go test -count=1 -p 1 ./...
go vet ./...
go build ./...
```

For release validation, repeat backend framework resolution with `GOWORK=off` and the published `ad-framework` version, then run `cmd/migrate` twice against the intended environment before deployment.
