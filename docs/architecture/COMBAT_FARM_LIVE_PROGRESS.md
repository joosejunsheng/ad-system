# Combat Farm live-progress design

**Status:** partially implemented backend architecture, 2026-12-09 (Asia/Singapore). Zone-based deterministic encounters and the bounded PostgreSQL feed are implemented; React rendering/polling and optional SSE remain unfinished.

## Goal

Make an active 8-hour combat Farm feel live: the browser can show the monster currently being fought, encounter completions, rare elite/boss reveals, and loot earned during the run. Preserve the existing server-authoritative timestamp settlement model and avoid creating one durable database row per kill.

## Important current-state correction

The code does **not** yet select a random monster after every Farm kill:

- A manual `POST /v1/api/battle/fight` chooses one server-random monster from the submitted active `zoneId` and stores that chosen monster and seed in `character_battles`.
- A combat Farm starts with `monsterId`, snapshots that one monster into `farmRules.Plan`, and replays that same monster for the complete Farm. `FarmPlan` is therefore a fixed-monster loop.
- The current Farm response contains aggregate `settled` gains only. It cannot identify the monster that yielded an individual item.

The desired feature is therefore two changes: **zone-based per-encounter selection** and a **bounded presentation feed**.

## Decision

Use PostgreSQL as the authoritative run state and a normal authenticated Farm-status API as the recovery path. Do **not** add Redis for version one.

Redis with a 10-hour expiry would create a second, non-authoritative history that can disappear while an action run still exists. Redis Pub/Sub is not replayable; Redis Streams would add per-viewer cursors, trimming, reconnect and failure semantics that are unnecessary for one player reading their own active Farm. If a future version needs lower-latency cross-instance push, Redis may be a best-effort fan-out layer after PostgreSQL commits, never the reward or progress source of truth.

### Why this fits the existing architecture

- The server already replays deterministic fights from timestamps, seeds and a snapshot. It does no per-player background ticking.
- A player can reconnect, switch tabs, or use a second browser. `GET`/`POST` status must reconstruct the display from durable state instead of relying on a message that was received once.
- The game already aggregates Farm rewards in `character_active_actions.pending_rewards` and writes ledgers plus one `action_settlement_batches` row when the run ends. Keep that storage model.
- An eight-hour Farm has roughly hundreds to a few thousand fights. Storing an itemized permanent event for every encounter would grow with playtime; retaining only the newest 64 compact display entries needs about 22 KB per active Farm at an estimated 350 bytes per entry, while storing all 2,400 entries is roughly 820 KB for one run.

## Encounter-selection contract

### Start request

Replace the Farm's required `monsterId` with a zone and an encounter-policy version:

```json
{
  "zoneId": "emberwood_fringe",
  "weapon": "heavy_melee",
  "relic": "luck",
  "requestId": "6f3f3cdc-5c66-4b1d-a24e-0e1c5b41ec31"
}
```

The start transaction validates that the zone is active and snapshots all data required to replay the run:

```text
farmRules {
  encounterTable: [
    { monsterId, weight, tier }, ...
  ],
  encounterPolicyVersion,
  combatVersion,
  monsterBalanceVersion,
  lootBalanceVersion,
  playerStatsAtStart,
  loadout,
  farmSeed,
  respawnMs,
  endsAtMs
}
```

The submitted request must never choose normal/elite/boss directly. The server derives the selected monster for encounter `n` from the run seed and `n`, using the snapshotted weighted table. This makes each individual encounter deterministic and replayable, including rare elite and boss rolls.

### Recommended launch weighting

Make the weights explicit content, not a hard-coded random rule. A safe initial policy is normal-heavy and boss-excluding unless the run has an explicit boss-eligible rule:

```text
normal: 99.0%
elite:   1.0%
boss:    0.0%  // use scheduled/world bosses or an explicitly designed solo-boss policy
```

Do not quietly let a regular Farm roll catalog bosses. Bosses need their own reward, difficulty, visibility, anti-farming, and party-scaling policy. If solo Farm bosses are accepted later, version the policy and start with a very small configured weight, for example 0.01%, rather than embedding a probability in Go.

## Bounded live feed

### Durable active state

Extend `farmAccumulation` / `CharacterActiveAction.PendingRewards` with a fixed-size ring buffer. It is presentation data, not an accounting ledger:

