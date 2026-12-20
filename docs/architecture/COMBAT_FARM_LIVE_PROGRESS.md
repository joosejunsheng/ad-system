# Current Combat Farm progress contract

Implemented Go/PostgreSQL settlement and React presentation. The server remains authoritative; the browser interpolates animation from returned state and never awards rewards.

A zone hunt snapshots a weighted normal/elite encounter table, seed, combat/loot configuration, equipped gear, consumables, buffs and progression rules at start. Each subsequent encounter is selected deterministically. Fixed-monster compatibility hunts accept normal monsters only. Mid-run equipment or content changes cannot rewrite an active run. Every explicit start allows at most eight hours; defeat ends the hunt.

Farm status supplies the current encounter and a bounded sequence-based presentation feed. `afterSequence` supports incremental reads; a truncated feed tells the client to recover from the authoritative state rather than infer missing rewards. Aggregate settlement and durable reward ledgers remain the source of truth. Run history/detail uses owner-scoped API reads. No Redis or SSE service is required by this contract.

React renders the active duel, HP, attack effects, run totals, supply stock and rewards. Shared polling/cache avoids independent duplicate consumers. Party hunts and boss challenges use their own current contracts; do not apply a solo fixed-monster draft to them. See [Backend API](BACKEND_API.md) and [Frontend architecture](FRONTEND_ARCHITECTURE.md) for routes and implementation seams.

Primary sources: ad-backend/internal/logic/game/farm.go (snapshot, feed and settlement), ad-backend/internal/handler/game routes, and ad-frontend/src/features/combat. Historical proposals and benchmark estimates are in Git history.
