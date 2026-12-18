# Project progress

This file is the authoritative record of task status and completed work. Read it with [README.md](README.md) at the start of each work session. Update it after meaningful work, including unfinished work and failed verification. Use Asia/Singapore dates.

Last updated: 2026-12-18.

## Current handoff

- **State:** since 2026-12-09 the project is four repositories in one workspace folder: ad-system (this one: docs, decisions, progress, content, tools, legacy Python prototype), ad-framework (shared Go module), ad-backend (Go API) and ad-frontend (React client), all private on GitHub under `joosejunsheng`. There is no CI/CD for now (decision 46, revised): each repository only has to build and pass its checks locally. Two playable local browser experiences coexist. The Python/SQLite client is **combat-first** (decision 29) and remains on the legacy combat model until migration. The new `ad-frontend/` React/Vite client follows the supplied landing-page HTML/CSS structure and routes to a Sanctuary-first gameplay dashboard with offline preview and six visage choices. Its play page includes the grouped sidebar, Attribute sheet and Inventory/Gear page. The React client signs in (or registers), creates a character, then reads and mutates that character's state through the Go API; idle action settlement, skill XP, gathered stacks, gold and visage changes persist in PostgreSQL (decision 47; the SQLite store is gone). Attribute values and equipment instances remain presentation data. The PostgreSQL account backbone now separates character identity from wallets/ledgers, stack projections, independent progress, equipment instances/slots, action history/settlement batches and events, and character creation writes the starter grants through the ledgers. Email/password registration, login, check-email, logout and profile are served by `ad-backend/` under `/v1/api/account` with bearer sessions (the separate `micro-account` service was folded back in); the game routes require those sessions. Characters (one per account, seven attribute tracks), the combat profile (every stat with its sources), battle previews (expected damage and seeded simulations) and single server-resolved PvE fights against active zones are served under `/v1/api/character` and `/v1/api/battle` (decision 48). Manual fights now accept a zone and choose the encounter server-side; XP is rounded to two decimals. The combat Farm (`/v1/api/battle/farm/start|status|stop`, decision 50) repeats fights against one monster for up to 8 hours. Polling stores one pending aggregate; when it ends or is interrupted, one transaction commits the accumulated XP and rewards, writes compact ledgers and one queryable settlement batch with loot JSON (decision 51). Action and combat advisory locks replace the broad character-root lock, so unrelated gifts/items/buffs are not queued behind combat. Active Hearthmeadow normal/elite profiles and the mock Mossrat have loot tables; food and the first three canonical food/potion recipes are server-authoritative, and the React Inventory now reads/crafts those consumables through the authenticated API. Marketplace transactions, payments and quest DAG runtime are absent.
- **Current milestone:** P3 internal loop; P1 planning gaps remain.
- **Latest content change:** decision 120 — every zone through Astral Wastes now has fuller monster names, named gear that drops only from its own monster, per-monster material tables and a boss challenge (20% elite Sigil, first boss before final, trophies at 30 gold); each final boss opens the next zone and all 12 zones are active for internal testing. Decisions 118–119 did Ironroot, Tideglass and Thornwatch first. 33 Sigils/trophies use placeholder art (`docs/art/MISSING_ART.md`). Full per-zone drops: `docs/catalogue/encounters/DROP_TABLES.md`. Committed and pushed: ad-system (this commit), ad-backend `4fc122e`, ad-frontend `0ce7839`.
- **Latest UI change:** decisions 112–115 (Inventory inline stats and lazy Satchel; Attributes cards matched to Combat Statistics) and the mobile Workshop fit fix; all committed and pushed.
- **Next task:** scale trophy sell prices with zone depth (all 30 gold now); the first quest chain (needs the title, story canon and two quest rules); final art for the 33 placeholders. Potential and pets remain inactive. Natural progression, sustainability and further tuning remain deferred.
- **Latest art:** all 220 creature identities illustrated (144 normals/48 elites/24 bosses/4 World Bosses), 880 PNGs, zero remaining; full raster and 37-sheet visual review complete. Creature art is now wired into active combat/Sanctuary duels/boss cards and results; 115 tests/build and all asset checks pass, independent integration review passed with no security or logic blockers. Existing 528 equipment + 208 item identities remain wired locally; cleanup live rollout remains pending. Sources/gallery/tracker: `docs/art/monsters/`. No gameplay changes, activation, commits or deployment.
- **Completed bounded pass:** the minimal medieval gameplay shell and three-pane Inventory are implemented and browser-checked. Cooking/Crafting corrections and the separate UI remake both passed independent review with no blocking findings. The parent also verified the scoped footer-style correction in-browser. All current correction/remake changes remain uncommitted.
- **Release boundary:** exact task-owned staging/release verification remains before any commit. Targeted live Workshop/training/equipment persistence checks passed; a complete accelerated replay on the refreshed account was not performed. Natural-play progression, food sustainability and further tuning are deferred by the user—not current blockers. This is not a complete P3 or production-release claim. Accepted boss/Farm contracts and pre-existing unrelated work are preserved.
- **Latest verification:** 2026-12-18: ad-backend builds and passes 404 tests (zero failures/skips, disposable PostgreSQL) with `GOWORK=off` against ad-framework `v0.5.9`; frontend 131 tests, build, and fixture browser actions 6/6 at 1440×900, 1280×720 and 390×844 (the long-standing mobile Workshop failure is fixed).

## Task status

Status vocabulary: `done`, `in_progress`, `planned`, `blocked`, `deferred`. Use `done` only when the deliverable and its applicable checks exist. A proposal is not an implemented feature.

| ID | Task | Status | Evidence or remaining work |
|---|---|---|---|
| P0-01 | Save requirements and interview decisions | done | `docs/PRD.md`, `docs/DECISIONS.md` |
| P0-02 | Draft independent level-99 content catalogue (was level-150 until decision 67) | done | `data/content/`, `docs/catalogue/INDEX.md`; values remain proposed |
| P0-03 | Add content-integrity checks | done | `scripts/validate_content.py`; passed |
| P0-04 | Write development plan and persistent tracking instructions | done | `README.md`, `PROGRESS.md`, `AGENTS.md` |
| P1-01 | Specify first region, material/gold sources, and quest chain | planned | Must make the core loop feasible without mandatory world-boss attendance |
| P1-02 | Define initial balance and gameplay contracts | in_progress | Latest combat contract is `docs/gameplay/COMBAT_SYSTEM_DESIGN.md`; Go derivation/resolution/PvE/XP scaffolds exist with configurable parameters. Final monster/World Boss content is imported and structurally validated; encounter simulation, food, costs, skill content and migration still need work |
| P1-03 | Design persistent state and transactions | in_progress | Models, client and migration live in the `framework/` Go module (intersoft2 framework layout: `database.Main()`, `schema/maindb`, `schemamigrate`). The PostgreSQL/GORM backbone now separates character identity, wallet/inventory projections and ledgers, skills/attributes, unique-gear slots, action-run history and compact events; only registration writes starter state. Complete the PostgreSQL game-store migration, transactional equip/enhance/action settlement, session/authenticated-character middleware and encounter settlement contracts. |
| P1-04 | Select and document architecture | in_progress | React/TypeScript/Vite frontend and Go/PostgreSQL API are implemented and documented, joined by account sessions; Deployment and production operations remain |
| P1-05 | Define interface and visual direction | in_progress | Supplied HTML/CSS structure is ported into `frontend/src`; six local visages, responsive gameplay HUD, Attribute page and Inventory/Gear page are wired. Server-owned equipment, quest and story screens remain |
| P2 | Build persistent idle foundation | done | Was a local SQLite implementation, now PostgreSQL (2026-12-09, decision 47); 19-test suite covers offline restart, boundaries, retry/concurrency, costs and Starweaving; production operations remain later work |
| P3 | Complete internal gameplay loop | in_progress | Gathering, training, craft, equip, enhance, short quest and idle combat exist; combat-first client hides the skills; quest DAG and balance remain |
| P4 | Prepare external playtest and marketplace | planned | Depends on P3 |
| P5 | Expand economy and encounters | planned | Depends on playtest evidence |
| P6 | Add guild cooperation | planned | Detailed ordering remains open |
| P7 | Prepare release and monetisation | planned | Payments are not implemented or configured |
| P8 | Operate ongoing story releases and expansions | planned | Cadence must be validated before commitment |

## Work log

### 2026-12-18 — Every zone named, challenged and open to Astral Wastes (decision 120; committed with ad-backend `4fc122e` and ad-frontend `0ce7839`)

- Content: new `tools/zone_content.py` holds zones 2–12 normal names, 19 gear names per zone, Ironroot/Tideglass's authored material tables, zones 4–12 material families (expanded by `expand_loot`) and the Thornwatch→Astral challenge chain. `tools/build_catalogue.py` now derives `NAMED_ZONE_GEAR`, `PER_MONSTER_ZONES`, `ZONE_MONSTER_LOOT` and the zones 4–12 challenges from it (Ironroot/Tideglass output unchanged). Scratchpad `rename_zones.py` applied names and per-monster `loot_profile`s to `monsters.json`/`.csv` (only `name` and `loot_profile` changed; 216 unique profiles). Regenerated: `equipment.json` (0 placeholder names), `loot_tables.json` (`loot_tables_v9_named_all_zones`), `boss_challenges.json` (`boss_challenges_2026_12_18_all_zones`, 12 zones, Astral unlocks nothing), `docs/catalogue/INDEX.md`, `tables/equipment.md`, `DROP_TABLES.md`; `combat_balance.json` untouched.
- Activation: ad-backend `etc/backend.yaml` lists all 12 zones. Backend tests: config expects 12 zones; Ironroot and Tideglass journeys expect Sunken Archive locked (409), not absent; new `region_chain_integration_test.go` walks one character through all 24 boss challenges over the API (zone locked until the previous final boss, final boss needs the first, one Sigil per challenge, trophies paid, Astral ends the chain), using a content copy with 1-HP bosses and a level-99 profile so balance cannot make it flaky.
- Validator: the last zone must unlock nothing and every zone must have a challenge in zone order. Tool tests: every zone's gear is named and owned by one monster; chain reaches Astral Wastes; gear chance per kill never falls zone to zone.
- Art: audited every icon the game shows. Equipment 528/528 and monsters 216/216 have art; items had 33 gaps (Sigils and trophies after Hearthmeadow) and the dev-only Training Grounds mock monster has none. New `tools/art_placeholders.py` writes 33 placeholder SVGs (zone-tinted Sigil tokens with zone-number studs; plaques with one or two bars) registered as `art_status: "placeholder"`; ad-frontend `ITEM_COUNT` 208→241, synced and verified, five item-art tests updated. List: `docs/art/MISSING_ART.md`.
- Verification without hand play: content validator PASS; 44 tool tests OK; ad-backend vet OK and **405 tests passed**, zero failures/skips (`GOWORK=off`, disposable PostgreSQL); ad-frontend 131 tests and build passed; the 33 placeholders decode in the browser. Accepted boss-pressure audit replayed (`pressureprobe/refine`, 10,000 seeds per row) on current monsters with the audited `equipment.json`/`boss_challenges.json` (those two differ only in names, owner IDs and added zones; rules identical): 240/240 rows, 0 violations, wins/losses/timeouts identical to the saved plan. Accepted Farm regression (`farmregression`, 144 zone/style/emblem rows, 100 eight-hour runs each): passed, 100% completion everywhere; all 144 rows identical to the same run on the previous commit's content, so decision 120 changes no Farm result. Separately, 8 of 144 rows (seven Ironroot, one Verdant) already differed from the saved 2026-12-17 report before this work: same templates, different rolled stat lines, changing food per hour and end HP, not completion. Estimated per 8-hour Farm from those runs: Sigils 3.4 (Hearthmeadow) to 1.5–1.8 (later zones); gear 28 (Hearthmeadow) to 12–17.
- Finding: a generic prepared level-99 sword build with ordinary rolls beat The Last Star once in 36 real challenges (Astral Devourer 1 in 10); every earlier boss fell first try. The accepted audit's chosen entry builds win 16–84%, so endgame bosses demand well-chosen gear.
- Not done: trophy prices stay 30 gold in every zone; art records in `docs/art/monsters/` and `docs/art/equipment/` keep old names; no real-account playthrough.

### 2026-12-18 — Ironroot/Tideglass content pass and Thornwatch activation (decisions 118–119; committed with decision 120)

- Content: `tools/build_catalogue.py` names the 38 Ironroot/Tideglass gear templates (`NAMED_ZONE_GEAR`), records each one's owning `monster_id` (source type stays `zone_rank_drop`, so the balance audit is unchanged), builds one loot table per monster (`ZONE_MONSTER_LOOT`, `per_monster_equipment`) and adds Thornwatch to `BOSS_CHALLENGE_ZONES`. `data/content/monsters.json`/`.csv` rename 24 normals and point all 36 Ironroot/Tideglass monsters at their own `loot_profile` (only those lines changed). Regenerated from a scratch run and copied: `equipment.json`, `loot_tables.json` (`loot_tables_v8_named_zones_2_3`, 82 profiles), `boss_challenges.json` (`boss_challenges_2026_12_18_thornwatch`), `docs/catalogue/INDEX.md`, `docs/catalogue/tables/equipment.md`, `DROP_TABLES.md`; `combat_balance.json` untouched.
- Activation: ad-backend `etc/backend.yaml` adds `thornwatch_marsh` (internal testing; requires Glass Reaper victory). No backend code change: zone gating, Sigils, trophies and shop prices are data-driven.
- Checks: validator now rejects a zone-rank template that drops from a monster other than its owner; new tool tests cover Thornwatch's challenge chain and zones 1–3 named per-monster gear. ad-backend tests: config expects four active zones; the Ironroot journey expects Thornwatch locked (409) and Sunken Archive absent (404); the Tideglass journey expects Thornwatch locked before and open after the persisted Reaper win and the Reaper card to name it; the content test compares expected gear per kill of gear-carrying monsters instead of rank totals (and no longer exempts Hearthmeadow).
- Verification: content validator PASS; 42 tool tests OK; ad-backend `go vet` OK and 404 tests passed with `GOWORK=off`, zero failures/skips, against the disposable PostgreSQL cluster (stopped afterwards); ad-frontend unchanged, 131 tests and build passed.
- Not done: Thornwatch keeps placeholder gear and generic monster names and shared pools; Ironroot/Tideglass/Thornwatch Sigils and trophies have no item art (shown with the fallback icon, as before); creature-art records in `docs/art/monsters/` keep the old short names; the user's running backend picks up Thornwatch only after a restart; no live-account playthrough of Thornwatch.

### 2026-12-18 — Framework tag gap and mobile Workshop fit (locally verified; committed ad-backend `c5e3a91`, ad-frontend `719cf56`)

- Framework: tagged ad-framework `e835b54` (boss party tables, previously untagged after `v0.5.8`) as `v0.5.9` and pushed the tag. ad-backend `go.mod`/`go.sum` now require `v0.5.9`; before this, `GOWORK=off go build` failed on `maindb.BossParty`/`BossPartyMember`. With `GOWORK=off`: `go vet`, build and 404 backend tests passed (zero failures/skips) against a disposable PostgreSQL cluster, stopped afterwards.
- Workshop: at 390×844 a Field Gear craft added a full-width "crafted · details" row above the recipes and pushed the recipe pager 23px below the screen (the "last recipe pages … Result and controls fit" check). Smelting, Field Gear and Alchemy now place that result button beside Refresh in the toolbar (`dash-crafting-actions`), so a result adds no height. Files: `src/features/crafting/{Smelting,ConsumableCrafting,EquipmentCrafting}.tsx`, `src/features/dashboard/viewport.css`, `test/viewport.test.mjs` (new source test).
- Verification: 131 frontend tests, `tsc -b`, production build and `git diff --check` passed. Fixture browser actions (`test/hud.html?large`, zero real fetches): 6/6 at 390×844, 1280×720 and 1440×900; after the fix the Field Gear pager ends at 782px of 844 and the result dialog still opens.

### 2026-12-18 — 20% Sigils everywhere; Hearthmeadow on the zone gear curve (decision 117; locally verified, committed with ad-backend `9f0f127`)

- Changed: `tools/build_catalogue.py` sets `BOSS_SIGIL_CHANCE` to 20% for every challenge zone and replaces the Hearthmeadow 10% rule and the 3%/2% challenge-boss override with per-item rates: gear-carrying normals 4%, elites 15%, Mossback 17%, Bramblehorn 25% (accessories half). Regenerated only `loot_tables.json` (`loot_tables_v7_drop_curve_sigil_20`) and `boss_challenges.json` (`boss_challenges_2026_12_18_sigil_20`), again from a scratch run; `combat_balance.json` untouched. Report regenerated.
- Rules: `tools/validate_content.py` now checks every challenge zone's Sigil is 20% and that Hearthmeadow's expected gear per kill, by rank, is between half of and equal to Ironroot's; the Hearthmeadow elite-equals-normal exception from decision 116 is gone. `tools/test_region_progression.py` and ad-backend `internal/handler/ironroot_integration_test.go` expect 20% Sigils; the ad-backend content-test exception from decision 116 was reverted.
- Docs: decision 117; decision 116 and 76 marked superseded where they differ; `docs/gameplay/BOSS_ENCOUNTERS.md` reward table and Sigil text; encounter README.
- Verification: content validator PASS; 40 tool tests OK; ad-backend `go vet` OK; 404 backend tests passed, zero failures/skips, against the same disposable PostgreSQL cluster (stopped afterwards).
- Not done: Farm-hour Sigil and gear supply not re-measured; boss-pressure estimates in `boss_challenges.json` not rerun.

### 2026-12-18 — Hearthmeadow drop rates and all-zone drop report (decision 116; locally verified, superseded by decision 117's rates the same day; committed only as part of decision 117)

- Changed: `tools/build_catalogue.py` gives Hearthmeadow's four gear-carrying normals 10% per kill (was 1%) and each elite 10% per kill split across its templates (was 4% each), and raises the Hearthmeadow elite Sigil from 5% to 20% (`loot_tables.json` drops and `boss_challenges.json` `sigil_chance`). The stale loot note (boss 10–20%) now states the real rates. Balance versions: `loot_tables_v6_hearthmeadow_drop_rates`, `boss_challenges_2026_12_18_hearthmeadow_sigil`. Regenerated only those two files: the generator was first run unchanged in a scratch copy, which matched the repo except `combat_balance.json` (independently edited; not copied).
- Rules: `tools/validate_content.py` and ad-backend `internal/content/content_test.go` let Hearthmeadow elites equal (not exceed) normals' gear chance; the validator also pins the new Hearthmeadow rates. Other zones keep the strict rule.
- New: `tools/drop_report.py` writes `docs/catalogue/encounters/DROP_TABLES.md` (12 zones, 216 monsters; includes the Sigils and trophies the backend adds at load time, and active zones from `ad-backend/etc/backend.yaml`).
- Verification: content validator PASS; 40 tool tests OK; ad-backend `go vet`/build OK; 404 backend tests passed with zero failures/skips against a disposable PostgreSQL 16 cluster (scratch directory, port 55432, stopped afterwards). No player database, config or running service was touched.
- Not done: no Farm-hour Sigil/gear sustainability rerun; Ironroot/Tideglass rates unchanged by user choice.

### 2026-12-18 — Lazy-loading scrollable Satchel (decision 115; locally verified, committed ad-frontend `5ca62fc`)

- New shared `LazyList` in `ad-frontend/src/shared/layout/Workspace.tsx`: renders `batchSize` children, appends the next batch when the closest `[data-lazy-root]` container is scrolled within 200px of its end (re-checked after each batch so tall panes fill), resets to the first batch and top on `resetKey` change, shows a loaded-count status, and falls back to a "Show more" button without a scroll container. `ServerInventory.tsx` uses it for the Satchel (batches of 24) in place of `PagedContent`; `#inventory-items` is the `data-lazy-root` and scrolls inside the pane (`viewport.css`). An earlier IntersectionObserver version was replaced because hidden-pane throttling delayed it; scroll-position checks are deterministic.
- Tests: `viewport.checks.js` exempts `[data-lazy-root]` from the clipped-content rule; `viewport.actions.js` now asserts only the first batch renders, scrolling reaches all 729 fixture entries with the last item visible in the pane, search resets to top, and loading more keeps the selection; `viewport.test.mjs` adds an SSR `LazyList` test.
- Verification: 130 frontend tests passed; production build and `git diff --check` passed. Fixture browser actions (zero real fetches): 6/6 at 1440×900 and 1280×720; 5/6 at 390×844 with only the pre-existing Workshop recipe-fit failure (Satchel pane 356px, scrolls internally; page does not scroll). Manual real-wheel scroll loaded 24 → 48.

### 2026-12-18 — Attribute cards simplified (user follow-up; locally verified, committed ad-frontend `5ca62fc`)

- Removed the "N XP to Lv. n+1" text from each card (line 2 is now only "xp / next XP", or "Mastered") and the "Lv. 1 – 99" badge beside the Primary Attributes title, in both demo and server views; dropped the now-unused mobile hide rule.
- Verification: 129 frontend tests passed; production build and `git diff --check` passed. Fixture browser actions (zero real fetches): 6/6 at 1440×900 and 1280×720; 5/6 at 390×844 with only the pre-existing Workshop recipe-fit failure.

### 2026-12-18 — Richer attribute cards (refines decision 114; locally verified, committed ad-frontend `5ca62fc`)

- `AttributeRow` now lays out icon (36px) | name + level on line 1 and "xp / next XP" + "N XP to Lv. n+1" on line 2 | large progress % in a ruled right column, above an 8px bar. Level 99 (or no next threshold) shows "Mastered" and 100%. Long XP values wrap instead of truncating; on ≤560px the "to next level" text is hidden and the icon, gaps and % column tighten so "Intelligence" fits at 375px. Fills the 84px desktop cards with 11px top/bottom space instead of centred content with empty padding.
- Test change: `test/viewport.actions.js` asserts every card shows XP and a percentage and that no attribute text is clipped.
- Verification: 129 frontend tests passed; production build and `git diff --check` passed. Fixture browser actions (zero real fetches): 6/6 at 1440×900 and 1280×720; 5/6 at 390×844 with only the pre-existing Workshop recipe-fit failure. No clipped card text at 375×812 or 1440×900; an injected 1,234,567 / 1,500,000 XP card wrapped cleanly to 103px.

### 2026-12-18 — Combat Statistics restored; attribute cards grow to match (decision 114; locally verified, committed ad-frontend `5ca62fc`)

- Reverted decision 113's three-column `dash-stat-rows` override and the capped `space-between` list; Combat Statistics is back to its original two columns. At ≥1181px each `.dash-attribute-row` now uses `flex:1 1 0` (content centred) inside the stretched panel, so the cards grow evenly with the original 6px gap. Training highlight and no-hover/non-selectable rows unchanged.
- Test change: `test/viewport.actions.js` drops the "last attribute above the fold" assertion (superseded) and instead asserts row gaps ≤8px at desktop widths, alongside equal panel heights and the seven-row span fitting one screen height.
- Verification: 129 frontend tests passed; production build and `git diff --check` passed. Fixture browser actions (21-field profile, zero real fetches): 6/6 at 1440×900 (both panels 220–923px, cards 84px, gap 6px, last card ends 902px — the statistics panel itself ends at 923px) and 6/6 at 1280×720 (both panels end 941px, seven cards span 624px). 390×844: 5/6, only the pre-existing Workshop recipe-fit failure.

### 2026-12-18 — Matched Attributes panels and automatic training highlight (decision 113; locally verified, committed ad-frontend `5ca62fc`)

- At ≥1181px the Attributes grid stretches both panels to one height; the attribute list spreads its rows with `space-between`, capped at `100dvh − 310px` so the seven rows never leave the screen; Combat Statistics rows use `auto-fill minmax(180px,1fr)` (three columns at 1440px). `AttributeRow` takes a `training` flag (`attribute.training !== null` from the server profile; Intelligence in the demo view) and renders `.training` with the accent border/background. All rows have no hover change, `cursor:default` and `user-select:none`; there are no row buttons or click handlers.
- Tests: `test/viewport.test.mjs` asserts the training prop, no rendered training text and no row buttons/handlers; `test/viewport.actions.js` asserts at least one highlighted row, no list buttons and equal panel top/bottom at ≥1181px.
- Verification: 129 frontend tests passed (0 failed/skipped); `tsc -b`, production build and `git diff --check` passed. Fixture browser actions (`test/hud.html?large`, 21-field profile, zero real fetches): 6/6 at 1440×900 (both panels 220–812px, last row 791px) and 1280×720 (both panels 238–941px, last row 706px; the page scrolls only for the remaining statistics, as Attributes is exempt). At 390×844, 5/6 with only the pre-existing Workshop recipe-fit failure; panels stack and two trained rows (Strength weapon, Vitality relic) are highlighted. Hover and click left styles and highlight unchanged.

### 2026-12-18 — Inline Inventory stats and compact Attributes (decision 112; implemented and locally verified, committed ad-frontend `5ca62fc`)

- Inventory inspector (`ad-frontend/src/features/inventory/ServerInventory.tsx`) renders gear stat lines inline in `.med-item-stats` instead of the "Inspect stat rolls" dialog. Lines use a compact two-column grid (base line, headings and legend full width) so eight rolled lines fit the 1280×720 inspector without an inner scrollbar; an `overflow-y:auto` fallback remains for unusually long items.
- Attributes (`ad-frontend/src/features/dashboard/Dashboard.tsx`): both demo and server views share a new `AttributeRow`; training subtitles and the `dash-milestone-card` section are removed; rows show name, XP and level on one line. The `training` field stays in `combatProfileDisplay` (still covered by tests) but is no longer rendered in the list. Styles in `viewport.css`; the dead `.dash-milestone-card` rule was removed from `dashboard.css`.
- Tests: the decision 108 exact-hash lock in `test/viewport.test.mjs` is replaced by structural checks; `test/viewport.actions.js` now asserts inline stats (≥8 lines, last line reachable, no dialog button) and that the seven attribute rows fit one screen (last row on screen at desktop widths); `test/medievalInventory.test.mjs` asserts inline stats and no dialog.
- Verification: 129 frontend tests passed (0 failed/skipped); `tsc -b`, production build and `git diff --check` passed. Isolated fixture browser actions (`test/hud.html?large`, real Dashboard, real fetch blocked, zero escapes): 6/6 at 1440×900 and 1280×720. At 390×844, 5/6; the failing "last recipe pages … Result and controls fit" check fails identically on the stashed pre-change baseline, so it is pre-existing and untouched. Measured: last attribute row bottom 696px at 1280×720; on 375×812 mobile the seven rows span 400px (fit one screen, below the character card). No live-account, backend or data changes.


### 2026-12-18 — Mossback duo pilot verified with two browsers and PostgreSQL

- The previously missing server lobby and transactional encounter resolver now build. Public and private membership, missing-Sigil readiness, kick/leave, concurrent joins, retry and two-account rematches have PostgreSQL tests. Enabled only for Mossback duos via `Battle.PartyPilot`; no player DB migration, rollout or commit.
- Two independent Chrome profiles joined a private lobby, fought twice (win then loss), returned to the same lobby, and reconnected. Each participant’s stack and ledger went 2 → 1 → 0, reports matched on both clients and Ready was disabled after the last Sigil. Evidence: `~/.hermes/cache/scratch/party-evidence-YjoWHg/result.json`. Early probes found a stale QA schema/connection and a rematch blocked by passive HP recovery; migrated/restarted QA and changed readiness to allow increased HP with otherwise identical inputs. A regression for JSON null equipment/pity was fixed. Final backend run: 404 tests/subtests passed, none skipped; Go build/vet passed.

- Post-review: the lobby now distinguishes active Ready consent from having a Sigil, so a hunter can still Unready if their inventory changes. Launch uses the exact two validated combat setups rather than recalculating buffs later. Reran the complete backend and frontend suites/builds and the real two-browser win/loss rematch after both fixes. Final browser evidence: `~/.hermes/cache/scratch/party-evidence-oMHUip/result.json`.

### Earlier handoff — partial backend (superseded)

- Implemented client flow and shared-combat engine. Client verification: 129 tests and production build passed; desktop/mobile party tests used fixtures, not the player database. Partial framework schema, backend routes and tests exist. The gateway interrupted the lobby service and transactional duo settlement writes. A fresh backend compile failed on `undefined: duoResolvedEvent`; `game.Lobby`, `game.PartyCommand` and `ResolvePartyDuo` are also missing. Do not deploy this tree. Resume the two missing implementations in an interactive session; verify schema migration, solo regression and `TestMossbackDuoReconnectAndRematch` with disposable PostgreSQL before calling the pilot playable. No live-account changes.

- Implement the approved two-account Mossback slice: private codes and public lobbies, sidebar and mode selector, per-member Sigils/readiness, shared fight, personal costs/rewards, reconnect and rematch. Preserve solo calibration. Run only against disposable PostgreSQL during verification; no rollout or account grants on the player database.

### 2026-12-18 — Mossback two-browser smoke prepared; full run pending QA API

- `ad-frontend/test/mossback-live.browser.mjs` starts isolated Vite and two disposable Chrome profiles. From `ad-frontend`, run `node test/mossback-live.browser.mjs` after the pilot API starts on 18787. It proves the API reads `mossback_party_pilot` before registration, then checks the private finder, both Ready actions, shared reports, reconnect, fresh rematch and both Sigil ledgers. `--preflight` runs without creating accounts.
- Browser preflight passed: both real sign-in/register screens exercised and migrated DB identity verified. The full invocation stopped before registration because no API was listening; no fight, rematch or player-state changes claimed. Preflight screenshots and result: `~/.hermes/cache/scratch/party-evidence-wMpkLX/`.

### Party boss flow — design refinement

- Recorded decision 111 and updated the social progression proposal: public listing/private code, sidebar lobby, visible per-member Sigil readiness, leader kick and leave, automatic fight on unanimous Ready, personal combat stats and post-fight return to the same group. Replaces the private/friend-only pilot assumption; no runtime changes.

### Social progression concept — proposal only

- Added `docs/gameplay/SOCIAL_PROGRESSION_PROPOSAL.md`: friends, asynchronous private hunts with one matching Sigil per participant, skill-based cooperation, guild projects and permanent endgame expeditions. Cross-checked against the existing solo challenge, optional 2–6 player catalogue and World Boss separation. First proposed internal pilot is friends + Mossback duo. Party clear credit, group balance and rollout remain design decisions; no runtime change or first-playtest scope expansion.

### 2026-12-18 — Tideglass internal activation (implemented and locally verified)

- Shipped configuration includes Tideglass Coast after Deep Maw. Its regional Sigil, Salt Leviathan Scale and Glass Reaper Shard use existing challenge and shop rules. Farm and manual fights consult the same persisted challenge-win gate; bosses are excluded from manual draws. The client names each region's first boss, and the server omits inactive destinations from boss-card unlock promises.
- Disposable PostgreSQL journey: closed before Deep Maw; two earned regional Sigils; settled Farm XP/loot persisted once across reconnect/replay; Salt Leviathan then Glass Reaper each consumed one Sigil and awarded one trophy. Thornwatch stayed closed. The manual-route checks covered character isolation, historical non-challenge wins and owner replay.
- Local verification after fixing the review finding (legacy prefixed manual IDs replay only for the original owner and zone; actual challenges cannot replay as manual fights): 395 backend tests/subtests passed (none failed or skipped), Go vet/build and framework tests passed, 40 content-tool tests and the catalogue validator passed, 122 client tests and the production build passed. All ten prior accepted content hashes unchanged. Reused boss/Farm balance evidence; no stamina/food or natural acquisition-time claim. A disposable cluster initially used the wrong encoding for framework migration tests; rerunning on UTF-8 passed.
- The built binary was smoke-tested on 127.0.0.1:8787 with a disposable database (health OK; unauthenticated zones 401), then stopped. No migration or service rollout against the player's configured database, no grants, no commit or push.

### 2026-12-18 — Tideglass Coast readiness review (assessment only; not activated)

