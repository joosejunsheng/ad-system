# Current project handoff

## Hunt notification controls hidden (2026-12-20)

Hidden the Sanctuary hunt-notification settings strip at the layout layer so it contributes no height or margin and cannot push the main content downward. Email delivery, browser alert hooks, saved preferences and notification APIs remain unchanged. Existing browser opt-ins continue to work. Change is limited to viewport.css; no backend or account mutation. Verification: production build passed with the existing dynamic-import warning. Browser check of the production Dashboard fixture at 1280×720 confirmed the strip has display:none and zero layout boxes; workspace scroll/client dimensions both match (1090×662), with no overflow. No live account or deployment used.


## Account-page monster previews (2026-12-21)

Per the user's revised direction, login and registration show only the original fixed four Hearthmeadow monsters: Mossrat, Thornroot Treant, Mossback the Pantry Thief and Lantern Moth. Removed random selection, timed rotation and tab-change reselection to limit the artwork showcased publicly. Kept the larger 96px desktop/70px mobile frames and padding. This limits the account-page showcase; it does not add asset access control.

Files: frontend `AuthGate.tsx`; removed unused `pitchMonsters.ts`. Production build passed. No account submissions or deployment. Next: review the fixed account-page presentation.

## Public homepage restoration (2026-12-21)

Restored a public entrance at `/`; the whole-app AuthGate had hidden the original landing page. Added a cinematic homepage using the existing gold logo and painted assets, one new valley hero illustration, interactive region and visage previews, responsive navigation, and explicit `/login` and `/register` entry points. Gameplay stays behind AuthGate. Password-reset/email-verification paths retain their existing handling. The original design is available at `/reference/home`, visibly labelled as illustrative reference content; its demo numbers are not live game data. Reference interactions do not load or mutate a player account.

Affected frontend files: `SiteRouter`, `siteRoute`, `HomePage`, `LegacyHome`, their styles, `main.tsx`, the AuthGate entry-mode/backlink changes, a route regression test, and `public/ui/landing/journey-hero.webp`. Source art/provenance: `docs/art/homepage/`. User-requested original design reference: `docs/design/homepage-reference/`.

Verification: production build and three route regression tests pass. Browser review at desktop and 390px mobile confirmed the public homepage, no mobile horizontal overflow, menu opening/closing, region and visage selection, correct registration/sign-in tabs, homepage return link, and readable original-reference banner. No account was submitted and no deployment was performed. Other account, cleanup and content work in the shared workspace remains separate. Next: review the local homepage and deploy through the normal release workflow when requested.


Updated 2026-12-21 (Asia/Singapore). Only the current handoff is kept here; completed task history and superseded designs are in Git. Read README.md for the development plan and docs/README.md for authoritative contracts.

## Current implementation

React/Vite and the Go/PostgreSQL backend support persisted accounts/characters, inventory/equipment, healing, random zone hunts, regional bosses, party play and history. All twelve combat zones have internal progression gates. World Boss artwork exists, but World Boss encounters remain future work. Worldbreaker is the intended strongest and uses the latest oppressive basalt/turquoise titan portrait.

All 280 existing crafted templates across tiers 1–20 have implemented stats and compatible selection; advanced crafting includes specialist/masterwork output and salvage. Recipe IDs and original raw materials remain stable. Nine cumulative Starweaving trees are server-backed, with independent study XP and all purchased benefits active together. Gathering, timed Cooking/Alchemy, Crafting training and instant Smelting have current contracts. Combat now has a separate faster XP curve.

Current painted art covers 528 equipment, 241 items and 220 monsters, plus twenty tree and twenty ore actors, six colorful visages, regional/skill scenery and Sanctuary. Willow/Birch originals remain protected. World Boss art does not activate combat or change balance.

Account recovery, sliding sessions, soft email verification and hunt-ended notifications are present in the current workspace. SMTP configuration is needed for production delivery. Concurrent account/UI/combat work is separate from the cleanup; do not infer that all working changes have been committed or deployed.

## Cleanup task

Removed replaced artwork, redundant full-size runtime PNGs, old scaled exports, packaged galleries and retired identities after confirming current replacements. Full-resolution current masters and generation provenance are retained. Frontend sync now derives 256px WebP and rejects extra runtime copies. Updated source metadata, trackers and validators to the current format. The per-file deletion audit is docs/maintenance/cleanup-assets.json.

Removed GET/PUT food-loadout and GET food-options aliases, their wrappers and obsolete request/response aliases. Current healing-consumable routes remain wired; frozen Farm food snapshot fields remain compatible. Manual battle replay, health/readiness, account checks and consumable replay routes are retained where removal is not justified. See docs/maintenance/CLEANUP.md.

Consolidated current Starweaving, combat, Farm progress, equipment acquisition, PRD, decisions and art guides. Removed superseded combat/boss/Starweaving proposals and completed art batch documents, repaired links and disabled old generated-document emission. No live content regeneration, migration, restart or deployment was performed.

## Verification and remaining work

Route/character Go tests pass, including removed-route 404 and replacement registration checks. Ten focused art-sync tests pass. All 220 painted monster masters pass integrity, provenance and WebP coverage checks. All 205 frontend tests, production build, 989 WebP decodes, three export checks and seven affected disposable-PostgreSQL integration tests passed. All current Markdown file links resolve. Full content validation is blocked by the existing sell-price key-set mismatch; see docs/maintenance/CLEANUP.md.

Known balance gaps remain: Pale Regent/Moon Eater stronger-fixture failures and Salt Leviathan stronger-staff regression. The latest boss audit has 117/120 entry rows in band and 13 whole-game violations. Tiers 1–6 and tiers 7–20 crafting evidence are both retained because they cover different gear. Advanced crafting's old five-point guard failed; current 10/20-point normal/stress allowances and 85% crossing ceiling are documented. Acquisition time, sustain, economy, Starweaving headroom and future Potential/pets need further work. No saved gear was rerolled.

Next: review cleanup and the current document map, resolve any recorded verification blockers, then resume balance/economy and the narrow external-playtest plan. Do not restore obsolete v1 specifications or archive exports into the active tree.
