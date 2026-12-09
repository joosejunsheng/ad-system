# Quest graph (DAG) data model

Status: **proposal with accepted defaults**, written 2026-12-05 (Asia/Singapore). Open decisions 1, 2, 3 and 5 below were accepted by the user as decision 24; 4 and 6 remain open. Confirmed requirements are marked as such and point to [DECISIONS.md](../DECISIONS.md). Everything else here is a design default that still needs the user's approval. Nothing in this document is implemented yet: the prototype stores the story as one integer (`quest` in `legacy/prototype/game.py`).

## Confirmed requirements this model must satisfy

- Quests form a directed acyclic graph. A quest can require several quests and unlock several; it opens only when **all** its prerequisites are met; no chain may loop. (Decision 23.)
- A quest may also require minimum levels in named individual skills, e.g. Mining 12. There is no shared character level. (Decision 23; decision 4.)
- Story chapters remain permanently available, and new chapters ship roughly every two weeks. ([STORY.md](../content/STORY.md), decision 14.)
- Ordinary idle activities advance objectives. Core story is solo-friendly and must not require a hidden boss weapon. ([STORY.md](../content/STORY.md), decision 7.)
- Rewards and progress are decided on the server and cannot be duplicated by retries. ([IDLE_TIMING.md](../architecture/IDLE_TIMING.md), PRD acceptance criteria.)

## Core idea

Two levels, deliberately different:

1. **Between quests: a DAG.** Edges point from a prerequisite to the quest it unlocks. This is where branching ("one quest opens three") and joining ("needs both") live.
2. **Inside a quest: a short linear list of stages.** Chapter I's "deliver materials, then show Mara your blade" is one quest with two stages, not two graph nodes. This keeps the graph readable while still allowing multi-step conversations.

## Content definition

One file, `data/content/quests.json`, hand-authored (quests are writing, not generated balance), validated by `tools/validate_content.py`. Proposed shape for one quest:

```json
{
  "id": "q_s1_ch01_mark_beneath_copper",
  "title": "A mark beneath the copper",
  "kind": "story",
  "region": "hearthmeadow",
  "release": "prototype",
  "giver": "npc_mara",
  "requires": { "quests": [], "skills": {} },
  "stages": [
    {
      "id": "deliver",
      "objectives": [
        { "type": "deliver", "item": "ore_01", "count": 6 },
        { "type": "deliver", "item": "wood_01", "count": 4 }
      ],
      "rewards": { "gold": 50, "items": { "gem_01": 3 } },
      "journal": "journal_s1_ch01_a"
    },
    {
      "id": "blade",
      "objectives": [ { "type": "own_equipment", "template": "gear_sword_01", "count": 1 } ],
      "rewards": { "gold": 100 },
      "journal": "journal_s1_ch01_b"
    }
  ],
  "repeat": null,
  "recap": "recap_s1_ch01"
}
```

A later quest that joins two parents and has a skill gate:

```json
"requires": { "quests": ["q_s1_ch02_humming_well", "q_side_lost_lantern"], "skills": { "mining": 12 } }
```

Field notes:

| Field | Meaning |
|---|---|
| `id` | Stable forever. Never reused or renamed once released, because saves reference it. |
| `kind` | `story`, `side` or `daily`. Drives tracker colour, journal behaviour and validation rules. |
| `release` | Which content drop introduced it. The server loads only released quests, matching the existing "explicit active-content subset" rule in the README. |
| `requires.quests` | All must be complete. The DAG edges. |
| `requires.skills` | `{skill: level}`; all must be met. Levels never go down, so a met gate stays met. |
| `stages[].objectives` | Objective types are listed below. |
| `stages[].rewards` | Granted when that stage is turned in. Quest completion = last stage turned in. |
| `journal`, `recap` | Keys into story text (kept separate so writers edit prose without touching structure). |
| `repeat` | `null` for one-time quests; `{ "reset": "daily" }` for dailies. |

## Objective types

Each type says where its progress comes from, so the server can compute it during normal settlement without a per-event job.

| Type | Progress source | Completed by |
|---|---|---|
| `deliver` | Current inventory, capped at `count` | Turn-in; the items are consumed |
| `gather` | Cumulative gathered total minus a baseline saved when the stage started | Counter reaches `count` |
| `craft` | Cumulative crafted total minus a baseline (needs a new `crafted` counter) | Counter reaches `count` |
| `own_equipment` | Owns an equipment instance of the template | Turn-in; the item is kept |
| `reach_skill` | Current level of the named skill | Level reached |
| `talk` | None | The turn-in itself |
| `defeat` | Kill counter minus a baseline (combat slice) | Counter reaches `count` |

**Baselines instead of event hooks.** The prototype already keeps a cumulative `gathered` total per item. Starting a stage records `baseline = gathered[item]`; progress is `gathered[item] − baseline`. Idle settlement already updates `gathered` in the same transaction that credits items, so quest progress is automatically consistent with offline rewards and cannot be double-counted.