- Both Tideglass bosses are in the promoted plan: 20 fixture rows and positive stronger-gear evidence in all 10 boss/weapon comparisons. Current monsters.json and archived audit match the promoted hashes. No new calibration was run.
- Deep Maw points to Tideglass, but the zone is inactive and has no challenge/Sigil/trophy contract. Before opening it, apply the persisted victory gate to manual battle as well as Farm and keep challenge bosses out of the manual encounter pool (`ad-backend/internal/logic/battle/fight_logic.go`, `internal/content/content.go`). Verify pre-/post-Deep Maw access, Farm settlement/replay, both challenges/rewards, and continued exclusion of the next region.
- Content validator and 39 tool tests passed. Three targeted integration tests passed against disposable PostgreSQL, including the existing expectation that Tideglass Farm stays closed after Deep Maw. No Tideglass browser playthrough or natural-progression study; no runtime, configuration, balance, or account changes.

### 2026-12-18 — Bounded Ironroot activation (implemented, locally running and reviewed)

- Default canonical active zones are Hearthmeadow and Ironroot only, with Bramblehorn win required for Ironroot. Quarry King and Deep Maw challenge definitions, Ironroot Sigil and two trophy identities wired using existing global boss rules. Tideglass remains inactive after Deep Maw. Existing MockMonsters development option unchanged.
- Generic load-time per-monster reward overlay supplies missing configured Sigils/trophies while preserving original base tables and existing Hearth reward order. Parent aligned content validator with overlay semantics: existing entries must match probability/quantity exactly, missing configured rewards are supplied by runtime; five focused validator tests and full content validator passed.
- Parent parsed executed PostgreSQL evidence: 108 test/subtest passes, zero failures/skips. Covers actual persisted boss-win gate, 18 Ironroot monsters, Farm reward/XP settlement/replay/reconnect, correct boss Sigil and rewards, frozen rules and later-zone inactivity. Test cluster/databases cleaned up. Author vet/build passed; parent rebuilt successfully. Prepared level-99 fixtures prove transactions, not natural progression.
- Parent independently rehashed all ten accepted content files: unchanged. Existing December 17 combat balance/Farm evidence reused, no calibration or acquisition-time study rerun.
- Applied locally: replaced old backend listener with freshly built server PID 14007 on 127.0.0.1:8787; /healthz returned ok and unauthenticated zones returned 401. No admin unlocks/test grants/account mutations; user must qualify normally. Read-only account-specific access was not verified. No git commit/push. Verification: docs/architecture/ironroot-activation-verification.json. Independent read-only review passed with no blockers: persisted unlock gate, per-monster reward copies, no duplicate trophies, frozen settlement and unchanged combat balance confirmed. Parent separately completed Python-validator alignment and checks.


- User authorizes internal opening, prioritizing short turnaround and reusing accepted balance. Backend author owns two-zone active config and missing Ironroot boss/Sigil/trophy wiring, preserving Bramblehorn gate and all later zones inactive.
- Reuse existing prepared-loadout and database helpers; targeted genuine PostgreSQL access/Farm/reward/replay/persistence checks, no new tuning or natural progression study. Preserve canonical combat/loot/recipe/equipment files and report hashes. Parent owns docs and rollout decision after source verification.

### 2026-12-18 — Fixed-viewport gameplay layout (paused; old Attributes restored)

- Attributes rollback completed: DemoAttributeView and ServerAttributeView restored exactly from fixed-viewport-before snapshot; task-specific AttributeInspector and attribute CSS removed. Attributes exempted from fixed-height rules to retain original scrolling. Snapshot/hash focused checks 3/3 and production build passed; parent inspected restored left-list/right-statistics screenshot.
- Other viewport changes are saved but unfinished. Final full suite/art matrix and latest recipe-result-dialog browser verification remain outstanding; do not claim every page complete. Broad work stopped per user turnaround feedback. Child preview processes were terminated at exit; the reported old preview URL is no longer a live handoff. No commits/deployment/backend or live-account changes.


- Latest user override: Attributes looks worse; restore exact pre-fixed-viewport structure/styling from task snapshot, including an exception to shared no-scroll rules if needed. Author instructed to stop redesigning Attributes and perform a narrow rollback. Do not claim restoration until verified.


- User refinement: preserve prior Attributes two-column composition, full primary list left and detailed statistics right. Compact the left rows/padding instead of replacing the page with a new inspector. Frontend author redirected; other layout requirements unchanged.


- User requests non-scrolling full-screen pages/sidebar, compact sidebar Farm status, removal of repeated global Activity Journal, reduced Inventory heading padding and a detailed single-screen Attributes redesign.
- Frontend owns bounded shell and route layouts, explicit list pagination/section switching, state-preserving controls and responsive browser matrix. Content must remain reachable; no clipping-only solution. Combat report/history remains in Combat; no new journal persistence/backend work.
- Preserve current medieval HUD, Shop modal stacking fix, Sanctuary art and all earlier uncommitted work. Gates: all seven routes at desktop/laptop/mobile, long-list last-page reachability, unchanged real action contracts, tests/build/assets and visual inspection. No commits/deployment/live account mutations.

### 2026-12-18 — Richer illustrated Sanctuary (implemented, locally verified and independently reviewed)

- Created and integrated five original SVGs: courtyard, trailhead, armoury, forge and workbench. Actual Sanctuary uses an asymmetric expedition folio, illustrated navigation-only destinations, real player/Dust/Farm state/current monster and remaining healing stock. Responsive mobile scene/buttons and missing-art fallback verified.
- Parent reran all 118 tests (0 failures/skips), production build, all three existing art byte checks and diff check: passed. Author HUD 17/17 + Sanctuary 8/8 at each desktop/mobile width, plus Shop short-height hit tests. Parent inspected idle/active desktop and mobile screenshots. Evidence and source hashes saved in docs/art/sanctuary/.
- Independent read-only review passed with no security/logic blockers: navigation-only callbacks, authoritative state including zero healing stock, exact enemy ID, scoped CSS and safe static SVGs confirmed. Parent also reran 8/8 Sanctuary browser checks at 756px; temporary preview stopped. No backend/gameplay changes, live account mutations, commits or deployment. Existing global HUD and Shop stacking fix preserved.


- User grants Sanctuary visual redesign freedom and original artwork. Direction: sheltered medieval courtyard, armoury/forge/path motifs, real activity folio and four existing navigation destinations. No fake functional buildings, rest/healing, rewards, upgrades or mutations.
- Disjoint work: artist owns five new `public/ui/sanctuary/` SVGs; frontend owns Sanctuary React/CSS/tests and isolated real-Dashboard verification. Preserve recent HUD/Shop stacking fix and all prior art/gameplay work. Parent owns final visual review, asset tracking and docs.

### 2026-12-18 — Unified medieval gameplay HUD (implemented; modal stacking corrected and verified)

- Independent review found one medium regression: sticky HUD z-index 40 sits above Shop backdrop z-index 30 and can obscure dialog controls on short viewports. Existing bounding-box checks did not cover hit testing. Corrected with scoped Shop backdrop z-index 50; header remains 40. Parent independently verified elementFromPoint close targeting, header coverage and actual click dismissal at 390×550 and 1440×550. Fix author reran 117 tests/build and 34 browser checks; passed. Independent re-review passed: the Shop stacking blocker is resolved, with no remaining blocker within that correction. No existing Escape handler was added. Extreme 300px viewport-height autofocus/scroll clipping is a separate known limitation, not covered by this stacking fix. Evidence saved in docs/art/hud/verification/shop-stacking-*.

- Actual CSS/theme implementation complete: walnut header/nav, vellum work surfaces, six generated SVG decorations, thin engraved panel frames, coherent controls/dialogs, scoped legacy-dark/footer overrides and retained type roles. Sanctuary, Attributes, Inventory, Combat, Skills, Workshop, Shop and journal covered; no production handler or gameplay changes.
- Parent reran full 117 tests (0 failed/skipped), production build, 528-equipment/208-item/220-monster byte checks and diff check: passed. Author browser 34/34 checks across 1440×1000 and 390×844; parent independently reran 17/17 checks at 756px. Screenshots inspected for combat, inventory, skills, workshop, shop and mobile boss result; no overflow. Six decoration hashes unchanged and all SVGs decode.
- Evidence copied to `docs/art/hud/verification/`; independent review pending. Workshop craft/smelt mutations were not browser-executed; existing contract tests passed. Isolated mock data only, no live account mutations. One earlier Vite cache-race suite failure passed on unchanged rerun; nonfatal HMR collision warnings remain. No commits or deployment.


- User requests entire gameplay HUD refresh with generated backgrounds/containers and consistent medieval theme. Frontend styling/layout work covers shell, combat/Sanctuary, inventory, skills/workshop, shop and dialogs while preserving real state/actions. Landing/auth remain outside HUD scope.
- Created six original lightweight SVG decorations (5,224 bytes total) under frontend `public/ui/medieval/`, mirrored and hash-tracked in `docs/art/hud/`. All six decode in browser. Vellum/walnut/burgundy/brass, restrained panel frame, clear live DOM text; no remote imagery or scripts.
- Actual UI integration, tests/build and desktop/mobile route verification in progress. No gameplay changes, new activation, live account edits, commits or deployment.

### 2026-12-18 — Creature combat integration (implemented, locally verified and independently reviewed)

- All 220 source SVGs synced by exact immutable-ID allowlist with shared strict SVG validation. MonsterPortrait has bounded unknown/broken fallback and resets on identity changes. Prominent portraits added to active Farm combat, Sanctuary duels, boss cards and returned boss reports; HP/timeline/actions preserved.
- Parent reran all 115 frontend tests (zero fail/skip), build, 220-monster/208-item/528-equipment byte checks and diff check. Parent also reran eight automatic real-component browser checks; author evidence adds desktop/mobile layouts and mobile boss result for 11 checks total. All 220 images decode, zero API traffic; desktop/mobile screenshots inspected and copied into art evidence.
- Farm aggregate history/settlement is backend name-keyed, so remains readable text rather than guessed art. No backend edits, availability changes, commits, deployment or live-account mutation. Core features have recorded red/green tests; lifecycle/reused sync checks were added afterward, not independently red-first. Temporary isolated-data preview on 62727 was stopped after verification. Independent reviewer compared pre-task files, confirmed unchanged HP/actions and exact-ID lifecycle, reran byte sync and one focused rejection test; no blockers found.


- User explicitly requested wiring creature artwork and showing it in combat. Frontend implementation owns exact-ID mapping/safe fallback, full 220-source sync, prominent live/Farm enemy portraits, boss cards/results and identity-bearing history surfaces.
- Combat mechanics, HP/timeline, API mutations and content activation remain unchanged. Pending gates: TDD, all asset checks, full tests/build, actual-asset mounted combat fixture, desktop/mobile visual check. No live backend rollout or account mutation authorized by this display change.

### 2026-12-18 — Full creature artwork complete (local artwork only)

- After explicit permission, executed both blocked generators: 72 remaining SVGs created. Fixed a generator's arbitrary minimum-element assertion (no art was lost) and allowed the safe polyline primitive already in the art contract.
- Completed 220 exact canonical identities: 144 normals, 48 elites, 24 zone bosses and four World Bosses. 880 PNGs at 40/64/128/256, nonzero coverage and zero clipping; 220 unique normalized geometry signatures. All original six SVGs/24 PNG hashes preserved.
- Parent inspected all 37 roster contact sheets and three equal-size rank-progression ladders. Larger silhouettes/anatomy/armour distinguish ranks; zone-specific materials and developed forms distinguish progression. Individual visual approval remains separate.
- Searchable standalone `bestiary.html`: all 220 SVGs decoded; boss filter returned 24, Mossrat search returned one. Current manifests/tracker/readme/evidence updated. `docs/art/monsters/` contains sources, rasters and previews. `docs/art/monsters-complete.zip` verified by ZIP CRC, every member/source byte comparison and successful extracted standalone validation (220 masters/880 PNGs/zero remaining).
- No frontend integration, gameplay/stat changes, zone activation, live-data mutation, service restart, commits or deployment. Prior cleanup live rollout remains unrelated and pending.

### 2026-12-18 — Complete creature roster with visual strength progression (blocked on execution approval)

- Four author groups produced 142 new SVGs. Parent rendered all of them: cumulative 148 SVGs/592 PNGs, zero clipping, exact IDs/titles and hash-bound raster validator passed; original 30 asset hashes unchanged. Created 27 available-roster/progression sheets; representative four-zone rank ladder and World Boss sheet inspected. Full visual acceptance remains pending.
- Two other groups prepared generators for 72 images (Obsidian Foundry, Moonveil Necropolis, Verdant Expanse, Crystal Rift), but tool execution was denied. Parent requested explicit approval; clarification timed out with no consent. Do not retry those generators or recreate their output through another tool without approval. Scripts: scratch `author4_creatures.py` and `author5_creatures.py`.
- Completion target remains 220; do not claim complete. New archive not yet produced; original six-image batch ZIP remains historical.


- User authorized all monsters and explicitly requires elites/bosses to look stronger, with increasing visual threat across zones. Frozen 214 remaining IDs and hashes of six existing masters/24 PNGs in `docs/art/monsters/remaining-selection.json`; full target 220 includes four distinct World Bosses.
- `ART-DIRECTION.md` defines rank silhouette/mass/anatomy and zone material progression. Parallel authors own disjoint two-zone SVG sets; coordinator owns rasterization, all contact-sheet/progression review, tracking and packaging. No stat changes, content activation or frontend wiring authorized by this art request.

### 2026-12-18 — First monster/boss artwork batch

- User requested beginning monster and boss illustrations. Produced six Hearthmeadow samples: four ordinary enemies plus Mossback the Pantry Thief and Bramblehorn. Canonical IDs and names preserved; full manifest covers 216 monsters (including 24 bosses) plus four World Boss identities, not superseded legacy bosses.
- Six transparent SVG masters and 24 PNG exports; actual browser rasterization has nonzero coverage and no edge clipping at 40/64/128/256. Contact sheet inspected on light/dark backgrounds. `docs/art/monsters/` owns sources, full tracker, selection, raster evidence, validator and preview. Individual approval pending; 214 identities remain.
- Artwork only: no frontend integration, gameplay/stat changes, content activation, commits, live writes or service restarts. Prior item/equipment assets untouched. Next pending canonical entry: Copper Beetle.

### 2026-12-18 — User changed cleanup to removal, not merge (locally verified; rollout pending)

- User requested removing obsolete items instead of merging. Previous merge implementation was never applied to live data and is superseded. Retire twelve explicit name-based IDs; preserve canonical stacks, gear and Aether Dust unchanged. No conversion credits. Backend removal-only implementation is verified: 80 disposable-PostgreSQL test/subtest passes, zero skips, inventory race test, vet/build and diff checks passed. Quartz:2 is debited without credit while gem_01:24 remains 24; canonical/unknown items and Aether Dust unchanged. Old/frozen rewards cannot recreate retired IDs; immutable history preserved. Scratch databases and cluster cleaned up. Frontend removal-only revision verified by parent: 107 tests, production build, both asset checks and 17 mounted browser checks passed; 208 item and 528 equipment images decoded. Active art metadata/hash verification updated for Aether Dust; prior 1,035 item asset bytes unchanged. Independent cleanup review passed with no security or logic blockers; reviewer also ran focused backend and seven frontend checks. Disposable-PostgreSQL concurrency/rollback/owner-isolation tests were already executed by the implementation agent, not rerun by the reviewer. Live rollout remains pending; no live data mutation or restart performed.
- Eight legacy illustrations moved to `docs/art/items/retired-art/`; active manifest now 208 (previous 207 plus Aether Dust). No canonical item removed. Earlier 216/migration test results are historical and not evidence for this revised removal policy.

### 2026-12-18 — Inventory identity cleanup and runtime-art gap (in progress)

- User screenshot exposed five fallback entries despite full canonical coverage. Audit found 13 runtime IDs outside the previous artwork allowlist: four exact aliases (Copper Ore→ore_01, Willow Log→wood_01, Quartz→gem_01, Dewmint→herb_01), eight unmatched legacy prototype outputs and genuine aether_dust. Earlier catalogue-complete claim did not cover this runtime superset.
- User authorized identity cleanup plus genuinely missing artwork. Implement quantity-preserving, owner-scoped ledger reconciliation for confirmed aliases; stop duplicate IDs from reappearing and preserve immutable history/replays. Unmatched legacy items remain owned, explicitly marked legacy, without arbitrary conversion or invented mechanics.
- Added nine frozen illustration targets in `docs/art/items/identity-cleanup-selection.json`, extending current manifest to 216 identities while preserving the previous 207 asset hashes. Runtime aliases are explicit; no name-based guessing/path construction.
- Backend/persistence, frontend compatibility and artwork have separate ownership. No live database mutation, deletion, server restart or commit performed. Final persistence tests, browser checks, independent review and any live rollout remain pending.

### 2026-12-18 — All remaining item images completed, integrated and independently approved

- Completed 207 item illustrations: 205 new masters plus two preserved potion masters, 828 PNGs, 207 distinct geometry signatures. All 21 detailed sheets and both refined-food sheets inspected. Prior 3,180 equipment/potion asset files remain unchanged. Across both libraries: 735 illustrated identities and 2,940 PNGs.
- Final sync/read-back passed: 207 item SVGs and 528 equipment SVGs match masters and manifests exactly. ItemIcon covers existing inventory/inspector, recipe inputs/results, smelting/alchemy, gathering/Cooking/action outputs, shop, healing picker, combat loot/history/activity/settlement and boss sigil/trophy displays; emblems delegate without altering equipment's 528-ID allowlist. Runtime names and gameplay unchanged; Trade Writ remains proposed artwork only.
- Independent review identified namespace-qualified unsafe SVG tags bypassing the old validation. Replaced blacklist with restrictive XML/SVG element/attribute parsing; adversarial tests reject namespaces, scripts, foreignObject, entities, CSS/external references and malformed XML while retaining legacy local gradients/clipping. Parent resynced all 20 refined foods after the fix. Independent remediation re-review passed with no blockers: 31 focused tests passed, including 22 adversarial cases and all 735 masters; both sync checks and diff check passed.
- Parent first full rerun: 101/102 passed; CLI-output fixture failed because macOS /var symlink paths bypassed the fixture's ESM entrypoint guard. Canonicalized fixture temporary path with realpath, retained assertions; focused check passed, then **102/102 frontend tests passed, zero skips**, production TypeScript/build and diff checks passed. Existing Vite port-24678 warnings remain nonfatal.
- Production-built isolated browser: **16/16 checks passed**, including every **528 equipment + 207 item SVG decoded**, material inventory/inspector, shop, crafting/alchemy/smelting, food picker, skill/action outputs, boss sigil/trophy rewards, activity loot and identity/error fallbacks. Desktop 1440px and mobile 390px show no horizontal overflow. Explicit fixture data, no real account or natural progression testing. Preview stopped; port 57872 confirmed no listener.
- `docs/art/items/` contains current manifest/tracker, all raster hashes, contact sheets, browser results, desktop/mobile screenshots and executable `validate.py`. `docs/art/items-complete.zip`: 207 SVGs, 828 PNGs, 1,114 files; archive integrity and every archived byte checked, extracted standalone validation passed. Local/uncommitted/undeployed.


### 2026-12-18 — Remaining item illustrations and frontend wiring (in progress)

- User requested remaining images and wiring. Frozen 207 identities: 200 resource/product entries, one boss sigil, two trophies, three training emblems and the proposed Trade Writ (art only). Preserve the two already-used potion images; create 205 new SVGs in the established First Forge style and export four transparent sizes per identity.
- `docs/art/items/selection.json` snapshots canonical identities and prior equipment/potion hashes; `manifest.json` and `TRACKER.md` own current progress. Parallel authors own disjoint families, frontend author owns code/tests only; parent owns rendering, visual review, sync verification, documentation and package acceptance.
- No mechanics, names, item availability, paid features, backend changes, commits or deployment in scope. Existing equipment art and unrelated dirty changes remain preserved.
- Parent pass: all 207 initial masters rendered at 40/64/128/256 (828 PNGs), zero clipping; all 21 detailed sheets inspected. Visual review requested more distinct vessels/serving arrangements across the 20 cooked foods; refinement in progress. Non-food artwork accepted for this pass. All 207 images synced initially; item/equipment byte checks passed, 77 frontend tests and production build passed. Independent review found one blocker: shared SVG validation accepted namespace-prefixed script/foreignObject elements. Remediation with adversarial RED/GREEN tests is in progress. All 20 food refinements are now visually accepted and rerendered; final raster evidence verifies 207 SVGs, 828 PNGs, 207 distinct geometry fingerprints and 3,180 prior files unchanged. Final resync/browser verification awaits validator remediation. Reviewer missing-directory observation preceded the parent’s successful 207-item sync; it is no longer a deployment blocker.
- Review-sheet generation permission timed out without execution; user explicitly authorized retry, which succeeded. No workaround executed before consent.
- Prior equipment integration independent review passed: no security/correctness blockers; optional destination-symlink hardening and extra boss/activity mounted tests only. Prior completion evidence remains valid.

### 2026-12-17 — Equipment artwork completed; frontend verified locally (independent review pending)

- Completed final 198 illustrations and 792 PNGs: cumulative **528/528 SVGs, 2,112 PNGs, zero missing**. All twenty batch-06 detail sheets visually inspected at enlarged and actual 40/64px sizes. Corrected three filled amulet cords and refreshed affected rasters/previews. All previous 1,650 assets hash-identical; 528 unique normalized geometry signatures; all new raster records match current SVG/PNG hashes, with nonzero coverage and zero edge clipping.
- Synchronized all 528 canonical IDs into `ad-frontend/public/items/equipment/`; shared EquipmentIcon and safe fallback now serve inventory/equipped/inspector, crafting, shop, combat and boss displays. No aliases needed; template IDs stay separate from instance IDs. No backend, mechanics, loot availability, future-zone activation or canonical-name changes.
- Parent verification: `art:check` passed 528 exact-byte assets; **npm test 68 passed, zero failed/skipped**; production TypeScript/build and both repositories' `git diff --check` passed. Existing Vite HMR port-24678 warnings remained non-failing.
- Built isolated actual-component browser fixture passed **six checks**, including all **528/528 actual bundled SVGs decoded**. Shop/confirmation/receipt, crafting recipe/result, inventory selection, image-error fallback and identity reset covered. Real-art inventory inspected at 1440px and 390px, no horizontal overflow. Fixture uses explicit test data, not a live account; natural progression was not exercised. Parent preview stopped; port 53978 confirmed no listener.
- Tracking separates 209 provisional placeholder identities and 525 awaiting individual review from completed illustration/mapping. All work local/uncommitted, no deployment. Independent read-only integration review dispatched; verdict pending.
- Tooling note: first manifest overwrite was safely refused because the read was paginated. Read all pages and retried successfully; no partial mutation or data loss. Current manifest/validation/checklist are reconciled.

### 2026-12-17 — Complete equipment art and wire frontend (initial authorization)

- User authorized finishing the remaining 198 illustrations and connecting equipment art to the actual frontend. Selection is frozen in `docs/art/equipment/batch-06-selection.json`, with one checklist entry per remaining ID and baseline hashes for the previous 1,650 asset files.
- Remaining entries retain placeholder names/provisional identities. No catalogue renaming, future-content activation, stat/loot changes or commits are authorized by this visual-integration scope.
- Parallel SVG authoring owns disjoint zone groups; frontend work owns display mapping/components/tests only. Parent retains shared tracker updates, raster/visual acceptance, asset sync verification and final test/build/browser gates. Existing unrelated UI/crafting/Sanctuary/Aether Dust changes must remain intact.

### 2026-12-17 — Equipment art batch 05: next 100, cumulative 330/528 (11 provisional identities)

- Produced canonical entries 231–330: 100 new transparent SVG masters and 400 PNG exports at 40/64/128/256px. Previous 230 SVGs and 920 PNGs unchanged against baseline hashes. Includes remaining endgame families, all five remaining hidden-boss weapons, nineteen named Hearthmeadow drops and eleven Quarry illustrations.
- Eleven Quarry entries still have canonical placeholder names. Preserved their exact IDs/names and marked `identity_status: provisional_catalogue_identity`, plus SVG descriptions, preview labels and tracker notes. Rendering does not finalize their collectible identity or imply user approval. No catalogue renaming or gameplay edits performed.
- Parent rasterized all 400 exports and checked dimensions, alpha format, painted coverage, zero edge clipping, and evidence hashes. Inspected all 100 at enlarged/40px/64px sizes across ten 1100×716 sheets. Corrected Worldheart Axe placement before export, widened/shortened Godglass Dagger for distinction, and repaired inadvertently filled open necklace, earring and bow paths. Re-exported affected chunks and refreshed/reinspected their contact sheets. Full overview captured at 1440×2576, with separate five-special-weapon sheet.
- `validate.py --expected-complete 330` passed; all 330 geometry signatures unique. Manifest/tracker, 100-item checklist and batch report updated. 330/528 (62.5%), 198 without artwork; 11 of the 330 remain identity-provisional. Three explicit approvals, 327 awaiting review, no integration. Next `gear_ironroot_quarry_elite_04_02`.
- Incremental ZIP contains 100 SVGs/400 PNGs plus previews and tracking snapshots. No server restart, mechanics/ability change, commit or runtime integration.

### 2026-12-17 — Equipment art batch 04: next 80, cumulative 230/528 (render-verified)

- Completed canonical entries 151–230, Mithril Sword through Starbough Staff: 80 original transparent SVGs and 320 PNGs at 40/64/128/256px. All previous 750 asset files (150 SVGs/600 PNGs) remain byte-for-byte unchanged.
- Material-specific construction covers Mithril, Adamant, Mooniron, Sunsteel, Voidiron and the Astralite weapons. Individually illustrated Amber Farewell, The Unkind Joke, Hunter’s Lost Moon, Sunless Crownblade (canonical bow) and Hunger Beyond. No item definitions, abilities, stats or acquisition rules changed.
- Parent rendered all new exports and checked dimensions, alpha/nonzero painted coverage, no edge clipping, and matching SVG/PNG evidence hashes. Inspected all eighty icons across eight 1100×716 light/dark actual-size detail sheets, plus 1440×1982 overview and five-weapon special sheet. All 230 geometry signatures are unique.
- `validate.py --expected-complete 230` passed. Full 528-ID manifest/tracker, individual checklist and verification snapshots updated: 230/528 (43.56%), 298 pending; three explicitly approved and 227 awaiting review. Next `gear_shield_16` (Astralite Shield). Incremental ZIP contains exactly eighty new SVGs and 320 exports plus previews/tracking snapshots.
- No gameplay integration, game/server restart, mechanics edits or commits. Prior art and unrelated UI/gameplay changes are preserved.

### 2026-12-17 — Equipment art batch 03: next 80, cumulative 150/528 (render-verified)

- Completed canonical entries 71–150, Silver Boots through Regent’s Last Word: 80 new editable transparent SVGs and 320 PNGs at 40/64/128/256px. The prior seventy SVGs and 280 PNGs remain byte-for-byte unchanged against their saved SHA-256 hashes.
- Extended distinct material construction across gold, cobalt, nickel, chromite and titanium, five wooden weapon sets and six gemstone accessory groups. Individually authored the hidden-boss weapons Antler of Returning, Miremother’s Mercy, Silent Bell, Ashen Testament, Drowned Horizon and Regent’s Last Word. Artwork does not add gameplay abilities or activate proposed content.
- Parent rasterized and verified every new export: exact dimensions/alpha format, nonzero painted coverage, no edge clipping, and SVG/PNG hashes matching render evidence. Inspected all eighty on eight 1100×716 detail sheets with enlarged and actual-size light/dark previews; captured the 1440×1982 overview and dedicated six-weapon sheet. All 150 masters have distinct geometry signatures, not colour-only duplicates.
- `validate.py --expected-complete 150` passed; updated full 528-ID manifest/tracker, 80-item checklist and verification snapshots. Cumulative 150/528 (28.41%), 378 pending, three explicitly approved and 147 awaiting review. Next `gear_sword_11`. Incremental batch archive includes only the eighty new masters and 320 exports plus previews/tracking evidence.
- No game/server restart, integration, balance change or commit. Previous artwork and unrelated game/UI changes remain untouched.

### 2026-12-17 — Equipment art batch 02: next 50, cumulative 70/528 (render-verified)

- Generated exactly canonical entries 21–70, from Tin Shield through Silver Gloves: 50 editable transparent SVG masters and 200 transparent 40/64/128/256px PNGs. Preserved the first twenty masters and eighty raster exports byte-for-byte, verified against the prior hashes.
- Extended the approved First Forge style with material-specific shapes and construction: angular iron, slab-like coalstone, fluted silver, distinct wooden bow/staff shapes and agate/jasper/carnelian settings. Briar Oath, Howl Between Leaves and Wellkeeper’s Promise receive individual hidden-weapon motifs. No stats, catalogue identities or gameplay rules changed.
- Verified all 200 new exports have nonzero alpha coverage and no edge clipping, matching SVG/PNG SHA-256 render evidence. Inspected all fifty icons on five enlarged / actual-size light-dark contact sheets; captured the complete 50-item overview at its actual 1100×1802 content dimensions. An initial bulk image-decode wait timed out; read-back confirmed 30/30 images loaded, and all five sheets were subsequently captured and inspected.
- `validate.py --expected-complete 70` passed. Updated the 528-ID manifest, full tracker, 50-item checklist and verification reports. Cumulative 70/528 (13.26%), 458 remaining; three explicitly approved and sixty-seven awaiting review. Next `gear_boots_05` (Silver Boots). Batch 02 archive contains only the fifty new masters and two hundred exports plus its previews/tracking snapshot.
- No game integration, server restarts, mechanics edits or commits. Existing UI/gameplay changes and batch 01 artwork remain untouched.

### 2026-12-17 — Equipment art batch 01: first 20 of 528 (render-verified)

- User approved the storybook medieval style and requested default sword/bow/staff plus tracked completion of the first twenty catalogue templates. Reused the three approved copper weapon SVGs without double-counting; illustrated seventeen additional templates, including Willow Bow/Staff, the remaining tier-1 crafted equipment, Pantry Keyblade and the five tier-2 crafted weapons.
- Durable collection: `docs/art/equipment/`. `manifest.json` tracks all 528 immutable IDs, names, tiers, art status, user review and integration separately; `TRACKER.md` is the full readable checklist. Current coverage: 20 render-verified, 508 pending (3.79%). Three original drawings user-approved; seventeen new drawings awaiting review. Next canonical item: `gear_shield_02`.
- Produced twenty SVG masters and eighty transparent 40/64/128/256px PNGs, plus default-trio and full-batch HTML/PNG contact sheets. Final raster checks found nonzero artwork and no edge clipping for every export; visually inspected all twenty, correcting glove handedness. `validate.py` passed against the 528-entry catalogue and checked IDs, names, SVG structure, PNG sizes/alpha channels and render evidence; `verification.json` records counts and asset hashes.
- No art is wired into gameplay yet. No mechanics/content balance edits, background workers, test-server restarts or commits. This batch is artwork completion, not full-catalogue completion or deployment.

### 2026-12-17 — First three beginner weapon illustrations (style proposal)

- Created original transparent SVG icons for canonical `gear_sword_01` (Copper Sword), `gear_axe_01` (Copper Axe) and `gear_dagger_01` (Copper Dagger), under `docs/art/beginner-weapons-v1/`. Proposed style: storybook medieval, warm copper facets, oxblood grips, strong outlines and distinct small-scale silhouettes.
- Included transparent PNGs at 40/64/128/256px, a self-contained HTML style sheet, rendered PNG comparison and a style/mapping README. Verified all three SVGs parse, all twelve PNG exports render and no artwork touches the canvas edges; visually inspected the contact sheet.
- User's eventual scope is art for all equipment/weapons, but only these three samples were produced. Direction awaits feedback before broader production. No gameplay integration, mechanics changes, commits or test-server restarts.

### 2026-12-17 — Medieval gameplay typography (verified, uncommitted)

