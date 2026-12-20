# Current asset, API and documentation cleanup

## Result

Removed 7,535 obsolete or redundant files totalling 1,588.93 MiB before replacement-export size differences (about 1.55 GiB). The frontend item asset tree is now about 19 MiB. These are working-tree savings; Git history still contains the old objects. No history rewrite or deployment was performed.

The [per-file asset audit](cleanup-assets.json) records each removed path, replacement or current identity manifest, reason and previous size. Current full-resolution PNG masters remain: 528 equipment, 241 items and 220 monsters. Runtime uses one 256px WebP per identity. Directly used brand/resource PNGs and current landscape/visage masters remain. Removed material includes duplicate runtime PNGs, replaced SVGs, old scaled exports, retired identities, previous Worldbreaker versions, preview packages and superseded screenshots. Exact current generation prompts and provenance are retained.

The frontend exporter derives WebP with cwebp quality 85 and 256px width, checks exact canonical coverage and refuses unexpected runtime files. The existing format-aware image loader and its tests are included in the cleanup integration so production requests only available WebPs. The current format map excludes retired potion prototypes. SVG validator tests use explicit safe fixtures rather than deleted art.

## Endpoint decisions

| Route | Decision and evidence |
|---|---|
| GET/PUT /v1/api/character/food-loadout | Removed. Uncalled food-only wrappers around the generalized healing loadout; client uses healing-consumable-loadout. |
| GET /v1/api/character/food-options | Removed. Superseded food-only filter; client uses healing-consumable-options. |
| healing-consumable-loadout/options | Retained and tested with canonical food/potions, stock and frozen Farm behavior. |
| battle/fight, preview, monsters | Retained. Supported manual-fight/replay and test contracts; absence from the main UI alone does not establish obsolescence. |
| recipes/consumables and /craft | Retained. Historical owner-scoped crafting replay and contract tests remain; timed Alchemy replacement does not justify deleting persisted replay behavior during asset cleanup. |
| account/check_email and profile | Retained. Browser identity probe, account workflows and tests still use them. |
| actions/settle, Farm detail/history, potions/use | Retained. Actual client callers exist. |
| health/readiness | Retained. Operational consumers, not player navigation. |

Removed route handlers, forwarding logic and obsolete HTTP aliases. The FoodLoadout struct and persisted loadout table remain because frozen Farm snapshots/current healing still use them. No schema migration is required. Regression coverage asserts old aliases return 404 while replacement routes remain registered; integration tests exercise the generalized API and snapshot compatibility.

## Documents

[Replacement map](document-replacements.json) lists removed specifications and their current destinations. Starweaving has one nine-tree contract; obsolete combat formulas, old World Boss schedule tables and completed art-batch reports are removed. PRD, development plan, current decisions, Farm progress, equipment acquisition, balance status and art guides now describe the current system. PROGRESS is a current handoff instead of competing historical feature states. AGENTS directs future work to current documents and Git for history. Old generated boss/constellation document emission is disabled without regenerating canonical gameplay content.

Current evidence for crafting tiers 1–6 and tiers 7–20 is retained because coverage differs. Current unimplemented World Boss, story, quest, social and future-power requirements are retained explicitly as future scope. Supplied canonical data filenames containing v1 are not deleted merely for their names.

## Verification

- All 205 frontend tests passed, including export preflight, direct WebP selection, canonical identity and SVG validation fixtures.
- Frontend production build passed; the existing dynamic-import warning remains. An initial build overlapped concurrent landing-page edits and could not find HomePage; the completed workspace build passed afterward.
- All three art export checks passed: 528 equipment, 241 items, 220 monsters. All 989 WebPs decoded with dwebp.
- All three source coverage/integrity validators passed. Painted-monster provenance/integrity check passed for 220; resource actor/gear check passed for 68 with protected Willow/Birch unchanged. Cached alpha evidence is reused only for identical source hashes.
- Handler/character/type Go tests passed. Seven selected route/healing/Farm/region-chain tests passed against a fresh disposable UTF-8 PostgreSQL cluster, which was stopped afterward. No live account/database was used.
- All current Markdown file links resolve.
- Full content validation now passes the former stale artwork-link stage but fails the existing sell-price key-set assertion (`tools/validate_content.py`: every stack item needs a sell price). Canonical economy data and validator logic were not changed by this cleanup; that separate mismatch remains open.
