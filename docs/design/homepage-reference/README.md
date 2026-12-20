# Original homepage reference

Retained at the user’s explicit request while rebuilding the public homepage (2026-12-21). Open `/reference/home` in the frontend to compare the original layout; `/` is the current public design.

`App.before-public-home.tsx.txt` captures the original App source from the frontend HEAD before this task. `styles.before-public-home.css` captures its shared styles as present in the workspace. These files are design references, not active product contracts. The original page includes illustrative counts, countdowns and an outdated idle simulator; the live reference page labels this clearly and uses isolated local demo state without account operations.

The new implementation is in `ad-frontend/src/features/landing/`. Account and game routes are selected in `src/app/SiteRouter.tsx`. Hero artwork and generation provenance are in `../../art/homepage/`.