- Applied the approved Cinzel/Alegreya pairing in `ad-frontend/src/features/dashboard/medieval-theme.css` and removed hardcoded Inventory Georgia overrides in `medieval-inventory.css`. Cinzel covers headings, navigation and item names; Alegreya covers body/control text, with a true italic face. Existing plain numeric typography is retained for key prices, quantities and stats.
- Bundled variable font files and their SIL Open Font Licenses in `ad-frontend/public/fonts/`, downloaded from the official `google/fonts` repository (`ofl/cinzel` and `ofl/alegreya`). No runtime Google Fonts request or package dependency was added. Styling remains scoped to gameplay.
- Verification: all 11 focused medieval UI tests passed, production build passed, and diff check passed. A browser-only typography specimen loaded all three font faces and verified heading/body/numeric computed families and 390px overflow. The initial large browser payload failed; smaller transfers succeeded. This specimen check is not a fresh full-app visual regression. No gameplay API or test server was restarted, and no commits were made.

### 2026-12-17 — Bounded correctness and minimal medieval UI (verified, uncommitted)

- Final independent UI verdict passed with no security concerns, logic errors or suggestions. Review covered exact ring positions, owned-instance payloads, requirements/removal guards, refreshed selection, error handling, unchanged live Farm/vitals controller behavior, truthful wallet/activity displays, escaping and responsive CSS. The reviewer ran both medieval test files sequentially: 11 passed without skips or HMR warnings. Parent reran the same 11 tests sequentially against the final source plus `git diff --check`; all passed without warnings. No commits were made.

- Parent verification checkpoint: shell/theme and three-pane Inventory are implemented in `Dashboard.tsx`, `medieval-theme.css`, `main.tsx`, `ServerInventory.tsx` and `medieval-inventory.css`, with focused component/controller tests. Real portraits, twelve equipment positions, ownership/actions and live balances are preserved; decorative fake realm metrics are removed.
- Disposable Rowan browser smoke verified: smelt two Copper Bars; sibling Field Gear recipes refresh immediately; craft Quartz Ring; equip in Ring 2 and remove from that actual position; consume the remaining bar through Crafting training; fresh sign-in returns 21 Crafting XP, zero bars and no active action. This is a targeted regression smoke, not a complete fresh-character progression run. The attempted additional QA-clock command was not authorized and did not run; no replacement clock mutation was attempted. Training settled during elapsed verification time, without intentional gameplay waiting.
- Desktop Skills/Workshop/Attributes/Shop/Combat/Inventory navigation passed overflow and captured uncaught-error checks. Inventory was inspected at 1440×1000 and 390×844. Reproduced an inherited dark landing-page footer with a failing computed-style assertion, then scoped its background/border/padding reset to the inventory inspector; the browser assertion passed afterward.
- Final parent frontend run: 58/58 tests, no skips/failures, production build and `git diff --check` passed; existing parallel-test HMR-port warning retained. Closed-loop independent review: 378 backend passes with disposable PostgreSQL, no skips/failures, and 47 frozen pre-UI frontend passes. Separate UI review also passed, as recorded above; the two approvals cover distinct scopes.
- Evidence is under local scratch `medieval-ui-pass/evidence/`: `inventory-verified.png`, operational-page screenshots, `navigation-smoke.json`, and `09-training-settlement.json`. Test servers and accounts are disposable; live saves/services were not altered. No commits for this pass.

- User explicitly stopped natural-play progression and deferred sustainability/further tuning; decisions 94–95 record the new boundary. No first-elite/Mossback playthrough or balance rerun is a gate for this pass.
- Completed browser observations on an isolated disposable account: timed fish→five broth, four smelted Copper Bars, crafted/equipped Quartz Amulet and Copper Shield, reload and fresh sign-in persistence. Finite-stock Farm banked 26 kills, 81 gold, 335.4 combat XP and loot, consumed five broth and ended defeated. Its displayed 12m17s window includes 600 seconds of explicit QA-clock advancement; total QA advancement later reached 1,200 seconds for restocking. This is functional evidence, not a sustainable-food budget. No live saves or artificial item/XP grants were used.
- Initial worker checkpoint: backend corrections (timed-food enforcement, historical replay, one material-consuming Crafting action, frozen rules/exhaustion/rollback) and frontend training/cross-panel refresh corrections reported 378 backend test/subtest passes, no skips, and 47 frontend passes plus production build. Subsequent independent reviews and parent verification are recorded above.
- UI implementation now targets actual React gameplay: parchment/burgundy shell, truthful activity/metrics, persistent inventory inspector, existing portrait and all twelve equipment positions. Preserve functional APIs and existing Aether Dust behavior. Starting frontend snapshot and repository diffs are saved under scratch `medieval-ui-pass`; no blanket stash/reset.
- Bounded review, automated tests, targeted live smoke, desktop/narrow visual checks and tracking updates are complete. Full refreshed accelerated browser replay was not performed; its attempted additional QA-clock command did not run. Exact staged release verification remains before any commit; no commits for this correction/remake.

### 2026-12-17 — Hearthmeadow closed-loop playtest (superseded by bounded verification)

- User confirmed closed-loop-first priority. Scope: fresh-character gathering → cooking → healing setup → Farm → first elite Sigil → Mossback, plus reachable Smelting/Field Gear and reconnect persistence. No new zone activation or future-power expansion.
- Preparing a loopback-only browser/API harness against a generated disposable PostgreSQL database. No live saves, admin-granted equipment or XP; any explicit test-clock advancement will be logged separately from real elapsed time. Existing unrelated working-tree edits are preserved.
- A read-only economy audit is checking active sources, material/level gates and food production rates. Prior prepared-loadout Farm survival is not treated as proof of fresh-character economic sustainability.

### 2026-12-17 — Final boss-pressure promotion

- Exact staged release verification passed independently of unrelated working-tree edits: 347 backend tests/subtests with disposable PostgreSQL and no skips/failures, 33 Python tests plus content validation, and 36 frontend tests plus production build. A fresh execution of all 240 rows at 10,000 seeds reproduced the accepted profiles, fixtures, outcome rows and safety rows exactly; 42 Farm-relevant production files match the completed final-Farm run.
- Final runner re-review passed: the original symlink/`..` overwrites are rejected, with focused uncached race tests and vet passing. Scope is trusted local/offline use, not hostile concurrent filesystem mutation.
- Promoted the exact accepted candidate to canonical `monsters.json`; regenerated its CSV, encounter table, fixed-contract table and combat-balance anchors without rerunning the global catalogue generator. Normal/elite records remain identical to the preserved pre-pressure baseline.
- Saved `tools/plans/boss_pressure_targets_2026_12_17.json`, the full replayable `.audit.json.gz`, and `boss_pressure_farm_2026_12_17.json`. Both complete matrices pass; retained eleven ≥95% stronger warnings and the White Death dagger 99.95% result. No quantitative Potential/pet budget is claimed.
- Final promoted-content backend rerun passed 353 tests/subtests, no skips/failures, plus vet/build. An initial invocation was rejected by the test helper because it selected the admin database; rerunning with a non-admin settings name exercised the generated disposable databases successfully.
- User explicitly approved separate prerequisite commits for existing dagger scaling/equipment and Farm balance, because omitting them would not reproduce the audited game. Aether Dust, unrelated UI and future-system proposal edits are excluded. Prerequisites were committed separately (`ad-backend` `d1097de`, `ad-system` `22f3144`); backend boss pressure is `84ccef9`, and the client contract is `faeb215`. This system change records the promoted content and evidence.

### 2026-12-17 — Bounded boss calibration accepted and promoted

- User approved the recommended narrower process: stop global gear optimization, reuse saved legal fixtures, locally tune failing bosses, use staged calibration followed by full final acceptance, and defer acquisition-time/precise future-power budgets. Decision 93 records the scope; all-boss/style and Farm gates remain mandatory.
- The corrected 32/1,024-roll run completed with 108 violations: 240 unique rows; entry 83/120, old five-point gear gain 100/120, stronger headroom 117/120, bounded special 90/120, material Wound 102/120, duration 120/120, zero timeouts, no identical paired profiles. The freshly selected entry fixtures differ from v4; the boss contracts were not recalibrated to those new fixtures. Saved JSON remains diagnostic, not an accepted plan.
- Local refinement is implemented and test-backed; its earlier six-case v4 diagnostic improved entry coverage to 117/120 but reduced five-point gear coverage to 95/120, so it was not a pass. Corrected-fixture local tuning and a tested credible-positive paired gear gate are now in progress. No new global gear search, canonical promotion, or commit.
- Fast-path checkpoint: current content validator and 19 pressure-specific Python tests pass, including the real Go roundtrip; frontend 40/40 tests (no skips), production build, and diff checks pass. These checks do not approve unfinished boss calibration.
- Bounded frozen-fixture result verified: 18/24 bosses pass their current complete checks; 240 unique outcome rows at 1,000 heldout seeds, entry 114/120, credible paired gear gain 119/120, stronger headroom 117/120, special/Wound/duration 120/120, zero timeouts, ten violations across six bosses. Parent recomputed exact binomial probabilities and verified unchanged fixtures/input hashes. The approximately 88-second simulator budget excludes implementation/review time; no global gear search was repeated.
- Paired gear gate now persists and validates exact winning-seed witnesses; positive discordant gain and one-sided exact p≤0.05 replace the five-point minimum. Updated one stale synthetic calibration fixture to integral, explicit paired outcomes. A separate RED→GREEN regression fixed objective prioritization: hard-gate passing contracts now outrank invalid contracts with prettier soft margins. Affected balanceaudit/CLI/refiner tests and vet pass.
- One six-boss targeted pass (67.2 seconds simulator time; 512×64 screens, 16×1,000 finalists and 16×1,000 polish per boss) reduced ten violations to one: parent-verified 23/24 bosses, all 120 entry/credible-gain/special/Wound/duration checks, 119/120 stronger headroom, zero timeouts. White Death stronger dagger won 1,000/1,000 heldout versus 999/1,000 calibration; no pass claimed. All frozen fixtures/input hashes and the other eighteen previously passing bosses were preserved. A White Death-only robustness pass is in progress; no global gear search or promotion.
- Independent review cleared paired-gain math/witness handling but rejected two runner path-safety defects: input aliases/progress-path collisions can overwrite the source, and output paths can target canonical content. Scoped RED→GREEN fixes now protect both output destinations, filesystem aliases and canonical content/balance roots, and use atomic replacement writes; final independent re-review is pending.
- The White Death-only bounded retry retained the unchanged boss. Rather than retry seeds or weaken the gate, a fixed 10,000-seed validation was declared for all 240 rows with every boss and fixture frozen. It passes all 120 entry/credible-gain/headroom/special/Wound/duration checks and has zero timeouts. Parent verified exact paired-binomial counts, source/fixture/profile identity, and complete coverage. Entry wins span 16.33–84.05%; minimum credible gear gain is 1.31pp; minimum Wound benefit is 11.91pp. White Death stronger dagger has 9,995 wins and five deaths (99.95%): eleven stronger rows trigger the preferred ≥95% warning, so no meaningful numeric Potential/pet budget is claimed.
- Final-candidate full backend verification against isolated copied content and disposable PostgreSQL passes: 346 tests/subtests, no skips/failures; vet/build/diff checks pass. The first isolated-content attempt failed three CLI tests because the scratch copy omitted the expected tools/plans directory; corrected workspace layout passed the full rerun. Final 144-row Farm regression is running against the exact converted candidate. Target plan, replayable compressed audit, and fixed-contract table are prepared in scratch only; canonical promotion/commit await Farm and re-review.
- Path re-review found a remaining symlink/`..` mismatch between lexical validation and the original write destination. A scoped second correction is in progress. The actual completed audits used plain absolute scratch destinations; their preserved source/profile/hash checks remain valid. No canonical content was touched by the review reproducer or audit runs.
- Final-candidate Farm regression PASSED all 144 unique zone/style/emblem rows (100/100 eight-hour runs and 16/16 monsters at 400 seeds each). Parent verified the entire report is identical to the old-engine baseline, including speed, food, health and survival; both byte hashes are `27749c7bcdf9d25d6768087de88b2f4437c1696077362faf45362c54febbe705`. The prepared target plan now records both boss and Farm passes. Final runner re-review remains before promotion/commit.

### 2026-12-17 — Authored boss-pressure implementation and rejected-candidate history

- Replacing decision 90's median/timeout-based solver with explicit per-boss stats and bounded healing pressure on landed Slam/Nova attacks. No pressure on normals or Farm elites; no player-dependent boss scaling.
- Acceptance work covers each of 24 bosses separately against heavy melee, dagger, ranged and magic legal source-compatible gear, entry versus stronger gear, and independently seeded win/death/timeout outcomes. Farm-speed loadouts require full eight-hour, carried-health regression checks.
- Farm regression gate PASS at 200 legal rolls/template: all 144 zone × weapon × emblem Farm-speed rows completed 100/100 full eight-hour runs, and each passed all 16 normal/elite encounters over 400 seeds. The runner rejects any non-boss encounter-stat or weight change versus the pre-pressure snapshot. The isolated pre-pressure engine and new engine produced exactly equal complete JSON reports for all 144 rows, including throughput, food use and carried-health results. This establishes engine non-regression as well as the preserved Farm baseline; rerun against the final promoted boss catalog.
- First complete pressure calibration was rejected: 24 bosses × five concrete weapons (sword/axe/dagger/bow/staff) × entry/stronger = 240 rows, 1,000 heldout seeds each. It removed all timeouts but only 44/120 entry rows met 15–85%; 15 stronger proxy-selected gear sets regressed. No candidate was promoted. Follow-up is testing authored spike cadence/resistance contracts and real-resolver gear selection rather than hiding style failures in medians.
- v3 reached 120/120 entry bands and zero timeouts, but failed 37 stronger improvements. Paired Wound ablation then exposed full-health critical special bounds for Salt Leviathan (101.5–115.5% HP across styles) and Glass Reaper (100.6% versus dagger); Salt's wounds were not material. Candidate rejected, not promoted. Added explicit offline single-special ≤70%-HP and Wound-ablation ≥5pp acceptance requirements before further tuning; see `docs/gameplay/BOSS_PRESSURE_ACCEPTANCE.md`.
- Added unit-tested runtime→canonical contract mapping (rates/channel conversion, unchanged Farm/loot), authored contract export including basic cadence and criticals, and a guard preventing the old median solver from overwriting authored content. Python tests: 23/23; validator passed. API/client now also disclose critical stats and non-unit basic coefficients; frontend 40/40 plus build passed.
- Independent read-only review of the boss-pressure runtime/content-loader/API/UI found no blocking logic or security defects. Focused tests passed with caches disabled; authored lifesteal preserves its existing baseline and only Wound reduces it. Authenticated browser smoke and PostgreSQL integration remain unverified (no test credentials/DSN).
- Disposable local PostgreSQL verification now ran successfully: handler suite 40 tests passed, no skips/failures, including Boss challenge rewards/idempotency and final-boss zone unlock. Initial attempt failed because PostgreSQL exited during locale initialization; restarting the isolated loopback-only cluster with `LC_ALL=C` resolved it. This verifies existing HTTP/persistence paths; rerun against final promoted content.
- Independent full audit/export review rejected the current implementation for four defects: omitted recipe hash in frozen replay, truncated instead of rounded selection HP, runtime `monsterId` versus converter `id`, and incomplete speed/channel/basic validation. Scoped fix agents resolved all four with regression tests, including a used-Field-Gear recipe removal and a fractional-HP case (0 truncated versus 9 rounded training wins). Python now has 34 passing tests, including actual Go serialization→canonical converter→real Go loader roundtrip with no skip. Independent exporter/validator re-review passed (19 pressure-specific tests including the Go roundtrip, no skips); audit/gear re-review also passed with uncached tests and vet. Both reviews approve the fixes, not unfinished encounter balance. The pre-fix v4 matrix remains diagnostic.
- Complete v4 diagnostic: 240 unique rows, 114/120 entry bands, 98/120 gear gains, 117/120 stronger headroom, zero timeouts; all 120 entry rows meet special ≤70%-HP and material Wound pressure (minimum ablation gain 11.8pp). 32 total violations remain, including one duration failure. This pre-review-fix binary is not promotion evidence. New fixed-code gear generation is testing the same authored candidates with 32/1,024 opportunity pools; local per-boss refinement will retain fixed profiles and use calibration-only selection.
- The six-boss actual-selection diagnostic contains identical entry/stronger profiles for Mossback axe, bow and staff; no fixed boss can give different same-seed outcomes to identical profiles. Testing a 1,024-roll stronger opportunity pool (entry remains 32) to establish whether obtainable upgrades exist before attempting further tuning. This is a diagnostic, not a changed accepted acquisition target.
- Full current backend suite with disposable PostgreSQL passes: 243 test/subtest pass events, no failed or skipped tests; `go vet ./...`, `go build ./...` and diff checks pass. Package-level “no test files” skips are not counted as exercised tests. Main content validation now invokes complete authored-contract validation when pressure exists; 24 Python tests pass.
- Initial backend combat/content/balanceaudit tests pass. Existing unrelated changes in three repositories are preserved; baseline patches and the pre-change audit binary were saved outside the repositories. No candidate has passed or been promoted yet; no commit is authorized until the complete matrix passes.


### 2026-12-17 — Loadout frontier audit: Farm holds with good gear, boss targets do not

- Added `balanceaudit -mode frontier` (ad-backend `internal/balanceaudit/frontier.go`, `cmd/balanceaudit/frontier.go`). It rolls every obtainable template 200 times with the game's gear code. Rolls another roll of the same slot matches or beats on every stat that changes derived stats are dropped exactly. It then searches 20 weightings of four objectives (Farm speed, food sustain with lifesteal, boss damage, defense), keeps the Pareto front, and checks every frontier build with 400 seeded Farm fights per monster and 400 boss challenges.
- Farm (decision 86) at entry level: on committed v4 every zone through Voidborne Citadel has, for every weapon kind and emblem, a build that beats every Farm monster; Astral Wastes has none. With the uncommitted late damage cut, Astral passes too.
- Bosses (decision 90) do not hold against attainable gear. Of 96 boss × weapon checks: 4 hold, 5 are early, 34 fall on arrival, 52 are in zones where the target level is the entry level (the best build wins 100%), and 1 is unreachable (Mossback with dagger). Results and causes are in `docs/gameplay/COMBAT_REBALANCE.md` → *Loadout frontier*.
- Boss targets need a new reference build (drops after the target hours, per weapon kind, hours not levels in late zones) before decision 91's gates can be measured.

### 2026-12-17 — Future power is budgeted, not used to hide boss imbalance

- Added `docs/gameplay/FUTURE_POWER_SYSTEMS.md` and decision 91. Equipment Potential and pets remain specification-only until the legal rolled-loadout Pareto/frontier audit returns the actual available boss-success headroom.
- Potential is constrained to deterministic, non-destructive permanent-base-line enhancement; it cannot reroll/add modifier lines, alter source rank/quality, or become a universal final multiplier. Pets are frozen at activity start, occupy one explicit account specialization, and the first slice excludes Boss Damage, final damage, revives, emergency heal stock, and uncapped food effects.
- Release gates require normal/elite eight-hour Farm safety to survive, bosses to remain fail-able for prepared legal builds, and combined future systems to stay below a 95% same-zone boss chance. The document records the required full-engine regression matrix.
- The Pareto/frontier implementation is already in progress separately in `ad-backend`; this work intentionally does not duplicate or overwrite its uncommitted audit changes.

### 2026-12-17 — Visage-led playable UI layer

- Reworked the React dashboard visual system around the supplied visage art: obsidian surfaces, weathered lilac stone, crystal-amethyst active state, muted parchment text, and restrained aged-gold reward accents.
- Replaced broad gold/purple gradients, glassy blur, rounded bubble controls, and generic card stacks with compact carved panels, seam highlights, beveled action buttons, square status labels, and a dense game-operating hierarchy.
- Preserved the existing dashboard, attribute, inventory, combat, and responsive component structure; this is a token/component skin, not a destructive layout rewrite.
- Added `ad-frontend/src/features/dashboard/visage-theme.css` and imported it after the existing dashboard CSS. Local visual QA covered Sanctuary and Attributes in demo mode; frontend tests (34/34), typecheck, and production build passed.

### 2026-12-17 — Smooth monster curve, auto-heal, character health and boss targets (decisions 87–90)

- `ad-backend`: auto-heal eats as soon as the health lost covers one serving, or at the threshold (`combat.shouldAutoHeal`, decision 88). Base Maximum HP grows 3.5% per combat level (`Config.BaseMaxHP`, shown as a "Combat Level" source in the profile breakdown, decision 89). Content loading rejects a balance version that would not fit the battle record's 64-character column. `balanceaudit` gains `-mode curve` (kill times per Farm monster), `-mode health` (largest beatable health per monster) and `-mode boss` (each boss's damage and health for its difficulty target). Three stale handler integration tests were updated (starter wood, Smelting as the 11th skill, region gathering). Tested.
- `ad-system`: `tools/smooth_monster_curve.py` sets normal and elite health from a smooth kill-time curve (decision 87); `tools/set_boss_targets.py` applies every boss's target (decision 90); `tools/monster_content.py` regenerates `monsters.csv` and the encounter catalogue page from `monsters.json`, which had drifted (XP, Hearthmeadow attack and names). Committed inputs are under `tools/plans/`. The content validator no longer requires bosses to outrank elites. Tested.
- `ad-frontend`: the healing picker explains the new auto-heal rule.
- Result (`monsters_v4_2026_12_17`): mixed gear meets the eight-hour Farm target from Hearthmeadow through Verdant Expanse; from Crystal Rift, 20 monsters kill through food until late dishes heal more. Every boss is a 50% win for elite drops after about 8 (first) or 72 (second) hours in its zone. Details in `docs/gameplay/COMBAT_REBALANCE.md` and `docs/gameplay/BOSS_ENCOUNTERS.md`.
- Checks: content validator PASS; content tool tests pass; `go vet`, `gofmt` and the full backend suite (with the local test database) pass; frontend type check passes.

### 2026-12-17 — Loadout evaluator (decision 85, step 2c)

- `ad-backend`: `balanceaudit -mode loadout` builds legal gear sets from real rolls for every zone, weapon kind (sword/axe, dagger, bow, staff) and emblem. There are six kinds: normal, elite, mixed, boss_dps, defensive and ceiling. Each set then gets the decision 86 Farm check, a per-monster check with enough food (`EvaluateFarmMonsters`) and boss estimates. Audit profiles now carry their weapon kind, so the Farm and encounter audits no longer assume a sword. Tests cover the gear pool, determinism, kind ordering, every weapon/emblem and the legality checker.
- Results are in `docs/gameplay/COMBAT_REBALANCE.md` under *Loadout evaluator*:
  - Hearthmeadow and Ironroot pass with any gear. Tideglass Coast passes only with near-best rolls.
  - From Thornwatch Marsh, no legal loadout beats every elite. The elite_04 shield archetype is the first wall; from Moonveil Necropolis monsters kill through any food.
  - Elites are 5.6× normal health today; gear cannot carry 7×.
  - Emblems barely matter at entry levels. Daggers lag the other weapons.
  - Hearthmeadow bosses fall at levels 15–20 with drop gear, well before decision 79's targets.
- Checks: `go vet` and `go test` for `balanceaudit`, `combat` and `logic/...` passed. Full audit: `-runs 100 -boss-seeds 400`, about 5 minutes.

### 2026-12-17 — Farm target decided; a killing blow is death (decision 86)

- **Decision 86 (user):** an 8-hour Farm must last 8 hours. If the player brings enough food, every sampled Farm at a zone's intended profile must finish, with no lost fight and no 10-minute fight timeout. There is no fixed food budget; food use is reported per hour. It replaces decision 85's per-fight Farm win targets.
- **Killing blow (user):** `ad-backend/internal/combat/monster.go` no longer auto-heals after a hit that takes health to zero; that hit is a loss and eats no food. New test `TestKillingBlowEndsFightWithoutEatingFood`; three combat tests that relied on a heal undoing a one-hit kill now give the player 150 HP so their first hit is survivable.
- `ad-backend`: the Farm audit takes `-food-stocks unlimited` (enough food: a stock that never runs out; now in the default list), reports `meetsFarmTarget` (`balanceaudit.MeetsFarmTarget`) and counts timeouts on elites (`timedOutOnElite`).
- Results are in `docs/gameplay/COMBAT_REBALANCE.md` under *Decision 86 target check*: at each tier's required level Hearthmeadow and Ironroot Quarry pass; Tideglass Coast and Thornwatch Marsh fail on elite timeouts; from Sunken Archive characters also die, mostly to normals. The killing-blow fix changed only zones that already failed, and left the Mossback and Bramblehorn win chances unchanged.
- Checks: `go vet ./...` passed; `go test ./...` passed except the three known stale handler integration tests (`TestIdleActionFlowOnPostgres`, `TestMiningAndWoodcuttingGatherCanonicalResources`, `TestEquipmentCraftingCreatesDurableFieldGearAtomicallyAndReplays`); boss challenge integration tests passed on a local PostgreSQL; content validator passed.

### 2026-12-16 — Sustained Farm audit (decision 85, step 2b)

- `ad-backend`: `balanceaudit.SimulateFarm` and `balanceaudit -mode farm` run whole 8-hour Farms through the production `FarmPlan.AdvanceFromPlayerHP` (carried health, 10% rest, one shared food stock, live zone weights, first loss ends the run) over seeded runs per zone and food stock. The Farm encounter weights moved into `combat` (`FarmEncounterWeight`), and the server reads them from there.
- Results are in `docs/gameplay/COMBAT_REBALANCE.md` under *Sustained Farm audit*:
  - In Hearthmeadow from Strength 15, normals cost no food and every run without food ends at the first elite (~15 min). An 8-hour run needs about 100–200 dishes; 300 is safe from Strength 10. The 30 starter Elixirs last 2–3 hours.
  - Every zone past Ironroot Quarry fails sustained Farms even at all-99 with tier-20 base lines.
- Proposed (not decided): replace per-fight Farm targets with per-run targets plus a food budget.
- Checks: `go vet`; `go test` for `balanceaudit`, `combat` and `logic/game` passed. Three handler integration tests (`TestIdleActionFlowOnPostgres`, `TestMiningAndWoodcuttingGatherCanonicalResources`, `TestEquipmentCraftingCreatesDurableFieldGearAtomicallyAndReplays`) already fail on the committed backend because they expect the old starter kit and gathering levels.

### 2026-12-16 — Combat progression recalibration started (decision 85)

- **Audit evidence:** real-engine deterministic simulations confirmed the curve breaks immediately after starter normals. A fresh starter beats Hearthmeadow normals 100% in 13.84 seconds but has 0% elite/boss wins. At the corresponding Tier-2 profile Ironroot normals win only 7.08%; all normal encounters from Tideglass Coast onward and every elite/boss are 0% at their full-base focused reference profiles.
- **Endgame sanity check:** an intentionally generous all-attributes-99 / full-Tier-20-base profile still recorded 0% Astral Wastes wins. A representative normal had 396,313 HP, while the player dealt 439 expected DPS and took 4,207.9 expected DPS with 4,120 HP: about 902.8 seconds to kill versus 0.98 seconds to die.
- **Working record:** added `docs/gameplay/COMBAT_REBALANCE.md`, including audit evidence, Farm-versus-boss difficulty rules, target scenarios, MMO design references, guardrails and a step ledger that must be updated with each recalibration step.
- **Reusable audit:** added backend `cmd/balanceaudit` and `internal/balanceaudit`. It creates legal focused melee profiles from canonical gear and the actual 75% weapon / 25% relic XP route, then runs every zone/rank through `combat.EstimateMatchup`; focused audit tests pass.
- **Candidate calibration:** added `tools/calibrate_monsters.py` with transform tests. It applies a single geometric zone/rank normalization curve while preserving clamped archetype variation. A temporary full-catalogue candidate restored all normal wins but exposed unsafe late Farm elite rates (Verdant 92.5%, Crystal 82.25%, Voidborne/Astral 50% with base-only focused profiles). It is documented but deliberately not applied to canonical content.
- **Fixture correction:** the first audit profile omitted the second ring's base HP despite two ring positions. The backend audit now includes both rings and has a regression test. Existing candidate figures are retained as evidence but are explicitly non-acceptance results until rerun.
- **All-99 bounds:** after the correction, candidate v1 was run for naked all-99 and all-99 plus Tier-20 base lines across all 12 zones/ranks. Naked 99 fails late bosses and late elites; Tier-20 base lines return 100% per-encounter wins through Astral Wastes, but the 122-second final boss is too short for the provisional hard-boss target. These are bounds, not “best equipment” tests: no random modifier lines, source-compatibility constraints, food, or sustained Farm state are included.
- **7×/10× rank probe:** candidate v2 uses elite HP 7×, boss HP 10×, elite outgoing 1.05× and boss outgoing 1.20×. Real-engine results reject it as an all-Farm rank curve: zone-appropriate base profiles fail elite reliability immediately, and even all-99/Tier-20-base fails final elites (50%) and final boss (0%). The health increase requires about 2.59× more effective elite-ready DPS than v1. The documented next decision is whether these become opt-in gear-check encounters, or whether Farm uses a lower rank curve.
- **Harder-damage probe:** candidate v3 raises outgoing damage to elite 1.25× and boss 1.50× while retaining 7×/10× HP. It correctly raises pressure, but pushes the generous all-99/Tier-20-base bound to 80.75% Crystal elite, 33.25% Astral elite, 50% Verdant boss, and 0% Voidborne/Astral bosses. It is recorded but not activated.
- **Next:** extend the audit to sustained healing/carried HP and rolled-equipment profiles, then add failing target-contract tests and retune the shared elite/boss curve. Do not hand-patch 216 monsters.

### 2026-12-16 — Source-ranked monster gear line budgets (decision 84)

- **Readability correction:** monster gear now uses both rolled tier and source rank for its modifier count after the permanent base line. Normal drops use 1 / 1 / 2 / 2 / 3 modifiers across tiers 1–3, 4–7, 8–11, 12–15 and 16–20; elite drops use 2 / 2 / 3 / 3 / 4; boss drops use 2 / 3 / 4 / 5 / 6. Existing Field Gear and non-monster legacy/shop profiles retain their separately defined profiles.
- **Meaning:** a Tier-1 normal shield is now base defense plus one modifier, while higher-rank drops visibly carry more build choices at the same tier. Equipment templates persist `line_rank`, so the server alone selects and freezes the exact source-ranked roll.
- **Checks:** regenerated canonical content (`528` equipment templates); `python3 tools/validate_content.py`, four region-progression tests, and the 36-test legacy suite passed. Backend `go test ./...`, `go vet ./...`, `go build ./...` and diff checks passed.

### 2026-12-16 — Aether Dust and live Sanctuary status (decision 83)

- **Universal reward:** added account-bound Aether Dust to every defeated monster: 1 from a normal, 5 from an elite and 25 from a boss. The server stores it as a ledger-backed `aether_dust` stack and hard-caps a character at 10,000,000; manual battle, Farm settlement and boss challenge reward paths all report only the amount actually credited.
- **Frontend:** the left profile card now renders the real `Aether Dust owned / 10,000,000` balance directly beneath the display picture. It refreshes from the server game-state projection after Farm settlement. The Sanctuary `dash-offline-banner` now reflects real active Farm state: a live player-versus-monster treatment during an encounter, a search treatment during the next-monster gap, and an honest idle prompt otherwise.
- **Checks:** backend `go test ./...`, `go vet ./...`, `go build ./...`; frontend tests (34), TypeScript typecheck, production build and diff checks passed. Live PostgreSQL integration still requires `AETHERDUNGEON_TEST_POSTGRES_DSN`.

### 2026-12-16 — Hearthmeadow progression correction (decision 82)

