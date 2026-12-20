# Aetherdungeon

The public site now opens on a cinematic fantasy homepage at `/`, with separate sign-in (`/login`), registration (`/register`) and game (`/play`) routes. The user-requested original design remains viewable at `/reference/home` for comparison; its illustrative demo content is not a gameplay contract. See [homepage reference notes](docs/design/homepage-reference/README.md).


A desktop-browser idle fantasy MMO with deep skills, equipment crafting, player trading, and a permanent conversation-based story. Aetherdungeon is the working project label. The creator is building with AI assistance, including original generated artwork.

This README is the development plan. [PROGRESS.md](PROGRESS.md) is the authoritative task-status and work-history file. Update both when the scope or next milestone changes; record changed product decisions in [docs/DECISIONS.md](docs/DECISIONS.md).

## Current state

Starweaving now has nine server-backed cumulative stars, permanent ranked benefits, eight-hour study and Combat damage/XP buffs. See [implementation and validation](docs/gameplay/STARWEAVING_IMPLEMENTATION.md); unavailable target activities remain gated.

A playable local prototype exists: a browser client, Python server and SQLite save support timestamp-based offline actions, ten non-combat skills including Smelting and Starweaving, instant crafting/enhancing, equipment, a short story quest and idle monster combat. Since 2026-12-08 the Python prototype client is **combat-first**: it shows only hunting, attributes and combat stats (decision 29). A separate `ad-frontend/` React/Vite client ports the supplied landing-page HTML structure and CSS verbatim, keeps the landing page focused on the realm pitch and visage selection, and routes `#play` to a dedicated Sanctuary-first gameplay dashboard. The Go backend serves the React-facing account and game API against Supabase PostgreSQL; a logged-in account creates one character, fights server-random catalog monsters by zone through `/v1/api/battle/fight`, and can run an 8-hour timestamp-settled combat Farm that keeps going with the browser closed. The server-backed client also has Fishing, Mining, Woodcutting and Cooking as idle actions that share Combat's one action slot, so fish can be cooked into the healing food Combat uses (decisions 65–66); an Inventory **Use** action for healing items; a healing picker on the Combat page; and cursor-paged Combat History. Every skill and combat attribute caps at level 99 on one shared XP curve, and the catalogue has 20 tiers (decision 67). Equipment is persisted per character: weapons, five armour slots and an amulet each roll several stat lines (base, attribute, and offense or defense lines, coloured grey/white/blue/gold by roll) and feed the combat profile (decisions 68–69). Tier-1 weapons, armour and the Quartz Amulet are sold in the shop, and Hearthmeadow drops roll tiers 1–4 with per-item level requirements (decisions 74–75). Hearthmeadow's two zone bosses can be challenged with Sigils dropped by elites, with an exact win-chance estimate, rare boss equipment, trophies and selling to the shop (decision 76). Combat is sustainable in Hearthmeado...

The generated progression catalogue contains 240 resources/products in 14 families, **528 equipment templates** (280 craftable tier bases, 20 hidden boss weapons and 228 monster target-farming templates), 340 recipes, 40 training actions, 22 Starweaving constellations, rolled stat-line rules for weapons (`weapon_stats.json`) and armour/amulets/accessories (`armour_stats.json`), generated combat-balance anchors (`combat_balance.json`) and a legacy proposed 36-spawn rotation across 20 bosses. The final supplied encounter catalog adds 216 monsters across 12 combat zones and four public World Bosses across five tiers. The economy catalogue retains 10 resource regions, with Hearthmeadow as their shared starter identity; generated balance values remain proposed until simulation/playtest, and only explicitly activated zones enter a playtest.

The current milestone is **P3: complete the internal playable loop**, alongside unfinished P1 specifications. The local P2 idle foundation is implemented and tested. New combat services follow [docs/gameplay/COMBAT_SYSTEM_DESIGN.md](docs/gameplay/COMBAT_SYSTEM_DESIGN.md); the Python idle combat slice remains legacy until save migration and balance simulations are complete. Expansion beyond the first material-consuming Crafting training action, enhancement, the mastery buff, and the accepted quest DAG remain before the full internal loop is complete. The bounded correction pass now implements the first Crafting training action and removes the instant-food bypass; automated tests and targeted live Workshop/training/equipment checks pass. The parchment/burgundy gameplay shell and three-pane Inventory are implemented, browser-checked and independently reviewed with no blockers. Next is visual feedback on this first slice; changes remain uncommitted pending exact release-scope verification. Fresh-character sustainability and acquisition-time tuning are explicitly deferred: prepared Farm fixtures and a single finite-stock browser run do not establish those guarantees. Decision 94 prioritizes code correctness and a minimal medieval gameplay-shell/Inventory remake before further tuning. No release date or budget has been committed.

