# Tier 3–6 crafting balance verification — 2026-12-20

## Result

No new entry matchup crosses the 85% win ceiling. Ordinary mixed crafting produces no win-rate increases: 119/120 rows are identical, and Mossback dagger changes from 18.3% to 18.2% due to an existing tier-2 replacement. With all new crafted non-base lines granted their stored maximum and +5% Starweaving damage on both sides, the largest increase is 3.5 percentage points (Pale Regent axe, 48.4% → 51.9%). No boss or dropped-gear stats were changed.

This is a scoped regression check, not a claim that the existing boss balance universally passes. Existing outliers remain; the baseline uses a smaller gear-selection budget than the original 10,000-fight tuning audit.

## Method

- 24 bosses × sword, axe, dagger, bow and staff: 120 matchups.
- Existing committed boss preparation levels; identical attributes, Vitality emblem routing, food, 30-heal cap and 300-second timer before/after.
- Baseline excludes newly enabled crafts. It uses 32 real rolls per dropped template and a bounded 64-seed independent gear-selection search. Current-zone boss drops are excluded.
- Every wearable tier 1–6 crafted template and every allowed attribute choice is considered. Crafting/gathering time and regional material access are deliberately ignored, giving crafting an optimistic availability bound.
- Compare baseline, mixed gear, fully crafted gear, baseline with +5% Starweaving, and enhanced mixed gear with the same +5% Starweaving. Each final scenario uses 1,000 heldout fights: 600,000 heldout fights total.
- Mixed and fully crafted sets use the existing bounded stat-objective optimizer. Mixed substitutions that lose more on a separate 128-seed calibration bank are discarded. Heldout results never select equipment.
- Enhancement stress grants every new crafted attribute/defensive line its stored maximum without charging attempts, resources or skill. Base lines remain fixed as in the runtime field profile. It is an optimistic cap test, not a claim that all such outcomes are ordinarily reachable.
- Regression gates: no gain over five percentage points and no newly crossing 85% in either before/after comparison. These are implementation regression thresholds, not new approved global boss-balance targets.

The optimizer is bounded, not exhaustive. This does not certify all levels, emblem choices, elixirs, Farm sustain or the acquisition economy. Fully crafted gear is deliberately weaker than established dropped sets and becomes obsolete later. The test assumes the existing rule that two rings use different templates.

## Corrections made before activation

Simply enabling the old catalogue equip levels (6/9/12/16) made Mossback a 100% win for every style. The newly activated recipe templates now require combat levels 24/28/32/37, independently of Crafting unlocks 6/9/12/16. Extending selection to starter tiers also raised early boss wins materially, so tiers 1–2 retain their original deterministic attribute. Tiers 3–6 receive the new choice and exact server-owned preview.

Recipe unlocks are automatic at Crafting level. The generator and canonical JSON were reconciled by targeted edits, preserving unrelated equipment art and monster-tuning changes rather than regenerating the whole catalogue.

## Reproduce

From `ad-backend`:

```sh
AETHERDUNGEON_CRAFT_AUDIT=/tmp/crafting-boss-stress.json go test ./internal/balanceaudit -run '^TestCraftingBossRegression$' -v
```

[Compressed per-matchup results](../../tools/plans/crafting_balance_2026_12_20.json.gz) retain seed-index win witnesses, confidence intervals, food use and encounter durations. The test uses the canonical content and runtime combat engine, with deterministic heldout and calibration banks.

## Functional verification

- Go crafting/content/gear tests and vet pass. PostgreSQL crafting and HTTP tests pass against a disposable local cluster, including selected tier-six output, illegal attributes, atomic debit, no Crafting XP, combat locks and replay.
- Frontend production build and both crafting payload tests pass. All compatible choices across all 84 active recipes create valid durable rolls in the unit test.
- Full frontend suite: 197/199 pass; two unrelated art tests fail because SVG masters were removed during existing art work. Existing bundle warnings remain.
- Full content validator stops on the pre-existing `docs/art/equipment/TRACKER.md` link to missing `svg/gear_sword_01.svg`. Do not report that validator as passing.
- No schema migration, live-player mutation, deployment or service restart. Browser visual verification and playtest acquisition pacing remain follow-up work.