```go
type FarmEncounterEvent struct {
    Sequence       int64             `json:"sequence"`       // monotonically increases within run
    MonsterID      string            `json:"monsterId"`
    MonsterName    string            `json:"monsterName"`    // snapshot/display-safe
    Tier           string            `json:"tier"`           // normal | elite | boss
    Outcome        string            `json:"outcome"`        // won | lost | timeout
    FinishedAt     time.Time         `json:"finishedAt"`
    Gold           int64             `json:"gold"`
    Items          map[string]int64  `json:"items"`
    Xp             map[string]float64 `json:"xp"`
}

type farmAccumulation struct {
    // Existing aggregate accounting fields remain.
    ...
    NextSequence int64                `json:"nextSequence"`
    RecentEvents []FarmEncounterEvent `json:"recentEvents"` // newest 64 only
}
```

Rules:

1. Generate an event only after an encounter has finished and its reward has been included in the aggregate.
2. Append it while `advanceFarm` replays completed fights; trim to the newest 64 events in the same transaction that advances the checkpoint.
3. A loss/timeout gets an event with empty loot and the terminal outcome; it lets the UI explain why the Farm stopped.
4. `settled` remains the accounting delta for this API call. `recentEvents` is only a UI feed. The two must never be used interchangeably.
5. The run-end `ActionSettlementBatch` continues to retain only aggregate queryable totals plus the final loot map. Do not put the entire event feed in `rewards_snapshot`.

A ring buffer survives refresh and backend restarts because it is in PostgreSQL with the active run. It disappears naturally when `finalizeFarm` deletes the active-action row; the complete run summary remains the aggregate settlement batch.

## Farm status API

Keep the existing endpoint shape but make status a read-and-settle projection request. The initial implementation can remain `POST /v1/api/battle/farm/status`; changing to `GET` is optional and should not be mixed with this feature.

Accept an optional client cursor:

```json
{"afterSequence": 184}
```

Return current presentation state in addition to the existing fields:

```json
{
  "farm": {
    "runId": "...",
    "zoneId": "emberwood_fringe",
    "status": "active",
    "fightsCompleted": 191,
    "currentEncounter": {
      "sequence": 192,
      "monsterId": "emberwood_fringe_normal_01_boar",
      "monsterName": "Boar",
      "tier": "normal",
      "startedAt": "2026-12-09T10:00:06Z",
      "expectedEndsAt": "2026-12-09T10:00:10Z"
    },
    "respawnUntil": null
  },
  "settled": {"fights": 3, "wins": 3, "gold": 7, "items": {"boar_hide": 2}},
  "feed": {
    "events": [
      {"sequence": 189, "monsterId": "...", "tier": "normal", "outcome": "won", "items": {"boar_hide": 1}},
      {"sequence": 190, "monsterId": "...", "tier": "elite", "outcome": "won", "items": {"ember_core": 1}}
    ],
    "nextSequence": 192,
    "truncated": false
  },
  "gold": 150,
  "inventory": {"boar_hide": 0}
}
```

Important semantics:

- `gold` and `inventory` remain the committed character projections. While the Farm remains active, they intentionally exclude pending Farm rewards.
- The UI displays `settled`/feed rewards in a **run overlay** and shows them as pending until stop, defeat, replacement or deadline finalization commits the aggregate.
- `currentEncounter` is a server-generated projection as of `serverNow`, not a client claim. It may be null during the respawn interval, after completion, or after defeat.
- If `afterSequence` precedes the 64-entry buffer, return the retained entries and `truncated: true`. The UI resets its scrolling feed and renders the authoritative aggregate run totals instead of attempting to invent missing individual drops.
- Every response includes `serverNow`. The frontend uses it to animate locally between polls; it does not alter rewards.

## Frontend behavior

1. Start the Farm, render the returned `currentEncounter`, and save `{runId, lastSequence}` in component state/session storage.
2. While the combat page is visible, call status every **5 seconds**. When hidden, use 30–60 seconds; immediately refresh on focus, reconnect, and route return.
3. Merge events by `(runId, sequence)`; duplicates are normal because retries and multiple tabs can request overlapping ranges.
4. Drive the HP bar, attack animation and countdown locally from `startedAt`, `expectedEndsAt`, `serverNow` and the deterministic fight data. Treat the next status response as the correction point.
5. On an elite or future boss event, use a stronger visual notification. Do not change the loop's settlement frequency merely because it is rare.
6. On `totals`, present a final summary grouped by monster/tier and item, then clear the active feed state after acknowledgement.