- **Regional bands:** replaced one-tier-pair economy regions with overlapping material bands. Hearthmeadow now exposes tiers 1–3 and Ironroot Quarry exposes tiers 2–5; every resource records its source regions and Field Gear validation requires all tier-1/tier-2 inputs to be available in Hearthmeadow.
- **Distinct random-Farm loot:** Hearthmeadow remains a random zone Farm with no fixed-monster Farm route. Its twelve normals and four elites now have distinct material identities (for example hides, ore, Quartz, wood/fibre and tier-2 concentrations), while bosses provide larger/higher-tier bundles. The generated validator rejects a universal normal loot profile and boss-gated early Field Gear inputs.
- **First boss access:** the first won elite in a zone gives an owner-scoped one-time guaranteed Boss Sigil when its Farm settles; an ordinary Sigil dropped in that same Farm satisfies the guarantee without duplication. The marker, pending item grant and cap check run atomically in the settlement transaction. In Hearthmeadow, Bramblehorn is now server- and UI-locked until Mossback has been defeated, so the guaranteed first entry cannot be diverted from Mossback.
- **Checks:** `python3 tools/build_catalogue.py`, `python3 tools/validate_content.py`, `python3 -m unittest tools.test_region_progression -v`, legacy Python suite (36 tests), backend `go test ./...`, and frontend test/typecheck/build all passed. Live PostgreSQL settlement coverage remains pending a disposable test DSN.

### 2026-12-15 — Smelting and simplified Field Gear implementation (decision 81)

- **Decision 81:** Smelting is an independent skill. Each bar is an instant Smelting recipe made from exactly three pieces of its own-tier ore; no alloy/mixed-ore recipe exists. Smelting awards its own canonical XP through that conversion, while Crafting and Enhancing retain separate idle training actions consuming bars and herbs.
- **Catalogue:** removed leather, cloth and practice-assembly/matrix resource families and their recipes. Equipment recipes now consume direct same-tier hide for hide-relevant armour and direct same-tier fibre for bows/staves. Tier-1/tier-2 Field Gear stays `skill_level` unlocked (automatically known); no Field Gear recipe-drop item is generated. The generator now produces 200 resources in 10 families, 340 recipes and 40 training actions across 11 independent skills.
- **Sources:** Hearthmeadow normals and elites now both drop Mossrat Hide and Quartz; bosses award higher rates and quantities, preserving them as better material sources rather than mandatory gates.
- **Invariant checks:** `tools/validate_content.py` now rejects absent Smelting, alloy/mixed-tier bar recipes, tanning/weaving/assembly resource families, non-automatic Field Gear unlocks, cross-tier equipment prerequisite chains, and early hide/Quartz material distributions that lack normal/elite sources or fail to make bosses better.
- **Runtime/API:** added the server-loaded canonical Smelting catalogue and authenticated `GET /v1/api/character/recipes/smelting` plus `POST /v1/api/character/recipes/smelting/smelt`. The transaction locks action then combat slots, rejects manual battle/Farm overlap, validates Smelting level/materials, debits ore and credits its matching bar through the inventory ledger, awards server-owned XP and persists owner/request-scoped replay. New characters gain the Smelting skill at level 1.
- **Frontend:** Inventory now presents **Smelting** above **Known Field Gear**. It submits only `recipeId`, quantity and request ID; it shows server results and refreshes game state/Inventory. Field Gear is named **Known Field Gear** to make automatic early blueprint knowledge explicit.
- **Docs/checks:** updated decision 81, `EQUIPMENT_CRAFTING.md`, API/frontend architecture, README/PRD scope, encounter loot notes and generated tables. `build_catalogue.py` reports `{"resources": 200, "equipment": 528, "recipes": 340, "bosses": 20, "spawns_per_day": 36, "independent_skills": 11}` and validation passes. Backend focused tests/vet/build and frontend 30-test/typecheck/build checks passed; real PostgreSQL integration is still blocked on a dedicated test DSN.

### 2026-12-15 — Longer, uneven road to 99 (decision 79)

- User: 600–700 hours to 99 is too fast; at least 4,000+, not even, for every skill including combat. Follow-up: keep the hours but lower the XP numbers (not 1.11 billion), production skills about 3,000 hours, and Mossback about two days or more with the starter weapon, scaling the rest from there.
- Generator (`tools/build_catalogue.py`): `BASE_HOURS_TO_MAX` 4000, `CURVE_POWER` 2.0, 2,880 XP/hour at tier 1, `SKILL_PACE` per skill; `xp_curve.json` lists each skill's pace and fastest hours (cooking 2,963 to Starweaving 6,061). Level 2 needs 36 XP; level 99 111,109,010. Regenerated resources, recipes, training, constellations, combat balance summary and catalogue tables.
- Monsters: `base_xp` ×0.6 in `monsters.json` (balance `monster_catalog_v2_xp_2026_12_15`); the development mock Mossrat 6 → 4. Mossback HP 25,225 and Bramblehorn 12,335, from simulations on the real combat code: Mossback needs level 19 with the starter sword; Hearthmeadow Combat reaches 19 in about 49 hours with the default emblem.
- Server and client code unchanged; tests updated for the new XP numbers (curve thresholds, gathering and cooking XP, mock Mossrat 4 XP so Strength reaches 2 after 12 wins, reconcile levels).
- Checks: content validation; `go vet` and the full backend suite on a local PostgreSQL database; frontend tests 28/28 and typecheck.
- Docs: decision 79, PROGRESSION, README, BOSS_ENCOUNTERS, encounter README note, generated INDEX.

### 2026-12-15 — Starter emblems (decision 78)

- User: give characters default emblems to equip, so Vitality and the other attributes can level from Combat.
- Server (ad-backend): `content.Emblems` (Bulwark/Vitality, Ward/Wisdom, Fortune/Luck) and an `emblem` equipment slot. Character creation grants all three and equips Bulwark; listing equipment grants them to existing characters and equips Bulwark once if the slot was never set. `ResolveEquippedLoadout` sets the loadout's relic from the equipped emblem, so the existing 75/25 XP split applies to fights, Farms, previews and boss challenges. Emblems only fit the emblem slot.
- Client (ad-frontend): the Inventory has an Emblem position (twelve slots); an emblem's window explains its 25% XP training.
- Tests: equipment flow (default Bulwark, swap to Ward, wrong-slot refusals, profile relic, unequip stays empty) and updated XP expectations (Mossrat 4.5 Strength + 1.5 Vitality; Strength level 2 after 12 wins instead of 9). Full backend suite passed twice on a local PostgreSQL database (one earlier run had a single unrelated healing-loadout test failure that did not reproduce alone or on rerun); `go vet`; frontend tests 28/28, typecheck and build. Checked in the browser with a throwaway server and database, since deleted: a new character wears Bulwark, and equipping Ward moved it into the Emblem slot.

### 2026-12-15 — Quick UI and starter fixes

- Consumable Recipes shows real item names ("Pond Minnow Broth", "Pond Minnow") and plain player text instead of ids and "server-authoritative" notes.
- Inventory: every item family has a useful description (herbs, gems, hides, fibre, Sigils, trophies); header text no longer says "server-owned".
- Removed the unused starter weapon picker from the Combat page.
- New characters' starter materials use the catalogue ids `ore_01`, `wood_01`, `gem_01`, so they stack with gathered ones (no more two "Copper Ore" stacks). Existing characters' old stacks are untouched.
- Checks: full backend suite on a local PostgreSQL database (starter-material assertions updated), `go vet`, frontend tests 28/28, typecheck and build; checked the Inventory and recipes in the browser with a throwaway server and database, since deleted.

### 2026-12-15 — Combat sustain and economy (decision 77)

- User: run the healing and economy pass and implement the best fix directly, then document and push.
- Measured on the real Farm engine (Hearthmeadow, Elixir at 50%, health carried between fights as the server does): a normal fight cost a new character about 40% of max HP; 3 starter Elixirs lasted 1.6 minutes; Elixirs cost about 2,000 gold an hour against about 700 earned at every level tested. (A first pass that reset health each fight looked fine and was discarded.)
- Options simulated: normal attack ×1/0.7/0.5/0.4/0.3 against rest-after-win of 0–15% of max HP. Chosen: attack ×0.4 and 10% rest, which keeps armour meaningful (it halves level-1 healing) and leaves elites as the main healing cost.
- Server (ad-backend): `combat.Config` gains `RestRecoveryPercent` (10) and `RecoveryPercentPerMinute` (4), version `combat-system-design-2026-12-15-sustain`; the Farm engine rests after each win when carrying health; `character.SavedHealth` applies out-of-Combat recovery for the health endpoint (not while a Farm runs), the Use action, boss challenges and Farm start, which now always saves the start value pinned at the start time. Starter Elixirs 3 → 30.
- Content (ad-system): Hearthmeadow's 12 normals at 40% physical and magic attack in `monsters.json`, balance `monster_catalog_v2_sustain_2026_12_15`; catalogue regenerated (combat balance anchors).
- Client (ad-frontend): the healing card explains rest and recovery; the boss defeat message says Health refills on its own.
- Results with the new rules: see [SUSTAIN](docs/gameplay/SUSTAIN.md) (level 1 no armour +254 net gold an hour and 45 minutes on 30 Elixirs; level 1 with the shop set 174 Elixirs and about 5,700 gold per 8-hour run; level 30 with the set +888 an hour).
- Docs: decision 77, new `docs/gameplay/SUSTAIN.md`, BACKEND_API health and healing notes, COMBAT_SYSTEM_DESIGN exclusion note, BOSS_ENCOUNTERS, README current state.

### 2026-12-15 — Zone boss challenges, selling, 230 weapon-base top (decisions 75–76)

- User: raise the weapon base's tier-20 top to 230 and size the region-1 bosses near their suggested levels (Bramblehorn 20/25, 18/25, 15/20; Mossback 5/10, 4/8, 6/12; region-1 gear / shop gear), "don't make it too hard", then implement without asking.
- Content (ad-system): `WEAPON_BASE = (8, 230)` (sword base 6–8, 13–17, 18–24, 22–30 at tiers 1–4; 172–230 at tier 20). Mossback HP ×1.6 (22,522); Bramblehorn HP ×0.85 (11,861) and magic resistance 210. New `boss_challenges.json` (heal cap 30, 300 s, Sigil cap 5, pity after 10, 10,000 estimate seeds; Hearthmeadow Sigil, trophies, Ironroot unlock; sell prices). Hearthmeadow elites drop the Sigil at 5%; bosses always drop a trophy and roll equipment at 3% (accessories 2%). Generator and validator updated; WEAPON_STATS table regenerated.
- Boss tuning simulation (40 seeds per cell, 30 Elixirs at 50%, 300 s; first level with a 50%+ win, region-1 gear / shop gear): Mossback ×1.6 sword 2/9, bow 2/8, staff 5/12; Bramblehorn ×0.85 with magic resistance 210 sword 14/26, bow 12/24, staff 10/20. Also modelled: Mossback ×1.5 and ×1.7; Bramblehorn ×0.85 with resistance 190, ×0.88 and ×0.90.
- Server (ad-backend): `GET /v1/api/battle/bosses`, `POST /v1/api/battle/bosses/challenge`, `POST /v1/api/shop/sell` and `sellPrices` on the shop catalogue; `combat.BossChallenge` with a parallel 10,000-seed `EstimateWins` and Wilson range, shared setup for estimate and fight, a hash-keyed estimate cache, bad-luck protection, Sigil cap applied when a Farm settles, Ironroot Quarry locked until a Bramblehorn win (`battle_zone_locked`). Boss fights are battles with a `boss:` request prefix that never occupy the fight slot. Tests: calibration (estimate 21.0/52.5/72.8% vs 20,000 real fights 21.6/52.4/72.8%), starting from saved health, Sigil cap, pity weights, the full HTTP flow and the zone unlock.
- Client (ad-frontend): `BossPanel` on the Combat page (Sigils, stats, win chance with range, rewards, bad-luck count, unlock note, Stop Combat while a run is going) and its result window; Sell 1 / Sell all in the Inventory item window; `formatWinChance` test. The browser check found and fixed two bugs: the game inventory wasn't refreshed after a challenge, and the page-wide footer style leaked into the boss cards on phones.
- Docs: decision 75 updated, decision 76 added, `docs/gameplay/BOSS_ENCOUNTERS.md` (was the proposal) rewritten as built, BACKEND_API and FRONTEND_ARCHITECTURE updated.
- Not done: an animated replay; challenges for other zones; challenges are refused (not auto-settled) while a Combat run is going.

### 2026-12-15 — Steeper low-tier gear stats (decision 75)

- User chose steeper low-tier stats so region-1 gear, not only level, decides boss fights. `weapon_max` in the generator now uses `TIER_GROWTH_SHAPE = 0.5`: maxima go from the tier-1 to the tier-20 value along ((tier − 1) / 19)^0.5 in log space. Tiers 1 and 20 are unchanged; sword base attack at tiers 2–4 is 13–17, 17–23, 22–29 (was 7–9, 8–11, 10–13). Applies to every weapon line, armour/amulet/accessory bonus lines and the amulet, ring and earring bases; armour Flat Defense keeps its zone-matched curve.
- Regenerated `weapon_stats.json`, `armour_stats.json`, `equipment.json` (template ranges) and the catalogue; rewrote the range tables in WEAPON_STATS.md and ARMOUR_STATS.md from the data (the armour base table there was already stale since gloves were added).
- Simulation (30 heals, 300 s, 40 seeds; 50%+ win level; region-1 tier 2–4 gear vs shop tier 1): Bramblehorn ×1.0 sword 30/40, bow 25/40, staff 15/25; ×0.8 sword 10/22, bow 8/20, staff 1/10; Mossback ×1.6 sword/bow 1/8–10, staff 3/12. Shape 0.6 was also modelled (Bramblehorn ×1.0 sword 35, ×0.8 sword 12).
- Checks: content validator; `go vet`; full backend suite against local PostgreSQL.

### 2026-12-15 — Region-1 gear tiers 1–4 and equip level requirements (decision 74)

- User decision: an item's tier and required level are separate. Each drop template has a fixed required level and rolls its tier from a range, the higher tier rarer. Hearthmeadow normals roll tier 1/2 (80/20%) at levels 1–8, elites tier 2/3 at 8–18 (weapons 12), bosses tier 3/4 at 15–25. Weapons check the attribute their type trains; every other item the character's highest of Strength, Agility, Dexterity and Intelligence.
- ad-system: `tier_weights` and per-item `equip_level` in the generator for the 19 Hearthmeadow templates; equipment codes now name the lowest tier (`EQ-T02-HM-…` for elites, `EQ-T03-HM-…` for bosses); the validator checks tier ranges (ascending, first = template tier, falling weights) and that the disclosed base range spans the lowest tier's minimum to the highest tier's maximum; the equipment catalogue table has a Tiers column.
- ad-framework: `equipment_level_too_low` error code (needs a release tag before ad-backend builds without the workspace).
- ad-backend: templates load `tier_weights`; a roll picks its tier first (no extra random draw for single-tier templates, so existing seeds reproduce); Equip refuses an item above the character's level with 409 `equipment_level_too_low`; gear views carry `requiredLevel`/`requiredAttribute`; the equipment list returns `combatLevels`. Tests: tier odds over 20,000 rolls (rare tier within 1.5 points of 20%), and a database test of the sword/staff/shield rules.
- ad-frontend: tiles show "Lv N" (red when too high), the item window shows the requirement and your level, Equip reads "Needs Strength 12" until met.
- Boss simulation with the new gear (30 heals, 5 minutes, 40 seeds, level where a win is 50%+): Bramblehorn at normal HP still needs about level 40 with a sword (35 bow, 22 staff) even in tier 2–4 region-1 gear; at 0.8× HP, 18 sword, 15 bow, 8 staff. Mossback at 1.6× HP: 5 sword/bow, 8 staff. Tiers 2–4 help by only 0–5 levels because low-tier base stats grow slowly.
- Checks: content validator; `go vet`; full backend suite against local PostgreSQL; client tests 27/27, typecheck and build.

### 2026-12-15 — Dropped equipment in Combat reports; elite drop-rate simulation

- **Drop test:** `TestFarmEquipmentDropsAreDurableAndReported` first ran against a local PostgreSQL test database and failed only because it still used the removed `gear_hearthmeadow_mossrat_01` template; it now uses `gear_hearthmeadow_thornback_boar_01` and also checks that history returns the same dropped items as the stop totals.
- **ad-backend:** `GET /battle/farm/history` and `/battle/farm/{runId}` return `settlement.equipment`, summed from each settlement batch's saved rewards (no double counting; no live content lookup).
- **ad-frontend:** the end-of-run pop-up has an "Equipment found" panel (name, slot, tier, roll quality, stat lines); History rows and Activity Log cards show dropped items as chips before ordinary loot, tinted by each item's best line; the Activity Log text counts dropped equipment. Pure helper `gearDrops` in `combatReport.ts`, with a test.
- **Browser check:** throwaway server/database with a test-only content copy that raised Training Grounds drop chances; two runs showed drops in the pop-up, History (also after reload and when reopening an older run) and the Activity Log, on desktop and phone width. A CSS order bug that showed every drop card white was fixed. Database dropped afterwards.
- **Elite simulation** (real Farm engine and content, Hearthmeadow zone mix, 20 seeded 8-hour runs per row, ample Meadowleaf Elixirs at 50%, rolled Copper Sword, attributes Strength/Agility/Vitality at the given level):

  | Character | Elite weight | Fights | Elites met | Elite items | Normal-monster items |
  |---|---|---:|---:|---:|---:|
  | Level 1, sword only | 100 (current) | 1,869 | 6.0 | 0.45 | 6.0 |
  | Level 1, sword + tier-1 set | 100 (current) | 1,910 | 6.3 | 0.55 | 6.0 |
  | Level 15, sword + tier-1 set | 100 (current) | 2,397 | 8.1 | 0.70 | 7.6 |
  | Level 50, sword + tier-1 set | 100 (current) | 3,609 | 11.8 | 1.05 | 12.6 |
  | Level 1, sword + tier-1 set | 300 | 1,835 | 20.8 | 1.2 | 6.3 |
  | Level 1, sword + tier-1 set | 500 | 1,794 | 28.9 | 2.9 | 5.6 |
  | Level 1, sword + tier-1 set | 1000 | 1,668 | 54.5 | 3.9 | 5.5 |
  | Level 1, sword + tier-1 set, one elite on repeat (API only) | — | 325 | 325 | 25.4 | 0 |

  With healing available, every elite fight was won, even at level 1; the earlier "loses to elites" note assumed no healing. At the current weight about 0.3% of fights are elites, so a run gives about half an elite item and a specific elite item takes about 17 runs, while normal-monster items arrive 10× as often, the reverse of the drop proposal's intent.
- **Decision 73 applied (user, 2026-12-15):** elite weight 100 → 300 (`farmEliteWeight` in `internal/logic/game/farm.go`), and the legacy fixed-monster Farm start now refuses elites and bosses with 404 `battle_monster_not_found`. New integration test `TestFixedMonsterFarmIsNormalOnlyAndZoneWeightsElites` checks both refusals and the frozen 12×9,900 / 4×300 encounter weights. Full backend suite and `go vet` pass against the local PostgreSQL test database.

### 2026-12-15 — Full 20-tier equipment/drop catalogue and safe content migration

- **Generated canonical content:** `tools/build_catalogue.py` now produces 528 templates: 280 craftable bases for all 14 equipment item types across 20 tiers, 20 hidden boss weapons, and 228 monster target-farming templates. Every template has a unique `equipment_code`, disclosed base range and roll floor; `amulet` remains unchanged. All 12 zones have canonical resource/gold/equipment profiles. The standard pool is 4 normal / 8 elite / 7 boss templates per zone; non-Hearthmeadow shared profiles are explicitly zone/rank pools.
- **Endgame/balance:** elite rolls use an 82% floor, bosses 88–90%, and tier-19/20 boss weapon uniques 94%, with no extra hidden stat lines or caps. Generated `combat_balance.json` and `tables/combat_balance.md` bind zone tier bands to supplied rank HP/outgoing-attack averages and reference weapon/armour bases; `validate_content.py` enforces the full-zone pools, chance ordering, code uniqueness, high-floor endgame weapons and balance progression constraints.
- **Runtime safety:** backend template loading validates floors; weapon/armour rolls narrow and persist the range for new eligible drops. New TDD regression coverage proves all-zone rates/floors, preserves baseline ranges, and reads a pre-floor frozen Farm snapshot as the old ordinary 75% floor. No `equipment_instances` migration/update/reroll exists; durable existing instances and frozen runs retain their stored values/rules. `docs/architecture/EQUIPMENT_CATALOGUE_MIGRATION.md` documents deployment and rollback.
- **Verification:** system generator/validator; backend, framework and frontend complete local suites/builds all passed (details in current handoff). PostgreSQL durable-drop integration remains unexecuted because `AETHERDUNGEON_TEST_POSTGRES_DSN` is still unset; this change did not run a production migration or mutate player data.

### 2026-12-15 — Eleven-position equipment and 19-drop Hearthmeadow catalogue

- **Implemented:** added `gloves`, `ring_1`, `ring_2`, and `earring` positions across backend slot validation, frozen Farm rules, API equipment projections, and the server Inventory UI. `ring` remains one template type compatible with either ring position; a named ring template is rejected if another instance of it is already equipped in the other ring position. `amulet` remains the identifier and UI label.
- **Rolls/content:** gloves use the armour path. Rings and earrings use a distinct channel-neutral accessory pool (Attack %, Accuracy, Crit Chance/Damage, Attack Speed; Luck/Agility/Dexterity; lower-weight utility defense) while amulets retain their existing mixed semantics. Regenerated canonical templates now include gloves/ring/earring; Hearthmeadow has exactly 19 monster templates: 4 normal at 1%, 8 elite at 4%, and 7 boss entries at 10% defensive / 5% accessory rates. Farm snapshots serialize the expanded immutable rules.
- **Verification:** `python3 tools/build_catalogue.py` and `python3 tools/validate_content.py` pass; `ad-backend` focused TDD regressions plus `go test ./...`, `go vet ./...`, and `go build ./...` pass; `ad-framework` `go test ./... && go vet ./... && go build ./...` passes; `ad-frontend` `npm test` (25/25), `npm run typecheck`, and `npm run build` pass. No service was listening on ports 8787 or 5173, so browser verification was not runnable. `git diff --check` passes in all changed repositories. No commit was made.

### 2026-12-15 — Hearthmeadow canonical starter combat zone and monster-exclusive drops

- **ad-system:** zone 1 in the 216-monster catalog is `hearthmeadow`, retaining K=250 and all existing balance values while carrying 12 normals, 4 elites and 2 bosses. The roster includes the established anchors Mossrat, Thornback Boar, Hollow Wisp, Bramble Warden, Mossback the Pantry Thief and Bramblehorn. `equipment.json` has 36 uncraftable, tier-1 named Hearthmeadow target-farming templates: two uniquely sourced templates for Thornback Boar, Copper Beetle, Willow Rootlurker, Hollow Wisp, Young Drakelet and Bramble Warden; three for each elite; and six for each boss. The other six normals retain unique resource/gold profiles but have no equipment drops. Every template records `source.type: monster_drop` and its exact `source.monster_id`. `build_catalogue.py` generates the templates and readable table; `validate_content.py` verifies profile/template provenance, exact targeted counts, retained resource/gold rewards, and starter-recipe reachability. Docs now separate 12 combat zones from 10 resource regions, with Hearthmeadow as their shared starter identity.
- **ad-backend:** loot tables load/validate `equipment_drops`; startup rejects an unknown equipment template. Farm reward rolls now carry template IDs deterministically per fight. The frozen Farm snapshot includes gear rules; newly completed successful rolls are materialized in the pending aggregate with deterministic stats, exposed as `equipment` in `settled`, `totals`, and feed events, and created as durable `equipment_instances` in the same final settlement transaction as XP/wallet/stacks/batch. Replayed stop responses do not reissue drops. `character.NewGearWithSeed` is the safe exported deterministic factory.
- **Tests/checks:** `python3 tools/build_catalogue.py` regenerated 276 equipment templates; canonical content validation PASS. Added a focused backend regression test for the exact 6-normal/4-elite/2-boss target-farming distribution, including retained gold/resource tables. `ad-backend`: `go test ./...`, `go vet ./...`, `go build ./...`, and diff checks PASS. PostgreSQL integration coverage for durable Farm drops, feed/totals, and idempotent stop replay compiles but is skipped here because `AETHERDUNGEON_TEST_POSTGRES_DSN` is unset.
- **Next:** run `TestFarmEquipmentDropsAreDurableAndReported` against the disposable PostgreSQL test DSN before committing; then wire the Inventory/Combat UI to render Farm equipment rewards.

### 2026-12-15 — Armour and amulets roll stat lines (decision 69)

- **ad-system:** decision 69 and [ARMOUR_STATS.md](docs/gameplay/ARMOUR_STATS.md). `tools/build_catalogue.py` generates `data/content/armour_stats.json` (lines per tier, defense weights and per-slot shifts, amulet offense at half value, 75% floor and weapon bands, base Flat Defense sized from zone monster defense so a full set cuts damage about 8% at tier 1 and 16% at tier 20, amulet Max HP 30→600) and marks armour and amulets in `equipment.json` with `stat_rules: armour_stats`; `validate_content.py` checks it. New catalogue page `tables/armour_stats.md`.
- **ad-backend:** `internal/content/armour.go` loads the rules; `GearRules` bundles weapon and armour rules. `internal/gear/armour.go` rolls, validates and decodes armour and amulet rolls and turns them into combat bonuses. The combat engine gained flat and percent Max HP, flat Defense, Magic Resistance, Evasion, Crit Resistance and the new Healing Received (Combat auto-heals only). All seven slots equip and unequip (wrong-slot items rejected) and every equipped item feeds the profile and Combat. The shop sells tier-1 helm, chest, legs, boots, shield and the Quartz Amulet. API: equipment and shop items carry `gear` (was `weapon`), shop summaries use `bonusLines`/`bonusKind`.
- **ad-frontend:** the Inventory shows seven slot chips, armour and amulet lines with a Defense group, **Equip &lt;slot&gt;** and **Unequip**, and reloads Health after a gear change; the shop shows armour and amulets with their own icons and line counts.
- **Checks:** content validator PASS; `go vet`; full backend suite on a local PostgreSQL (new roll, odds, tamper, shop, slot and full-set profile tests); frontend `npm test` 24/24, typecheck, build. Browser on a throwaway server and DB (deleted): bought the Quartz Amulet (receipt showed Defense and Offense groups), bought and equipped all five armour pieces, Health rose from 1020 to 1212, unequipping the shield dropped it to 1154 and re-equipping restored it, a Combat run started with Max HP 1212, and changing gear during the run was refused. The user's servers on 8787 and 5173 were not touched.
- **Not done:** armour crafting and drops; equip level requirements; late-game armour defense falls behind the last zones' monster scaling and needs a balance pass. Existing characters own no armour until they buy it.

### 2026-12-15 — Weapons roll several stat lines (decision 68)

- **ad-system:** decision 68. `tools/build_catalogue.py` generates `data/content/weapon_stats.json` (lines per tier, offense weights, type shifts, 75% floor, grey/white/blue/gold bands, ranges for all 20 tiers) and marks every weapon in `equipment.json` with `stat_rules: weapon_stats`; the validator checks it. `docs/gameplay/WEAPON_STATS.md` describes the final design; catalogue page `tables/weapon_stats.md`. BACKEND_API and FRONTEND_ARCHITECTURE updated.
  - Changes from the proposal, per the user: offense pool now includes Flat Attack, flat weapon-channel attack, Penetration and Accuracy (most common), with crit stats rare and Lifesteal/Boss Damage rarest. "Flat" = number, "Attack" = percent. Boss weapons roll like any other: no extra line, no guaranteed Boss Damage. Crafting level does not change the odds.
- **ad-backend:** `internal/content/weapons.go` loads the rules; new `internal/gear` package rolls, validates, decodes (including legacy +5 weapons) and converts lines into combat bonuses. The combat engine's gear bonuses gained attribute points, Accuracy, Crit Chance/Damage, Armour/Magic Penetration and Attack Speed %, and the stat breakdown shows them as gear. New characters' Copper Sword and shop bows/staves are rolled; `GET /character/equipment` and the shop return a `weapon` view; the shop buy response includes the rolled `equipment`. `ShopItem.statKey/statValue` were removed.
- **ad-frontend:** `WeaponStatLines` and `weaponLines.ts` show coloured lines with ranges in the Inventory and shop receipt; tiles tinted by the best line.
- **Checks:** content validator PASS; `go vet`; full backend suite on a local PostgreSQL (new gear, shop and rolled-weapon profile tests); frontend `npm test` 23/23, typecheck, build. Browser on a throwaway server and DB (deleted): a new sword showed four coloured lines, buying a Willow Bow rolled and showed its lines, equipping it moved exactly those lines into the combat profile, and the item dialog fits at 375 px.
- **Not done:** existing characters keep their legacy one-line +5 weapons (rerolling them changes saved data and needs approval). No weapon crafting, drops, enhancement or rerolling yet; only tier-1 weapons exist in play. Equip-level requirements are not enforced. `WeaponLoadout` in CombatConsole is unused dead code.

### 2026-12-15 — Level-99 cap, 20 tiers, shared XP curve, ores and logs in several regions

- **Decision 67** (user decision after reviewing the proposal): every skill and combat attribute is 1–99 on one curve; XP stops at 18,328,883 (level 99) and reaching it marks the skill Mastered (mastery buff is a placeholder). 20 tiers in 10 regions (Whispering Vale, Frostfire March and Twilight Highlands removed); unlocks at 1, 3, 6, 9, 12, 16, 20, 24, 28, 32, 37, 42, 47, 52, 58, 64, 71, 78, 86, 95. Fastest route to 99 is about 700 hours.
- **ad-system:** `tools/build_catalogue.py` now generates the 20-tier content, the XP curve (time per level ∝ level^1.5 at 2,880 XP/hour × 1.15 per tier), idle action times/XP for every idle skill, and `regions` for ores and logs (home region plus one neighbour; every region has 3–4 of each). Crafted-gear binding starts at tier 15 (same materials as the old tier 21). Constellations 28 → 22, legacy bosses 26 → 20. `tools/validate_content.py` checks the 99 cap, rising XP per level, 20 milestones and the region spread. The catalogue index lists ores/logs per region and the full XP table. AGENTS.md, README, PRD, PROGRESSION, STARWEAVING, COMBAT_STATS, QUESTS and BACKEND_API/FRONTEND_ARCHITECTURE updated.
- **ad-backend:** new `domain.XPCurve` (from `xp_curve.json`) replaces the legacy `100 × 1.42^(level−1)` skill curve; settlement credits only XP below the cap (`XPGranted` is the credited amount). Combat attribute XP is clamped at the same cap in battles, Farm accumulation and finalization. `GET /v1/game/skilling` adds `maxLevel`, `maxXp`, `mastered` and spot `regions`. Start-up `svc.ReconcileLevels` recalculates stored skill and attribute levels from XP and clamps XP; it only changes rows that differ. Tests: curve/cap/mastery domain tests, content tests (20 spots, regions, new thresholds), `TestReconcileLevelsRecalculatesFromXP`; existing tests updated for 52 XP at level 2 (Strength now levels after 9 wins instead of 17).
- **ad-frontend:** XP bars show "Level N / 99" and a gold Mastered badge at the cap ("mastery buff coming soon"); ore and log rows show region tags, home region highlighted. Remaining "1–150" labels changed to 99.
- **Verification:** content validator passes; backend full suite on disposable PostgreSQL and `go vet` pass; frontend `npm test` 20/20, typecheck, build pass. Browser check against a throwaway backend/DB: a character with old levels was recalculated at start-up (Fishing 1 → 58 at 2.4M XP, Mining 150 → 99 Mastered with XP clamped to 18,328,883, Woodcutting 20 → 4, Strength 11 → 15); Skills page shows levels / 99, the Mastered badge and region tags on desktop and at 375 px with no overflow.
- **Note:** the user's own server on port 8787 still runs the previous build. When it restarts with this code, start-up reconciliation recalculates the levels of every saved character in the connected database (Supabase), as decided.
- **Open:** mastery buff effect; whether Cooking/Alchemy should level faster than gathering; the demo starter stacks (`Copper Ore`, `Willow Log`, `Quartz`) are still separate from `ore_01`/`wood_01`/`gem_01`.
- **Committed** 2026-12-15 (not pushed).