All 280 existing equipment recipes now have runtime profiles through tier 20, including specialist/masterwork materials, compatible attribute selection and salvage. This completes the internal crafted-gear catalogue; it does not expand the first external playtest. See [crafting contract](docs/gameplay/EQUIPMENT_CRAFTING.md).

## Repositories

Since 2026-12-09 the project is four GitHub repositories, cloned side by side into one workspace folder (decision 46):

| Repository | Contents | Local check |
|---|---|---|
| [ad-system](https://github.com/joosejunsheng/ad-system) (this one) | Product and system documentation, decisions, progress, canonical content (`data/`), content tools (`tools/`), the legacy Python prototype (`legacy/`). No service code. | `python3 tools/validate_content.py` |
| [ad-framework](https://github.com/joosejunsheng/ad-framework) | Shared Go module `github.com/joosejunsheng/ad-framework`: PostgreSQL models, client, migration, error codes | `go vet ./... && go test ./...` |
| [ad-backend](https://github.com/joosejunsheng/ad-backend) | Go API server and `cmd/migrate`; reads `../ad-system/data/content` at runtime | `go vet ./... && go test ./... && go build ./...` |
| [ad-frontend](https://github.com/joosejunsheng/ad-frontend) | React/Vite client | `npm run build` |

There is no CI/CD for now (the user's decision, 2026-12-09): each repository only has to build and pass its checks locally.

Local workspace:

```sh
mkdir aetherdungeon && cd aetherdungeon
for r in ad-system ad-framework ad-backend ad-frontend; do gh repo clone joosejunsheng/$r; done
cp ad-system/tools/workspace/go.work .   # uses the local ad-framework instead of the tagged release
```

ad-backend depends on a tagged ad-framework release (`require github.com/joosejunsheng/ad-framework vX.Y.Z`). With `go.work` in the workspace folder, local framework changes are used immediately; without it, the tag is used. To release a framework change: merge it, tag `vX.Y.Z` in ad-framework, then bump the requirement in ad-backend (`GOPRIVATE=github.com/joosejunsheng/* go get github.com/joosejunsheng/ad-framework@vX.Y.Z`) and update the version in `go.work`'s `replace` line. Because the module is private, Go needs `GOPRIVATE=github.com/joosejunsheng/*` to fetch it (git uses the `gh` login).

## Product rules to preserve

- Each non-combat skill independently progresses from level 1 through 99, and so do the seven primary-attribute combat tracks; all share one XP curve capped at the level-99 threshold (decision 67), and each skill earns XP at its own pace, so 99 takes about 3,000 hours for production skills, 4,000–4,550 for gathering and about 6,000 for Starweaving (decision 79). Neither system has a shared character cap.
- One primary idle action repeats for up to eight hours; the player returns to restart. Supplies or defeat can stop it earlier.
- A character can learn every skill; equipped weapons determine combat style.
- Equipment crafting and enhancing are instant. Separate material-consuming idle training gives their skill XP.
- Equipment has absolute stat caps and limited enhancement attempts. Failures consume attempts without destroying equipment.
- Core story and progression are solo-friendly. Trading and later guild activities create the MMO experience.
- Main story chapters remain permanently available; the long-term goal is a release every two weeks for at least three years.
- Selected strong bound items can become tradable through a cash-purchased special item. The one-transfer Trade Writ policy is proposed, not a settled requirement.
- Subscription boosts are provisionally limited to +5% XP and +5% action speed, with equal idle limits, caps, and equal-skill item probabilities.

## First external playtest

Target one region, a short quest chain, a functioning marketplace, combat, and all ten non-combat skill loops: mining, woodcutting, fishing, cooking, herbalism, alchemy, smelting, crafting, enhancing, and starweaving. Smelting is the bar-refining skill; early Field Gear recipes are automatically known, use same-tier prerequisites and consume direct hides/fibre rather than leather/cloth (decision 81). The supplied 12-zone monster catalog and public World Boss schedule are expansion content; they are not all activated in the first playtest.

Hearthmeadow is both combat zone 1 and the shared starter identity for the separate 10-region resource catalogue; proposed starting content is Hearthmeadow and tiers 1–2. The full 20-tier, level-99 catalogue remains available for later expansion but is not required to ship in the first test. The internal prototype may initially use just mining and crafting before adding the remaining loops.

The playtest must let a player gather materials, train, craft and equip an item, fight, enhance it, advance a quest, list a tradable item, and return later to persisted progress. Include ordinary-enemy or gathering sources for necessary gems/hides so boss attendance does not block the core loop. Supply a defined source of gold before testing the marketplace.

Direct trading, commissions, guilds, large-scale world-boss operations, payments, mobile adaptation, and the complete story saga are later milestones.

## Development phases

Task status and evidence live in [PROGRESS.md](PROGRESS.md). These phases describe the intended delivery order, not calendar commitments.

| Phase | Deliverable | Dependencies | Exit condition |
|---|---|---|---|
| P0 | Saved requirements and catalogue | Design interview | Documents and machine-readable content exist; integrity validation passes |
| P1 | Playable-slice specification and architecture | P0 | Starting loops, sources/sinks, state model, wireframes, and technical choices are documented |
| P2 | Persistent idle foundation | P1 | Start, stop, reconnect, supply exhaustion, and eight-hour settlement work without duplicate rewards |
| P3 | Internal playable loop | P2 | Gather → train → craft → equip → fight → enhance → quest works and survives reload |
| P4 | External playtest | P3 | Nine non-combat skills plus combat, accounts, basic marketplace, onboarding, and useful feedback capture work together |
| P5 | Expanded economy and encounters | P4 evidence | Direct trades, commissions, binding enforcement, and world-boss rewards are reliable |
| P6 | Guild cooperation | P5 | Cooperative bosses, construction, and eventual leader scheduling work for asynchronous players |
| P7 | Release preparation | Validated earlier phases | Operational checks, content reserve, art consistency, and payment rules meet acceptance criteria |
| P8 | Ongoing story and expansion | Release readiness | Fortnightly stories remain permanent; updates preserve progression integrity and remain sustainable |

### Remaining P1 planning tasks

1. **P1-01 — Starting content.** Define the first region's resources, enemies, gold sources, starter inventory, recipes, and one quest chain. Connect every required material to an accessible source.
2. **P1-02 — Balance contracts.** Specify combat/food behaviour, production timing, XP, enhancement odds, item costs, and recipe unlocks. Keep provisional values clearly marked and estimate their progression impact.
3. **P1-03 — State and transactions.** Model characters, independent skill XP, stacks, unique gear instances, active actions, recipe knowledge, quests, currency, and ownership. Define atomic updates and retry behaviour.
4. **P1-04 — Architecture choice.** Select the client/server stack, transactional storage, local setup, content-loading approach, deployment path, and tests after checking current documentation. React/Vite and the Go/PostgreSQL API are implemented and connected through account sessions; deployment and production operations remain open. Record reasons and trade-offs; avoid extra services without a demonstrated need.
5. **P1-05 — Interface and art brief.** Plan the activity panel, offline summary, inventory, equipment, crafting, enhancement, and story journal. Establish a consistent original art direction before generating bulk assets.

### Accepted boss-pressure contract

Decision 92 replaces the median/timeout boss solver with authored fixed boss contracts and boss-only bounded healing pressure. Before promoting or committing the new targets, validate all 24 bosses against heavy melee, dagger, ranged and magic legal source-compatible entry/stronger gear, with independent outcome seeds and preserved eight-hour Farm-speed reliability. Potential/pets remain later work; they must not hide baseline style lockouts. Current evidence and remaining gates are in `PROGRESS.md`, [Boss-pressure acceptance](docs/gameplay/BOSS_PRESSURE_ACCEPTANCE.md), and `docs/gameplay/BOSS_ENCOUNTERS.md`.

The full 24-boss matrix and final Farm regression now pass; authored contracts are promoted. See [fixed boss contracts](docs/gameplay/BOSS_PRESSURE_CONTRACTS.md) and `tools/plans/boss_pressure_targets_2026_12_17.json` for the exact candidate and evidence. Near-automatic stronger builds remain explicit warnings, not proof of future-power headroom.

Decision 93 narrows the calibration process: reuse frozen legal fixtures, preserve passing bosses, locally refine failures with staged seed budgets, and require credible positive paired gear improvement rather than a universal five-point gain. Do not restart global gear searches. Acquisition-time guarantees, near-optimal equipment coverage, and numeric Potential/pet budgets are deferred; the complete final boss/Farm matrix and commit gate remain mandatory.

### Internal region progression

The internal scope is Hearthmeadow → Ironroot Quarry after Bramblehorn → Tideglass Coast after The Deep Maw (decisions 109–110). The Tideglass challenge order is The Salt Leviathan, then The Glass Reaper; Region 4 remains inactive even after victory. The same victory prerequisites apply to Farm and manual combat. No admin unlock or grant is needed or authorized. Reuse the accepted encounter balance. See `docs/architecture/ironroot-activation-verification.json` for the earlier two-zone milestone and `PROGRESS.md` for current verification and rollout status.

### Fixed-viewport gameplay layout

Use the full available viewport without document/page or sidebar scrolling (decision 106). Simplify the sidebar Farm readout, remove the repeated global Activity Journal, tighten Inventory heading space, and preserve the prior Attributes split layout: compact primary-attribute list on the left, existing detailed statistics on the right (decision 107). Long lists use explicit paging/selection rather than clipped content. Preserve rich Sanctuary and existing real controls; test all seven routes at desktop, laptop and mobile sizes.

### Unified gameplay HUD

Revamp every implemented gameplay screen with one minimal medieval visual system (decision 104). Generate local SVG backgrounds and container details; retain readable typography, existing art and all real actions. Verify desktop/mobile navigation, controls, dialogs, cascade/contrast and production build. Keep landing/auth outside the gameplay scope. Evidence and asset sources: `docs/art/hud/`.

### Monster and boss illustrations

Complete all 216 monster identities (144 normals, 48 elites, 24 bosses) plus four distinct World Bosses. User requires obvious normal → elite → boss threat and increasing visual strength across zone progression. Preserve six initial samples; author remaining 214 with distinct silhouettes/anatomy/materials, not recolours. All 220 illustrations and 880 PNGs are complete. User subsequently authorized frontend combat integration (decision 103): show canonical-ID enemy portraits in existing live/Farm combat, boss cards/results and relevant history. Preserve gameplay and content activation. Integration verification/status is tracked separately from art completion in `PROGRESS.md`; sources and previews: `docs/art/monsters/`.

### Runtime inventory identity reconciliation

Decision 101 supersedes merging: retire the twelve exact obsolete name-based IDs through ledger debits only, without canonical credits; preserve canonical quantities and Aether Dust. Prevent retired rewards returning and preserve audit history. Removal-only implementation and targeted PostgreSQL/frontend/browser verification are complete; live rollout remains separate. Active item artwork totals 208; eight unused legacy drawings are archived.

### Remaining item illustrations and display

Implemented and locally verified: the 207 defined non-equipment item identities (200 resources/products, sigil, trophies, emblems and proposed Trade Writ) and wire canonical-ID images into existing item surfaces. Preserve two existing potion images, all equipment artwork and runtime semantics. Validate source/export coverage, safe fallback, frontend byte synchronization, tests/build and isolated mounted views. The Trade Writ image does not implement purchases or trading.

### Equipment illustration and runtime display

The user authorized completing all 528 equipment illustrations and wiring them into the frontend. Finish the remaining artwork, retain immutable template IDs and existing gameplay contracts, then synchronize a complete frontend asset map with safe fallbacks. Verify image coverage, inventory/equipped/detail views and existing recipe/shop equipment surfaces through tests, a production build and mounted browser checks. Art availability must not activate unreleased content. Placeholder-named catalogue entries retain explicit provisional identity status; renaming and individual approval are separate from image integration. All 528 illustrations and frontend mappings are now implemented and locally verified; final independent review is tracked separately. Current evidence/status lives in `PROGRESS.md` and `docs/art/equipment/manifest.json`.

### Implementation approach

- Keep runtime formulas and reward settlement on the server. Client clocks and claimed outcomes cannot grant rewards.
- Proposed timing design: persist timestamps and calculate unpaid progress on interaction; no continuously ticking server timer per offline player. Shared-event deadlines use separate durable jobs. See [idle timing architecture](docs/architecture/IDLE_TIMING.md).
- Separate reusable simulation rules from presentation and content data. Use an injectable clock and random source for meaningful boundary tests.
- Load only an explicit active-content subset so unreleased tiers do not appear accidentally.
- Track unique equipment instances separately from stackable resources; rolled stats, binding, and remaining attempts belong to the instance.
- Integrate small complete loops, then expand. Do not generate every visual asset before the interface and item silhouettes are established.
- Use the same source of truth for runtime content and readable catalogue exports. Reconcile edits before regenerating files.

## Verification gates

Before P2 is complete, verify the eight-hour boundary, repeated settlement, reconnect, action switching, and material exhaustion. Before P3 is complete, verify independent XP, recipe checks, item caps, failed enhancement costs, combat defeat, and persistent quest objectives.

Before external trading, verify ownership, currency conservation, concurrent purchases, insufficient inventory, and retry safety. Before bosses and commissions, verify per-encounter loot issuance, reservations, eligibility, and binding across every ownership-transfer path.

The saved content validator checks data structure and references only. Passing it does not establish game balance, gameplay quality, payment correctness, or server security.

## Playtest learning goals

The primary questions are whether players voluntarily return across a week and whether they want the next story chapter. Observe return behaviour, action restarts, crafting comprehension, quest completion, and reasons for leaving. Numerical success thresholds remain undecided until the test cohort is defined.

After the internal loop works, measure the actual effort to implement and test several story episodes before setting a public fortnightly release schedule.

## Later decisions

Resolve decisions when their dependent phase approaches: blueprint trading, market fees, enhancement balance, multi-stat gear, boss enrolment and rare-drop protection, guild feature order, permanent versus single-transfer trade unlocks, subscription stacking, payment pricing, and mobile scope. None of these prevents starting P1.

## Project files

| File or directory | Purpose |
|---|---|
| [PROGRESS.md](PROGRESS.md) | Current status, next task, and chronological work log |
| [AGENTS.md](AGENTS.md) | Instructions for future contributors and AI sessions |
| [docs/README.md](docs/README.md) | Design library index |
| [docs/PRD.md](docs/PRD.md) | Product requirements and acceptance criteria |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Confirmed requirements, proposed rules, and open decisions |
| [docs/gameplay/PROGRESSION.md](docs/gameplay/PROGRESSION.md) | Per-skill levels, crafting, enhancement, and economy rules |
| [docs/gameplay/STARWEAVING.md](docs/gameplay/STARWEAVING.md) | Starweaving skill: confirmed rules and proposed constellations |
| [docs/gameplay/COMBAT_SYSTEM_DESIGN.md](docs/gameplay/COMBAT_SYSTEM_DESIGN.md) | Latest authoritative combat attributes, damage pipeline, XP affinity and Go/PvE contract |
| [docs/gameplay/COMBAT_STATS.md](docs/gameplay/COMBAT_STATS.md) | Superseded combat-first prototype specification and historical proposals |
| [docs/architecture/FRONTEND_ARCHITECTURE.md](docs/architecture/FRONTEND_ARCHITECTURE.md) | React/Vite frontend boundaries, supplied UI ports, Attribute/inventory sheets, and Go API seam |
| [docs/architecture/BACKEND_API.md](docs/architecture/BACKEND_API.md) | Go API endpoints, timestamp settlement, PostgreSQL transactions, and local runbook |
| [docs/gameplay/QUESTS.md](docs/gameplay/QUESTS.md) | Proposed quest DAG data model and validation rules |
| [docs/catalogue/encounters/README.md](docs/catalogue/encounters/README.md) | Final monster catalog and World Boss system |
| [docs/content/STORY.md](docs/content/STORY.md) | Three-year conversation-based story-production structure |
| [docs/catalogue/INDEX.md](docs/catalogue/INDEX.md) | Readable content tables |
| `data/content/` | Editable JSON content definitions |
| `data/balance/combat.json` | Legacy Python combat balance data and Hearthmeadow monsters (not generator-owned) |
| `data/balance/combat_system.json` | Latest configurable Go combat-system parameters and weapon/relic affinities |
| `tools/` | Catalogue generator and validator |
| `legacy/` | Superseded Python prototype (`prototype/`) and its tests |

## Working with the catalogue

Run the existing integrity check from the ad-system root:

```sh
python3 tools/validate_content.py
```

When changing generator-owned content, first reconcile any manual JSON/table edits with `tools/build_catalogue.py`, then regenerate and validate:

```sh
python3 tools/build_catalogue.py
python3 tools/validate_content.py
```

The generator rewrites catalogue files. It is not the command for running the game.

## Run the local prototype

The superseded Python prototype is kept in `legacy/`. From the ad-system root (Python 3, standard library only):

```sh
cd legacy
python3 -m prototype.server --dev-tools
```

Open http://127.0.0.1:8765/. This uses ad-system's `.runtime/demo.sqlite3` and exposes a testing clock. Omit `--dev-tools` for the separate normal `.runtime/game.sqlite3` save. Keep the existing database to preserve progress. The server binds only to this computer and has no account system.

The screen is combat-first. Pick a monster on the left (keys 1–4), choose an attack style and food, and start the hunt. The fight animates from the server's seeded replay, and victories keep settling while you are away, for up to 8 hours. The right dock allocates attribute points and shows every derived combat stat. Inventory (B) lists items and weapons; Journal (J) switches the log to recent events. With `--dev-tools`, the testing window advances the clock and grants 20 testing broth, since cooking is hidden.

## Run the reference-UI frontend

The scalable React/TypeScript client lives in `ad-frontend/`, separate from the Python combat prototype. It defaults to the Go API; the localStorage gateway remains available for isolated UI work:

```sh
cd ../ad-frontend
npm install
npm run dev
```

In another terminal, start the Go API below. The frontend defaults to the API at `http://127.0.0.1:8787`; copy `ad-frontend/.env.example` to `ad-frontend/.env.local` to change it. Use `VITE_GAME_API_MODE=local` for the localStorage adapter. Open http://127.0.0.1:5173/ and use “Begin Journey”, “Playground” or “Enter the playground” to open the `#play` gameplay page. The client asks you to sign in or create an account, then to create a character; idle skill XP, gathered stacks, action start/stop and visage choice persist on that character in PostgreSQL. Inventory gear remains a frontend presentation slice. See [docs/architecture/FRONTEND_ARCHITECTURE.md](docs/architecture/FRONTEND_ARCHITECTURE.md) for the boundary and migration notes.

## Run the Go API foundation

The Go API lives in `ad-backend/` and keeps all state in PostgreSQL: idle actions for the logged-in character, accounts under `/v1/api/account`, characters and battles. It needs `AETHERDUNGEON_POSTGRES_DSN` (see [BACKEND_API.md](docs/architecture/BACKEND_API.md)); settings are in `ad-backend/etc/backend.yaml`. `ad-backend/cmd/migrate` creates the shared identity/player-state schema through GORM when `AETHERDUNGEON_POSTGRES_DSN` points to PostgreSQL. The PostgreSQL models, client and migration live in the separate `ad-framework/` Go module (laid out like intersoft2's `framework`; see [ad-framework/README.md](https://github.com/joosejunsheng/ad-framework/blob/main/README.md)), so every backend service uses the same models through `database.Main()`:

```sh
cd ../ad-backend
cp .env.example .env   # Supabase session-pooler DSN (or a local DSN); .env is git-ignored
# explicit development migration; server startup never runs DDL
go run ./cmd/migrate
go run ./cmd/server
```

Supabase is supported. Use the session pooler (or direct connection) with `sslmode=require` or stricter; the transaction pooler on port 6543 switches to the simple protocol automatically. Migration enables Row Level Security on every table so Supabase's public Data API cannot read or write game data. See [BACKEND_API.md § Supabase](docs/architecture/BACKEND_API.md#supabase).

It listens on http://127.0.0.1:8787 by default. See [docs/architecture/BACKEND_API.md](docs/architecture/BACKEND_API.md) for the endpoint contract. Every game route needs the bearer session token from register or login.

Checks for this repository (the code repositories run their own; see [Repositories](#repositories)):

```sh
python3 tools/validate_content.py
(cd legacy && python3 -m unittest discover -s tests)
node --check legacy/prototype/static/app.js
```

[Current home template](docs/screenshots/profile-home.jpg). Next development work: combat balance simulations and a food source for the combat-first slice, then the quest DAG; narrative work: original saga outline, conversations, secrets (彩蛋), and permanent unlock chains. The complete storyline is not written yet.