Five-second polling is deliberately not animation cadence. The browser paints animation at frame rate from timestamps; the server receives only a bounded settlement/projection request.

## Optional later push transport

Do this only after polling works and profiling demonstrates that five-second polling is the bottleneck or players need sub-second shared/combat visibility.

### SSE is the appropriate first push protocol

This game only needs server-to-browser Farm updates. Server-Sent Events provide named server-to-client events and event IDs suitable for reconnection cursors. The normal Farm status endpoint remains mandatory for initial load, recovery and reconciliation.

Suggested endpoint:

```text
GET /v1/api/battle/farm/stream
Authorization: Bearer <token>
Last-Event-ID: <runId>:<sequence>
```

After a successful Farm-status transaction commits:

1. publish the small feed delta to local subscribers;
2. send it over SSE with `id: <runId>:<sequence>`;
3. on reconnect, call status with the cursor before resuming SSE.

For a single backend process, an in-process subscriber hub is sufficient. For multiple API instances, publish **after commit** to Redis Pub/Sub or a bounded Redis Stream solely to fan out to the instance owning an open SSE connection. A dropped push must cause a later status/cursor recovery, never a reward discrepancy.

### Why not WebSockets first

WebSockets provide bidirectional sessions, but Farm progress does not require real-time client commands over the same connection. Start/stop remains authenticated HTTP with idempotency. WebSockets add connection lifecycle, load-balancing and bidirectional protocol concerns without improving authority or recovery.

### Why not Redis Streams as the Farm ledger

Redis Streams are persistent append-only logs with consumer cursors, acknowledgement and trimming behavior. That is useful for worker fan-out, but using it as the player's Farm history would require a stream per run or careful multiplexing, retention/trimming rules, cursor recovery, and a second consistency boundary with PostgreSQL. A ten-hour TTL is an arbitrary loss condition: a player returning after it expires still needs PostgreSQL to reconstruct the run. Keep Postgres as truth and use a small ring buffer.

## Storage and scale guardrails

- `recentEvents` maximum: 64 entries; hard-code the limit beside a test, not in the frontend.
- Event payload: compact IDs, numbers and quantities; no hit-by-hit combat logs, full monster profile, repeated player stats or duplicated image URLs.
- The full Farm summary contains aggregate `killsByMonster`, `killsByTier`, `items`, gold, XP and duration. These maps are small because the number of monster/item types is bounded, unlike fights.
- Add a `jsonb` size/serialization benchmark and an integration test that advances an eight-hour run with the maximum event buffer. The active-action JSON must not grow with total kills.
- Keep one settlement batch per finalized Farm. If product analytics later needs permanent per-encounter history, send sampled or aggregate analytics asynchronously; do not turn the player transaction path into an event warehouse.

## Implementation slices

1. **Model and pure simulation:** replace fixed `Plan.Monster` with a snapshotted weighted encounter table and deterministic `MonsterForFight(seed, sequence)`. Test repeatability and distribution boundaries.
2. **Farm accumulation:** add per-monster/per-tier aggregate counts and the 64-entry ring buffer. Generate event data while advancing a fight; cap it in all code paths.
3. **Status contract:** add `afterSequence`, `serverNow`, `currentEncounter`, respawn projection, cursor feed, truncation and final grouped summary. Preserve idempotency and old aggregate semantics during a versioned frontend rollout.
4. **Frontend:** add a Farm gateway, status scheduler, event merge/dedupe, current-monster card, pending-loot overlay and final summary.
5. **Validation:** deterministic polling-frequency equivalence; refresh and cursor recovery; two-tab duplicate delivery; loss/timeout; elite roll; buffer truncation; 8-hour maximum with no unbounded JSON; Farm end atomicity; no direct boss selection.
6. **Optional SSE:** only after the above is measured. Test reconnect using `Last-Event-ID` plus status reconciliation and multi-instance post-commit fan-out.

## Explicit open product decisions

1. Is a regular Farm permitted to roll solo bosses at all? Recommendation: **no** for first implementation; elites are the rare Farm excitement, while bosses remain explicit content.
2. What is the confirmed encounter weighting by zone and player state? Keep it content versioned and tuneable.
3. Are elite/boss drops immediately committed or intentionally pending until the Farm ends? Recommendation: preserve the current all-at-finalization rule for every reward; the UI can show them as pending.
4. Should a loss end on the first failed encounter? The current backend does; retain it until the product decision changes.