### 2026-12-15 — Mining and Woodcutting

- **ad-backend:** the skilling catalog is now general gathering (`GatheringSkills` = fishing, mining, woodcutting; `GatheringSpots(skill)`), loading all 26 ores and 26 logs; `resolveTarget` handles any gathering skill; `GET /v1/game/skilling` adds `mining`/`woodcutting` progress and spots; targetless mining/woodcutting is refused. New `GET /v1/game/items` (canonical name and family per resource). Tests: catalog test, `TestMiningAndWoodcuttingGatherCanonicalResources` (locked spot, wrong-skill targets, 3 Copper Ore + 24 XP, 2 Willow Logs + 16 XP, demo stacks untouched, runs replaced/stopped, item names). The legacy idle and Combat flow tests now start targeted `ore_01`/`wood_01` runs.
- **ad-frontend:** the Skills page is "Gathering & Cooking" with Fishing, Mining, Woodcutting and Cooking cards; the Inventory shows canonical names (it showed raw ids such as "ore 01" before) and short notes for fish, ore and logs.
- **Verification:** backend full suite and `go vet` pass; frontend `npm test` 20/20, typecheck, build pass. Browser play-through against a throwaway local backend/DB: mined 3 Copper Ore, chopped 2 Willow Logs, Inventory names correct.
- **Open:** the starter kit's demo stacks `Copper Ore`, `Willow Log`, `Quartz` (stored under those names) now sit next to canonical `ore_01`, `wood_01`, `gem_01` with the same display names, so the Inventory shows two "Copper Ore" stacks. Merging them changes saved characters and needs the user's approval. The Inventory's Consumable Recipes panel still shows raw ids ("Food 01").
- **Committed** 2026-12-15 with the fishing/cooking loop (not pushed).

### 2026-12-15 — Fishing → Cooking → Combat healing loop

