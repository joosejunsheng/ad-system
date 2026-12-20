# Remaining painted monsters — 2026-12-21

The audit found 108 current painted masters in zones 1–6 and 112 older SVG masters in zones 7–12 and the four World Bosses. The founder requested completion of every remaining portrait. Canonical monster identities, names, families and combat values are unchanged.

Each replacement is generated individually with the built-in image tool. Exact prompts are in `remaining-painted-prompts.json`; `remaining-painted-generated.json` records the original generated file for each identity. PNG masters are copied without image edits. Runtime WebPs are 256px derivatives produced with cwebp quality 85. Source masters remain in the historically named `svg/` folder; the active format is PNG.

`complete-painted.py` preflights all 112 outputs before promotion, archives both original SVG copies under `archive/remaining-svg-2026-12-21/`, and refreshes the optional frontend format manifest. `validate-painted.py` checks exact roster coverage, PNG integrity and real transparency, unique hashes, source/runtime equality, provenance and archived originals. Previous 108 PNG masters must remain byte-identical.

The isolated frontend fixture `/test/painted-monsters.html` renders all 220 through production MonsterPortrait, with zone filters and light/dark surfaces. It makes no API calls and changes no account state.

All 112 replacements are installed. Browser checks decoded all 220 through production MonsterPortrait. Every new portrait was reviewed by zone; Astral and World Boss images were also checked on light backgrounds. The 108 earlier masters match their pre-task SHA-256 values. Both monster-art test suites passed (9 tests) and production build passed with existing bundle/import warnings. The test harness emitted a sandbox WebSocket listen warning, but all tests completed successfully. The standalone 220-master validator passed; the full alpha scan passed for all 220 distinct RGBA masters, matching runtime PNGs/WebPs and all 112 provenance/archive checks. Individual user approval is not inferred. No gameplay activation or deployment is part of this task.

Complete locally. Frontend artwork commit: `bf17369`. The existing optional format map was refreshed in the working tree; its pre-existing uncommitted loader implementation remains outside this artwork commit. The committed portrait component also supports these assets through its existing SVG → WebP → PNG fallback. No deployment was performed.

Worldbreaker subsequently received a [reference-led dark titan redesign](worldbreaker-redesign/README.md); its prompt, provenance and verification hash now describe that revision.
