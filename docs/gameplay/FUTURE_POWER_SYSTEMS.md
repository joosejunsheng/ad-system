# Future Power Systems: Equipment Potential and Pets

**Status:** specification only. Neither system is implemented or active in balance.

## Purpose

Bosses are intended to remain preparation encounters: current prepared entry builds should not clear them automatically, while future progression gives players ways to raise success. These systems must **add choices without erasing the gear chase, the boss failure state, or the frozen-run contract**.

The pending legal rolled-loadout frontier audit is the release gate for all numeric values in this document. Until it establishes actual boss win-rate headroom, the rules here are structural only.

## Shared rules

1. **No unconditional all-stat multiplier.** Flat/percentage additions are assigned to an explicit combat bucket only. They never multiply the final damage result or every other progression contribution.
2. **Snapshot at activity start.** Potential state and the equipped pet's resolved effect are frozen at Farm or boss-challenge start, alongside loadout, healing stock, food threshold, potions, content version and seed.
3. **No mid-run mutation.** Enhancing potential, changing pet, feeding pet, or claiming pet progression is rejected while an activity or manual fight is active.
4. **Separate objectives.** Potential improves one owned equipment instance. A pet supplies a broad account specialization. Neither replaces source-compatible rolled equipment.
5. **No destruction or downgrade.** Failure, if ever introduced, cannot destroy an item, remove a potential level, or make a previous roll worse.
6. **Bosses remain meaningful at the legal ceiling.** The audited legal ceiling may improve an entry-boss chance, but may not turn the current zone's two bosses into guaranteed clears.

## Power budget gates

The Pareto/frontier audit must establish these inputs before numbers are activated:

- `entry_boss_win`: best attainable arrival build at a zone's entry level;
- `target_boss_win`: best eligible pre-boss build at the boss target level;
- `ceiling_boss_win`: current legal rolled ceiling without potential or pets;
- `farm_margin`: worst normal/elite Farm reliability and food/hour for every retained frontier build.

Release gates for the first potential/pet slice:

| Measure | Required outcome |
|---|---|
| Normal and elite Farm | Still meets the full-eight-hour contract with enough food; no new runaway food/hour cost. |
| First boss, arrival build | Can remain below 50%; it must be possible to fail. |
| First boss, prepared build | Improves materially but is not guaranteed. Target band: 60–80% after one system, not both. |
| Second boss, prepared build | Remains a meaningful later goal; do not use potential/pets to bypass its intended elapsed progression. |
| Both systems together | Must not make a same-zone boss 95%+ for the audited legal frontier. |
| Future system capacity | Reserve at least half of the remaining boss-success gap for later content, rather than spending all headroom in the first release. |

If the frontier audit finds a boss already trivial, reduce or redesign that boss before activating either system. Do not compensate by making future materials arbitrarily expensive.

## Equipment Potential

### Player promise

Potential is a **deterministic, bounded enhancement track for an owned item**. It makes a favorite high-quality drop better, but a poorly rolled normal item should not overtake the corresponding elite/boss chase merely by being upgraded.

### Proposed first slice

- Every eligible equipment instance has `potential_level` from `0` to a small fixed cap.
- Potential adds only to the item's **permanent base line**:
  - weapons: base channel attack;
  - armour: base defense;
  - accessories: base HP or their disclosed universal base bonus.
- It does **not** reroll existing modifier lines, add a new line, change item source rank, change quality, or bypass equipment-level requirements.
- Each level costs account-bound materials plus a same-tier material sink. Aether Dust can be considered only after its spend economy is designed; it is not automatically selected as the cost.
- The operation is server-authoritative, owner/idempotency scoped, atomic, and writes an immutable before/after event.

### Why base-line-only

A modifier-line upgrade favors whichever roll happened to contain the strongest compounding stat and makes source rank unreadable. Base-line-only is legible, bounded, and preserves the reasons to seek better elite/boss rolls.

### Activation rule

Choose the level cap and per-level values only after the frontier report. The first implementation should consume **no more than one quarter** of the measured gap between the prepared pre-potential build and the boss-win upper bound set above.

## Pets

### Player promise

Pets are a broad account specialization, not a required boss-key system. A player chooses one companion for the next activity; the pet changes *how* they progress rather than being a universal damage multiplier.

### First-pet categories

| Category | Allowed role | Disallowed role |
|---|---|---|
| Forager | Small material/yield efficiency in a named activity | Generic combat damage |
| Provisioner | Reduced food use or a small healing-received bucket bonus | Extra automatic food selection or mid-run food injection |
| Vanguard | Small defense/HP bucket bonus | Final-damage reduction or a death-prevention proc |
| Hunter | Small target-farming/drop-quality utility under explicit caps | Guaranteed named-equipment drops |
| Scholar | XP/mastery efficiency | Combat stat growth that makes the pet mandatory |

The initial release should expose **one combat-adjacent specialization and one economy specialization**, not all categories at once.

### Combat constraints

- A pet may contribute to one named derived-stat bucket, capped before combat starts.
- A pet may not add Boss Damage, final damage, a second healing stock, an emergency revive, cooldown reset, or an uncapped food multiplier in its first release.
- Pet effects use the exact same start snapshot as the character's gear and food.
- A boss estimate includes the selected pet effect, so the displayed chance remains honest.

## Sequencing

1. Complete and review the legal rolled-loadout Pareto audit.
2. Correct any boss that is already trivial or unreachable for legal builds.
3. Implement **equipment potential only**, with a small audit-derived cap and regression matrix.
4. Rerun the frontier audit with potential applied.
5. Implement a two-pet prototype only after that result leaves sufficient boss headroom.
6. Rerun the combined audit before exposing pet progression to players.

## Required regression matrix

Every future change must run the production resolver over:

- normal and elite eight-hour Farm scenarios with carried HP and frozen food;
- entry, prepared, defensive and ceiling legal frontier loadouts;
- every weapon kind and emblem;
- boss win chance, time, healing used, loss reason and timeout rate;
- no-pet/no-potential, potential-only, pet-only and combined states.

The audit result—not raw item level, attack, HP, or a UI power score—is the authority for releasing new permanent power.