## Player state

Only facts are stored. Whether a quest is locked or available is **derived** every time from those facts plus the current content, so new releases appear without migrating saves.

```json
"quests": {
  "q_s1_ch01_mark_beneath_copper": { "stage": 1, "started_at": 1764900000, "baselines": {}, "completed_at": null },
  "q_side_minnows": { "stage": 0, "started_at": 1764901000, "baselines": { "gather:fish_01": 812 } }
},
"quest_completions": { "q_daily_willow_bundle": { "count": 3, "last_reset_key": "2026-12-05" } },
"pinned_quests": ["q_s1_ch01_mark_beneath_copper", "q_side_minnows"]
```

Derived status, in order:

1. **Complete:** `completed_at` is set (one-time quests), or the daily was turned in for the current reset key.
2. **Ready:** active, and every objective of the current stage is met.
3. **Active:** has a stage entry and is not complete.
4. **Available:** every `requires.quests` is complete and every `requires.skills` is met.
5. **Locked:** otherwise. The UI shows "1 of 2 met" and names the unmet prerequisites and skill levels.

Proposed acceptance rule: story quests start automatically when they become available (no accept click). Side quests and dailies are accepted from their giver or the quest log.

## Operations (server)

All go through the existing transaction path: settle idle progress first, then mutate, and record the request ID in `operations` so a retried request returns the original result.

| Operation | Checks | Effect |
|---|---|---|
| `quest_accept {quest}` | Quest is available and not active | Creates the stage entry and records baselines |
| `quest_turn_in {quest}` | Quest is active; all current-stage objectives met | Consumes `deliver` items, grants stage rewards, advances the stage or sets `completed_at`, records new baselines |
| `quest_pin {quest, pinned}` | At most 5 pinned | Updates `pinned_quests` (a UI preference, stored server-side so it follows the player) |
| `quest_abandon {quest}` | Side or daily only; story cannot be abandoned | Removes the stage entry; nothing is refunded |

## Validation (content checks)

Add to `tools/validate_content.py`:

- Every `requires.quests` ID exists, and no quest requires itself.
- **No cycles:** topological sort of the quest graph fails on any loop, using the same approach as the existing recipe-cycle check.
- Skill names exist and gate levels are within 1–150.
- Every `deliver`, `gather` and `craft` item exists, has a reachable source, and that source's skill level is not above what the quest's own gates and prerequisites guarantee (so a quest never asks for an item the player cannot yet obtain).
- Story quests do not require: dailies, boss-only drops, or community-event quests (from STORY.md's solo and late-arrival rules).
- Dailies are leaves in the graph: other quests may not require a daily.
- Released-content safety: a quest already in an earlier `release` may not gain new prerequisites or stages that re-lock or reset players. Loosening (removing a prerequisite) is allowed.

## Mapping the prototype's quest

| Prototype `quest` value | New state |
|---|---|
| `0` | `q_s1_ch01_mark_beneath_copper` at stage 0 (`deliver`) |
| `1` | same quest at stage 1 (`blade`) |
| `2` | same quest with `completed_at` set |

The existing behaviour is preserved exactly: same objectives, same rewards, same journal text.

## UI hooks (matches the approved docked HUD)

- Tracker (right dock): pinned quests; ready ones first; the focused one expanded.
- Quest log List tab: grouped Story / Side / Daily; each quest shows Requires and Unlocks, including unmet skill gates such as "Mining 12 (you're 5)".
- Quest log Map tab: the DAG, columns by depth, filterable by region and season so hundreds of quests stay readable.
- Journal: story text unlocked per completed stage; recaps per chapter; finished chapters re-readable forever.

## Decisions

Accepted 2026-12-05 (decision 24): 1 all-of only; 2 no exclusive story branches; 3 story auto-start; 5 story may require a solo, non-daily side quest. Still open: 4 and 6.

1. **Accepted: all-of only.** "Either A or B" prerequisites. Allow `requires.any_of` groups, or keep all-of only? Proposal: all-of only for now; add any-of only when a real quest needs it.
2. **Accepted: none for story.** Mutually exclusive choices (picking one branch closes another). Proposal: not for story quests, because it conflicts with permanently available chapters.
3. **Accepted: auto-start.** Story auto-start. Proposal above: story quests start automatically when available.
4. **Open.** Daily reset time and time zone. Not decided.
5. **Accepted: allowed with conditions.** Can a story quest require a side quest? The mockup showed Chapter II needing "Whetstones for Mara". Proposal: allowed, as long as the side quest is solo-completable and not a daily.
6. **Open.** Deliver vs gather. `deliver` lets players with stockpiles finish instantly; `gather` requires new effort after accepting. Which should story chapters prefer?
