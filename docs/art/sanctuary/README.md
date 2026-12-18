# Illustrated Sanctuary

Actual gameplay Sanctuary redesigned as an operational medieval courtyard, not a new game mechanic. Original 1200×460 courtyard plus four transparent 200×160 destination vignettes. Warm outlined stone/timber, forge, gate/path, garden and woodland match the current vellum/walnut HUD.

Four real navigation-only destinations: trailhead → Combat; armoury → Inventory; forge → Workshop; workbench → Skills. Expedition folio displays actual player identity/Aether Dust, authoritative Farm state, exact-ID current enemy and remaining healing stock. No false rest/healing, reward, building upgrade or automatic dispatch. Mobile separates accessible destination controls from the cropped scene. Missing artwork does not disable navigation.

Parent reran all 118 frontend tests, production build, 528 equipment/208 item/220 monster byte checks and git diff check: passed. Author real-component browser evidence covers HUD 17/17 and Sanctuary 8/8 at each of 1440/390px, plus Shop close hit-tests at both 550px-high viewports. Five decorative SVGs decode, keyboard focus and reduced motion checked. All results use explicit fixture API doubles, not a live account. Existing medieval-theme.css/Shop stacking fix preserved.

Sources are mirrored from frontend public/ui/sanctuary and hash-tracked in manifest.json. Evidence screenshots/JSON under verification/. Current source is implemented locally; independent read-only review passed with no security or logic blockers; no commit or deployment.
