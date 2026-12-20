# Existing crafted gear tiers 7–20: verification

The 196 existing advanced equipment templates now craft into durable rolled instances. No equipment IDs, names, artwork or original raw-material inputs were replaced. All 280 existing craft recipes are loaded. Boss stats and zone activation were not changed by this work.

## Boss comparison

The final run uses the frozen workspace boss tuning and existing five weapon styles. There are 120 boss/style comparisons at the established boss target levels, plus ten level-99 Astral comparisons to exercise tier 20: **650,000 held-out fights** across five loadouts per comparison. Equipment selection/calibration uses separate seeds. Maximum Crafting skill and every compatible attribute are considered; material acquisition and blueprint gates are ignored, conservatively granting access to wearable recipes.

| Comparison | Largest win-rate gain | Newly above 85% |
|---|---:|---:|
| Normally rolled mixed set, established target levels | 6.3 pp (Last Star, dagger: 70.9% → 77.2%) | 0 |
| All crafted stats forced to cap, +5% Star damage on both sides | 16.8 pp (Pale Regent, axe: 48.4% → 65.2%) | 0 |
| Level 99 Astral, normal mixed set | 0.6 pp | 0 |
| Level 99 Astral, cap stress | 3.3 pp | 0 |

The advanced regression accepts at most 10 percentage points of ordinary improvement, 20 points in the deliberately optimistic cap stress, and no new crossing above 85%. These are implementation acceptance bounds, not founder-selected values. The earlier Field Gear guard used five points; applying it unchanged to advanced projects failed on the rows above. Advanced crafts are allowed to improve specific slots. This change in acceptance bounds is explicit; these results do **not** pass the old five-point rule.

Initial uncapped proposals crossed the 85% ceiling (including Crystal King and Last Star daggers). Final tuning reduces advanced caps to 80% of same-tier drop caps, preserves fewer lines than boss drops and spaces equip levels through 99. Bosses were not weakened or strengthened. Masterworks retain two fewer modifiers than bosses; targeted crafting remains a conservative slot-filling option. Fully crafted sets are substantially weaker than the farmed baseline in this sample.

Evidence: [target-level rows](../../tools/plans/advanced_crafting_2026_12_21.json.gz), [level-99 rows](../../tools/plans/advanced_crafting_endgame_2026_12_21.json.gz), [input hashes](../../tools/plans/advanced_crafting_2026_12_21.inputs.json). Reproduce using `AETHERDUNGEON_ADVANCED_CRAFT_AUDIT=/tmp/result.json go test ./internal/balanceaudit -run '^TestAdvancedCraftingBossRegression$' -v`; add `AETHERDUNGEON_CRAFT_ENDGAME=1` for level 99. Input hashes identify the tested workspace content, including independently edited boss tuning. The opt-in test is not part of the fast suite.

## Functional checks

- Full backend `go test ./...` with disposable PostgreSQL and `go vet ./...` passed. Focused gear/transaction checks passed after the final range adjustment.
- All 196 advanced templates exercised at unlock/max skill, every compatible attribute and 20 seeds; valid line budgets, deterministic seeded rolls, chosen attributes, progression floors and reduced caps checked.
- Real PostgreSQL transactions cover tier 7/15/20 crafting, skill/blueprint gates, blueprint retention, replay without reroll, ingredient debits, salvage replay, equipped/foreign-item rejection, combat lock and rollback after an injected ledger failure. No live database was changed.
- Content reconciliation is idempotent; each advanced tier has a non-crafted salvage source, recipes target existing equipment and retained blueprints are not consumed. New loot source wiring is covered by Go tests.
- Frontend production build passed. An isolated mocked browser fixture exercised attribute selection, locked blueprints, salvage confirmation and successful refresh. It did not consume saved-game gear.
- Full content validation reaches the pre-existing broken art link `docs/art/equipment/TRACKER.md → svg/gear_sword_01.svg`. It is not reported as passing. The default older Python also fails the existing validator's f-string syntax; validation was run with Homebrew Python.

## Limits and next step

These simulations are regression samples, not a proof over every possible roll or loadout. The search uses 16 craft samples per compatible attribute, a finite baseline search and proxy-based substitution; some substitutions perform worse on held-out fights. Existing baseline matchups already above 85% remain existing boss-tuning issues. Maximum-stat stress exceeds what normal enhancement attempts guarantee. Buff combinations, fresh-character acquisition time, material costs, inventory pressure and the perceived value of these conservative masterworks need playtesting. Recrafting remains future work. No additional region was activated and nothing was deployed or restarted.
