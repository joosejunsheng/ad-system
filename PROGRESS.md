# Current project handoff

## Inventory portrait proportions and equipment spacing (2026-12-20)

Fixed competing shell and lazy Inventory styles: a fixed portrait height combined with the later wide image rule flattened the arch. Scoped the responsive portrait rules more specifically, kept a square frame with automatic height, and prevented flex shrinking. Removed the late auto-margin above Equipped and the health block margin so the right column stays grouped. Changes are limited to frontend viewport.css.

Verification: production build passed with the existing BossPanel chunk warning. A temporary fixture deliberately appended Inventory CSS last: desktop 1908×916 portrait measured 146.55×146.55px, and the health-to-equipment gap is 8px instead of roughly 177px. Checked the Equipped tab at 390×844; portrait remains square. Removed the temporary fixture. Completed locally; no gameplay changes or deployment.

## Workspace commit and push (2026-12-20)

User requested all remaining workspace changes be committed and pushed across all four repositories. Included account recovery/email verification and notification schemas/services/UI, session lifetime handling, combat supplies/playback and skilling/inventory updates, combat XP/content/balance changes, catalogue projections, and current artwork tooling. Previous committed cleanup, themes, backgrounds and favicon are included in the branch push.

Verification: frontend npm test passed; latest production build passed with the known BossPanel dynamic-import warning. Go tests passed across framework/backend after allowing local HTTP test listeners outside the sandbox. Frontend tests emitted sandbox listener warnings but completed successfully. Content validation with Python 3.12 still fails the existing sell-price coverage assertion; default Python is too old for the validator syntax. This content gap remains unresolved and is not represented as passing. Removed one trailing CSS whitespace issue; all repository diff checks pass. No service deployment or live-data migration requested.

## Gold A favicon (2026-12-20)

Replaced the full-wordmark favicon link with an isolated gold A and its curved flourish. Added a transparent 64px PNG plus 32px ICO fallback in frontend public assets; the ICO also resolves the existing notification icon path. Retained the generated extraction master and provenance in docs/art/brand, and updated decision 163. Verified small-size appearance, dimensions, alpha, production build and emitted icon links/files; build passes with the existing BossPanel dynamic-import warning. Committed locally, no deployment. Next: normal release.

## Fantasy interface surfaces and scrollbars (2026-12-20)

Completed the matching dark/light surface layer in frontend `fantasy-theme.css`, imported by `viewport.css`: panels, sidebar, navigation, buttons, form controls, mobile navigation and account cards now share the background palettes. Replaced heavy paper borders with fine seams and rounded surfaces. Applied thin themed scrollbars with transparent tracks globally, including nested lists and dialogs, retaining native scrolling and forced-colour support. Updated decision 122 to replace the superseded brown-theme contract. No artwork or gameplay changes.

Verification: production build and eight existing HUD/theme checks passed (existing BossPanel dynamic-import warning remains). Browser checked the matching login card, dark/light Inventory at 1440×900, sidebar and satchel scrolling, and mobile light Inventory at 390×844; document width remains 390px. Computed scrollbars are thin with transparent tracks in both modes. Completed locally; no deployment or live account changes. Next: player aesthetic review.

## Matching fantasy backgrounds (2026-12-20)

Generated a moonlit teal fantasy valley and matching pearl/sage morning painting. Login/register and dark gameplay share the dark image; light gameplay uses its companion. Preserved current theme behavior and region/skill illustrations. Full PNG masters and exact prompts/hashes are in docs/art/backdrop; runtime WebPs total about 260 KiB. Removed replaced ancient-wall assets and their one-off generator.

Verification: production build and eight focused HUD/theme tests passed; existing dynamic-import warning remains. Browser checked login, registration, dark/light Inventory, and registration at 390×844 with no horizontal overflow. No form submitted, live account changed or service deployed. Completed locally; next is player aesthetic review.


## Inventory column collapse fixed (2026-12-20)

The lazy-loaded Inventory stylesheet restored an obsolete outer three-column grid after the shell CSS. Its single child, SectionTabs, then packed all three real panels into the first outer column. Increased the shell wrapper selector specificity so only the inner responsive SectionTabs owns the column grid, independent of stylesheet order. Change is limited to viewport.css; inventory data, notification logic and other working changes are preserved.

Verification: production build passed with the existing dynamic-import warning. An isolated 729-item fixture deliberately loaded Inventory CSS last. At 1908×916 the wrapper and inner grid both span 1682px, with columns 582/611/465px; satchel scrolling advanced to 857px and appended items from 48 to 72. At 390×844, the active panel spans 370px and document width stays 390px. Removed the temporary reproduction fixture afterward. Earlier standard HUD checks loaded shell styles last and therefore missed this production-order issue. Completed locally; no live account changes or deployment.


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
