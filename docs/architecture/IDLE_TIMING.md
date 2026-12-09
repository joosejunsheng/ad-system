# Idle timing architecture proposal

Recorded 2026-12-05. Proposed design, not implemented. The database and framework are still undecided. This contributes to P1-03 and P1-04 without completing either task.

## Calculate elapsed progress when needed

Store a persistent action record rather than keeping a process or a ticking timer alive for every offline character. The record includes an action ID, character, start time, eight-hour deadline, simulation checkpoint, credited cycle count, relevant rules version, and any equipment/buff/random-state information needed for reproducible results.

For constant-duration gathering with adequate supplies:

```text
effective_end = min(authoritative_now, action_deadline)
elapsed = max(0, effective_end - started_at)
completed_cycles = floor(elapsed / cycle_duration)
new_cycles = max(0, completed_cycles - previously_credited_cycles)
```

Example: one ore each 30 seconds, started at 09:00, deadline 17:00. A first return at 12:00 earns 360 ore. A subsequent return at 20:00 earns another 600, for 960 total. A second request at the same time earns zero. These are illustrative rates, not catalogue balance.

Settle before showing authoritative progress or performing a dependent mutation such as stopping, changing action/equipment, spending or selling inventory, or restarting. Preserve unfinished cycle progress across ordinary settlement calls. Never restart the eight-hour allowance simply because progress was read. Define explicit stop/switch partial-cycle policy during implementation.

If nobody interacts with the character at the deadline, the database row may still say active, but its effective state is expired and no later time produces rewards. A punctual database update is unnecessary for the reward rule itself.

## Atomic updates and consistent time

Serialize settlement and dependent inventory changes per character. In one short transaction, read/lock current state, compute unpaid progress, consume inputs, credit rewards, and advance the checkpoint. All participating mutation routes must use that protocol. Transactions/unique operation IDs prevent duplicate credits and duplicate starts after retried requests; do not rely solely on a client-provided request ID.

Reserve training materials/food up front or settle before any mutation that could remove them. Choose one consistent policy before runtime implementation. Do not calculate eight hours using the inventory observed only at the end if resources changed during that period.

Use authoritative server/database time, with one cutoff per settlement and no backwards checkpoint movement. With row locking, acquire the current state before sampling the settlement cutoff; a transaction-start timestamp may predate time spent waiting for the lock. Client countdowns are display estimates only.

PostgreSQL is one possible implementation: its row locks can serialize competing updates; its time functions distinguish transaction-start time from current wall-clock time. This does not commit the project to PostgreSQL. [Row locking](https://www.postgresql.org/docs/18/explicit-locking.html), [time functions](https://www.postgresql.org/docs/18/functions-datetime.html).

## Accrued rewards and crash recovery

The backend owns both reward calculation and persistent inventory. The frontend can animate an estimate, but cannot supply an accepted ore count. Before starting the visible action, commit its action ID, start timestamp, deadline, applicable rules, input reservations where used, and replay state to durable storage. A browser acknowledgement is sent only after that commit. If the acknowledgement is lost, retry/read by operation ID to discover the already-started action rather than create another.

Distinguish the materialized inventory balance from pending earned rewards. Suppose inventory contains 100 ore and a saved action produces one ore per 30 seconds. Two hours later, 240 ore have accrued even if no inventory row has changed. On a request for usable inventory, the server calculates the 240, adds them to obtain 340, and advances the credited-cycle counter in the same transaction. Ordinary periodic UI reconciliation can invoke this too; no per-ore write is required. Spending, listing, and other dependent operations first settle and validate authoritative state.

Crash cases:
- Browser closes or crashes: the committed action remains; reconnect calculates elapsed progress.
- Application server restarts before settlement: load the committed action and replay its unpaid interval.
- Crash during settlement before commit: inventory credits and checkpoint changes roll back together; retry recalculates the interval.
- Crash after commit but before the response arrives: inventory and checkpoint are both saved; retry sees already-credited cycles and does not duplicate rewards.
- Starting the action never committed: it never authoritatively started; the client must not claim success based only on a local animation.

This depends on correct transactions and durable database configuration. Database loss requires backups/recovery; timestamps do not protect against destruction of the storage itself. Proposed downtime policy: ordinary personal actions continue to accrue through application downtime until their saved deadline or earlier depletion/defeat, while shared events follow their own recovery policy. Preserve the applicable rules and random sequence so replay does not change outcomes. Buffs and changing rates require the segmented calculation described below.

## More complex simulations

The simple division applies only while rates and state are constant. Split calculations at buff/subscription expiry, level-dependent rate changes, depletion, or other material boundaries. Snapshot/version rules so balance changes do not unpredictably rewrite earlier activity.

Combat may require sequential encounter or event simulation to preserve HP, food, death, drops, and XP. It does not require waiting in real time. Persist secret random state or outcomes so retries, reloads, and splitting settlement into many calls do not reroll loot. Results for a single eight-hour settlement should match equivalent smaller settlements under the same events. Benchmark worst-case simulations and use bounded resumable jobs if needed; do not hold database locks over long replay work.

## Scheduling shared events

The 36 daily boss spawn times can be derived from the schedule. Notifications, shared encounter resolution, guild deadlines, and offline guild contributions may require background work even when players do not return. Use a small durable due-job worker with unique encounter IDs, retries, and idempotent effects. An indexed due-time query and atomic job claiming are a possible initial design; avoid repeatedly scanning every player.

Spawn frequency is not total boss cost: participant calculations and reward writes scale with participation. Multi-worker coordination can be added as load requires it. No dedicated timer process per player is necessary.

## Capacity and verification

Load depends on active requests, settlement complexity, shared-event participation, and database contention—not simply the number of offline accounts. For illustration, 100,000 uniformly distributed hourly check-ins average about 27.8 check-ins/second; this excludes all other traffic and bursts and is not a server-capacity claim. Local UI countdown animation should not cause per-second API calls.

Before adoption, test the eight-hour boundary, partial cycles, duplicate/concurrent requests, action switching, depleted supplies, buff expiry, restart after downtime, deterministic combat, and shared-event retries. No runtime tests or load tests exist yet.
