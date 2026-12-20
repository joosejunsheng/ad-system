# Aetherdungeon project context

This is the ad-system repository: documentation, decisions, progress, canonical content and content tools, with no service code. The code lives in sibling repositories ad-framework, ad-backend and ad-frontend, normally checked out next to this one (see README.md → Repositories). Record work done in any of them here.

Read `README.md`, `PROGRESS.md`, `docs/README.md`, `docs/PRD.md`, and `docs/DECISIONS.md` before planning or changing the game. These files preserve the user's requirements, development plan, and current handoff.

The user explicitly requires ongoing file-based tracking of everything built. After each meaningful task, update `PROGRESS.md` with what changed, affected files, verification performed and its result, unfinished work, and the next step. Keep the current handoff accurate, including blockers and in-progress work. Record failed checks honestly. Do not claim implementation when only a proposal or catalogue exists.

`README.md` owns the development plan; `PROGRESS.md` owns current task status; `docs/DECISIONS.md` owns product decisions. Update the plan when scope or milestone ordering changes and the decision log when a requirement changes. Keep only current contracts and the latest handoff in the working tree. Consolidate unique current requirements before deleting a superseded document; Git history preserves earlier versions. Never treat historical Git documents or old generator output as current requirements. Use Asia/Singapore dates. Do not store secrets in tracking files.

Every individual skill independently progresses from level 1 through level 99 ; non-combat skills use the skilling curve and combat attributes use the separate faster combat curve. XP stops at the level-99 threshold, which masters the skill. Resource tiers are content unlock milestones, not the number of levels. Do not replace this with a shared character-level cap.

Distinguish confirmed requirements from proposed content and balance. Names, recipes, numbers, schedules, probabilities, and formulas in the initial catalogue are proposals unless explicitly confirmed in the decisions log.

Canonical content definitions live in `data/content/`. Readable tables live in `docs/catalogue/`. `tools/build_catalogue.py` currently seeds both; update that source when changing generated content, then regenerate and run `python3 tools/validate_content.py`. Never rerun the generator over independently edited data without reconciling those edits first.

The full catalogue is a long-term design inventory, not a commitment to implement every tier in the first playtest. Do not silently expand the launch milestone.

Keep the decision log current when the user changes a requirement. Newer explicit user decisions supersede older ones; replace superseded statements with the current contract.
