# Go API backend

Status: local playable idle slice plus email/password accounts, characters with combat attributes, server-selected PvE fights and timestamp-settled combat Farms, 2026-12-09 (Asia/Singapore). Since 2026-12-09 the idle game routes require an account session and keep their state in PostgreSQL; the SQLite store is gone. Multiplayer, payments, marketplace transactions, equipment persistence and deployment are not implemented.

## Internal Mossback party pilot

`Battle.PartyPilot` enables the two-player Mossback lobby. It defaults off; the internal `etc/backend.yaml` opts in. Apply the current framework migration to the intended test database **before** starting the updated API. Existing player services are not automatically migrated or restarted.

Authenticated `GET /v1/api/battle/party` returns the requesting hunter's lobby (or null) and open public parties. `POST` supports create, join, ready, unready, kick and leave; lobby actions carry the party ID, current version and request ID. A private invite is not included in public listings. A complete roster's fresh Ready triggers the server encounter. Both Sigils are spent and the shared report is written in that transaction; since decision 144 the fight then plays out in real time (`lastFight.startedAt`/`endsAt`, lobby `serverNow`), each hunter is busy until it ends (`battle_in_progress`), and each hunter's health, healing used, rewards and progress are applied on that hunter's first signed-in request after the end. Report members list won gear under `equipment` with its name and lines, not among `items`. Ready expires after 15 minutes; passive HP recovery alone does not revoke consent. After returning from the report, a rematch needs two fresh Ready actions and two new personal Sigils. Other bosses remain solo.

## Hunting parties

Decisions 121, 134 and 135. Authenticated `GET /v1/api/battle/farm-party` returns `{party, open, rules, selfLevel}`:

- `party` is the reader's group or null. Each member carries `combatLevel`, `visageId`, `ready`, `zoneUnlocked`, `healingItemId` and `healingStock`. `healingStock` is the equipped food in the inventory plus what a running Farm still holds. The group also carries the hunt (`running`, times, end reason, shared report) and `messages`, the last 40 chat lines (`id`, `characterId`, `name`, `text`, `at`).
- `open` lists public groups with a free seat and no running hunt, each with `levelMin` and `levelMax` (its members' combat levels).
- `selfLevel` is the reader's combat level.

`POST` takes `action` and a `requestId`:

- `create` (`zoneId`, `visibility`) and `join` (`partyId` or `code`) first leave a group the reader sits in whose hunt is not running. If that hunt is running, they answer 409 `farm_party_seated`.
- `ready`, `unready`, `leave`, `kick` (`memberId`) and `start` carry `partyId` and the current `version`. A stale version answers 409 `party_conflict`.
- `say` carries `partyId` and `text`, but no version, and does not change it. Text is 1–140 characters once whitespace is collapsed, with no control characters. A member may post once a second (429 `farm_party_chat_slow`). A group keeps its newest 100 lines, and they are deleted with the group.

Invite links have the form `/play?party=<public party id or private code>`. The client keeps the link through sign-in and joins only when the player clicks.

## Runtime shape

```text
ad-frontend/src/domain/gameGateway.ts
        │ HttpGameGateway (Authorization: Bearer <session token>)
        ▼
ad-backend/cmd/server ── config (etc/backend.yaml) → svc.ServiceContext → rest.Server
ad-backend/internal/handler/routes.go ── route table only
        ├── internal/handler/game → internal/logic/game ── idle actions on the logged-in character (PostgreSQL)
        ├── internal/handler/account → internal/logic/account ── accounts, sessions (PostgreSQL)
        ├── internal/handler/character|battle → internal/logic/character|battle ── characters, fights (PostgreSQL)
        │       └── internal/combat (engine) + internal/content (monsters.json, xp_curve.json)
        │       └── internal/domain ── pure timestamp settlement rules
                ▼
ad-framework/ (separate Go module `framework`, laid out like intersoft2/framework)
        ├── lib/init/database ── databaseinit.NewDatabaseClient (process-wide client)
        ├── models/gorm/database ── database.Main() / MainSlaveDB()
        ├── models/gorm/schema/maindb ── one file per table + I<X>Model queries
        └── models/gorm/schemamigrate ── Migrate + integrity guards
                ▼
            accounts + character state tables
```

No single service owns the PostgreSQL schema. It lives in the `ad-framework/` module (see [ad-framework/README.md](https://github.com/joosejunsheng/ad-framework/blob/main/README.md)). `cmd/server` connects once with `databaseinit.NewDatabaseClient` (optional replica via `AETHERDUNGEON_POSTGRES_READONLY_DSN`). Any package, including combat and settlement, then calls `database.Main()` and the `maindb` models (`maindb.NewAccountModelWithCtx(ctx, database.Main()).Create(...)`) instead of declaring its own structs or opening its own pool.

The server owns authoritative action settlement. The client may animate a countdown, but it cannot submit a reward quantity. Every mutation settles the current action before applying its requested change.

The game logic (`internal/logic/game`) runs every idle mutation through one helper, `mutate`, which opens one database transaction and inside it:

1. takes the character's action-slot advisory lock, so idle/Farm transitions serialize without locking the character root row;
2. if the request carries an ID and `idempotency_operations` already holds it, returns the stored response unchanged;
3. loads gold, skills, stacks and the active action, applies the pure `internal/domain` rule with the server time, and writes only the difference: gold and item changes through the append-only wallet and inventory ledgers, changed skill rows, a settlement batch on the action run that earned the cycles, and the action run and active-action rows;
4. stores the response under the request ID.

Any error rolls everything back. Combat uses a separate combat-slot advisory lock and locks attribute rows only while applying XP. Wallet, inventory and other independent grants do not wait on a character-root lock.

Layout follows intersoft2's `micro-gamesdk` (no proto):
- `internal/rest.Server` owns the router, the `http.Server`, CORS and graceful shutdown.
- `internal/handler/routes.go` only declares route groups with `server.AddRoutes(rest.WithMiddlewares(...), rest.WithPrefix(...))`.
- Each endpoint is an `XxxHandler(svcCtx)` in `internal/handler/<area>`; account endpoints call an `XxxLogic` in `internal/logic/account` and use `internal/types`.

To add an endpoint, write its handler (plus logic and types for account-style endpoints) and add one `rest.Route` entry in `routes.go`. All game routes use the same `Authorization: Bearer` session as the account routes; the old development `X-Player-ID` header is gone.

## Local development

```sh
cd ad-backend
GOCACHE=/private/tmp/aetherdungeon-go-cache go run ./cmd/server   # -f etc/backend.yaml is the default
```

`etc/backend.yaml` holds the non-secret settings: host/port (default `http://127.0.0.1:8787`), request timeout, session TTL, CORS origins and the rate limit. Unknown keys are rejected. The old `AETHERDUNGEON_ADDR` / `AETHERDUNGEON_DB` variables are replaced by this file.

PostgreSQL is needed for the account routes and for `cmd/migrate`. PostgreSQL is needed for every game, account, character and battle route; without `AETHERDUNGEON_POSTGRES_DSN` the server still starts, those routes answer `503 service_unavailable` and `/readyz` reports not ready. Variables can be exported or placed in `ad-backend/.env`, which both commands load; shell values win, and `.env` is git-ignored. See [ad-backend/.env.example](https://github.com/joosejunsheng/ad-backend/blob/main/.env.example).

```sh
cd ad-backend
cp .env.example .env   # fill in the Supabase connection strings, or a local DSN
go run ./cmd/migrate
go run ./cmd/server
```

| Variable | Purpose |
|---|---|
| `AETHERDUNGEON_POSTGRES_DSN` | Server connection. Unset disables PostgreSQL features. |
| `AETHERDUNGEON_POSTGRES_MIGRATE_DSN` | Optional migration connection (direct or session pooler); falls back to the server DSN. |
| `AETHERDUNGEON_POSTGRES_READONLY_DSN` | Optional read replica for `database.MainSlaveDB()`. |
| `AETHERDUNGEON_POSTGRES_SIMPLE_PROTOCOL` | `true`/`false`. Unset means on for port 6543 (transaction pooler), off otherwise. |
| `AETHERDUNGEON_POSTGRES_MAX_OPEN_CONNS` / `_MAX_IDLE_CONNS` | Pool size, default 10 / 5, kept under Supabase pooler client limits. |

### Supabase

- **Server connection: use the session pooler** (`aws-0-<region>.pooler.supabase.com:5432`, user `postgres.<project-ref>`). It is IPv4-reachable and supports prepared statements. The direct host `db.<project-ref>.supabase.co:5432` also works, but it is IPv6-only unless the project has the IPv4 add-on.
- **Transaction pooler (port 6543)** works too. It does not support prepared statements, so the backend switches pgx to the simple protocol for that port. `jsonb` columns are `json.RawMessage` because pgx sends `[]byte` as `bytea` under the simple protocol, which PostgreSQL rejects for `jsonb`. Run migrations through the session pooler or direct connection with `AETHERDUNGEON_POSTGRES_MIGRATE_DSN`.
- **TLS:** a DSN for a `*.supabase.co` / `*.supabase.com` host must use `sslmode=require` or stricter. `prefer`, `allow`, `disable` or an unset `sslmode` would allow a plaintext fallback, so configuration is refused before connecting. `require` encrypts but does not verify the certificate; for verification, download the project's CA certificate and use `sslmode=verify-full&sslrootcert=<path>`.
- **Data API exposure:** Supabase publishes the `public` schema over its HTTP Data API to anyone with the project's anon key. `schemamigrate.Migrate` therefore enables Row Level Security on every table and verifies it, with no policies. The `anon` and `authenticated` API roles see and change nothing. The backend connects as the table owner (`postgres`) and is unaffected. Do not add RLS policies or use the service-role key from clients without a reviewed access design.
- The backend connects as `postgres`, which owns the tables it creates. A different role, or tables created by the Supabase dashboard, need their own ownership and RLS review.

At startup, the server only opens the configured store and never issues DDL. Run `go run ./cmd/migrate` explicitly to invoke `schemamigrate.Migrate`: GORM `AutoMigrate` plus the project's PostgreSQL integrity guards in one database transaction, serialized with a transaction-scoped PostgreSQL advisory lock. It is suitable for the present local wiring only; replace it with reviewed, versioned migrations before deployment. The one data write at start-up is level reconciliation (decision 67): because levels are stored beside XP, the server recalculates every `character_skills` and `character_attribute_tracks` level from its XP with the current curve and clamps XP to the cap, changing only rows that differ, so a second start changes nothing.

## Account and character schema

| Table | Responsibility |
|---|---|
| `accounts` | Durable human identity; normalized email is unique. |
| `account_credentials` | One bcrypt password hash per account, separated from identity for future passkey/OAuth support. |
| `characters` | Account-owned identity root: name, selected `visage_id`, lifecycle timestamps; it deliberately does not hold balances or derived combat stats. |
| `character_wallets` | Current gold-balance projection, one row per character. |
| `wallet_ledger_entries` | Append-only gold deltas with a transaction reason. |
| `character_skills` | Independent 1–99 idle-skill XP tracks on the shared curve; XP stops at the level-99 threshold. |
| `character_inventory_stacks` | Current stackable-item projection. |
| `inventory_ledger_entries` | Append-only item quantity deltas with a transaction reason. |
| `character_attribute_tracks` | Seven independent combat attributes with level and XP, on the same curve and XP cap. |
| `equipment_instances` | Unique rolled/enhanced/binding-aware gear instances; not stack inventory. |
| `character_equipment_slots` | Current equipped-instance reference for each loadout slot. |
| `character_active_actions` | Hot projection for the one currently running timestamped action. |
| `character_action_runs` | Durable action history and rules/loadout snapshots at action start. |
| `action_settlement_batches` | Aggregated settlement checkpoints; never one row per combat hit or idle cycle. |
| `character_events` | Compact player-facing/audit feed for major mutations and settlements. |
| `idempotency_operations` | Committed mutation responses keyed by character and request ID. |

Registration creates only `accounts` + `account_credentials` rows and a session. `POST /v1/api/character/create` then creates the character with its seven attribute tracks and the starter grants (a proposal, not a confirmed balance decision): 150 gold, all eleven skills at level 1, and 18 Copper Ore, 12 Willow Log and 2 Quartz. Each grant writes a ledger entry with reason `starter_grant` and operation ID `character_created`. `characters` also holds the idle summary shown in the game state (`last_message`, `completed_cycles`). `character_active_actions.action_run_id` points at the `character_action_runs` row of the running action (a composite foreign key, so it must belong to the same character). `account_sessions` stores login sessions as SHA-256 token hashes; `accounts.status` is limited to `active`, `suspended`, `banned`.

PostgreSQL guards the structural invariants already known: email uniqueness is case-insensitive; wallet and stack balances cannot be negative; ledger deltas cannot be zero; wallet/inventory ledgers and settlement batches reject updates/deletes; ledger operation keys are idempotent at the appropriate character scope; idempotency records must reference a real character; action request IDs are unique per character; settlement sequence numbers are unique per action run; and composite foreign keys ensure settlement batches and equipped instances belong to the same character as their parent action/slot. Account and character deletion is restricted: auditable history is retained rather than cascade-deleted. Migration verifies index ownership, uniqueness and definitions plus ownership constraints and triggers after installing them, so a same-named but incompatible database object fails closed. The game settlement transaction described above relies on these guards: a bug that tried to double-credit or rewrite history would fail on a constraint and roll back.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/healthz` | Process health; does not require the database. |
| `GET` | `/readyz` | PostgreSQL readiness check. |
| `GET` | `/v1/game/state` | Bearer. Settles and returns the logged-in character's state. |
| `GET` | `/v1/game/items` | Bearer. Every canonical resource's `name` and `family`, keyed by item id, for labelling inventory stacks. |
| `GET` | `/v1/game/skilling` | Bearer. Settles, then returns the gathering and Cooking screen: `fishing`, `mining`, `woodcutting` and `cooking` level and XP band (`level`, `xp`, `levelXp`, `nextLevelXp`, plus `maxLevel` 99, `maxXp` and `mastered`), every canonical spot (`fishingSpots`, `miningSpots`, `woodcuttingSpots`, each with `regions`, home region first) and cooking recipe with `unlocked`, owned counts and `maxBatches`, the `active` action with its frozen `rules`, `combatActive`, and `serverNow`. |
| `POST` | `/v1/game/actions/start` | Bearer. Settles, then starts one skill action. `{"skillId","targetId"}`: fishing needs a canonical fish (`fish_XX`), mining an ore (`ore_XX`), woodcutting a log (`wood_XX`), and cooking a canonical cooking recipe (`recipe_food_XX`); their numbers are frozen into the run (`rules_snapshot`) and the run's `content_id` is the target. Errors: `game_unknown_target` (400), `game_skill_level_too_low` (409), `game_not_enough_ingredients` (409). Starting ends a running Combat. Cooking consumes its inputs per batch and its run closes as `finished` when they run out (settlement `exhausted: true`, `costs`). |
| `POST` | `/v1/game/actions/stop` | Bearer. Settles, then stops the current action. |
| `POST` | `/v1/game/actions/settle` | Bearer. Settles unpaid cycles without changing the action. |
| `PATCH` | `/v1/profile/visage` | Bearer. Settles, then changes the character's visage. |
| `POST` | `/v1/api/account/check_email` | `{"email"}` → `{"email","exists"}`. Rate-limited. |
| `POST` | `/v1/api/account/register` | `{"email","password"}` → session. Rate-limited. Creates an `active` account; no character. |
| `POST` | `/v1/api/account/login` | `{"email","password"}` → session. Rate-limited. |
| `POST` | `/v1/api/account/logout` | Bearer. Revokes this session only → `{"success":true}`. |
| `GET` | `/v1/api/account/profile` | Bearer → `{"account":{...}}`. |

### Account routes

Session response (register and login log the account in):

```json
{"token":"<43 chars>","tokenType":"Bearer","expiresAt":"…","account":{"accountId":"<uuid>","email":"a@b.com","status":"active","createdAt":"…"}}
```

Send `Authorization: Bearer <token>` on logout and profile. Account errors are `{"error":{"code","message"}}` with codes from `ad-framework/lib/consts/errormsg`:

| Code | HTTP | When |
|---|---|---|
| `invalid_param` | 400 | malformed JSON, unknown fields, body over 64 KiB |
| `account_invalid_email` | 400 | not a single plain address, or over 320 bytes |
| `account_invalid_password` | 400 | not 12–128 characters, or over 72 bytes (bcrypt limit) |
| `account_email_taken` | 409 | email already registered, in any letter case |
| `account_invalid_credentials` | 401 | wrong password or unknown email (same response for both) |
| `account_disabled` | 403 | correct password but status is not `active` |
| `unauthorized` | 401 | missing, unknown, expired or revoked token, or inactive account |
| `too_many_requests` | 429 | over the per-IP limit (default 20 per minute) |
| `service_unavailable` | 503 | PostgreSQL is not configured |
| `system_error` | 500 | anything else; details are only logged |

### Gear stat lines

A weapon's `equipment_instances.rolled_stats` is a version-2 roll (decision 68): `{"version":2,"rules","type","weapon","channel","tier","base","attributes":[...],"offense":[...]}`, where every line is `{"stat","unit","value","min","max","quality"}` and `quality` is `grey`, `white`, `blue` or `gold`. The server validates a stored roll before using it. The +5 weapons made before decision 68 (`{"meleeAttack":5}` and similar) are read as one fixed base line. API responses never expose the raw roll; each weapon instance instead carries a view:

```json
"gear": {"name":"Willow Bow","type":"bow","slot":"weapon","tier":1,"legacy":false,
  "lines":[{"kind":"base","stat":"flatWeaponAttack","label":"Flat Ranged Attack","unit":"flat","value":8,"min":6,"max":8,"quality":"blue"},
           {"kind":"attribute","stat":"agility","label":"Agility","unit":"flat","value":2,"min":2,"max":3,"quality":"grey"},
           {"kind":"offense","stat":"penetration","label":"Armour Penetration","unit":"percent","value":0.9,"min":0.8,"max":1.0,"quality":"white"}]}
```

Armour and amulets (decision 69) store a version-2 roll `{"version":2,"rules","slot","tier","base","attributes":[...],"defense":[...],"offense":[...]}`; only amulets have `offense`. Their `gear` view has the same shape with `slot` set, and lines of kind `base`, `attribute`, `defense` and (amulets) `offense`. The profile gains a `healingReceived` utility stat, which scales Combat's automatic heals.

Every `gear` view also has `requiredLevel` and `requiredAttribute` (decision 74): the level needed to equip the item and what it is checked against, `strength`, `agility`, `dexterity` or `intelligence` for a weapon (the attribute its type trains) or `highest` for any other item. `tier` is the item's own rolled tier: a template with `tier_weights` rolls its tier when the item is made, the higher tier rarer, and the roll's ranges and line counts follow that tier.

### Character and battle routes

All need PostgreSQL and `Authorization: Bearer <token>`. Errors use the same `{"error":{"code","message"}}` shape.

| Method | Path | Body | Returns |
|---|---|---|---|
| `POST` | `/v1/api/character/create` | `{"name","visageId"}` | The character, as in `info`. One character per account; all seven attributes start at level 1 with 0 XP. |
| `GET` | `/v1/api/character/info` | — | `{"character", "attributes":[{"attribute","level","xp","levelXp","nextLevelXp"}], "stats", "combatVersion"}`. `stats` is derived from attribute levels only (no gear yet). |
| `POST` | `/v1/api/character/profile` | Compatibility `{"weapon","relic"}` fields are ignored | The combat profile from the server-owned equipped loadout (below). |
| `GET` | `/v1/api/character/equipment` | — | Owned equipment instances and their equipped slots. Each rolled instance carries `gear` (see below); before decision 69 this field was named `weapon`. `combatLevels` gives the character's Strength, Agility, Dexterity and Intelligence levels, which equipment requirements check (decision 74). |
| `POST` | `/v1/api/character/equipment/equip` | `{"slotId","equipmentInstanceId"}` | Equips an owned item in its own slot: `weapon`, `shield`, `helm`, `chest`, `legs`, `boots` or `amulet`. An item in the wrong slot is rejected with `invalid_param`. An item above the character's level is rejected with `equipment_level_too_low` (409): a weapon checks the attribute its type trains, any other item the highest of the four combat attributes (decision 74). Every equipped item's rolled lines feed the combat profile. Refused while Combat is running. | An emblem (`emblem_bulwark`, `emblem_ward`, `emblem_fortune`) goes only in the `emblem` slot; it has no roll or level requirement, and its `gear` view has one `training` line naming the attribute that takes 25% of Combat XP (decision 78).
| `POST` | `/v1/api/character/equipment/unequip` | `{"slotId"}` | Unequips the item in any of the seven slots. Refused while Combat is running. |
| `GET` | `/v1/api/character/healing-consumable-options` | — | Every canonical `restore_health` food/potion with `itemId`, `name`, `family`, `healAmount`, `ownedQuantity`, `equipped`, plus `autoHealThresholdPercent`. |
| `GET`/`PUT` | `/v1/api/character/healing-consumable-loadout` | `{"healingConsumableItemId","autoHealThresholdPercent"}` | Reads or saves the equipped healing consumable (food or potion). Saving during a live Combat is allowed and applies from the next run; the live run keeps its frozen supplies. CORS allows `PUT` (it was missing before 2026-12-15, so browsers could not save this). |
| `POST` | `/v1/api/character/potions/use` | `{"itemId","quantity?","requestId"}` | Drinks `quantity` (1–16, default 1) of one combat buff elixir (`attack_bonus`, `defence_bonus` or `healing_bonus`) at once (decision 151): debits that many and gives one buff lasting `quantity` × its duration, added after any time the same elixir still has left. Replays are owner-scoped and return `replayed: true`. |
| `POST` | `/v1/api/character/consumables/use` | `{"itemId","requestId"}` | The Inventory Use action (decision 63). A `restore_health` food/potion debits one item and raises persistent Combat HP by its canonical amount, capped at max: `{"itemId","kind":"restore_health","healed","health":{"currentHp","maxHp"},"inventoryQuantity","replayed"}`. `potion_01` delegates to `potions/use` and returns `kind: "timed_effect"` with `effect`. Errors: `invalid_param` (not a usable consumable), `consumable_not_owned` 409, `consumable_health_full` 409, `battle_in_progress` / `battle_farm_in_progress` 409. Owner-scoped idempotent replay. |
| `GET` | `/v1/api/character/health` | — | Persistent Combat health `{"currentHp","maxHp"}`; a never-fought character reports max HP. Outside Combat the saved value recovers 4% of max HP per minute since it was saved (decision 77); during a live Combat it is the run's start value and does not recover. |
| `GET` | `/v1/api/shop/items` | — | Hearthmeadow Supply items. A weapon, armour or amulet item has `templateId` and `gear` `{"type","slot","tier","baseLabel","baseMin","baseMax","attributeLines","bonusLines","bonusKind"}` describing what its roll can be (`bonusKind` is `offense`, `defense` or `bonus` for amulets); quantity is always 1. Tier-1 items: Copper Sword, Willow Bow, Willow Staff, Copper Helm/Chest/Legs/Boots/Shield and Quartz Amulet. |
| `POST` | `/v1/api/shop/buy` | `{"itemId","quantity","requestId"}` | Buys an item. A weapon, armour piece or amulet is rolled on purchase and returned as `equipment` (with its `gear` view). Replays return the same result. |
| `POST` | `/v1/api/shop/sell` | `{"itemId","quantity","requestId"}` | Sells stackable items the shop buys (`sellPrices` in `GET /shop/items`: boss trophies at 30 gold, raw ore, logs, herbs, fish, gems, hides and fibre at 2 gold × tier). Returns `itemId`, `quantity`, `unitPrice`, `totalPrice` and the new `gold`. Idempotent by `requestId`. |
| `GET` | `/v1/api/character/potions/active` | — | Server-time-filtered active timed effects (`effects`, `serverNow`); expired rows are omitted without a background cleanup job. Also `options` (owned combat buff elixirs: `itemId`, `effectType`, `percent`, `durationSeconds`, `owned`) and `maxQuantity` (decision 151). |
| `GET` | `/v1/api/character/recipes/consumables` | — | The active canonical food/potion recipes with required skill level, current unlock state, canonical input/output quantities and the character's owned ingredient quantities. |
| `POST` | `/v1/api/character/recipes/consumables/craft` | `{"recipeId","quantity","requestId"}` | Atomically debits canonical inputs and credits canonical output through inventory ledger rows. Client-supplied item IDs, rewards and effects are rejected because the body permits none. |
| `GET` | `/v1/api/character/recipes/smelting` | — | The canonical same-tier ore-to-bar conversions, with Smelting unlock state and owned ore quantities. |
| `POST` | `/v1/api/character/recipes/smelting/smelt` | `{"recipeId","quantity","requestId"}` | Atomically debits exactly one canonical ore input, credits its matching bar, awards canonical Smelting XP and records owner-scoped idempotency. Mixed ore, client-selected outputs and client XP values are impossible through the request contract. |
| `GET` | `/v1/api/character/recipes/equipment` | — | Field Gear recipes only: the canonical tier-1 and tier-2 recipe-source equipment templates, with required Crafting level, current unlock state, canonical ingredient quantities and the character's owned quantities. Each recipe's `output` is `{"templateId","name","slot","tier"}`, with the template's player-facing name and slot (decision 139). Monster, elite, boss and unique templates are not exposed. |
| `POST` | `/v1/api/character/recipes/equipment/craft` | `{"recipeId","quantity","requestId"}` | Atomically debits canonical materials through inventory-ledger rows and creates one bound durable equipment instance per item. The response returns the actual field-rolled instances, never a stack. The server owns the template, roll, recipe inputs and source profile; the body permits none of them. |
| `POST` | `/v1/api/battle/preview` | `{"monsterId","weapon","relic"}` | How a fight would go (below). Fights and records nothing. |
| `GET` | `/v1/api/battle/zones` | — | All 12 catalog zones in difficulty order, with `active` marking the ones that can be fought. Each zone also has `suggestedLevel` (the weapon level of the gear tier a hunter arrives with; omitted for test zones) and, for active zones, `monsters` `[{"monsterId","name","rank"}]` in catalog order. The response has `combatLevel`, the character's highest combat attribute level (decision 140). |
| `POST` | `/v1/api/battle/monsters` | `{"zoneId"}` | The active zone's monsters with their full combat profile. Rates are percentages (accuracy `92` = 92%). |
| `POST` | `/v1/api/battle/fight` | `{"zoneId","requestId"}` | One resolved encounter against a server-random monster from the active zone (below). Compatibility weapon/relic fields are ignored. |
| `GET` | `/v1/api/battle/meta` | — | Safe authoritative UI metadata: combat version, live feature flags, manual/Farm durations, Farm respawn, history defaults/cap, and request-ID limit. It never returns configuration secrets or DSNs. |
| `POST` | `/v1/api/battle/farm/start` | `{"zoneId","requestId"}` | Starts a zone Farm with server-selected encounters: each fight draws one of the zone's normals (weight 9,900 each) or elites (300 each, decision 73); bosses are never entered. The weights are frozen into the run. It snapshots the equipped healing-food plan and reserves its current stock. `monsterId` remains a legacy fixed-monster fallback, accepted only for a normal monster (an elite or boss answers 404 `battle_monster_not_found`). `requestId` optional. |
| `POST` | `/v1/api/battle/farm/status` | `{"afterSequence"}` | Credits completed fights and returns bounded encounter/loot feed entries after the optional cursor; `farm` is null when none is running. With no hunt running, `bossFight` is a solo or party boss fight still playing out (decision 144): `battleId`, `monsterId`, `monsterName`, `party`, `partnerName`, `startedAt`, `endsAt`, `playerMaxHp`, `playerStartHp` and the hunter's `hpFrames` (`t`, `hp`), never the result. |
| `POST` | `/v1/api/battle/farm/stop` | `{"requestId"}` | Credits every finished fight, ends the Farm and returns its totals. |
| `GET` | `/v1/api/battle/farm/history?limit=&beforeRunId=` | — | Owner-scoped terminal Farm reports, newest first (`stopped_at DESC, id DESC`). `limit` defaults to `Battle.HistoryLimit` and is capped at 100. Cursor paging: pass the previous page's `nextBeforeRunId` as `beforeRunId`; `nextBeforeRunId` is `null` on the last page. A malformed cursor, or a cursor combined with `offset > 0`, is `invalid_param`; a missing, active or foreign cursor is `battle_farm_not_found`. The legacy `offset` is still accepted without a cursor. Each run's `settlement.equipment` lists the unique items it dropped, with the stats saved at settlement (empty when none dropped). A run hunted in a party carries `party` (the shared hunt report: members with names, damage share and rewards; decision 150). |
| `GET` | `/v1/api/battle/farm/{runId}` | — | Owner-scoped Farm report. It settles an active requested Farm through the normal server-authoritative status rules; if it remains active, returns an explicit active snapshot instead of inventing terminal totals. |
| `GET` | `/v1/api/battle/bosses` | — | Zone boss challenges (decision 76). Returns `healCap`, `timeLimitSeconds`, the equipped `healItemId`, `healsAvailable`, `currentHp`, `maxHp`, `farmRunning`, and `bosses`: each with zone, HP, defense, magic resistance, `final`, the zone it unlocks, `sigilItemId`, `sigilsHeld`/`sigilCap`, `wins`, `dryWins`/`pityAfter`, trophy, equipment chances and `estimate` `{chance, low, high, seeds, wins}` (10,000 simulated fights, 95% range). `estimate` is null while a Combat run is going. `serverNow`, and `activeFight` (the full challenge response of a solo boss fight still playing out, decision 144) when there is one. With `?estimates=lazy` it returns only estimates already measured for the current inputs and leaves the rest null, so the list costs no simulation; the client measures each shown boss with `bosses/estimate`. |
| `POST` | `/v1/api/battle/bosses/estimate` | `{"monsterId"}` | Measures one boss's `estimate` now (same inputs, seeds and cache as the list). Returns `{monsterId, estimate, farmRunning}`; `estimate` is null while a Combat run is going. `boss_not_challengeable` (404) for a monster that is not a challenge boss. |
| `GET` | `/v1/api/battle/bosses/fights?limit=&before=` | — | Finished solo and party boss fights, newest first by end time (decision 144; `limit` 1–50, default 20): each is the stored challenge response without `events`; a party fight is the hunter's own summary with `party`, `partnerName` and `eligible`. A fight still playing out is left out. Paging (decision 151): `nextBefore` is set when older fights exist; pass it as `before` (RFC 3339) for the next page. |
| `POST` | `/v1/api/battle/bosses/challenge` | `{"monsterId","requestId"}` | Spends one Sigil, decides the fight at once and records it to play out over its simulated length (decision 144: `startedAt`, `endsAt`, `playerStartHp`; until `endsAt` the character is busy, so another challenge, a hunt, crafting or using items is refused with `battle_in_progress`) (at most 30 heals, 5 minutes). Gold, items, Aether Dust, gear, XP, health and healing used are applied only when it ends, before the next signed-in request after `endsAt`; until then the win does not count in the bosses list. Returns `outcome` (`won`, `lost`, `timeout`), duration, both sides' HP, `healsUsed`, `gold`, `items`, `equipment`, `pityGuaranteed`, the `estimate` it was fought at, the updated `boss` view and the fight `events`. Refused while a Combat run is going. Replays with the same `requestId` return the stored result. |

**Combat profile** (`POST /v1/api/character/profile`): what the character fights with, and why.
- `loadout`: `weapon` (default `heavy_melee`), `relic`, the basic `attackSkill`, its `channel`, `attackPower` (that channel's attack), and the `weaponAttribute`/`relicAttribute` the loadout trains.
- `attributes`: the seven tracks as in `info`, plus `perLevel` (what one level adds, e.g. Strength `{"meleeAttack":2,"armorPenetration":0.05}`) and `trainedBy` (`weapon` or `relic` for this loadout).
- `stats`: the 20 derived stats (every `info` stat except the generic `attack`), each `{"stat","group","unit","value","cap","capped","sources":[{"source","value"}]}`. `group` is `offense`, `defense` or `utility`; `unit` is `flat`, `percent`, `perSecond` or `multiplier`. A source is `base`, an attribute name, `gear` (always absent until gear is persisted) or `cap` (the negative amount a cap removed). Sources always add up to `value`; a percentage bonus shows as the points it adds where it applies in the formula (Agility's attack-speed bonus, for example). `value` equals the stat in `info` and in a fight.

**Battle preview** (`POST /v1/api/battle/preview`): uses the same stats as a fight.
- `odds.player` / `odds.monster`: `maxHp`; `attack` — the weapon attack or the monster's basic attack against the other side's unbuffed stats: `hitChance`, `critChance` (after critical resistance; 0 if the skill cannot crit), `mitigation`, `damage` and `critDamage` of one hit, `expectedDamage` per attack (misses included), `attacksPerSecond`, `expectedDps`; `secondsToDefeatOpponent` (opponent max HP ÷ expected DPS, or null). The monster side lists its `specialSkills`, which the odds leave out.
- `simulation`: 200 fights through the real encounter loop, monster abilities included, with seeds 1–200, so the same profile and monster always give the same numbers: `wins`, `losses`, `timeouts`, `winRate`, `averageWinSeconds`, `averagePlayerHpLeftOnWin`, `averageLossSeconds`. Measured worst case over the whole catalog: about 30 ms.
- `xpOnWin`: the XP split a win would award at the current levels; `playerStats`; `monster`; `combatVersion`.
- It ignores whether a fight is in progress and writes nothing.

**Fight rules (implementation of the combat design and monster catalog):**
- **Loadout:** the server resolves the owned equipped weapon; client weapon/relic values do not select combat style. The first live mapping is the bound Copper Sword (`gear_sword_01`) in the `weapon` slot, resolving to `heavy_melee` with validated rolled melee attack. Characters predating that grant fall back to unarmed heavy melee.
- **Resolution:** the server picks the seed and runs `combat.SimulateMonsterEncounter`. Both sides start at full HP and attack on their attack-speed schedule. Damage goes through the shared pipeline in `resolve.go`, using the zone's `K` as the mitigation constant. A fight is `won`, `lost` (player at 0 HP) or `timeout` (`Battle.MaxFightDuration`, default 10 minutes of fight time).
- **Monster abilities:** all 13 used by the catalog run. Special skills fire on their initial delay and cooldown in place of a basic attack. `flicker_strike` gives +10 Evasion points for 5s (cap 65), `ward_pulse` +15% MR for 6s, `armor_sunder` −12% player Defense for 6s, and `short_barrier` a 6%-max-HP shield for 8s that replaces itself. The phase rules are `phase_enrage` (+12% outgoing below 35% HP) and `phase_ward` (+15% MR from 70% HP). The catalog's effect text is checked against this library at start-up, so a changed or unknown ability stops the server instead of being ignored.
- **Encounter selection:** `zoneId` must name an active zone. The server chooses one of that zone's normal, elite or boss monsters using a server-generated seed; the client cannot choose a specific monster. The selected monster and seed are stored in the battle row, so retries replay the same encounter.
- **XP:** a win awards the monster's `base_xp`, represented and rounded to two decimal places, split 75% to the weapon attribute and 25% to the relic (100% weapon without a relic) by `AllocateCombatXP`. A capped track's share goes to the other track or to mastery XP. Levels follow `data/content/xp_curve.json`, capped at 99. Losses and timeouts award nothing, and nothing is lost.
- **Pacing:** a fight occupies the character for its simulated duration (`battle.finishesAt`). Another fight before then is refused with `409 battle_in_progress`. Combat decisions use a combat-slot advisory lock; only the attribute rows being updated are locked, so unrelated wallet, inventory, gift and buff writes are not blocked by a character-root lock.
- **Idempotency:** repeating a `requestId` returns the recorded fight (`"replayed": true`) and awards nothing new. Its event log is rebuilt from the stored seed and attribute snapshot. Reusing a `requestId` for a different zone or loadout is `409 battle_request_conflict`.
- **Loot and response:** on a win, the server rolls the selected monster's snapshotted `loot_profile` using a deterministic seed derivation, writes gold and items through the wallet/inventory ledgers in the same transaction, and persists the result with the battle's consumables snapshot. `battle` includes that immutable `gold` and `loot` summary; a replay returns the same summary and writes no additional ledger rows. `events` is the hit-by-hit log, each entry with `t`, `actor`, `skillId`, `hit`, `critical`, `damage`, `absorbed`, `effects`, and both sides' HP afterwards. A normal-monster fight is about 20–35 events, roughly 5 KB.
- **Healing consumables:** a player explicitly chooses one canonical `restore_health` item and a threshold. After an enemy hit the character survives, one selected item is consumed if the health lost is at least what it heals or HP is at or below the threshold (decision 88); it heals up to max HP. A hit that takes HP to zero is death and eats nothing (decision 86). No item is guessed from inventory. Actual consumption is ledgered and stored in the battle summary/replay snapshot. In a Farm the character also rests after each win, recovering 10% of max HP before the next fight (decision 77).
- **Timed attack potion:** only canonical `potion_01` (`attack_bonus`) is active. `POST /v1/api/character/potions/use` debits exactly one inventory item, snapshots canonical `percent`, `duration_seconds` and `highest_only_per_effect`, and refreshes the per-item effect expiry from server time. Player-requested use is rejected with `battle_in_progress` during a manual battle or `battle_farm_in_progress` during a Farm. Active effects resolve at a new manual battle/Farm start; the highest active effect for a given type wins. A start snapshots both the modified loadout/stat result and effect list, so later player use, expiry or external grants cannot modify that live action. Internal external grants deliberately bypass the active-action rejection but still affect only later starts. **Superseded in part by decision 151:** `defence_bonus` (defence %) and `healing_bonus` (healing received %) now apply like `attack_bonus`, and a solo hunt uses each buff only until it ends (a party hunt still uses the buffs active at its start for the whole hunt). `gather_yield_bonus` is stored/readable content but has no runtime semantics yet.
- **Consumable crafting:** startup loads exactly `recipe_food_01`, `recipe_potion_01`, and `recipe_potion_02` from canonical `recipes.json`, validated against their output resource's `source.recipe_id` in `resources.json`. A craft request names only a recipe, multiplier and request ID; it never grants skill XP. It takes the action-slot then combat-slot transaction locks, rejects a live manual battle or combat Farm (`battle_in_progress` / `battle_farm_in_progress`), verifies the required independent cooking/alchemy level and all owned ingredients, then appends input debits and output credit through the inventory ledger in one transaction. Repeating the request ID returns the stored response without new ledger rows. Missing recipe, unavailable skill, malformed bodies and invalid quantity return `invalid_param`; an insufficient stack returns `409 craft_insufficient_ingredients` with no partial debit.
- **Smelting:** startup derives exactly the canonical bar recipes marked `smelting`. Each must consume three units of one same-tier ore and output one matching bar; alloys and mixed inputs fail content validation. The request names only recipe, multiplier and request ID. The transaction takes action then combat locks, rejects a live manual battle/Farm, validates Smelting level and inventory, debits ore and credits the bar through immutable ledger rows, applies canonical Smelting XP, and persists an owner-scoped idempotency response. The client cannot select ore mixtures, output bars, or XP.
- **Field Gear crafting:** startup additionally derives the active Field Gear catalogue from `recipes.json` plus `equipment.json`. It exposes only recipe-source tier-1/tier-2 templates. The request supplies only recipe ID, multiplier and request ID; server-owned rules validate Crafting level and inputs, lock action/combat slots, reject live manual battle/Farm overlap, ledger-debit every material, then create one bound `equipment_instance` per item in the same transaction. Field rolls use the template's disclosed minimum, grey quality and a deliberately limited legal line package; the result persists normally and can be equipped. Replay returns the original equipment IDs without another debit or instance. No existing item or frozen run is modified.
- **Storage:** each fight is one `character_battles` row (seed, selected monster, outcome, HP left, XP, loadout, attribute and consumables snapshots, combat and monster balance versions) plus one `battle_resolved` `character_events` row. The hit log is not stored. XP fields use PostgreSQL `numeric(20,2)`; the API uses two-decimal numeric values.

| Code | HTTP | When |
|---|---|---|
| `character_not_found` | 404 | the account has no character yet |
| `character_exists` | 409 | the account already has one |
| `character_invalid_name` | 400 | not 3–24 letters, digits, single spaces, `'` or `-`, starting with a letter |
| `character_invalid_visage` | 400 | not `visage-01` … `visage-06` |
| `battle_zone_not_found` / `battle_monster_not_found` | 404 | unknown, or in a zone that isn't active |
| `battle_invalid_loadout` | 400 | unknown weapon or relic |
| `battle_invalid_request_id` | 400 | `requestId` missing or over 128 bytes |
| `battle_request_conflict` | 409 | `requestId` reused for a different fight |
| `battle_in_progress` | 409 | the previous fight's duration hasn't passed |
| `battle_farm_in_progress` | 409 | a manual fight while a Farm is running |
| `battle_farm_not_found` | 404 | `farm/stop` with no Farm running |
| `battle_zone_locked` | 409 | a Farm in a zone the character hasn't unlocked (Ironroot Quarry needs a Bramblehorn win) |
| `boss_not_challengeable` | 404 | not a configured zone boss |
| `boss_sigil_required` | 409 | no Sigil for the boss's zone |
| `shop_item_not_sellable` | 400 | the shop doesn't buy this item |
| `shop_not_enough_items` | 409 | selling more than the character owns |
| `craft_insufficient_ingredients` | 409 | a canonical craft's required input stack is insufficient |

**Combat Farm** (`/v1/api/battle/farm/*`): the idle loop. The character fights one monster again and again for up to 8 hours, and advances a pending aggregate whenever it asks.
- **No server timers.** Nothing runs between requests. Start fixes a plan: the stats, attack skill, monster profile, loot table, gear-roll rules, a random Farm seed, the respawn gap and the 8-hour deadline. It is stored as the run's `rules_snapshot`. Every later request replays the fights finished since the last checkpoint and adds them to the pending aggregate. Fight *n* uses seed `FightSeed(farmSeed, n)`, so the same fights come out however often, or rarely, the Farm is checked.
- **Timeline:** a fight starts at the checkpoint, lasts its simulated duration, then the respawn gap passes (`Battle.FarmRespawn`, default 2s) before the next. Only fights that have *finished* by now are credited. None finishing after the deadline (start + 8h) is credited.
- **Each fight:** it starts at full HP and uses the Start Farm-snapshotted food item, direct-heal amount, reserved stock and threshold. The stock carries across encounters; an exhausted stock cannot heal, and a loss or timeout ends the Farm as `defeated`. A win gives the monster's XP (split as in a manual fight, at the levels reached so far, so levels gained mid-Farm count for XP but the fight stats stay those of the start) and rolls the monster's loot table: gold in its range, stack-item drops by chance/quantity, and zero or more equipment templates by chance. Each successful equipment template is rolled with the frozen gear rules into a unique durable `equipment_instances` row at finalization.
- **Crediting:** polling advances only the timestamp checkpoint and a compact pending aggregate on `character_active_actions`; it does not append reward ledgers or mutate combat XP. At stop, deadline, defeat or replacement, one transaction applies the accumulated XP, one wallet delta and one inventory delta per item, creates every pending unique equipment instance, then writes one `action_settlement_batches` row with queryable `kills`, `xp_granted`, `mastery_xp` and `gold_granted` columns plus the stack-loot map in `loot_snapshot` JSON. The active-action row holds the checkpoint and pending aggregate. One request credits at most 20,000 fights; 8 hours of Mossrat (about 4,700) took under 0.2 s in tests.
- **One action at a time:** a Farm uses the same action slot as idle skills (`skill_id = combat_farm`). Starting a Farm credits and replaces a running idle skill or Farm. Every idle-game request (`/v1/game/*`) credits a running Farm first. Starting an idle skill replaces it, and stopping stops it. Manual fights are refused while it runs; a Farm can't start while a manual fight is still in progress.
- **Response** (all three): `farm` (`runId`, monster, `loadout`, frozen `foodLoadout`, `status` `active`/`finished`/`stopped`/`replaced`/`defeated`, `startedAt`, `endsAt`, `fightsCompleted`, `currentFightStartedAt`, `respawnSeconds`, `playerStats`), `settled` (what this call added to the pending aggregate: `fights`, `wins`, `gold`, `items`, `equipment`, `foodConsumed`, `xp`, `masteryXp`, `levelUps`, `endOutcome`), `totals` (the whole Farm when it ended or was replaced in this call), and the character's `gold` and `inventory` afterwards. Feed events also include their rolled `equipment` views. Unused reserved food returns exactly once at finalization. While active, pending Farm rewards are not yet in stack inventory projections. `start` and `stop` with a `requestId` replay their recorded response.
- **Historical reports:** terminal reports are rebuilt from the owner-scoped `character_action_runs` row and its `action_settlement_batches`, not from live combat content. They expose run/status/timestamps, snapshotted zone/loadout when present, and aggregate `kills`, total XP, per-attribute XP, mastery XP, gold and durable loot snapshots. Frozen food reservation and recorded consumption appear only when stored in the run/batch snapshots; no food-return quantity is reported because the current settlement summary does not persist one explicitly.
- **Loot tables** are in `data/content/loot_tables.json`, keyed by the monster's `loot_profile`. Stack outputs are canonical resource IDs; `equipment_drops` reference canonical `equipment.json` templates and startup rejects unknown templates. Hearthmeadow has one profile per monster: six selected normals have two uncraftable monster-specific templates each, all four elites have three each, and both bosses have six each—36 templates total. The other six normals have resource/gold rewards only. Every template records its `source.monster_id` provenance. The normal/elite profiles still supply `fish_01`, `herb_01`, and `herb_02`, the inputs for the implemented food/potion recipes. Chances are proposed balance.
- **Mock content:** with `Battle.MockMonsters: true` (on in `etc/backend.yaml`, for local development only), `data/content/mock_monsters.json` adds the always-open zone `training_grounds` with **Mossrat**, about 4 s per kill at level 1, and its loot table `training_grounds_mock_loot` (1–3 gold, `hide_01` always, `ore_01` 30%, `gem_01` 5%). Both are marked as test content, not balance.

**Config (`etc/backend.yaml` → `Battle`):** `ContentDir` (`../data/content`), `ActiveZones` (default only `hearthmeadow`), `MaxFightDuration`, `HistoryLimit`, `MockMonsters`, `FarmRespawn`.

**Not built yet:** Specialist Crafting (tiers 7–14), Masterwork Crafting (tiers 15–20), equipment salvage/recrafting, party scaling and World Bosses. Field Gear and the player-facing Inventory crafting UI are implemented only for canonical tier-1/tier-2 recipe-source templates.

**Account status** is `active`, `suspended` or `banned` (a database check). Registration creates `active` accounts. Only `active` accounts can log in or use their sessions, so suspending or banning an account stops its tokens immediately. A wrong password never reveals the status. There is no admin endpoint yet; an operator sets the status in the database.

**Security notes:**
- **Passwords:** bcrypt, cost 10. Unknown-email logins still run a bcrypt comparison, so timing doesn't reveal which emails exist.
- **Tokens:** 32 random bytes. Only their SHA-256 is stored (`account_sessions.token_hash`). They expire after the TTL and are never extended; `last_seen_at` is updated at most once a minute.
- **Email lookup:** `check_email` reveals whether an email is registered, which live sign-up feedback needs; it and register/login are rate-limited per client IP. The limiter is in memory per process and keys on the TCP peer address, so running behind a proxy needs a trusted-proxy rule in `middleware.ClientIP`.
- **Logging:** request bodies are never logged.
- **Not built yet:** email verification, password reset or change, and listing or revoking other sessions.


Mutation body fields:

```json
{"skillId":"mining","requestId":"client-generated-operation-id"}
```

The visage endpoint uses `visageId` instead of `skillId`. `Idempotency-Key` takes precedence over the body `requestId`. Request IDs are at most 128 characters (else `400 game_invalid_request_id`). Without a character the game routes answer `404 character_not_found`; an unknown skill is `400 game_unknown_skill`; an invalid visage is `400 character_invalid_visage`. A repeated request for the same character and operation ID returns the originally committed mutation response; reward credits and checkpoints are not duplicated.

## Settlement contract

- `startedAt` and `endsAt` are server timestamps in Unix milliseconds.
- Effective settlement time is `min(server_now, endsAt)`.
- New cycles are `floor((effective_time - startedAt) / skill_duration) - credited_cycles`.
- The eight-hour deadline is never extended by reads, reconnects or repeated settlement calls.
- Wallet and inventory ledger entries, stack and skill projections, the settlement batch, action run and active-action rows and the idempotency record commit in one PostgreSQL transaction. Idle mutations use the action-slot advisory lock; combat/Farm finalization also takes the combat-slot advisory lock and locks only the rows it updates.
- A settlement batch covers `[startedAt + previously credited cycles × duration, + new cycles × duration)` of its run; its sequence numbers start at 0 per run.
- Shared world-boss deadlines and notifications are intentionally outside this personal-action transaction; they will use durable jobs later.

## Deliberate non-goals in this slice

There is no email verification, password-reset flow, CSRF policy, account/alt-limit policy, marketplace, guild operation, combat encounter replay, equipment mutation, `character_events` writes for idle actions, or payment integration yet. Rate limiting covers only check-email, register and login, in memory per process. Registration is not safe to expose publicly until the abuse-prevention pieces are implemented.

## Persistent Starweaving

See [Starweaving implementation](../gameplay/STARWEAVING.md) for GET `/v1/game/starweaving`, POST `/v1/game/starweaving/buy`, study start/stop and the server-owned catalogue.