- **User decision:** build gameplay first, starting with the fish → cook → equip → fight loop (decision 65).
- **ad-backend:** `domain.StartTarget` and `ActionRules` (frozen per-cycle duration, XP, inputs, outputs); targeted settlement consumes inputs and ends an action that cannot pay for another batch (`exhausted`, `costs`). `content.LoadSkillingCatalog` loads the 26 canonical fish and 26 cooking recipes (cook time from the food's `base_action_seconds`, heal amount). `POST /v1/game/actions/start` accepts `targetId` and checks the skill level and one batch of ingredients; rules persist in the run's `rules_snapshot` and reload on every settlement; an exhausted run closes `finished`. New `GET /v1/game/skilling`. Targetless fishing/cooking is refused. Tests: `internal/domain/skilling_test.go` (first domain tests), the catalog test, and `internal/handler/skilling_integration_test.go` (fish → cook → stops when out → equip food → Combat reserves it → fishing ends Combat). One legacy idle test now starts a targeted fishing run.
- **ad-frontend:** new `features/skills/SkillingPanel.tsx` (+ css) replaces the demo Skills view in API mode; tested `skillingProgress.ts`; `domain/skillingApi.ts`. The Combat healing picker has a "Catch & cook more food" link and "Restock healing" opens Skills.
- **Verification:** backend full suite and `go vet` pass; frontend `npm test` 20/20, typecheck, build pass. Browser play-through against a throwaway local backend/DB: fished 5 Pond Minnows (40 XP), cooked them into 5 Pond Minnow Broth (60 XP, cooking stopped by itself when out of fish), equipped the Broth on the Combat page, started Combat (all 5 packed), and Skills then offered "Start · ends Combat". Mobile layout measured as one column with no overflow.
- **Rough sustain numbers (not balanced):** 8 h of fishing ≈ 2,880 Pond Minnows; 8 h of cooking ≈ 1,920 Broths (300 HP each). An 8-hour Mossrat Combat for a starter used ~685 Elixirs (≈308k HP), so about 1,000 Broths. Skill levels use the legacy idle curve (Fishing 6 for Brook Perch needs 577 XP ≈ 12 minutes at Pond Minnow).
- **Committed** 2026-12-15 (not pushed).

### 2026-12-15 — Combat healing picker and cursor-paged Combat History

- **ad-framework:** `CharacterActionRunModel.ListClosedBefore(characterID, actionType, beforeID, limit)` — owner-scoped keyset query after a terminal run in `stopped_at DESC NULLS LAST, id DESC` order; nil for a missing/foreign/active/other-type cursor. Covered in `action_run_integration_test.go`. Released as ad-framework v0.5.7 (pushed); ad-backend's `go.mod` requires v0.5.7 and builds and tests without the workspace.
- **ad-backend:** `GET /battle/farm/history` accepts `beforeRunId` and returns `nextBeforeRunId` (fetches limit+1); bad cursor → `invalid_param`, foreign/missing → `battle_farm_not_found`; legacy `offset` kept. Healing options now carry the canonical `name`. **Bug fix:** CORS `Access-Control-Allow-Methods` lacked `PUT`, so browsers could never save the healing loadout. New `farm_history_cursor_integration_test.go`; CORS and catalog tests extended.
- **ad-frontend:** new `HealingLoadoutPicker` (+ css) replaces the hard-coded "Restore Potion" card on the Combat page; Combat History pages 10 at a time with Newer/Older; settlement pop-up names the equipped healing item instead of "Elixirs". `orderHealingOptions` helper is test-first.
- **Tests/verification:** framework maindb tests pass; new backend tests pass; `go vet`/`go build` pass. The full backend suite has the same 6 pre-existing handler failures (starter kit/+5 sword expectations), no new ones. Frontend `npm test` 17/17, typecheck, build pass. Browser check against a throwaway local backend/DB: 27 healing items listed, equipping Silver Carp Pie saved on the server, live-run lock note shown, history page 1 = 10 runs, page 2 = 2 runs, Newer returns; mobile layout checked.
- **Committed 2026-12-15.** Six stale handler tests were updated to the current starter kit (one +5 Copper Sword, 3 Meadowleaf Elixirs at 50%); the 8-hour Farm test now grants ample Elixirs so it still tests the time limit. The full backend suite passes with and without `go.work`. The user's "In inventory" request was left unfinished in their message and is still to be clarified.

### 2026-12-15 — Combat History, Activity Log and settlement pop-up redesign

- **ad-frontend:** new `features/combat/CombatReports.tsx` (+ `combatReports.css`) with `CombatHistoryList`, `ActivityFeed` and `SettlementModal`, used by `CombatConsole` and the dashboard rail. Runs are colour-coded by outcome (gold completed, purple stopped early, red defeated) with an icon, outcome chip, zone name, kills/gold/XP, readable loot chips, relative time and duration. The pop-up has an outcome hero, KPI tiles, loot, per-monster kill bars, healing used/left, start→end times, Escape/backdrop close and a mobile layout. The Activity Log's fake `index × 4m ago` times and non-functional All/Loot/XP filter badges were replaced with real relative times. History reports now include healing consumed from the server's `food.consumed`. Fixed an app-wide gold-button hover that turned text gold-on-gold. Removed the superseded `farm-summary-*`/`dash-history-button` styles.
- **Tests/verification:** test-first `combatReport.ts` helpers (item names, outcome tones, durations, relative times); `npm test` 16/16, `npm run typecheck`, `npm run build`, `git diff --check` pass. Browser check against a throwaway local backend/DB at 1440×900 and 390×800: history rows for completed/stopped/defeated runs, reopening reports from History and the Activity Log, live end-of-run pop-up with Elixirs left, Escape close.
- **Not committed** (same uncommitted stack as 2026-12-14).

### 2026-12-14 — Verified Combat continues with the browser closed

- **Finding:** Combat (Farm) settlement is purely server-timestamp based; no client heartbeat is required. On the next status/stop request after any offline gap, the server replays every fight that finished by `min(now, start + 8h)` from the frozen snapshot and seed, then commits XP/gold/loot once when the run has ended. Nothing is written to attribute/wallet rows until the player returns, but the result is identical whenever they return. Healing running out does not end the run; the next lethal fight does (`defeated`). A timed attack tonic is frozen at Start, so its expiry mid-run does not weaken that run.
- **Balance observation (not changed):** a fresh character with the 3 starter Meadowleaf Elixirs against the training Mossrat was defeated within about 4 minutes (~37–39 fights). With ample stock it reached the 8-hour limit at ~4,700 fights using ~685 Elixirs. Under the current proposed numbers an 8-hour idle run needs hundreds of potions.
- **User decision (2026-12-14):** keep the current behaviour. A run continues after healing runs out and ends on the next defeat, as decision 58 already states; no safe stop at zero potions.
- **Test:** added `ad-backend/internal/handler/farm_offline_integration_test.go` (`TestCombatKeepsEarningWhileNoClientIsConnected`): no requests for 3h then 10h, credited fights/XP, death after potions run out, 8-hour cap, no credit after end, and frozen tonic after expiry. Passes on disposable PostgreSQL. Not committed.

### 2026-12-14 — Inventory consumable Use action

- **ad-backend:** new `POST /v1/api/character/consumables/use` (`internal/logic/character/consumables.go`) and `GET /v1/api/character/health`. Direct-health items (`restore_health`, e.g. Meadowleaf Elixir) debit one stack item through the ledger (`consumable_use`) and raise persistent `character_combat_health` by the canonical amount, capped at derived max HP, in one combat-slot-locked transaction with owner-scoped idempotent replay. Full health → `consumable_health_full`, none owned → `consumable_not_owned` (both 409); live manual battle/Farm → existing `battle_in_progress`/`battle_farm_in_progress`. `potion_01` delegates to the existing timed-potion path. No framework change was needed.
- **ad-frontend:** `ServerInventory` now shows a Health bar and a **Use** button for consumables next to the existing **Equip weapon** for weapons, previews the capped heal, disables at full health / none left, keeps the dialog open with the result when the last item is used, and refreshes the sidebar Health meter, game state and healing projections. Added inventory grid/health CSS (the grid classes had no styles). The dashboard seeds sidebar HP from `/character/health` outside Combat.
- **Tests/verification:** test-first `consumableUse` helper test (failed while missing, then passes; `npm test` 13/13), `npm run typecheck`, `npm run build`. Backend unit tests for heal capping/projection and a disposable-PostgreSQL handler test (`TestInventoryUseRestoresPersistentHealthThroughLedger`: not-owned, non-consumable, full health, heal, replay, cap, ledger count, timed potion, Farm rejection) pass; `go vet ./...` and `go build ./...` pass. Browser check against a throwaway local DB/server: 200 → 650 → 1020 (capped +370) with the button then disabled, the timed tonic activated (confirmed via `/potions/active`), and the last Elixir 100 → 550 with "None left".
- **Pre-existing failures, not caused by this change:** the full backend handler suite has 5 failing tests at the last commit (`51e0aca`) — stale expectations about starter stock/equipment — and a 6th (`TestCombatProfileAndPreview`) from the uncommitted +5 starter-weapon edit already in the working tree. These need their expectations reconciled.
- **Not committed:** ad-backend and ad-frontend already held uncommitted work from earlier (shop weapons, single +5 starter sword, `ServerInventory` itself, Dashboard wiring) that this change builds on; committing needs the user's go-ahead because it would include that work.


### 2026-12-14 — Persistent Combat health and activity-locked equipment

- **Persistent HP:** Combat start loads the character's durable current HP rather than resetting to maximum HP. A first-time/legacy character initializes once at derived maximum HP; every settled/defeated/stopped Combat stores the carried final value, including `0` on defeat. The next Combat begins from that saved value.
- **Freeze enforcement:** weapon equip and unequip now reject when *any* character activity is active. The Combat weapon cards are also disabled during a live run and explicitly state `Locked until Combat ends`; the backend remains the authority against direct API calls.
- **XP validation:** the equipped weapon maps XP to Strength (sword), Dexterity (bow), or Intelligence (staff). A focused backend test verifies the winning XP award and its primary attribute for all three weapon kinds.
- **Zero-health guard:** starting Combat at zero persistent HP now returns a named conflict instead of creating a doomed run. The client also aligns visual encounter time to server time from Farm responses, avoiding a browser clock making UI HP appear ahead of server settlement.
- **First server shop:** Marketplace now exposes Hearthmeadow Supply with the first purchasable SKU, Meadowleaf Elixir (`potion_02`): 25 gold each and 450 health restoration. Purchase confirmation accepts integer quantity, previews total and post-purchase balance, and atomically records the wallet debit plus inventory credit through immutable ledgers with a character-scoped idempotency key.

### 2026-12-14 — Authoritative equipped-loadout Attribute profile

- **ad-frontend:** API-mode Attributes now calls `POST /v1/api/character/profile` and renders the server response rather than the reference sheet: persisted attribute level/current-level XP progress, equipped Melee/Ranged/Magic channel, matching Strength/Dexterity/Intelligence weapon-training attribute, and every server-derived stat/source grouped by offense, defense and utility. Local mode preserves the existing demo sheet unchanged.
- **Refresh contract:** returning to Attributes reloads the profile, and a successful Combat weapon equip reloads it before the equip interaction completes. The active channel and hero totals therefore reflect the new authoritative server loadout.
- **Tests/verification:** a focused frontend test was written first and failed because the display projection did not exist; it now validates current-level XP (using server `levelXp`/`nextLevelXp`), magic/ranged active channels, weapon training, and stat-source formatting. `npm test` (8 tests), `npm run typecheck`, `npm run build`, and `git diff --check` pass in `ad-frontend`.

### 2026-12-14 — First selectable Combat weapon set

- **Server-owned set:** new characters now receive three bound common weapons—Copper Sword, Willow Bow and Willow Staff—while retaining the sword as their initial equipped weapon. The loadout resolver maps each owned instance to its authoritative melee/ranged/magic channel and matching flat rolled-stat bonus; malformed or unknown gear remains rejected.
- **Legacy ownership and selection:** reading authenticated equipment idempotently persists any missing starter weapons for existing characters under the combat-slot lock, without overwriting an existing equipped weapon. The existing equip endpoint can select one for a later run; an already started Combat keeps its frozen snapshot.
- **Combat UI:** the automatic Combat screen now loads actual equipment and presents the three starter weapons as themed selectable cards. Selection calls the server equipment endpoint—there is no client-side loadout or stat authority.
- **Verification:** wrote a failing unit test for bow/staff resolution before mapping it; it now passes with the equipment resolver tests. Frontend `npm test` (6 tests), typecheck and production build pass. Backend character/game package tests, `go vet ./...`, `go build ./...` and diff checks pass. The disposable-PostgreSQL HTTP equipment test is present but skipped here because `AETHERDUNGEON_TEST_POSTGRES_DSN` is not configured.

### 2026-12-14 — Combat recovery loop and canonical live HP display

- **Recovery:** the React Combat settlement modal now explains the terminal outcome, reports kills/gold/XP/loot/healing/remaining Restore Potions, and offers a themed `Craft Restore Potions` route into Inventory when the settled inventory has none. The same modal remains reusable from durable Combat History and the in-session Activity Log.
- **Canonical visual HP:** the frontend now projects every player HP label from one frozen server encounter timeline helper. The active Combat header and versus card consume that helper, and the left profile Health meter receives its updates from the same projection instead of a hard-coded `840 / 840` demo value.
- **Verification:** added a test-first `combatVitals` projection test for current-encounter and respawn-gap HP. `npm test` (6 tests), `npm run typecheck`, `npm run build`, and `git diff --check` pass in `ad-frontend`. Browser smoke testing reached the sign-in gate in a fresh profile, so authenticated visual verification requires the user's existing signed-in browser session.

### 2026-12-13 — Active first-region combat loot completion

- **Canonical content:** `loot_tables.json` now defines the active Hearthmeadow normal and elite profiles (the distinct per-monster `hearthmeadow_*_loot` profiles) with canonical resource IDs. Normals provide `fish_01`/`herb_01`; elites add `herb_02`, so the implemented food and potion recipes have combat acquisition sources. The development Mossrat table now also uses canonical IDs. The tables remain explicitly `proposed_unbalanced`; catalog boss rewards are intentionally deferred.
- **Runtime settlement:** backend startup now rejects any active normal or elite monster with a missing `loot_profile` table. Manual wins deterministically roll the selected table, ledger gold/items atomically, persist the immutable reward summary with the battle snapshot, and replay without duplicate rewards. Farm settlement keeps the same deterministic table rolls and now emits canonical inventory IDs.
- **Validation/docs:** `tools/validate_content.py` verifies canonical loot IDs, first-region normal/elite profile coverage, and reachability of each implemented consumable ingredient. Updated the encounter catalogue, decision record and backend contract. No client UI changed and no commit was made.
- **Verification:** content validation passed. Targeted backend content/service tests passed; PostgreSQL-backed manual battle replay/ledger and Farm settlement tests passed. `git diff --check` passed in both changed repositories.

### 2026-12-13 — Server-authoritative first-region consumable crafting

- **ad-frontend:** added typed `consumableRecipesApi` wrappers for the authenticated recipe list and craft endpoints and embedded `ConsumableCrafting` beneath the Inventory presentation sheet. It renders only server-provided recipe IDs, skill unlock state, canonical per-craft inputs/outputs and owned input quantities; the craft body contains only `recipeId`, selected `quantity` and a generated request ID.
- **Authoritative refresh/local honesty:** craft success renders the server result, then re-reads the recipe projection. The component neither calculates a reward nor mutates client inventory/satchel state. Local mode renders an explicit unavailable notice and supplies no fabricated recipes or persistence.
- **Tests/docs:** added a Node contract test first for the strict craft payload; it failed while the helper did not exist, then passed after implementation. `npm run typecheck` passed, and browser verification in `VITE_GAME_API_MODE=local` confirmed the Inventory panel's disabled/explained state. Updated `docs/architecture/FRONTEND_ARCHITECTURE.md`. No commit was made.

### 2026-12-13 — Server-authoritative first-region consumable crafting

- **Canonical recipes:** `ad-backend` now loads only the active first-region source-content recipes `recipe_food_01`, `recipe_potion_01`, and `recipe_potion_02` from `ad-system/data/content/recipes.json`, validating each against the output resource's `source.recipe_id` in `resources.json`. Their existing cooking/alchemy requirements, inputs, output quantities, and existing food/buff/healing semantics were reused without inventing effects.
- **Authenticated API and accounting:** added `GET /v1/api/character/recipes/consumables` (server-provided unlock and owned-ingredient projections) and `POST /v1/api/character/recipes/consumables/craft`. Craft clients can supply only `recipeId`, `quantity`, and `requestId`; the server locks action then combat slots, rejects live manual battle/Farm overlap, checks skill and stacks, debits canonical inputs and credits output through inventory-ledger entries atomically, and stores owner-scoped replay responses. Instant craft grants no skill XP. The narrow `craft_insufficient_ingredients` 409 distinguishes a failed supply check from malformed/unknown requests.
- **Tests/docs:** new disposable-PostgreSQL handler coverage verifies authentication/no-character, malformed/unknown/forbidden-body validation, all three outputs (food, timed attack potion, direct-health potion), insufficient-input rollback, projection-to-ledger reconciliation, replay without duplicate ledgers, and manual battle/Farm rejection. `docs/architecture/BACKEND_API.md` records the contract. No UI was added; no commit was made.

### 2026-12-13 — React live server-authoritative combat UI

- **ad-frontend:** replaced the mock Combat & Zones panel with `CombatConsole` and typed `domain/combatApi.ts` wrappers over the authenticated combat APIs. The live UI discovers metadata, zones and zone monsters; requests previews; starts server-selected manual fights; reads active/reconnected fight state and manual history; reads the server-owned loadout; and renders server errors without client-side reward or timing logic.
- **Farms and consumables:** the same screen starts, polls, stops and displays Farm feed/totals/history; reads and writes the direct-healing consumable + threshold; reads active timed-potion effects and manually activates the supported attack potion. Request IDs are generated only for idempotent mutations. Local mode retains a clearly labelled static training preview with live mutations disabled.
- **Docs/verification:** updated `docs/architecture/FRONTEND_ARCHITECTURE.md`. The frontend has no unit-test runner, so each implementation slice was TypeScript-checked; final `npm run typecheck`, `npm run build`, and changed-repository `git diff --check` pass. No commit was made.

### 2026-12-12 — Manual timed attack potion activation and frozen combat effects

- **ad-framework:** registered `character_active_potion_effects`, retaining immutable canonical effect fields per character/item. Re-use refreshes the effect expiry. Added a database check for nonempty item/effect/stacking fields, positive percent/duration and non-retrograde expiry.
- **ad-backend:** added canonical timed-potion loading, `POST /v1/api/character/potions/use` and authoritative `GET /v1/api/character/potions/active`. Only `potion_01` / `attack_bonus` is accepted. Manual use consumes exactly one inventory item through the ledger and uses owner-scoped idempotency. It is rejected during a live manual battle (`battle_in_progress`) or Farm (`battle_farm_in_progress`). Server time controls effect expiry; effects use `highest_only_per_effect` and only the approved attack mapping (`Bonuses.AttackPercent`) is resolved.
- **Frozen runs/external grants:** new manual battles and Farms resolve and snapshot active attack effects in their loadout/stats and rules snapshots. An internal `GrantActivePotionEffect` path persists/refreshes grants without rejecting active actions; existing manual battles/Farms remain unchanged and only a subsequent start uses the updated effect set. No semantics were assigned to defence, gather-yield or healing buff types.
- **Docs/tests:** documented the HTTP and snapshot contracts in `docs/architecture/BACKEND_API.md`. Focused PostgreSQL coverage verifies owner-scoped idempotent use, one ledger debit, active read model, active-action rejection, highest-effect resolution through new manual/Farm starts, and external grants leaving current manual/Farm runs unchanged. Framework coverage verifies persistence/refresh and the new database constraint. No commit was made.

### 2026-12-12 — Generic automatic healing consumables

- **Content:** `tools/build_catalogue.py` now generates `potion_02` (Meadowleaf Elixir) as the canonical direct-health potion (`restore_health: 450`); regenerated `data/content/resources.json`. `potion_01` remains an `attack_bonus` buff potion and is excluded from automatic healing.
- **ad-backend:** direct-health food and potions now load through `HealingConsumableCatalog`; new generic `GET`/`PUT /v1/api/character/healing-consumable-loadout` and `GET /v1/api/character/healing-consumable-options` expose generic names. Legacy food routes and snapshot fields remain compatible. Manual fights and Farms consume/reserve the equipped potion through the existing deterministic auto-heal, inventory-ledger, snapshot and Farm-return paths. Timed buff activation/persistence was not implemented.
- **Verification:** canonical content validation passed. Disposable-local-PostgreSQL integration coverage first failed before the generic Farm snapshot field existed, then passed for health-potion option/equip, `attack_bonus` rejection, manual-fight consumption plus ledger debit, and Farm reservation/return. `ad-backend` passes `go test -count=1 -p 1 ./...`, `go vet ./...`, and `go build ./...`; `ad-framework` passes `go test -count=1 -p 1 ./...` and `go vet ./...`. No commit was made.

### 2026-12-11 — Combat metadata and cursor-paginated manual history

- **ad-framework:** added owner-scoped `CharacterBattle.ListBefore`, using the battle UUID cursor's durable `(created_at, id)` order. The UUID tie-breaker now makes same-time history order stable; foreign and missing cursors never return records.
- **ad-backend:** added authenticated `GET /v1/api/battle/meta`, limited to UI-safe combat version, explicit live/deferred feature flags, manual/Farm timing, Farm respawn, history limits and request-ID cap. It does not expose config files, DSNs or other secrets. `GET /v1/api/battle/history` now accepts `limit` (1–100) and `beforeBattleId`, returns `limit` plus nullable `nextBeforeBattleId`, remains owner-scoped newest-first, and preserves its no-query legacy default. Malformed parameters return `invalid_param`; a missing or foreign cursor returns the indistinguishable `battle_not_found` 404.
- **Docs/tests:** documented both contracts in `docs/architecture/BACKEND_API.md`. New disposable-PostgreSQL integration coverage first failed while `/battle/meta` was absent, then passed for metadata, pages without duplicates, owner isolation, invalid parameters and legacy history. Framework integration coverage first failed before the page query existed, then passed. No commit was made.

### 2026-12-11 — Durable owner-scoped Combat Farm reports

- **ad-framework:** added `CharacterActionRun.ListClosedByCharacterActionType`, constrained by character owner and action type, ordered by terminal time and excluding active runs; no migration was needed.
- **ad-backend:** added `GET /v1/api/battle/farm/history?limit=&offset=` and `GET /v1/api/battle/farm/{runId}`. Terminal reports reconstruct only from durable `character_action_runs` plus `action_settlement_batches`: run metadata, frozen zone/loadout where present, and aggregate kills/XP/mastery/gold/loot. Owner mismatches and invalid IDs return the existing `battle_farm_not_found` 404. History excludes active runs. Detail first invokes the established authoritative Farm status settlement; if the Farm remains active, it returns an explicit `active` snapshot instead of a fabricated terminal report. Food reservation/consumption are exposed only from persisted snapshots, and no return count is exposed because the current durable settlement summary has no explicit returned-food field.
- **Docs/tests:** registered static `/farm/history` before `/farm/{runId}` and documented the behavior in `docs/architecture/BACKEND_API.md`. New PostgreSQL integration coverage first failed before the routes existed, then passed for active detail, post-stop report, history pagination/empty page and foreign-owner 404. No commit was made.

### 2026-12-11 — Manual battle snapshots, detail and active endpoints

- **ad-framework:** `character_battles` now persists paired `monster_snapshot` and `rules_snapshot` JSONB values. The rules snapshot includes combat config, monster-ability tuning, XP thresholds and max fight duration. Migration defaults existing rows to the paired `{}` legacy marker and a PostgreSQL guard rejects half-snapshots.
- **ad-backend:** new fights write immutable snapshots; request-ID replay, owner-scoped `GET /v1/api/battle/{battleId}`, and `GET /v1/api/battle/active` reconstruct from those snapshots. Only paired legacy `{}` rows use the deliberately narrow live catalog/config fallback. `active` is null once `finishesAt` passes. Added `battle_not_found` for invalid, missing or foreign battle IDs; static `/active` is registered before `/{battleId}`.
- **Verification:** focused disposable-PostgreSQL integration coverage first failed on the missing active route, then passed after implementation. It verifies persisted snapshots, immutable replay/detail responses after replacing live catalog and combat config, owner isolation, expired active null and no added food debit ledger row on replay. Both repositories pass `go test -count=1 -p 1 ./...`, `go vet ./...`, `go build ./...`, and `git diff --check`. No commit was made.

### 2026-12-10 — Endpoint regression audit and combat accounting corrections

- Added `docs/architecture/COMBAT_FOOD_AND_ENDPOINT_TEST_PLAN.md`: the executable-release test plan now documents the deterministic combat and food contracts plus success, authentication, parsing, availability, idempotency and durable-state cases for every registered HTTP endpoint.
- PostgreSQL handler regression runs exposed stale expectations and a real Farm aggregation defect. Active Farm rewards are pending until finalization, no-relic Copper Sword XP routes completely to Strength, and a completed deadline Farm remains `finished` rather than being retrospectively marked `replaced`.
- Fixed Farm XP being added twice during final aggregation after it had already been applied to the in-run virtual attribute state. Added a focused test that an encounter which does not finish by the settlement deadline does not consume reserved food, award XP, add loot, or increment fights.
- Corrected fight-history request-ID generation so its retention test covers unique numeric IDs (`fight-0` through `fight-17`) rather than control characters; shortened a replay clock advance to retain an active session under the test's real session-expiry policy.
- Verification: backend `go test -count=1 -p 1 ./...` (including PostgreSQL handler integrations), `go vet ./...`, `go build ./...`, and `git diff --check` passed against a generated disposable database that was dropped. The framework's focused full-schema/RLS PostgreSQL integration had already passed; its repeated full-suite disposable-DB run was not started because the tool approval window expired before executing it.

### 2026-12-10 — P0 food/Farm persistence release verified

- Released `ad-framework` `v0.5.0` (food-loadout/battle-consumable schema and migration compatibility) and `v0.5.1` (safe inventory-ledger debits), then updated ad-backend to require `v0.5.1`.
- The live database's old `check_character_battle_values` definition had PostgreSQL's legacy numeric casts. The migration now replaces only that migration-owned guard on `character_battles`; all other named integrity guards remain fail-closed. Running the migration twice against Supabase succeeded.
- Live PostgreSQL coverage exposed an inventory implementation bug: a negative `INSERT ... ON CONFLICT` checked the negative candidate row before its conflict update. Inventory debits now use an atomic guarded `UPDATE` on an existing sufficient stack and append their ledger entry only after that update succeeds. The regression test covers debit-to-zero and rejected overdraft.
- Verification: framework and backend full test/vet/build suites passed against the published `v0.5.1` module with `GOWORK=off`; a disposable database passed food-loadout persistence, inventory debit, and the Farm integration flow that reserves two equipped foods, preserves the 35% threshold after reconfiguration, and returns both unused foods at stop. The disposable database was dropped. No secrets were committed.

### 2026-12-10 — Equipped food and deterministic auto-heal

- **Confirmed requirement:** players explicitly equip one healing food and choose their own auto-heal HP percentage; the server never auto-selects food. Healing potions are deferred. A Farm freezes its selected food, heal amount, reserved stock and threshold at Start Farm; later food-loadout changes do not alter it.
- **ad-framework:** added `character_food_loadouts` (one owner-scoped row with food ID and threshold) and snapshot storage for manual-battle consumables.
- **ad-backend:** loads canonical healing foods exclusively from `resources.json` entries with `family: food` and `effect.type: restore_health`; `food_01` is therefore valid, while `potion_01` is not. Added `GET`/`PUT /v1/api/character/food-loadout`.
- Manual fights snapshot the selected food plan, automatically consume it only after an enemy hit reaches the configured threshold, debit actual consumption through the inventory ledger, and retain consumption in replay/history summaries. Farm start reserves the equipped food stack atomically, advances deterministically with the frozen stock, stops on defeat when stock is exhausted, reports consumption in encounter/settlement summaries, and returns unused reserved food once on stop/finish/replace/defeat.
- Verification: focused deterministic sustain and Farm stock-carry tests pass; `go test ./...`, `go vet ./...`, `go build ./...`, and `git diff --check` passed in ad-backend. The PostgreSQL handler integration test subsequently passed against a generated disposable database, including food reservation, frozen configuration, and unused-food return.

### 2026-12-10 — Equipment persistence foundation (in progress)

- **ad-framework:** added owner-scoped equipment-instance repository methods (`Create`, `List`, `LockOwned`) and character equipment-slot methods (`List`, atomic `Set`). The existing composite ownership foreign key and one-instance-per-slot uniqueness guard remain the database authority.
- Added a PostgreSQL integration test for persisting an owned equipment instance and assigning it to the `weapon` slot. The test compiles and is automatically skipped locally because `AETHERDUNGEON_TEST_POSTGRES_DSN` is unset; it has not yet run against PostgreSQL.
- **Not integrated yet:** there is no authoritative runtime mapping from proposed `equipment.json` templates to current combat weapon kinds/bonus fields. Do not infer one. The next slice must add an explicit validated mapping, a real acquisition grant/crafting path, equip/list API, and then resolve/snapshot equipped state inside Profile/Preview/Fight/Farm transactions.

- **ad-backend:** implemented the approved first vertical slice. New characters receive an equipped bound common Copper Sword (`gear_sword_01`) with a validated +8 melee-attack roll. Profile, preview, manual fight and Farm start resolve the server-owned weapon, apply its combat bonus, and persist it with battle/Farm snapshots; weapon and relic values in request bodies no longer select combat styles.
- Added focused unit coverage for the approved Copper Sword mapping and invalid roll/template rejection. `go test ./...`, `go vet ./...`, `go build ./...`, and `git diff --check` passed in `ad-backend`.
- **Still incomplete:** no player-facing inventory integration exists yet. Existing characters without the new starter record fall back to unarmed heavy melee. The live PostgreSQL migration and the equipment/food persistence path have now been exercised; broader equipment acquisition/mapping remains separate work.

- **ad-backend:** added authenticated `GET /v1/api/character/equipment`, `POST /v1/api/character/equipment/equip`, and `POST /v1/api/character/equipment/unequip`. The first slice accepts the `weapon` slot only, verifies ownership under the combat-slot lock, accepts only the approved mapped Copper Sword template, and intentionally allows changes during a Farm because the active Farm has already frozen its loadout/stats.
- Added PostgreSQL integration coverage for list → unequip → equip persistence. It compiles and skips locally without `AETHERDUNGEON_TEST_POSTGRES_DSN`; full Go test/vet/build checks pass locally.

### 2026-12-09 — Combat Farm start-time rules freeze

- **Confirmed requirement:** a Farm uses the exact combat/player state that existed when Start Farm was pressed. Mid-run buffs, potion use, equipment changes and live balance/content updates apply only to a subsequent Farm.
- **ad-backend:** the active Farm rules JSON now persists the combat config, monster-ability tuning, XP thresholds and level cap. Settlement and current-encounter projection use those persisted values rather than reloading live combat content. Final XP application also uses the frozen curve/cap.
- **Tests/verification:** added snapshot JSON and frozen-XP-threshold coverage; `gofmt`, `go test ./...`, `go vet ./...`, and `go build ./...` passed in `ad-backend`. Existing active Farms created before this data shape require a compatibility fallback before release.

### 2026-12-09 — Deterministic Combat Farm encounters and bounded backend feed

- **ad-backend:** implemented zone-based Combat Farm starts. `zoneId` snapshots eligible normal and elite monster profiles plus their loot tables; the Farm derives the monster for every fight from the persisted Farm seed and encounter sequence. Automatic boss entry is excluded. Legacy `monsterId` starts remain supported as a fixed-monster fallback for compatibility.
- `FarmPlan.Advance` now returns compact completed-encounter results without hit logs. The Farm applies XP using the actual selected monster and retains the newest 64 compact monster/outcome/loot entries inside the durable active-action aggregate. `farm/status` accepts `afterSequence` and returns a cursorable feed, `serverNow`, and a current-encounter projection, so a frontend can recover after reload without Redis.
- Tests: added deterministic weighted selection and selected-encounter advancement coverage. Verification in `ad-backend`: `go test ./...`, `go vet ./...`, `go build ./...` and `git diff --check` passed. Commit: `9f72c08 feat: add deterministic farm encounter feed`.
- **Not done:** React has not yet been wired to start a Farm, poll this endpoint, or render the live feed; SSE/Redis are intentionally not implemented. The current integration suite did not execute a live PostgreSQL Farm scenario in this environment.

### 2026-12-09 — Proposed Combat Farm live-progress architecture

- Audited the actual Farm, manual-fight, frontend gateway and API contracts. The audit found that the current manual fight chooses one random monster per request, but a Farm still snapshots one submitted `monsterId` and repeats it; it does not yet select a new random normal/elite/boss after every kill.
- Added [docs/architecture/COMBAT_FARM_LIVE_PROGRESS.md](docs/architecture/COMBAT_FARM_LIVE_PROGRESS.md). The proposal keeps PostgreSQL authoritative and timestamp settlement intact, snapshots a weighted zone encounter table at Farm start, deterministically selects each encounter from the Farm seed plus sequence, aggregates all accounting, and retains only the newest 64 compact encounter/loot UI events on the active-action JSON. It defines status cursors, current-monster projection, frontend polling/animation behavior, recovery after reload and explicit rare-encounter policy.
- Redis is deliberately rejected for the initial player-progress path: a 10-hour Redis record would be a second expiring source of truth, while Redis Pub/Sub cannot recover disconnected clients. The document reserves SSE plus post-commit Redis fan-out as an optional later optimization; the HTTP status/cursor endpoint remains required for correctness.
- No backend, framework or frontend code changed. No unapproved balance or boss-access policy was recorded as a confirmed decision.
- Verification: documentation links updated; repository worktree was clean before this documentation change. Implementation and tests are intentionally pending product approval.

### 2026-12-09 — Backend implementation and gameplay audit

- Reviewed the canonical requirements (`README.md`, `PROGRESS.md`, `docs/PRD.md`, `docs/DECISIONS.md`), the combat contract, the backend API contract, `ad-backend/`, `ad-framework/`, and the React gateway boundary.
- Confirmed implemented backend scope: PostgreSQL/Supabase account sessions; one-character creation; seven persistent combat attributes; wallet/inventory projections with append-only ledgers; timestamp-settled idle actions; deterministic combat profile/preview/single-fight/history endpoints; and an 8-hour timestamp-settled combat Farm with deterministic replay, XP, mock loot and action-slot replacement.
- Confirmed gameplay gaps: gear/equipment ownership and stat bonuses, food and HP carry-over, catalog loot tables, crafting/equipment/enhancement runtime, quests, marketplace, World Bosses, party scaling and frontend combat/Farm wiring are not implemented. The API still accepts a requested weapon/relic directly, so it is a scaffold rather than an ownership-safe equipment system.
- Findings requiring follow-up (no code change made in this audit): Farm request IDs are validated at 128 bytes but prefixed keys (`farm-start:`, `farm-stop:`) are stored in 128-byte database columns; a 128-byte request can therefore fail during persistence. A Farm that reaches its deadline remains in the active-action projection until another endpoint replaces/stops it, and a direct manual fight is still rejected while that stale Farm exists. Replayed battle responses rebuild `attributes` from current tracks, so replaying an old request after later fights does not return the original response shape. The legacy `combat` idle skill remains exposed alongside the new combat Farm despite the product's nine non-combat skill loops.
- Verification: `python3 tools/validate_content.py` passed; `go test ./...`, `go vet ./...`, and `go build ./...` passed in `ad-framework`; `go vet ./...`, `go build ./...`, and the backend `go test ./...` passed after allowing the test server's local loopback listener. The first sandboxed backend test attempt failed only because IPv6 `httptest` binding was prohibited by the environment. No PostgreSQL integration run was available in this audit.
- Next: fix the three runtime findings, remove or explicitly retire the legacy idle combat action, then wire the Farm to the frontend and add canonical monster loot before treating the internal combat loop as gameplay-complete.

### 2026-12-09 — Random encounters, decimal XP and aggregate Farm settlement

- **ad-backend:** `POST /v1/api/battle/fight` now takes `zoneId`; the server chooses a monster from that active zone with a server-generated seed and stores the selected monster/zone for idempotent replay. Combat XP is rounded to two decimal places in the API and reward calculations.
- **ad-backend/ad-framework:** combat attribute XP, battle XP, mastery XP and settlement totals use PostgreSQL `numeric(20,2)`-backed `float64` fields. Farm polling now advances a checkpoint and stores a compact pending aggregate in `character_active_actions`; it does not append reward ledgers or mutate combat XP until the Farm ends, is defeated, stopped or replaced. Finalization applies total XP, one wallet delta, one inventory delta per item, and one settlement batch with `kills`, `xp_granted`, `mastery_xp`, `gold_granted` and loot JSON. The framework release requirement is advanced to `v0.4.0` for these schema/model changes.
- **Concurrency:** the old character-root `SELECT ... FOR UPDATE` path is no longer used by battle/Farm/idle logic. PostgreSQL transaction-scoped advisory locks serialize the action slot and combat slot separately; attribute rows are locked only for actual XP writes. This allows unrelated wallet, inventory, gift and buff updates to proceed without waiting on the character root.
- **Docs:** updated `docs/architecture/BACKEND_API.md` and added decision 51. The Farm replacement response includes totals for the Farm it closed.
- **Verification:** `gofmt`, framework `go test ./...`, backend `go test ./...` with the required local listener permission, `go vet ./...`, and `go build ./...` pass. `python3 tools/validate_content.py` also passes. The sandbox-only backend attempt failed because IPv6 `httptest` binding was prohibited, not because of a code assertion. Live PostgreSQL migration and the new aggregation-specific integration assertions remain to be run; the targeted integration tests were skipped because `AETHERDUNGEON_TEST_POSTGRES_DSN` was not configured.
- **Not done:** the legacy idle `combat` skill is still present; manual-fight and Farm frontend wiring, catalog loot tables, persisted gear, food/HP carry-over, party scaling and the rest of the gameplay roadmap remain open.

### 2026-12-09 — Combat Farm loop (mock monster and loot)

- The user asked for a loop that kills a monster every few seconds with realistic damage, and puts all items in the inventory when stopped. Built in ad-backend: `POST /v1/api/battle/farm/start`, `status` and `stop` (decision 50, contract in `docs/architecture/BACKEND_API.md`).
  - Settlement is timestamp-based with no server timers. Each fight's seed is derived from the Farm seed and its index, so frequent and rare checks credit identical results.
  - Rewards go through the ledgers, a settlement batch per request, and the attribute tracks.
  - The Farm shares the action slot with idle skills: idle requests credit it first, start replaces it, stop stops it. Manual fights now take the character row lock and are refused during a Farm.
  - XP award helpers moved to `logic/character/xp.go`.
- Content in this repository: `data/content/mock_monsters.json` (Training Grounds, Mossrat, about 4 s per kill at level 1; test content, enabled by `Battle.MockMonsters`), and `data/content/loot_tables.json` with `training_grounds_mock_loot` (status `proposed_unbalanced`). `tools/validate_content.py` checks loot items exist in resources, chances and ranges, and that mock monsters stay out of the catalog.
- ad-framework v0.3.0: `CharacterActionRun.Get`, `ActionSettlementBatch.Last/ListByRun`, the `defeated` status and outcomes, and two error codes. ad-backend uses v0.3.0; both `go.work` copies point at it.
- Verification: framework and backend vet clean, and all tests pass with `-race` on local PostgreSQL 16 in extended and simple-protocol modes. New tests:
  - Farm determinism (settling every 7 s equals one settlement; a fight cap resumes exactly), the deadline and defeat stops, and seed uniqueness.
  - An HTTP flow with a fake clock: idle skill replaced, start/stop replay, manual fight refused, nine status polls, stop totals equal the sum of polls, inventory/gold/profile XP match, 8 hours (4,704 fights) settled in about 0.18 s, nothing credited after the deadline, the idle skill replaces a finished Farm, the inventory and wallet ledgers sum to their projections.
  - Framework queries.
  - Content validator passes.
- Live demo on a temporary local backend and throwaway database (not Supabase): a level-1 character with a luck relic farmed Mossrat for 3 real minutes, polling every 15 s. Each kill took about 6 s including the respawn. The Farm won 30 of 30 fights and Strength reached level 2. Stop returned 57 gold, Strength +120 / Luck +60 XP and 30 Mossrat Hide, 6 Copper Ore and 2 Quartz. The inventory became Copper Ore 24, Mossrat Hide 30, Quartz 4 and Willow Log 12, and gold 207, matching the starter grants plus the loot. The database had 12 settlement batches crediting 30 fights, a `stopped` run, and ledgers equal to the projections. The server and database were removed afterwards.

### 2026-12-09 — Combat Farms set to the 8-hour action limit

- The user decided combat Farms use the same 8-hour limit as every other action (decision 49). `docs/catalogue/encounters/MONSTER_SYSTEM.md` (design position, rank table, naming, normal monsters, risk table, activity table) and `MONSTER_CATALOG.md` now say 8-hour Farms instead of 10-hour; the PRD combat paragraph and BACKEND_API's not-built list state the limit. No code, data or frontend text referred to 10 hours.
- Still open for the Farm loop: loot tables for each `loot_profile` (none exist), the defeat rule (stop on the first defeat, as the PRD says, or after repeated deaths, as the handbook says), food and HP carry-over, and whether stats stay fixed from the Farm's start or update after level-ups.

### 2026-12-09 — Combat profile breakdown and battle preview

- **ad-backend combat engine:** `Config.Breakdown` explains each derived stat as additive sources (base, each attribute, gear, cap) with its group, unit and cap. `ExpectedAttack` gives hit chance, critical chance, mitigation, normal and critical hit damage, expected damage per attack and expected DPS from the same pipeline as `ResolveAttack`; `EstimateMatchup` runs the real encounter loop with seeds 1..N without building the hit log. The weapon/relic loadout rules moved from `logic/battle` into `combat` (`Loadout`, `ParseLoadout`).
- **Endpoints:** `POST /v1/api/character/profile` (optional `weapon`/`relic`) and `POST /v1/api/battle/preview` (`monsterId`, `weapon`, `relic`; 200 simulated fights, writes nothing). Fight responses now include `playerStats`. Profile, preview, info and fights derive stats through `character.Stats`/`character.Bonuses`, the one place gear bonuses will be added.
- **Verification:** the resolver refactor gives byte-identical results for 200,000 random attacks (hash compared before and after), so recorded fights replay unchanged. New engine tests: breakdown equals `Derive` and its sources sum to the value over 2,000 random level/gear combinations, caps show as a `cap` source; expected damage matches 200,000 rolled attacks within 1%; estimates are deterministic and agree with recorded simulations. New `TestCombatProfileAndPreview` covers auth and character gating, default and magic/luck loadouts, bad loadouts, profile values equal `info`, preview odds/simulation/XP, determinism, no battle rows written, fight `playerStats` equal to the preview's (also on replay), and profile XP after a fight. Full backend suite with `-race` on a throwaway PostgreSQL 16 in extended and simple-protocol modes passes. Worst preview over all 216 catalog monsters × 3 levels × 4 weapons: 30 ms.
- **No schema change**, so Supabase needed no migration; nothing was deployed or written to Supabase.
- **Not done:** the frontend Attribute and Combat pages still use hardcoded data; gear is still not persisted, so every `gear` source is absent; the preview has no rate limit beyond login.

### 2026-12-09 — Idle game state moved from SQLite to PostgreSQL; game routes need login

- **ad-framework:** `characters` gains `last_message` and `completed_cycles`; `character_active_actions` gains `action_run_id` with a composite foreign key to its `character_action_runs` row and a range check. New model methods: character `LockByID` (`SELECT … FOR UPDATE`) and `UpdateIdleSummary`; wallet `Gold`/`ApplyDelta` and inventory `List`/`ApplyDelta`, each writing its ledger entry; skill `List`/`Save`; active action `Get`/`Save`/`Delete`; action run `Create`/`Close`; settlement batch `Append` (next sequence per run); idempotency `Get`/`Create`. New error codes `game_unknown_skill`, `game_invalid_request_id`.
- **ad-backend:** `internal/logic/game` runs every idle mutation in one transaction that locks the character, replays a stored response for a repeated request ID, applies the unchanged `internal/domain` rules at server time and writes only the difference (ledgers, skills, settlement batch, run and active-action rows, idempotency record). Game routes use the account session; `X-Player-ID`, `internal/store`, the SQLite dependency and the `GameDatabase` setting are gone. `/readyz` now pings PostgreSQL. Character creation adds the starter grants (proposal, decision 47). CORS allows `Authorization` and `Idempotency-Key`.
- **ad-frontend:** `AuthGate` (sign in / create account → create character → game), `domain/apiClient.ts` (bearer token, server error codes, 401 signs out), `domain/accountApi.ts`, Sign out in the landing navigation. Local mode still skips the server.
- **Verification:** framework and backend `go vet`, `go test -race` against a throwaway local PostgreSQL 16 in extended and simple-protocol modes, all passing. New `TestIdleActionFlowOnPostgres` covers login/character gating, starter state, idempotent start and settle replays, settlement on read, replacing and stopping runs, visage, rejected bodies, concurrent retries and concurrent settlements, plus database checks (run statuses, batch sequences, ledgers equal stacks and gold, 14 idempotency rows). With the row lock removed the concurrent-settlement check failed (20 cycles credited for 10), so the test does guard the lock. `npm run build` passes. A browser run against a temporary local backend: registered, invalid then valid character name, started mining, reloaded after ~25 s and saw 3 settled cycles (ledger and batches agreed in the database), signed out and back in.
- **Supabase:** `character_active_actions` was empty, so `go run ./cmd/migrate` applied the new columns, foreign key and check (verified; 18 tables, all with RLS). No smoke data was written to Supabase this time; the local run covered the flow.
- **Release:** ad-framework tagged v0.2.0; ad-backend requires it, and both `go.work` files replace v0.2.0 with the local checkout.
- **Not done:** idle actions do not yet write `character_events`; battles and idle actions do not share the row lock. The dev servers are stopped; `ad-backend/.runtime` (old SQLite file, git-ignored) is no longer used and can be deleted.

### 2026-12-08 — Attribute page ported from supplied reference

- Updated `frontend/src/features/dashboard/Dashboard.tsx` to keep the existing top HUD while replacing the dashboard sidebar with grouped Character, Adventure and Realm navigation. Added the requested full-square visage profile card with Health and Aether bars, active expedition status and online footer.
- Added a new Attribute view using the supplied page's content structure: seven selectable primary attributes with XP bars, milestone detail for the selected attribute, and filterable Offense/Defense/Utility combat-stat groups. The view reuses the Aether Dungeon dusk-plum/amethyst/gold tokens and remains honest about demo values until per-attribute persistence is added.
- Added scoped styles to `frontend/src/features/dashboard/dashboard.css`, updated [FRONTEND_ARCHITECTURE.md](docs/FRONTEND_ARCHITECTURE.md), [DECISIONS.md](docs/DECISIONS.md) decision 36, and this handoff.
- Verification: `npm run typecheck` and `npm run build` passed. Browser verification at the local `#play` route confirmed desktop and 900px responsive layouts, Strength selection, Defense/All filters, the full-square profile and Health/Aether bars, with no console errors or warnings. No Go/Python runtime code changed.
- Next: add per-attribute state to the Go/domain contract, then replace the Attribute sheet's demo levels and stat values with server-owned derived combat data.

### 2026-12-08 — Latest combat system design adopted and Go PvE scaffolded

- Recorded the user's supplied `Combat_System_Design.md` as the latest authority in decision 35 and added [docs/COMBAT_SYSTEM_DESIGN.md](docs/COMBAT_SYSTEM_DESIGN.md). The earlier `docs/COMBAT_STATS.md`, Python combat engine and `data/balance/combat.json` are explicitly marked legacy rather than silently merged.
- Added `data/balance/combat_system.json` for the configurable 1–99 attribute model, level-one baseline, caps, mitigation constant, weapon affinities, relic attributes and 75/25 XP split.
- Added `backend/internal/combat/` service scaffolding: independent 1–99 attribute validation and derived stat calculation, shared hit/crit/penetration/mitigation/damage pipeline, deterministic PvE encounter simulation, weapon affinity mapping and capped-track/relic XP allocation. It is not yet exposed through HTTP or persistent character state.
- Updated `README.md`, `docs/PRD.md` and `docs/README.md` to point at the latest model and describe the migration boundary.
- Verification: `gofmt -w internal/combat/*.go`; `python3 -m json.tool data/balance/combat_system.json`; `python3 scripts/validate_content.py`; and, from `backend/`, `GOCACHE=/private/tmp/aetherdungeon-go-cache GOSUMDB=off go test ./...` and `go vet ./...` all passed. A root-directory `go test ./...` invocation was also attempted and correctly failed because the Go module lives under `backend/`; no balance simulation or save migration was claimed.
- Next: load combat configuration/content through the Go service, design character/gear persistence and migration, then add a server-owned encounter endpoint and balance simulations before replacing the legacy Python combat model.

### 2026-12-05 — Requirements and initial content saved

- Captured the design interview and subsequent content requests in the PRD and decision record.
- Recorded the clarification that every skill independently spans levels 1–150.
- Generated 364 resources/products across 14 families, 312 equipment templates including 26 hidden weapons, 468 recipes, 52 training actions, nine independent skill definitions, and 150 XP thresholds.
- Drafted 26 world bosses and a proposed 36-spawn daily rotation, plus binding/trade-unlock rules and a three-year story-production structure.
- Added the generator, content validator, and project-context instructions.
- Verification: validator passed for levels, references, recipe acyclicity, caps, thresholds, links, and 26-day boss rotation coverage.
- Limitation: content is draft design data. There is no implemented game, balanced economy, or generated art set.

### 2026-12-05 — Development plan and ongoing tracking established

- Expanded the root README into phases P0–P8 with a defined first playtest, dependencies, acceptance gates, and immediate planning tasks.
- Created this file as the task-status and chronological work record.
- Updated `AGENTS.md` to require reading and maintaining the plan, progress, and decisions across future work.
- Linked the tracking files from the design library; recorded the user's ongoing documentation requirement in the decision log.
- Verification: catalogue validation and local Markdown-link checks passed after the documentation changes.
- Next: P1-01. No application implementation was started during this planning task.

### 2026-12-05 — Idle timing architecture proposal recorded

- Addressed the concern that offline actions need a distributed ticking timer for every player.
- Added `docs/IDLE_TIMING.md` covering on-demand timestamp settlement, atomic rewards, local display countdowns, buff/combat boundaries, and separate shared-event jobs.
- Linked the proposal from both README files and the decisions log. Framework/database selection remains open; P1-03 and P1-04 are not complete.
- Verification: reviewed PostgreSQL documentation for locking and time semantics; local documentation links checked. No game code or runtime/load tests were added.
- Next remains P1-01; the timing proposal informs later architecture work.

### 2026-12-05 — Authoritative ore accounting and crash recovery clarified

- Extended `docs/IDLE_TIMING.md` to distinguish pending earned rewards from persisted inventory balances; the backend calculates and commits both inventory changes and credited-progress checkpoints.
- Documented durable action start, retry after lost acknowledgements, crash before/after settlement commit, and database recovery limitations.
- Recorded continued personal-action accrual during application downtime as a proposal, not an implemented or user-confirmed policy.
- Verification: reviewed the documented failure cases for atomic inventory/checkpoint updates. No executable implementation changed and no runtime recovery tests were run.
- Next remains P1-01; architecture work remains a proposal.

### 2026-12-05 — MMORPG HUD redesign proposed (mockup only)

- The user asked to move the prototype UI away from the IdleMMO-like dashboard toward an MMORPG look, and to review a before/after template first.
- Published a private before/after design canvas: the current screen next to a 1440×900 HUD mockup. The mockup has a full-screen world map with clickable gathering spots, a unit frame, a minimap, a quest tracker, a cast bar for the current activity, a hotkey action bar for the nine skills, a chat/system log, draggable Skills and Satchel windows, and a game menu (C/B/P/K/J/M).
- The mockup uses existing prototype data (mining 5, woodcutting 6, Copper Ore at 10s/+8 XP, the Mara quest, the satchel contents). New location names (Copper Hills, Willow Wood, Dewmint Glade, Millbrook Bend, Mara's Forge, Hearth Kitchen, Stillwater Hut, Thornwood) are proposals, not canon.
- Backed up the current UI to `prototype/legacy_ui_v0.1/` (index.html, style.css, app.js). This folder is not served.
- Verification: none for runtime; no prototype code was changed. Mockup layout was checked by reasoning only, not rendered.
- **Revision (same day):** the user said the full-screen map HUD was "too weird" and asked to rearrange the existing layout with the important things docked. That mockup was replaced by v2, a docked HUD that keeps the current look (dark green, serif, gold). It has a top bar (character, gold, menu with C/B/K/J hotkeys), a left skills dock with XP bars, a centre column (region scene with travel spots, the selected skill's actions, a tabbed message log), a right dock (quest, satchel grid, equipped weapon with enhance) and a bottom bar (current activity progress and Stop, skill hotkeys 1–8, XP). No floating windows over the map.
- **Many quests (same day):** the user asked how the layout copes with many ongoing quests. The right-dock quest panel became a quest tracker: up to 5 pinned quests, the focused one expanded with its objectives and a turn-in button, the rest one line each with progress, and the list scrolls. A new "Quest log window (L)" artboard groups Story / Side / Daily, lets you pin or unpin, and shows the full objectives, rewards and NPC line. Quest names other than Chapter I are examples, not content. The prototype still has only one quest, so multi-quest support would need game-state work beyond the UI.
- **Journal vs quest (same day):** explained to the user that the quest log is the to-do list and the journal is the permanent story record. Suggested merging them into one window with Quests and Story tabs; the user hasn't answered.
- **Quest DAG (same day):** the user required quests to form a DAG, recorded as confirmed requirement 23 in `docs/DECISIONS.md`. Added a "Quest log · Map tab (quest DAG)" artboard. It shows quests as cards (done / active / ready / locked) with arrows from prerequisite to unlocked quest, an example of branching (one quest unlocks three) and joins ("needs both"), and a skill-level gate. The quest log detail now shows Requires and Unlocks, and the HUD tracker counts were made consistent. The prototype stores quest progress as a single integer (`quest` in `prototype/game.py`), so a quest-graph model plus a content check that rejects cycles will be needed (the validator already checks recipe acyclicity).
- **Skill gates (same day):** the user confirmed that quests may also require individual skill levels (e.g. Mining 12) alongside prerequisite quests. Recorded in `docs/DECISIONS.md` item 23; the Map tab mockup already shows one such gate.
- Next: get the user's feedback on v2, then implement it in `prototype/static/` with the server and game logic unchanged, and run `python3 -m unittest`.

### 2026-12-05 — Docked HUD implemented in the prototype

- The user approved mockup v2 ("Yes, build it"). Rewrote the browser client only; `prototype/game.py`, `prototype/server.py` and the API are unchanged. The previous client is kept in `prototype/legacy_ui_v0.1/`.
- `prototype/static/index.html`: new frame of top bar, left skills dock, centre column, right dock, bottom bar, a non-modal window and the confirm dialog.
- `prototype/static/style.css`: docked grid layout in the existing palette. Breakpoints at 1180px (slimmer docks, one action column, XP bar hidden) and 820px (stacked, scrolling page with a sticky bottom bar).
- `prototype/static/app.js`:
  - Rendering for the skill list with XP bars and the running skill marked; place buttons (proposed names); the selected skill's actions, including input counts for cooking and alchemy and a workshop link for crafting and enhancing; and the message log with All/Loot/Quest/System filters.
  - Right dock: quest tracker, satchel grid with family icons and compact counts, and the equipped weapon with Enhance.
  - Bottom bar: activity progress and Stop, hotkeys 1–8, and XP.
  - Windows for Character, Workshop, Quests and Journal, plus the existing test-clock tools. Hotkeys: C/K/L/J, 1–8, and Esc.
  - Command, retry, sync, confirmation and tick logic carried over unchanged.
- Verification: `node --check prototype/static/app.js` passed. `python3 -m unittest tests.test_prototype` passed (15 tests, backend only; there are no UI tests). Checked in the in-app browser against the running dev-tools server at 1440×900 and 800×600: layout renders, hotkeys 1/K/C/L/Esc work, the log filter works, no console errors. Fixed one bug found there: log lines tagged `quest` picked up the quest-panel styles, so the log classes were renamed `kind-*`. No game actions were sent during the check, so start, stop, craft, equip, enhance and turn-in were not exercised through the new UI; their request code is unchanged.
- Not done: the quest log's Map tab and multiple quests (they need a quest-graph model in `game.py` plus a validator cycle check); merging Journal into the quest window (suggested, not decided); self-hosted fonts (not needed, since the UI uses system fonts).
- Next: a hands-on playtest of the new UI with real actions, then design the quest DAG data model (P1-01/P1-03).

### 2026-12-05 — Quest DAG data model proposed

- Wrote `docs/QUESTS.md`:
  - **Structure:** quests are DAG nodes, with a short linear list of stages inside each quest. A quest needs all of its prerequisite quests plus any skill gates.
  - **Content:** proposed `data/content/quests.json` shape, and seven objective types, each with its progress source. `gather`/`craft` use cumulative counters plus a baseline, so idle settlement and quest progress stay in one transaction.
  - **Player state:** stores only facts; locked and available are derived. Server operations: accept, turn in, pin, abandon, all idempotent through the existing operations table.
  - **Validation rules:** no cycles; references exist; gates within 1–150; items obtainable at the gated level; story quests never require dailies, boss drops or events; dailies are leaves; released quests can't gain new prerequisites.
  - **Prototype mapping:** `quest` 0/1/2 maps onto the new model with the same behaviour. Six open decisions are listed for the user.
- Linked from `docs/README.md` and the README project table; summarised as a proposal in `docs/DECISIONS.md`. P1-03 evidence updated.
- Verification: documentation only. No code, content file or validator changed. Checked the proposal against confirmed decisions 4, 7, 14 and 23 and STORY.md content requirements.
- Next: the user answers the open decisions in `docs/QUESTS.md`; then implement `quests.json` (Chapter I only), the validator checks, and the `game.py` quest state and operations, with tests.

### 2026-12-05 — Quest graph defaults accepted

- The user accepted the proposed defaults in `docs/QUESTS.md`: all-of prerequisites only; no mutually exclusive story branches; story quests auto-start; story may require a solo, non-daily side quest. Recorded as decision 24 in `docs/DECISIONS.md`; `docs/QUESTS.md` marked accordingly.
- Still open (no default was proposed): daily reset time and time zone; whether story objectives prefer deliver or gather.
- Verification: documentation only; no code changed.
- Next: settle the two open points (or defer them, since neither blocks Chapter I), then implement `quests.json` with Chapter I, the validator checks, and quest state and operations in `game.py`, with tests.

### 2026-12-05 — Starweaving skill added

- The user asked to add Starweaving. Clarified with them:
  - It trains like mining, using the one idle action slot.
  - Levelling unlocks constellations that give permanent bonuses to idle-trained skills.
  - It is in the first playtest.
  Recorded as decision 25. Decisions 4 and 12, the PRD and the README playtest scope and P4 row now count nine non-combat skills.
- Design: `docs/STARWEAVING.md` holds the confirmed rules and the proposed mechanics:
  - Ranks come from completed study cycles, with yield, speed and XP effects and a 25% cap per skill and effect.
  - Bonuses are snapshotted at action start and never touch crafting or enhancing rolls, caps, attempts or odds.
  - Combat gets XP and speed rather than damage, which is still open.
- Catalogue: `scripts/build_catalogue.py` adds `starweaving` to `skills.json` and generates `data/content/constellations.json` (28 constellations) and `docs/catalogue/constellations.md`, and the index count is updated. I first confirmed the generator reproduced the existing files byte for byte before changing it.
- Validator: `scripts/validate_content.py` now expects 10 skills and checks constellation targets, effects (yield only for gathering), milestone levels, positive values and the bonus cap.
- Prototype (`prototype/game.py`):
  - Study actions for tier 1–2 constellations, rank progress in `constellations` and bonus calculation.
  - Bonuses are applied as a rule snapshot at start. Fractional XP and yield are paid from cumulative totals (`xp_paid`, `yield_paid`); running actions from older saves fall back safely.
  - Migration for older saves without Starweaving; `bonuses` and `constellations` are now in the state and catalogue APIs.
- UI (`prototype/static/app.js`, `style.css`): Starweaving in the skills dock, hotkey 9, a Stargazer's Knoll place button, constellation rows with target, effect, rank and progress, a bonus summary, a "Celestial bonus" line on boosted skills, and Combat kept last.
- Verification:
  - `python3 scripts/validate_content.py` passed (10 skills, 28 constellations).
  - `python3 -m unittest tests.test_prototype` passed: 19 tests, including 4 new ones for study progress and XP, rank bonus with cap and start snapshot, deterministic non-duplicated yield, and old-save migration.
  - On a throwaway server (port 8791, temporary save, since deleted) in the in-app browser: started The Lantern-Bearer, advanced the test clock 1 hour, and got 120 cycles, Starweaving 5, rank 1 and Mining "yield +1%". No console errors.
  - The user's own server on port 8765 was not restarted, so it still runs the old `game.py`. It needs a restart to serve Starweaving. The client now defaults the missing `bonuses`/`constellations` fields, so the page still loads against the old server; checked on port 8765, with no new console errors.
- Next: restart the local server to play Starweaving; balance review of constellation numbers; then the quest DAG implementation.

### 2026-12-06 — Local server restarted with Starweaving

- At the user's request, stopped the old `python -m prototype.server --dev-tools` process (started 2026-12-05) and started the same command in a Terminal panel tab titled "aetherdungeon server", serving http://127.0.0.1:8765 from `.runtime/demo.sqlite3`.
- Verification: the API returns Starweaving (level 1, migrated onto the existing save; inventory and gold unchanged) and the four tier 1–2 constellations. In the browser, hotkey 9 shows the three Study buttons with no console errors.

### 2026-12-07 — Code status reviewed; Home now opens the profile

- Reviewed current client, server, tests and design documents. Preserved Starweaving, the docked interface, legacy UI archive and existing save. Corrected outdated application-status claims in this handoff and README; documented startup/save paths and navigation.
- `prototype/static/index.html`, `app.js`, `style.css`: Home is the default, with identity banner, aggregate levels/XP, independent skill cards, implemented combat-level/weapon-attack stats and permanent Starweaving bonuses. Combat gameplay is explicitly marked as upcoming. Clicking a skill opens Explore; Home stays the initial view even when the boot state contains an active action.
- Added the supplied combat model to `docs/COMBAT_STATS.md` and the profile template: seven primary attributes, offensive/defensive/utility secondary stats, independent stats and invariants. The UI marks the sheet as planned and keeps the current server-owned values separate, so it does not invent combat calculations before the simulator exists.
- Removed the permanent satchel/equipped panels. Inventory (B) contains named resource counts, equipment, equip/enhance controls and workshop access. Home (C), Explore (M), workshop/quest/journal hotkeys and the bottom idle dock remain accessible.
- Recorded decision 26 and the presentation requirement in `docs/PRD.md`. Saved the actual preview at `docs/screenshots/profile-home.jpg`.
- Verification: `node --check prototype/static/app.js`, `python3 -m unittest tests.test_prototype` (19 tests), and `python3 scripts/validate_content.py` all passed after the combat-sheet update. Browser: profile now visibly contains the planned attribute/stat sheet; no console errors. UI navigation only; equip/enhance/craft mutations were not exercised in this pass.
- Remaining: combat, quest graph runtime, online accounts/economy and full storyline are not implemented. Next: starting chapter DAG and original narrative bible/episode outline with permanent secrets and unlock chains.

### 2026-12-08 — Reference-HTML frontend and playable idle HUD

- Added a separate `frontend/` React + TypeScript + Vite app with Zustand state and a future TanStack Query boundary. The local gateway settles timestamped actions and deep-merges old saves so adding the combat skill cannot crash an existing browser save.
- Extracted the supplied HTML stylesheet into `frontend/src/reference-ui.css`, kept its section/class hierarchy in `frontend/src/app/App.tsx`, and added only small React integration rules. The landing page now uses Aether Dungeon copy while preserving the supplied dusk-plum, amethyst and gold visual system.
- Copied the six user-provided portraits into `frontend/public/visages/visage-01.png` through `visage-06.png`. The HUD, visage showcase, offline chronometer, professions, realms and guild sections are interactive; mining/combat/alchemy are local demo actions and all six visage radios persist through the gateway.
- Added [docs/FRONTEND_ARCHITECTURE.md](docs/FRONTEND_ARCHITECTURE.md), linked it from the design library and README, and recorded the user's strict supplied-UI requirement as decision 30. Saved the browser verification image at `docs/screenshots/frontend-reference-ui.jpg`.
- Verification: `npm run typecheck` and `npm run build` pass in `frontend/`; the Python 36-test suite, JavaScript syntax check and content validator also pass. An initial root-level `npm` attempt failed because the package lives under `frontend/`, then the same checks passed from the correct directory. In-app browser: the reference structure rendered from an existing save, mining started and settled, and radio selection changed the live HUD from Visage 06 to Visage 01. A prior stale-save `undefined.level` failure was fixed in the gateway migration and defensive legacy skill rail; the verified post-fix flow produced no new runtime errors.
- Remaining: connect a Go adapter and server-authoritative API, complete full gameplay screens, and preserve the Python combat prototype until the new client reaches feature parity. The three-year conversation storyline and quest DAG are still design/implementation work.

### 2026-12-08 — Restored reference web fonts

- The React entry document had preserved the CSS font variables but not the supplied HTML's Google Fonts `<link>` tags, so browsers fell back to Georgia/system sans/monospace. Added the exact `Cinzel Decorative`, `Cinzel`, `JetBrains Mono` and `Plus Jakarta Sans` preconnect/import tags to `frontend/index.html`.
- Verification: the font declarations now match the supplied HTML; `npm run typecheck` and `npm run build` pass, and the reloaded browser visibly renders the Cinzel Decorative headline, Cinzel labels, Plus Jakarta Sans body copy and JetBrains Mono counters with no new console errors.

### 2026-12-08 — Enter Playground gameplay room

- Replaced the previously empty `#playground` anchor with a dedicated gameplay section in `frontend/src/app/App.tsx`. It keeps the supplied dusk-plum/gold UI language while expanding the mini-HUD into a three-column idle command center: adventure navigation, live action/progress controls and story field note, plus character, satchel and conversation cards.
- Added responsive playground styles to `frontend/src/styles.css`; the navigation now exposes Playground and the existing “Enter the playground” button scrolls to a real destination.
- Verification: frontend typecheck/build pass. In-app browser confirmed the anchor scroll, rendered the playground room, started “Hunt Dusk Wyverns” from the room, and reported no console errors. Screenshot saved at `docs/screenshots/playground-room.jpg`.

### 2026-12-08 — Landing hero copy and live metrics matched to supplied reference

- Updated the landing hero in `frontend/src/app/App.tsx` to use the supplied message: “No Fixed Classes. You Are What You Wield.” followed by the mythic-wyvern, starlight-steel and player-driven-realm description.
- Replaced the CTA labels with “Begin Your Legend” and “Explore Offline Simulator”; the latter links to the existing chronometer. Updated hero buttons to use the UI sans font, title case and tighter tracking.
- Removed the “Independent Disciplines”, “Classless Freedom” and “Offline Progression” highlights. Added the supplied live-realm treatment: `14,892 Players Online`, `6,418 Active Expeditions`, and `01:40:31 World Boss Countdown` in a bordered metric card.
- Verification: frontend typecheck/build pass; in-app browser confirmed the new copy, labels and three metrics, with no console errors.

### 2026-12-08 — In-game dashboard added from supplied reference

- Added `frontend/src/features/dashboard/Dashboard.tsx` as a separate, reusable dashboard feature and `frontend/src/features/dashboard/dashboard.css` with prefixed tokens/classes to avoid collisions with the landing page. The `#playground` destination now renders the supplied dashboard pattern instead of the earlier compact command center.
- Implemented Sanctuary as the default view with timestamp-settled offline progress, active idle-loop hero, combat duel stage for the current combat task, one-click action chips, all ten independent skill cards, daily bounty previews and the Dusk Wyvern world-boss card.
- Added Combat & Zones with Hearthmeadow/Obsidian Spires content aligned to the combat docs, explicit seven primary attributes and tracked secondary stats; Skills & Gathering with all non-combat skills; Inventory & Gear with strict caps/enhancement language; honest Marketplace/Guild preview states; and a right rail with Activity Log / Realm Chat tabs and active buffs.
- Replaced the old Playground component in the app shell while retaining the landing page and `LocalGameGateway` boundary. Added the dashboard screenshot at `docs/screenshots/dashboard-sanctuary.jpg`.
- Verification: `npm run typecheck` and `npm run build` pass. In-app browser verified Sanctuary default, Combat & Zones, Skills & Gathering, Inventory & Gear, Realm Chat switching, and combat task controls; no console errors were reported.

### 2026-12-08 — Dashboard moved to dedicated play page and Sanctuary combat loop animated

- Removed the dashboard from the landing-page flow. The landing page now links `Begin Journey`, `Playground` and `Enter the playground` to `#play`; `Dashboard` renders only on that gameplay route and its brand link returns to `#top`.
- Sanctuary now keeps the fighting idle loop visible when Combat is selected, with left/right HP values (`840 / 840` and `240 / 240`), timed HP deductions, hit shake, animated HP-bar transitions and floating damage/critical feedback modeled after the supplied dashboard HTML. These values are local presentation feedback; reward settlement remains timestamp-based and server-authoritative by design.
- Updated `docs/FRONTEND_ARCHITECTURE.md` and decision 32 to record the separate-page requirement and presentation-only combat animation boundary.
- Verification: `npm run typecheck` and `npm run build` pass after the routing and animation changes. Browser re-check confirmed the landing page is presentation-only (no gameplay HUD/dashboard), `Begin Journey`, `Playground` and `Enter the playground` resolve to `#play`, Sanctuary is the default play view, HP changes from `840 / 840` to `814 / 840` and `240 / 240` to `130 / 240`, and the critical floating damage state appears. Browser console had no warnings or errors. `node --check`, the Python 36-test suite and content validator also pass; the root-level `npm` check still fails by design because the package lives under `frontend/`.

### 2026-12-08 — Go API foundation started

- Added `backend/` as a Go 1.24 service with `modernc.org/sqlite`, a clean `cmd/server` entry point, structured `internal/domain`, `internal/store` and `internal/httpapi` packages, graceful shutdown, CORS for the local frontend, health/readiness endpoints and configurable address/database paths.
- Implemented the frontend-aligned personal action contract: state loading, start, stop, settle and visage mutation. Timestamp settlement uses the eight-hour deadline, per-skill cycle rates, independent skill XP, inventory rewards and atomic SQLite writes. Repeated mutation requests with the same player/request ID replay the committed response without duplicating rewards.
- Added [docs/BACKEND_API.md](docs/BACKEND_API.md), updated the frontend architecture seam, README runbook and decision 33. Authentication, the React HTTP adapter, combat encounter replay, equipment transactions, marketplace, guilds, payments and deployment remain intentionally out of this slice.
- Added store and HTTP tests for seeded state, settlement, deadline capping, idempotency, endpoint status and JSON responses. `GOCACHE=/private/tmp/aetherdungeon-go-cache GOSUMDB=off go test ./...` passes. A local smoke check passed `/healthz`, `/readyz`, state loading and idempotent action start on `127.0.0.1:8787`.
- Next: add the React HTTP gateway behind a runtime configuration switch, then replace the development `X-Player-ID` with authenticated identity and request middleware.

### 2026-12-08 — SQLite moved behind a storage interface

- Added `store.GameStore` as the persistence port consumed by `internal/httpapi`; the server no longer depends on the SQLite concrete type.
- Renamed the concrete adapter to `SQLiteStore`, added `OpenSQLite`, kept `Open` and the `Store` alias for compatibility, and documented the Postgres replacement seam in [BACKEND_API.md](docs/BACKEND_API.md).
- Verification: Go formatting, `go test ./...` and `go vet ./...` pass after the interface extraction.

### 2026-12-08 — Combat-first client with idle monster combat

- The user asked to simplify to a combat-only UI with idle monster combat. Their answers: build directly (no mockup), hide the other skills for now, and use their supplied **combat specification v1.0** as the authoritative stat model. Recorded as decisions 28 and 29.
- `data/balance/combat.json` (new, hand-edited, not generator-owned) holds every base value, per-point conversion, cap and constant from the spec. It also holds clearly marked `proposed` values (3 attribute points per combat level, 50% auto-eat, 3 s respawn, minimum 1 damage, dev food grant) and four proposed Hearthmeadow monsters, tuned by simulation.
- `prototype/combat.py` (new): the derived-stat layers (base + attributes once + gear, then caps), a basic attack in the spec's ten-step order, and seeded encounter simulation with auto-eat and lifesteal.
- `prototype/game.py`:
  - Added `fight_<monster>` actions and per-hunt snapshots of player, monster and food, with a secret seed stripped from the view.
  - `settle_combat` credits finished encounters in order, with defeat, eight-hour and food handling.
  - New `allocate`, `reset_attributes` and dev-only `grant_food` operations; `fighter`/`battle` view data; monsters, foods and combat config in the catalogue.
  - Old saves migrate with `attributes={}`.
- `scripts/build_catalogue.py`: food healing rescaled from `15+15·t` to `150+150·t` for the new 1,200-HP scale. Before editing, I confirmed the generator reproduced the existing files byte for byte; I then regenerated. Only food amounts changed.
- Client:
  - Backed up the docked skilling client to `prototype/legacy_ui_docked_v0.2/`.
  - Rewrote `prototype/static/index.html` and `app.js`, and appended combat styles to `style.css`.
  - Layout: hunting grounds on the left; animated arena (HP bars, damage numbers, swings), hunt setup (style, food, rewards) and battle/journal log in the centre; attribute allocation and full derived-stat sheet on the right; hunt status, 8-hour bar and combat XP at the bottom.
- Docs: `docs/COMBAT_STATS.md` rewritten as v1.0 with the prototype proposals listed separately; `docs/DECISIONS.md` (27 marked partly superseded, 28, 29, proposal, open items); `docs/PRD.md`, `README.md`, `docs/README.md`.
- Verification:
  - `tests/test_combat.py` has 17 new tests: the level-1 table, spec examples, caps, hit floor, exact damage order with boss and crit, magic path, crit resistance, lifesteal cap, auto-eat, settlement, split-vs-single settlement equality, defeat keeps equipment, food use, eight-hour stop, level gates, allocation snapshot and reset, and the dev grant. All 36 tests pass, `node --check` passes and the validator passes.
  - Browser check on a throwaway save, port 8791, since deleted: a live hunt settled 2 victories; +1 hour settled 133 victories until 20 broth ran out and defeat ended the hunt with gear kept; combat level 3 granted 6 points; allocation raised Physical Attack 120→122; tablet layout stacks; no console errors.
- Findings for the user:
  - With no HP regeneration, a hunt without food ends within minutes.
  - At low levels the 1,000 mitigation constant makes Defense and Magic Resistance from Vitality and Wisdom weak next to HP: 33 Vitality is about 5.6% less damage but +55% HP.
  - The Copper Sword (+6–12 PA) is small against 120 base PA. Equipment needs rescaling to the new stat model.
- Remaining:
  - The four requested balance simulations.
  - A food source for non-dev saves.
  - Weapon-defined attack type, accessories and affixes, and bosses using Boss Damage.
  - Restoring the skills UI when wanted.
  - The quest DAG and storyline.

### 2026-12-08 — Ten original potion/flask SVG assets

- Created ten distinct vector silhouettes with tinted liquid, glass reflections, corks, brass fittings and individual emblems in `frontend/public/items/potions/`, plus usage notes in its `README.md`. The names are proposed art labels; no gameplay effects or catalogue entries were introduced.
- Added `docs/art/potion-flasks-contact-sheet.svg`, a rendered PNG preview, and `docs/art/potion-flasks-svg-pack.zip` containing all ten SVGs and usage notes.
- Verification: all ten XML files parse; 256 × 256 viewBoxes, unique IDs, and local gradient/clip references checked; no embedded raster images, scripts or foreignObject elements. All ten rendered successfully at 64 × 64 with `rsvg-convert`; the full contact sheet was rendered and visually inspected for silhouettes, colour, layout and clipping. No runtime code changed, so application tests were not rerun. Git status was unavailable because this workspace has no Git repository.
- Remaining/next: user art review, then map selected assets to inventory items when requested. No integration or gameplay functionality is claimed. Existing P3/backend next steps remain unchanged.

### 2026-12-09 — Inventory and gear page added

- Replaced the old three-card inventory placeholder in `frontend/src/features/dashboard/Dashboard.tsx` with a reference-shaped Inventory/Gear page: seven equipped slots, a 50-slot satchel, all-item filters, search, rarity sorting, selected-item actions, and rarity-coded item instances.
- Added local drag interactions: satchel-to-satchel sorting, compatible gear-to-slot swaps, displacement of the old item back into the satchel, equipment-to-satchel removal, and requirement/incompatibility rejection with a short shake animation. The page keeps the existing top HUD and grouped Character/Adventure/Realm navigation.
- Added scoped responsive styles in `frontend/src/features/dashboard/dashboard.css` and documented the demo-data boundary in `docs/architecture/FRONTEND_ARCHITECTURE.md` and decision 37. Server-owned unique gear, requirement checks and atomic inventory transactions remain future Go work.
- Verification: `npm run typecheck` and `npm run build` pass. In-app browser showed the Inventory route, seven loadout squares, 50-slot grid, search/filter controls and item tooltips; satchel drag sorting reordered the first two items. No browser console errors or warnings were observed. A direct equipment drop was not claimed as browser-verified; the event handlers and requirement rejection path are present in the component.
- Next: move inventory state behind the Go gateway and add server-authoritative equipment requirement/swap transactions.

### 2026-12-09 — React gameplay client connected to the Go API

- Added `HttpGameGateway` as the default frontend adapter, with configurable API URL, development-only demo identity, idempotency IDs, and API-backed state load, action start/stop/settlement, and visage updates. The localStorage gateway remains available through `VITE_GAME_API_MODE=local`; added `frontend/.env.example` and Vite env typings.
- Added visible game-server error and reconnect handling in the React shell, and updated local run instructions and architecture notes. Idle settlement requests are throttled to 15 seconds while the countdown remains a client-side display; only Go settlement responses award XP or inventory.
- Verified `npm run typecheck` and `npm run build`. Browser loaded the server-backed `#play` page and successfully started a Mining idle action with the eight-hour deadline. The API ran against temporary SQLite at `/private/tmp/aetherdungeon-mvp.sqlite`. No tests were added or run.
- Not included in this playable slice: server-owned combat encounters, persistent gear/equipment swaps, persisted attribute sheet values, authentication, multiplayer, marketplace, or quest runtime. Some dashboard views remain presentation/demo content.
- Next: connect the Go combat service to validated encounter content and expose a persisted PvE encounter flow; then add server-owned gear instances and atomic equip/enhance contracts.

### 2026-12-09 — Final monster and World Boss catalog imported; Markdown reorganized

- Imported the supplied final encounter files into `data/content/`: `monsters.json` (216 monsters), `monsters.csv`, `monsters.validation.json`, canonical `world_bosses.json`, and an untouched `world_bosses.source_v1.json` snapshot. The canonical World Boss copy normalizes the export's contradictory personal-scaling/AssaultPower wording to its own fixed shared-World-HP model; the source snapshot is retained for traceability.
- Added readable encounter references under `docs/catalogue/encounters/`: `MONSTER_SYSTEM.md`, `MONSTER_CATALOG.md`, `WORLD_BOSS_SYSTEM.md`, `README.md`, and the superseded `BOSSES_LEGACY.md`. Decision 38 records the final 12-zone/216-monster and two-daily-World-Boss contract and supersedes the old 36-spawn proposal.
- Reorganized supporting Markdown into `docs/architecture/`, `docs/gameplay/`, `docs/content/`, `docs/catalogue/tables/` and `docs/catalogue/encounters/`; retained `docs/README.md`, `docs/PRD.md`, and `docs/DECISIONS.md` as stable entry points. Updated README links, generated-catalogue references and moved-document links. Extended `scripts/validate_content.py` to validate encounter counts, solo/co-op rules, World Boss tiers, no-personal-scaling invariants and link integrity.
- Verification: `python3 scripts/build_catalogue.py` completed; `python3 scripts/validate_content.py` passes with generated legacy content plus 216 final monsters and four World Bosses across five tiers. No runtime encounter loader or playtest activation is claimed yet.
- Next: add a Go content loader and deterministic encounter simulation against the final catalog, then expose server-owned encounter snapshots to the frontend.

### 2026-12-09 — PostgreSQL/GORM account-registration backbone

- Added `backend/internal/accounts/` with GORM PostgreSQL models and migrations for `accounts`, `account_credentials`, `characters`, `character_skills`, `character_inventory_stacks`, `character_attribute_tracks`, `character_active_actions`, and `idempotency_operations`.
- Added transactional account creation: normalized unique email, bcrypt password credential, one starter character, the current ten independent idle-skill rows, starter stack inventory, and all seven level-one combat-attribute rows. No credential is sent in API responses.
- Added `POST /v1/accounts`, enabled only when `AETHERDUNGEON_POSTGRES_DSN` is configured and the explicit `go run ./cmd/migrate` development migration has run; the server itself never performs DDL. When Postgres is absent, the existing SQLite demo API remains runnable and registration returns an explicit unavailable response. Registration is intentionally not represented as login/authentication: it has no session, verified email, reset flow, rate limiting, or authenticated game identity yet.
- Updated `cmd/server`, `go.mod`, `docs/architecture/BACKEND_API.md`, `README.md`, `docs/DECISIONS.md`, and this tracker with the Postgres seam, local runbook, schema boundary and unfinished work.
- Verification: strict RED→GREEN tests covered registration validation/seed state, bcrypt's UTF-8 byte limit, credential JSON non-serialization, schema coverage, request-size/single-JSON-object enforcement, and a non-leaking HTTP registration response. `GOTOOLCHAIN=local go test ./...`, `go vet ./...`, and `go build ./cmd/server ./cmd/migrate` pass. A disposable local PostgreSQL database passed the explicit GORM migration/persistence integration test, including duplicate-email mapping; a live API smoke test returned `201` and a SQL readback found the account, character and ten skill rows. The disposable databases and smoke SQLite file were removed afterward.
- Next: add login/session issuance and authenticated character middleware; migrate timestamp-settled state from the SQLite demo `GameStore` to the PostgreSQL character root before routing the frontend through accounts.

### 2026-12-09 — Character state decoupled into projections, ledgers and durable history

- Refactored the GORM `Character` model into an identity/ownership root: removed the embedded gold/message/cycle fields and added separate current-balance projections plus append-only audit data. Registration now creates `character_wallets`, `wallet_ledger_entries`, `character_inventory_stacks`, `inventory_ledger_entries`, independent skill and attribute rows, and a compact `account_created` character event in one transaction.
- Added schema-ready tables/models for unique `equipment_instances`, `character_equipment_slots`, `character_action_runs`, and aggregated `action_settlement_batches`. The action-run model holds rules/loadout snapshots and a balance version; it is the future authoritative combat snapshot boundary. No fake equipment, combat report or settlement records are created during registration.
- Kept `character_active_actions` as a hot current-action projection. It will be replaced/linked during the SQLite-to-PostgreSQL game-store migration rather than pretending the two stores are already integrated.
- Updated [BACKEND_API.md](docs/architecture/BACKEND_API.md), README, decision 39, and this tracker with the schema roles and explicit boundary between current projections, immutable ledgers, and derived combat stats.
- Verification: account unit tests, full Go suite, vet and both builds pass. A disposable PostgreSQL integration test confirmed all migrated tables plus account creation/audit state. A live registration smoke test returned `201`, and SQL readback confirmed `gold=150`, 10 skills, 3 current stacks, 3 inventory ledger rows, 7 attributes, one wallet ledger row and one event. Temporary databases/files were removed.
- Next: implement authenticated identity and migrate the timestamp-settled `GameStore` to PostgreSQL; its settlement transaction must update current projections, ledgers, action-run batches, events and idempotency atomically.

### 2026-12-09 — PostgreSQL integrity guards added to the character backbone

- Added database-backed structural integrity guards on the GORM schema: case-insensitive email uniqueness; nonnegative balance/progression/attempt checks; nonzero ledger deltas; per-character ledger operation indexes; composite ownership foreign keys for equipment slots and action settlement batches; and per-character action-run request idempotency.
- Added append-only PostgreSQL triggers for both wallet and inventory ledgers. The future game-store settlement transaction must still update projections, append ledger rows, write a settlement batch/event and save idempotency in one transaction; no runtime PostgreSQL settlement implementation is claimed.
- Expanded the disposable PostgreSQL integration test to prove the database itself rejects case-variant account duplication, a mismatched settlement owner, cross-character equipment slots, global action-request collisions, and ledger mutation attempts.
- Verification: `GOTOOLCHAIN=local go test ./...`, `go vet ./...`, and both Go command builds passed with a disposable PostgreSQL integration database. The integration run intentionally observed PostgreSQL constraint/trigger errors for invalid writes and treated them as success conditions. The temporary test database was removed afterward.
- Next remains authenticated identity plus PostgreSQL `GameStore` settlement/equipment mutations using these guards.

### 2026-12-09 — PostgreSQL state-guard review findings closed

- Closed the independent schema review's blocking persistence findings in `backend/internal/accounts/`: settlement batches now have a per-action-run sequence unique index and an append-only trigger; idempotency rows must reference a real character; and migration validates expected index, foreign-key and trigger definitions after installing them instead of trusting same-named objects.
- Wrapped GORM `AutoMigrate` and all PostgreSQL guard installation/validation in one transaction. A failed guard installation now rolls back the migration operation rather than leaving its partial upgrade committed.
- Made the PostgreSQL integration test self-provision and remove its disposable `aetherdungeon_test_*` / `aetherdungeon_accounts_test` database, rerun migration to prove repeatability, and assert duplicate settlement sequence rejection, immutable settlement rows, orphan idempotency rejection, settlement ownership, equipment ownership, case-insensitive email uniqueness, per-character action request IDs, and immutable wallet/inventory ledgers.
- Updated `docs/architecture/BACKEND_API.md` with the exact current integrity contract. The PostgreSQL runtime still does **not** implement game settlement or equipment mutation; only the persistence foundation and its database constraints exist.
- Verification: `GOTOOLCHAIN=local go test ./...`, `go vet ./...`, and `go build ./cmd/server ./cmd/migrate` all passed. The integration test created, migrated, exercised and dropped its disposable PostgreSQL database during the full suite.
- Next: implement authenticated identity and move SQLite `GameStore` mutations into a PostgreSQL transaction that updates projections, immutable ledgers, settlement batches/events and idempotency together.

### 2026-12-09 — PostgreSQL review hardening follow-up

- A second independent review found unsafe same-named index acceptance, migration races, destructive fixed-database integration setup, unscoped legacy-index deletion, and contradictory cascade-delete declarations. Fixed all in `backend/internal/accounts/`.
- `Migrate` now takes a transaction-scoped PostgreSQL advisory lock before `AutoMigrate`; required unique indexes are catalog-checked for current-schema table ownership, `indisunique`, and expected columns/expressions. A malformed same-named index now fails migration rather than silently weakening email/action/settlement idempotency.
- Legacy index cleanup now refuses to drop an index unless it belongs to its expected table. The PostgreSQL integration test now creates a UUID-named `aetherdungeon_test_*` database from the supplied connection settings and drops only that database after the test; no caller-selected database is dropped.
- Changed modeled account/character relationships to `ON DELETE RESTRICT`, matching immutable financial/action history. The integration test verifies character deletion is rejected once history exists, two independent concurrent migration callers succeed, and a tampered non-unique settlement index makes migration fail.
- Verification: `GOTOOLCHAIN=local go test ./...`, `go vet ./...`, and `go build ./cmd/server ./cmd/migrate` pass. The PostgreSQL integration test passes under the full suite using a fresh random disposable database.
- Next remains unchanged: introduce authenticated identity, then replace the SQLite `GameStore` mutation path with a PostgreSQL transaction; do not expose schema-only equipment/settlement tables as live gameplay before that runtime work exists.

### 2026-12-09 — PostgreSQL models extracted into the shared `aetherdungeon/shared` module (layout superseded by the next entry)

- The user asked to move the database models out of `backend/internal/accounts` (Go `internal` rules meant combat and other packages or repos could not import them or open the same Postgres schema) into a separate shared repo. Created `shared/` as its own Go module, `aetherdungeon/shared` (decision 40):
  - `shared/dbmodel/`: every GORM struct, moved unchanged from `accounts/models.go`, plus `All()`. `SchemaTables()` also moved here.
  - `shared/pgdb/`: `Open`/`Close`/`Ping`, `Migrate` with all integrity guards (moved from `accounts/postgres.go`), `IsUniqueViolation`, `PruneIdempotencyBefore`, and the exported `AccountEmailUniqueIndex`/`SettlementBatchUniqueIndex` names.
  - `shared/pgdb/pgtest/`: `NewDatabase`/`NewMigratedDB` disposable test databases for any service.
  - `shared/README.md` covers usage and testing.
- `backend/internal/accounts` now holds only the registration service and a slim `PostgresStore` built with `NewPostgresStore(*gorm.DB)`; `models.go` and `postgres_test.go` were removed. The schema and integrity-guard integration test moved to `shared/pgdb/migrate_integration_test.go`; the accounts integration test now covers registration only. `httpapi` uses `dbmodel.Account`; `cmd/server` opens one shared handle with `pgdb.Open`; `cmd/migrate` calls `pgdb.Migrate`. `backend/go.mod` requires `aetherdungeon/shared` through `replace aetherdungeon/shared => ../shared` (there is no git remote yet). The rebuilt `backend/server` binary includes the change.
- **Pre-existing bug found and fixed:** `Migrate` failed on every fresh database with `check constraint check_wallet_gold_nonnegative is missing or has an unexpected definition`. It compared the source text `check (gold >= 0)` with PostgreSQL's rewritten `CHECK ((gold >= 0))`. The check-constraint guards were added after the last recorded passing integration run, so that run never covered them. Migration now compares the live constraint with the definition PostgreSQL produces for the same expression on a scratch temp copy of the table. A new integration assertion verifies that a weakened same-named check (`gold >= -100`) fails migration and that a dropped check is restored.
- Verification (2026-12-09): `go vet ./...` and `go test ./...` pass in both `shared/` and `backend/`; `go build` passes for `cmd/server` and `cmd/migrate`. Against a throwaway local PostgreSQL 16 cluster (UTF-8) with `AETHERDUNGEON_TEST_POSTGRES_DSN`, `TestMigrateCreatesTheSharedSchemaWithIntegrityGuards` and `TestPostgresStorePersistsAuditableStarterState` pass. `go run ./cmd/migrate` ran twice against it and created 16 tables. Logged PostgreSQL errors in the test output are the expected rejections. No disposable databases remained; the cluster was stopped and deleted. Two earlier attempts failed only because the throwaway cluster was misconfigured (locale, then SQL_ASCII encoding), not because of the code.
- Not done: `shared/` has no git repo or remote, so the module path is still local and consumers rely on `replace`. Combat does not use Postgres yet; it can now open `pgdb` and use `dbmodel`.
- Next: unchanged (authenticated identity, then the PostgreSQL `GameStore`), now building on `shared/dbmodel` and `shared/pgdb`.

### 2026-12-09 — Shared module restructured to follow the intersoft2 `framework` pattern

- The user asked for the shared repo to behave like `~/Documents/intersoft2/framework` (decision 41, superseding 40's layout). Renamed `shared/` to `framework/` (module `framework`; `backend/go.mod` uses `replace framework => ../framework`) and mirrored that repo's structure:
  - `lib/config/db.go`: `DatabaseConf` with pool settings and `Database{MainDb, MainDbReadonly}`.
  - `lib/init/database` (`databaseinit`): `NewDatabaseClient` / `MustNewDatabaseClient`.
  - `models/gorm/client`: the process-wide primary/replica client, plus `SetTestMainDB` in `test_helper.go`.
  - `models/gorm/database`: `Main()` / `MainSlaveDB()`.
  - `models/gorm/schema/maindb/`: the 16 tables split one file per table, with pointer-receiver `TableName()`. `AccountModel` (`Create` with `ErrAccountEmailTaken`, `GetById`) and `IdempotencyOperationModel` (`PruneBefore`) use the `I<X>Model` / `New<X>ModelWithCtx` pattern. The other tables have only their structs until a service needs queries.
  - `models/gorm/schema/modelregistry`: the canonical model list. Its test fails when a maindb table is not registered.
  - `models/gorm/schemamigrate`: the former `pgdb.Migrate` and its guards, unchanged apart from the moved constants.
  - `models/gorm/gormutil`: `IsUniqueViolation` and SQLSTATE constants.
  - `models/gorm/pgtest`: disposable test databases; `NewMigratedDB` also installs the database as `database.Main()`.
  - `framework/README.md` documents usage.
- Backend: `cmd/server` connects with `databaseinit.NewDatabaseClient` (optional `AETHERDUNGEON_POSTGRES_READONLY_DSN` replica) and builds `accounts.NewPostgresStore(database.Main())`. `accounts.PostgresStore.Create` delegates to `maindb.AccountModel` and maps its email error. `cmd/migrate` uses `databaseinit` plus `schemamigrate.Migrate(ctx, database.Main())`. `accounts`/`httpapi` use `maindb` types. The `backend/server` binary was rebuilt.
- Verification (2026-12-09): `gofmt`, `go vet ./...` and `go test ./...` pass in `framework/` and `backend/`, and both commands build. On a disposable UTF-8 PostgreSQL 16 cluster:
  - `TestMigrateCreatesTheMainSchemaWithIntegrityGuards` passes, now also covering `AccountModel.Create` duplicate classification and `GetById`.
  - `TestPostgresStorePersistsAuditableStarterState` passes.
  - `cmd/migrate` ran twice and created 16 tables.
  - The rebuilt server registered an account over HTTP (201) and rejected a case-variant duplicate (409).
  - No test databases were left; the cluster was deleted.
- Not done: `framework/` has no git repo or remote. Combat still does not read PostgreSQL; it can now call `database.Main()` and `maindb` models. Unlike intersoft2, there is no report/agent database, go-zero `logx` or `schemaaudit`, because nothing here needs them yet.
- Next: unchanged (authenticated identity, then a PostgreSQL `GameStore`), with new queries added as `maindb` model methods.

### 2026-12-09 — Backend prepared to connect to Supabase PostgreSQL

- The user asked for the backend to connect to Supabase Postgres (decision 42). No Supabase project credentials were provided, so the support was built and tested locally; it has **not** been run against a real Supabase project yet.
- `framework/`:
  - `config.DatabaseConf.PreferSimpleProtocol`, passed to the GORM/pgx driver, for transaction-mode poolers.
  - All seven `jsonb` fields in `maindb` changed from `[]byte` to `json.RawMessage`. A local probe confirmed that under the simple protocol pgx sends `[]byte` as `bytea`, which fails with `invalid input syntax for type json`, while `json.RawMessage` works. Existing `[]byte(...)` assignments still compile.
  - `schemamigrate.Migrate` now enables Row Level Security on every registered table and verifies `relrowsecurity` afterwards. Supabase's Data API (anon/authenticated roles) therefore cannot read or write game tables, while the table-owner backend connection is unaffected.
  - A new integration assertion grants a Supabase-style API role full table privileges and proves it sees 0 rows in every table and cannot update accounts.
- `backend/`:
  - `internal/envfile` loads a git-ignored `backend/.env` without overriding shell variables.
  - `internal/dbconfig` builds the framework config from env vars, adding a migration-specific DSN, an optional replica, simple protocol (automatic for port 6543), and capped pool sizes (default 10 open / 5 idle). It refuses Supabase-host DSNs without `sslmode=require` or stricter, and redacts DSNs from parse errors.
  - `cmd/server` loads `.env`, connects through `dbconfig.ForServer()` and checks reachability with `SELECT 1` within 10 s. `cmd/migrate` uses `dbconfig.ForMigration()`.
  - Added `backend/.env.example`. The root `.gitignore` now ignores `.env` and `.env.*` except `.env.example`. The `backend/server` binary was rebuilt.
- Docs: Supabase section and env-variable table in `docs/architecture/BACKEND_API.md`, README run instructions, `framework/README.md`.
- Verification (2026-12-09, local PostgreSQL 16 only):
  - `go vet` and `go test` pass in both modules, including new `dbconfig` and `envfile` tests (pooler-mode detection, TLS refusal without leaking the password, migration DSN preference, pool overrides).
  - Framework and backend PostgreSQL integration tests pass under both the extended protocol and `default_query_exec_mode=simple_protocol`.
  - `cmd/migrate` ran twice from a `.env` with forced simple protocol; all 16 tables have RLS.
  - The server registered an account (201), rejected a case-variant duplicate (409), and stored the event payload as a jsonb object.
  - A Supabase-host DSN without `sslmode` was refused.
  - No pgbouncer/Supavisor was available, so pooler behaviour was approximated by pgx's simple-protocol mode. The cluster and test databases were deleted.
- Not done: no run against a real Supabase project. Certificate verification (`verify-full` with Supabase's CA) is documented but not configured. Supabase Auth and client-side Supabase access are not used.
- Next: the user fills `backend/.env` with the project's session-pooler DSN, then `go run ./cmd/migrate` and `go run ./cmd/server` are verified against Supabase. After that, the main plan is unchanged.

### 2026-12-09 — Supabase schema migrated and backend verified live

- The user put the Supabase connection details in `backend/.env`, then asked to keep only what is needed. The file now contains just `AETHERDUNGEON_POSTGRES_DSN` (session pooler, port 5432, `sslmode=require`). The anon/publishable/secret/service-role keys, JWT secret and duplicate host/user/password values were removed, because nothing in the backend or frontend reads them. The file is git-ignored and mode 600; no secret is recorded in tracking files.
- Ran `go run ./cmd/migrate` against the Supabase project (PostgreSQL 17.12) twice; both runs succeeded.
- Catalog check: all 16 game tables exist, owned by `postgres`, with RLS enabled, no policies, and no other tables in `public`.
- Smoke test inside one transaction that was rolled back, because the append-only ledgers mean committed test accounts could not be deleted:
  - registration through `accounts.Service` and `PostgresStore` succeeded, and a case-variant duplicate returned `ErrEmailTaken`;
  - with `SET LOCAL ROLE anon` and then `authenticated` (Supabase's Data API roles), 0 rows were visible across all 16 tables, and `UPDATE accounts` affected 0 rows;
  - after rollback, `accounts` has 0 rows.
- Started the rebuilt `backend/server` against Supabase: it connected, `/healthz` returned 200, and an invalid registration returned 422 without writing.
- Not done: no real account has been committed to Supabase. The Data API was checked through its database roles, not over HTTP. The credentials pasted in chat have not been rotated.
- Next: rotate the shared Supabase credentials when convenient, then continue with authenticated identity and the PostgreSQL `GameStore`.

### 2026-12-09 — micro-account: email/password registration, login and check-email

- The user asked for a registration and login module with an email-exists check, scaffolded like intersoft2 `micro-gamesdk` but without proto (decision 43). The user was unsure what account status should mean; Claude proposed `active` / `suspended` / `banned`, recorded as a proposal.
- New `micro-account/` Go service (module `micro-account`, `replace framework => ../framework`):
  - `microaccount.go` with `-f etc/micro_account.yaml` (Name, Host, Port 8790, Timeout, Session TTL 168h, CORS origins, RateLimit 20/min). Unknown YAML keys are rejected; the DSN comes from the environment or a git-ignored `.env`.
  - `internal/{config,svc,handler/account,logic/account,types,middleware,common,rest,httpx}`. Handlers parse into `types`, call `NewXxxLogic(ctx, svcCtx).Xxx(req)` and write JSON. `rest.AddRoutes` mirrors go-zero route groups with middleware.
  - Routes under `/v1/api/account`: `POST /check_email`, `/register`, `/login` (logging + per-IP rate limit), and `POST /logout`, `GET /profile` (logging + bearer auth). Also `GET /healthz`.
  - Register creates an active account and its bcrypt credential plus a session in one transaction. Login uses the same error for an unknown email and a wrong password, runs a dummy bcrypt comparison for unknown emails, and reveals a non-active status only after a correct password.
  - Errors are `{"error":{"code","message"}}`, using `framework/lib/consts/errormsg` codes; unknown errors become `system_error` without details. Request bodies are never logged.
- `framework/`:
  - `maindb.AccountSession` (`account_sessions`: SHA-256 `token_hash` with a unique index, user agent, IP, created/last-seen/expires/revoked) with `IAccountSessionModel`.
  - `AccountModel.GetByEmailWithCredential` / `ExistsByEmail` (case-insensitive) and account status constants; `Account.PasswordHash` (transient) was removed.
  - Registry entry, plus check constraints for account status, session lifetime and a 32-byte token hash.
  - The env→`DatabaseConf` helpers moved from `backend/internal/dbconfig` to `framework/lib/config`, and `backend/internal/envfile` moved to `framework/lib/envfile`, so both services share them.
- `backend/`: removed `internal/accounts` and the `/v1/accounts` endpoint. **Starter-character seeding is removed with it; nothing creates characters until a character-creation endpoint exists.** The two body-validation tests now target `/v1/game/actions/start`. `cmd/server` opens the shared PostgreSQL client only when configured; `cmd/migrate` uses the framework helpers. The binary was rebuilt.
- Docs: `micro-account/README.md` (API contract, error codes, status, security notes), `framework/README.md`, `docs/architecture/BACKEND_API.md`, `README.md`, decisions 39 (marked partly superseded) and 43.
- Verification (2026-12-09):
  - `gofmt`, `go vet`, `go test` pass in all three modules. New unit tests cover email/password validation, token generation and bearer parsing, the rate limiter, config loading, and error mapping that never leaks internal errors.
  - Local PostgreSQL 16, extended and simple-protocol modes: the framework session/account test and the micro-account HTTP flow pass. The flow covers check_email, weak password, register, case-variant duplicate, bad logins, login, profile, logout of one session only, and suspension blocking live tokens and login without leaking status on a wrong password; a separate test proves the 429 limit.
  - The built service binary, run with `.env` and YAML, worked end to end with the CORS header present and no password text in logs.
  - Supabase: `cmd/migrate` added `account_sessions` and the checks (17/17 tables with RLS). A live smoke test passed (check_email false → register → duplicate 409 → login 200 → profile 200 → logout → 401), and the smoke account, credential and sessions were deleted, leaving 0 accounts.
- Not done: email verification, password reset/change, session listing, admin status changes, proxy-aware client IP, a distributed rate limit, a character-creation endpoint, and use of micro-account sessions in the game API. The frontend is not wired to micro-account.
- Next: character creation for logged-in accounts, then game-API authentication with these sessions.

### 2026-12-09 — micro-account: server separated from route table

- The user asked not to mix the server with the router, keeping routes separate. Following go-zero/micro-gamesdk:
  - New `internal/rest.Server` owns the `ServeMux`, the `http.Server` (timeouts from `RestConf`), CORS (`rest.WithCors` run option, which now answers preflight for every path), and SIGINT/SIGTERM graceful shutdown.
  - Routes are added with `server.AddRoutes(rest.WithMiddlewares(ms, routes...), rest.WithPrefix(p))`.
  - `internal/handler/routes.go` now only declares route groups (health; rate-limited check_email/login/register; authenticated logout/profile), with a `HealthHandler`.
  - `microaccount.go` is reduced to: load `.env` and config → connect database → `svc.NewServiceContext` → `rest.MustNewServer` → `handler.RegisterHandlers` → `server.Start()`.
  - `config.Config` embeds `rest.RestConf` inline (YAML keys unchanged), with `config.MustLoad`. Database setup moved to `svc.MustConnectDatabase`.
  - Removed `middleware/cors_middleware.go` and the old `rest.AddRoutes(mux, ...)`.
- Verification (2026-12-09): `gofmt`, `go vet`, `go test ./...` pass, including new `rest` tests (prefix, middleware order, CORS preflight, disallowed origin, conf validation). The HTTP integration tests pass on local PostgreSQL 16. The rebuilt binary served health, CORS preflight (204 with allow-origin), register, check_email, login, profile, logout → 401, and exited 0 on SIGTERM. API behaviour is unchanged, so Supabase was not re-run.
- Next: unchanged (character creation, then game-API authentication with micro-account sessions).

### 2026-12-09 — Account routes moved into backend; micro-account removed

- The user said they don't need `micro-account` and asked for the routes in `backend/` (decision 44).
- Moved into `backend/internal/`: `rest` (Server + route groups), `httpx`, `common`, `middleware` (logging, rate limit, bearer auth, new `RequireMiddleware`), `types`, `logic/account`, `handler/account`, `config`, `svc`. Imports were rewritten to `aetherdungeon/backend/...`. `micro-account/`, including its `.env`, was deleted.
- The backend now uses the same server/route split:
  - `cmd/server/main.go`: load `.env` and `etc/backend.yaml` → open the SQLite game store → `svc.ConnectDatabase()` (optional PostgreSQL) → `svc.NewServiceContext` → `rest.MustNewServer(..., rest.WithCors(...))` → `handler.RegisterHandlers` → `server.Start()`.
  - `internal/handler/routes.go` is the only route table: `/healthz`, `/readyz`; account groups under `/v1/api/account`; game routes under `/v1` (`game/state`, `game/actions/start|stop|settle`, `PATCH profile/visage`) with request logging.
  - Game handlers moved from `internal/httpapi` (deleted) into `internal/handler/game` as `XxxHandler(svcCtx)`. Paths, the 1 MiB body limit and the `invalid_request` / `unknown_skill` / `internal_error` responses are unchanged for the frontend. A double error write on an invalid start/visage body was fixed in passing.
  - CORS now allows `Authorization`, `Idempotency-Key`, `X-Player-ID` and `GET/POST/PATCH/OPTIONS`.
- Config: new `backend/etc/backend.yaml` (port 8787, timeout, `GameDatabase` path, session TTL, CORS, rate limit) replaces the `AETHERDUNGEON_ADDR` / `AETHERDUNGEON_DB` env vars. The DSN stays in `.env`. Without a DSN the game routes work and the account routes answer 503 `service_unavailable` (new `errormsg.ErrServiceUnavailable` in framework).
- `go.mod` gains direct `yaml.v3`, `x/crypto`, `uuid` and `gorm` requirements, added offline.
- Docs: `docs/architecture/BACKEND_API.md` (layout, config, account endpoint contract, error codes, status, security notes), `README.md`, decisions 39/43 annotated and 44 added.
- Verification (2026-12-09):
  - `gofmt`, `go vet`, `go test ./...` pass in backend, including new route-table tests: game flow, malformed bodies, the account 503 without Postgres, and CORS preflight with game headers.
  - On local PostgreSQL 16, extended and simple-protocol modes, the framework suites and the backend account flow/rate-limit tests pass.
  - The rebuilt binary on port 18787 (8787 was taken by an older `go run` backend the user started at 12:58, which was left running) served healthz, readyz, game state/start, CORS preflight 204, register → check_email true → login → profile → logout → 401, and exited 0 on SIGTERM, with no password text in logs. Without a DSN, game was 200 and check_email 503.
  - Supabase: the same account flow passed (check_email false → register → duplicate 409 → login → profile → logout → 401), and the smoke account was deleted (0 accounts, 0 sessions). The schema was unchanged, so no migration was run.
- Not done: the frontend is not wired to the account routes; game routes still use `X-Player-ID`. The running old backend on 8787 needs a restart to serve the account routes.
- Next: character creation for logged-in accounts, then game-route authentication with account sessions.

### 2026-12-09 — Characters and battle endpoints on the combat system

- The user asked to study the repo docs and create battle endpoints following the combat system, mocking or migrating player attributes/stats and monsters (decision 45).
- Studied: README, PROGRESS, docs/README, PRD, DECISIONS, COMBAT_SYSTEM_DESIGN, MONSTER_SYSTEM, encounters README, `data/content/monsters.json` (216 monsters, 13 abilities in use, no DoT, no monster crits), `xp_curve.json`, the `combat` package and the maindb schema (`character_attribute_tracks` already existed).
- `framework/`:
  - New `maindb.CharacterBattle` (`character_battles`): seed, outcome, duration, HP left, XP/mastery XP, loadout and attribute snapshots, combat and monster balance versions, a unique `(character_id, request_id)` and a recent-first index. Registered and FK'd to characters (RESTRICT).
  - Check constraints `check_character_battle_outcome` and `check_character_battle_values` (won ⇔ monster at 0 HP, lost ⇔ player at 0 HP, no XP unless won); the unique index is verified by migration.
  - Models: `CharacterModel` (CreateForAccount locks the account row; one character per account), `CharacterAttributeModel` (ListForUpdate, SaveProgress), `CharacterBattleModel`, `CharacterEventModel`.
  - New errormsg codes for characters and battles.
- `backend/`:
  - `internal/combat/monster.go`: `MonsterProfile`, the 13-ability library with tunable effect numbers (`MonsterAbilityTuning`), `ValidateMonster` (effect text must match the library), and `SimulateMonsterEncounter` (zone K mitigation, cooldown/initial-delay specials, shield absorption, timed buffs and debuffs, phase rules, timeout).
  - `internal/content`: loads `monsters.json` (fractions converted to percentages) and `xp_curve.json`, and validates every monster at start-up.
  - Logic and handlers: `character` (create, info) and `battle` (zones, monsters, fight, history).
  - Routes under `/v1/api/character` and `/v1/api/battle` (logging, database-required and bearer auth). `etc/backend.yaml` gains a `Battle` section; `AccountDBMiddleware` was renamed `DatabaseMiddleware`.
- Docs: BACKEND_API (character and battle routes, fight rules, errors, config), COMBAT_SYSTEM_DESIGN, PRD, README, framework README, decision 45.
- Verification (2026-12-09):
  - `gofmt`, `go vet` and the unit tests pass in framework and backend. They cover determinism, HP bookkeeping, special-skill timing, shield absorption, enrage, timeout, the evasion cap, rejection of unknown or changed abilities, catalog and XP-curve loading, name and loadout rules, and the active-zone filter.
  - A probe simulation (not a balance validation): a level-1 character with no gear beats all 12 Hearthmeadow normals in 12–21s and loses to its elites, bosses and every zone-2 monster. At Strength/Vitality 20 it still loses to elites and bosses and wins only some zone-2 normals.
  - Local PostgreSQL 16, extended and simple-protocol, with `-race`: the framework character/battle integration test passes, and the HTTP flow passes (no character → 404, create/duplicate/invalid, zones, inactive zone, invalid fights, win with 15/5 XP split, `battle_in_progress`, identical replay with no extra XP, request conflict, Strength level 2 after 7 wins, boss loss, history, rows and events).
  - The built binary on port 18787: two simultaneous fights gave one fight and one `battle_in_progress`; responses are about 5.5 KB; no error logs.
  - Supabase: migration added `character_battles` (18/18 tables with RLS) with its checks and FK. A live smoke test through the restarted backend on 8787 passed (create → monsters → fight won → replay → `battle_in_progress` → history → info XP), and all smoke rows were deleted (0 accounts/characters/battles/events).
- Not done: gear and stat bonuses, food and HP between fights, loot drops, the long Farm loop, party scaling, World Bosses, balance simulations, and frontend wiring. Game routes still use `X-Player-ID`.
- The backend was restarted in a new terminal tab (the earlier tab was closed) so it serves the new routes.

### 2026-12-09 — Split the workspace into four repositories

- The user asked to restructure the project into separate GitHub repositories: frontend and backend each with their own CI/CD, framework as a third code repository, and everything else (docs, Markdown, business and system material, no logic) in an `ad-system` repository. The user chose `ad-*` names, private repositories, logging in with the `gh` CLI, and keeping the Python content tools and legacy prototype in ad-system (decision 46).
- Moves: `frontend/` → `ad-frontend/`, `backend/` → `ad-backend/`, `framework/` → `ad-framework/`; `docs/`, `data/`, `README.md`, `PROGRESS.md` and `AGENTS.md` → `ad-system/`, `scripts/` → `ad-system/tools/`, `prototype/` and `tests/` → `ad-system/legacy/`, `.runtime/` → `ad-system/.runtime/`. Removed the empty `frontend/untitled folder`, the built `backend/server` binary, `.DS_Store` files and Python caches. A snapshot of the pre-move folder (without `node_modules`, `dist` and the binary) was kept outside the project for the session.
- Go modules: `framework` → `github.com/<owner>/ad-framework`, `aetherdungeon/backend` → `github.com/<owner>/ad-backend`. All imports were rewritten. ad-backend now requires ad-framework `v0.1.0` instead of `replace => ../framework`. A workspace `go.work` (template in `tools/workspace/go.work`) uses the local ad-framework; it also pins `v0.1.0` to the local folder, because Go otherwise tries to fetch that version's go.mod from GitHub.
- Content path: the backend reads `../ad-system/data/content` (`Battle.ContentDir`), and the new `AETHERDUNGEON_CONTENT_DIR` env var overrides it. Tests locate the content through the new `internal/testenv` package.
- Legacy prototype: `game.py`/`combat.py` resolve paths from the ad-system root; run it with `cd legacy && python3 -m prototype.server`.
- CI, one GitHub Actions workflow per repository:
  - ad-framework: gofmt, vet, `go test -race` against PostgreSQL 16 in extended and simple-protocol modes.
  - ad-backend: checks out ad-system's `data/content` next to itself, fetches the private framework with `AD_READ_TOKEN`, runs gofmt, vet and `go test -race` against PostgreSQL 16, and uploads a Linux `server`/`migrate`/`etc` artifact on pushes to `main`.
  - ad-frontend: `npm ci`, typecheck, build, `dist` artifact.
  - ad-system: content and link validator, legacy tests.
  - There is no deployment step yet, because no hosting target has been chosen.
- Docs: a README "Repositories" section (layout, clone steps, framework release flow, CI secret), per-repo READMEs and AGENTS.md files pointing to ad-system, a workspace-root AGENTS.md, updated paths in current docs (README, docs/README, BACKEND_API, FRONTEND_ARCHITECTURE, COMBAT_SYSTEM_DESIGN, COMBAT_STATS, QUESTS), and decision 46. Historical entries in this file and the decision log keep their original paths.
- Stopped the user's backend and Vite dev servers, which were running from the old paths.
- Verification: see the handoff above. Each repository was initialised on `main`. A staged-content scan found no `.env` files, binaries or `node_modules`, and none of the real Supabase project reference or password; only fake fixtures in `postgres_env_test.go` matched credential patterns.
- **Published (same day):** after the user logged in to the `gh` CLI as `joosejunsheng`, the owner placeholder was replaced everywhere and each repository was committed and pushed as a private repository: [ad-system](https://github.com/joosejunsheng/ad-system), [ad-framework](https://github.com/joosejunsheng/ad-framework) (tag `v0.1.0`), [ad-backend](https://github.com/joosejunsheng/ad-backend), [ad-frontend](https://github.com/joosejunsheng/ad-frontend).
- ad-backend now requires `github.com/joosejunsheng/ad-framework v0.1.0` with its checksum in `go.sum`. Without `go.work` it builds and passes `go vet` and `go test ./...` against the published tag; with `go.work` it uses the local checkout.
- `go mod tidy` pulled `github.com/rogpeppe/go-internal` v1.16.0 for a test-only dependency, which raised the module to `go 1.25`. That was reverted to `go 1.24` with go-internal pinned to v1.14.1.
- Mistake: while doing this, `go clean -modcache` wiped the user's Go module cache. It was restored through `https://proxy.golang.org`. The user's global `GOPROXY=direct` was left unchanged; with it, `gopkg.in` downloads failed with HTTP 502 at the time. Local private-module fetches need `GOPRIVATE=github.com/joosejunsheng/*`.
- CI first runs:
  - ad-system and ad-frontend passed.
  - ad-framework first failed because the workflow pointed its tests at the admin `postgres` database, which `pgtest` refuses. With a dedicated `aetherdungeon_it` database it passed in both protocol modes.
  - ad-backend failed at the ad-system checkout because the `AD_READ_TOKEN` secret did not exist.
- **CI/CD removed (same day):** the user then said no CI/CD is needed for now, only local builds. The `.github/workflows` files were deleted from all four repositories, the READMEs now list each repository's local check instead, and decision 46 was revised. No GitHub token or secret is needed.

### 2026-12-14 — Frontend play entry and combat-status correction

- Authentication now sends a signed-in character directly to the canonical `/play` route instead of leaving the landing page active. Legacy `#play` links still open the playable application.
- API mode no longer starts or settles the old generic `game/actions` idle loop from the dashboard. This removes the misleading client-visible Combat XP/progress stream; authoritative XP comes from the combat endpoints only.
- The Sanctuary action now says **Open Live Combat** and opens the actual combat console rather than starting the legacy dummy combat loop. Non-wired dashboard progress is static in API mode.
- Manual Fight now shows an in-progress state until its server completion time. When it completes, the UI refreshes history, shows the battle result, and emits a real activity entry. Stopping a Farm emits its settled wins/gold/loot summary into Activity; the prior Activity Log dummy entries were removed.
- A blank Combat view was reproduced in a real local browser session: an idle/no-Farm status response can omit `feed`, while the UI dereferenced it. The view now safely treats an absent Farm feed as empty; opening Live Combat was re-verified against the local API after the fix.
- Frontend verification: `npm test`, `npm run typecheck`, and `npm run build` pass.

### 2026-12-14 — Farm-only Combat surface and starter healing

- **Player surface:** the React live-combat page is now named **Combat** and exposes no manual Fight, preview, attack-buff, or manual-battle-history controls. It starts/stops only automatic Combat runs. The prior “Farm” is now a backend/API implementation term rather than the player-facing label.
- **Live run:** active Combat shows separate server-timestamp-derived progress bars for the complete run and the current monster, including progress, elapsed time, remaining time, expected encounter end, monster tier, and completed-kill count. It polls server Farm status every five seconds; the one-second visual clock does not settle rewards.
- **Healing and stopping:** new characters receive `potion_02 ×3` and a 50% automatic-heal loadout. Existing characters receive the same kit once when they first call Farm status/start. It is not re-credited on every run, avoiding unlimited inventory inflation. The server still freezes the loadout at start and ends Combat on unsustainable defeat, manual stop, or elapsed limit.
- **Settlement reporting:** stopped/completed Combat opens a settlement modal. Durable Combat History and in-session Activity Log entries both reopen that same modal. Activity Log is a transient UI feed for this session; Combat History is the durable backend record. Manual history is absent from the player UI.
- **Verification:** frontend `npm test`, `npm run typecheck`, and `npm run build` pass. A local browser session verified starter-kit grant (0 → 3 potions after backend restart), start Combat, both timing bars with a real Crow encounter, stop/settle modal, and reopening that modal from Combat History. The focused backend Farm handler test executed the new starter-kit assertions and all run requests but still fails during disposable PostgreSQL database teardown with `SQLSTATE 57014` statement timeout; that cleanup issue remains open.

### 2026-12-14 — Combat live arena and durable run detail

- **Live presentation:** retained the two-second respawn rule but renamed the no-current-encounter state to “Looking for the next monster.” Combat progress is now recalculated every 100ms for smooth bars while the authoritative server state is polled every three seconds. The active encounter includes a clearly-labelled visual VS arena showing changing player/monster HP and automatic-healing visual feedback; rewards and outcomes remain server-authoritative.
- **Reports:** a settlement popup now shows loot, healing consumed, and a grouped monster-defeat list. Farm history resolves the owner-scoped detail endpoint before opening the popup. The backend persists aggregate monster-kill counts in newly settled run rewards and reconstructs them deterministically from the frozen encounter plan for older runs, so old and new history reports both identify defeated monsters.
- **Verification:** backend game/battle package tests, `go vet`, and build passed; frontend tests, typecheck, and production build passed. Browser verification displayed live VS health/progress for a Hare and opened a durable history report showing `Hare ×1`. The temporary backend server used for the browser check was terminated; port 8787 is not running.

### 2026-12-14 — Persistent HP between completed Combat monsters

- Added a separate carried-HP Farm simulation path while preserving legacy full-health `Advance` behavior for existing engine callers. Active Combat settlement now persists player HP in the compact pending Farm state and begins the next monster from that exact HP; automatic healing remains part of the same frozen deterministic simulation. Farm status returns `currentPlayerHp`, and the UI displays carried HP during both a current encounter and the two-second “Looking for the next monster” phase.
- Added a red/green engine regression test proving that a multi-kill Farm path carries damage forward instead of starting each monster at maximum HP. Backend combat/game tests, build, frontend tests, typecheck, and production build pass. Live hit-by-hit state remains a later slice; this change reports authoritative HP only after completed encounters are settled.

### 2026-12-14 — Deterministic live Combat timeline

- Farm status now returns the frozen current encounter’s deterministic attack-event timeline, including attack-speed timestamps, actual HP after each hit, actual automatic-heal effects, and HP maxima. The Combat VS panel consumes that event timeline rather than invented phase-based damage, and displays reserved/remaining Restore Potions during a run. Terminal status refreshes durable Combat History automatically so a defeated/finished run appears without a manual page refresh.

### 2026-12-15 — Equipment-crafting policy and Field Gear implementation

- **Decision 80:** recorded the durable hierarchy in `docs/gameplay/EQUIPMENT_CRAFTING.md`: early Field Gear is a fallback below average same-tier monster gear; tiers 7–14 Specialist Crafting will consume elite patterns and salvage essence; tiers 15–20 Masterwork Crafting will consume boss blueprints/components and high-tier materials; later recrafting is bounded and non-destructive. Monster uniques remain uncraftable chase items.
- **Backend:** added an equipment recipe catalogue that exposes only the 28 existing tier-1/tier-2 recipe-source equipment templates. New authenticated routes are `GET /v1/api/character/recipes/equipment` and `POST /v1/api/character/recipes/equipment/craft`. Craft requests accept only recipe ID, quantity and request ID; action/combat locks, active battle/Farm rejection, Crafting-level/material validation, immutable-ledger debits, equipment-instance creation and owner-scoped idempotency occur in one transaction. Each result is a durable bound unique instance, never a stack.
- **Field rolls:** use the disclosed template minimum and grey quality with a deliberately limited valid line package. Weapons retain one weighted attribute and no offense lines; armour/accessories retain the smallest valid defensive package. Existing monster roll packages remain stronger on average, and existing owned items/frozen runs are untouched.
- **Frontend:** Inventory now has a Field Gear panel above consumable recipes. It reads the canonical equipment recipe projection, submits only the server-authorized body, displays the exact server-created instances, refreshes game state and asks Inventory to re-read equipment. It never makes a local roll.
- **Tests and verification:** watched new backend catalogue/field-roll/field-instance tests fail before implementation, then pass. `ad-backend`: focused packages, `go test ./...`, `go vet ./...`, `go build ./...`, `git diff --check` passed. `ad-frontend`: new request-contract test, `npm test` (29 passing), typecheck, build and diff check passed. `ad-system`: catalogue generator and validator passed. PostgreSQL HTTP integration tests are present but skipped because `AETHERDUNGEON_TEST_POSTGRES_DSN` remains unset; no real database mutation was performed.
- **Remaining:** Specialist Crafting, Masterwork Crafting, equipment salvage and bounded recrafting are intentionally not exposed yet; they require their pattern/blueprint/component content and disposable-PostgreSQL integration verification before release.

### 2026-12-17 — Sanctuary routes and Inventory/Workshop separation

- **Sanctuary:** replaced the fabricated idle-loop/combat-stage card with a route board. Its four preparation cards now navigate to the real Combat, Inventory, Workshop, and Skills views; none silently starts an activity. The live Farm status banner remains server-backed, and the Daily Realm Bounties and World Boss sections were retained but their calls to action now route to the appropriate game surface instead of triggering the legacy local task loop.
- **Inventory:** separated equipment/loadout from carried items. API-mode Inventory now provides an explicit equipped-slot ledger, server-health display, searchable/filterable satchel (Gear / Consumables / Materials), and the existing server-authoritative inspect/equip/use/sell flows. Crafting controls no longer appear below the inventory.
- **Workshop:** added a dedicated sidebar destination for Smelting, Field Gear crafting, and consumable crafting, and rewired Combat's preparation shortcut to it.
- **Frontend verification:** `npm run typecheck`, `npm test` (34/34), and `npm run build` passed. A local Vite UI check confirmed the Sanctuary has four route cards and that its Workshop action opens the new Workshop with Smelting present. The UI server used for the check is temporary; authenticated server-inventory visual QA still requires a local backend/account.

## How to maintain this file

1. Before work, review the current handoff and relevant requirements. Mark only the task actually being worked on as `in_progress`.
2. After meaningful work, update task status and append a dated entry with changes, file paths, verification results, and remaining work.
3. Update the handoff so another session can continue without reconstructing the chat.
4. If scope changes, update the README and decision log. Keep completed history; explain superseded decisions instead of erasing them.
5. Do not record secrets, credentials, or personal account data. Do not mark generated proposals as implemented features.
