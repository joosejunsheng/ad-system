# Frontend architecture

Status: frontend live-combat integration plus Go API foundation, 2026-12-13 (Asia/Singapore). Production deployment remains future work.

## Intent

The `ad-frontend/` app is a production-shaped browser client for Aether Dungeon. It keeps the supplied landing-page HTML's section order, class names, visual tokens, and CSS hierarchy while adding real idle-game interactions: timestamp settlement, three starter action controls, offline preview, and six hardcoded visage choices.

## Stack

- React + TypeScript for component boundaries and typed domain contracts.
- Vite for a fast local development server and production bundling.
- Zustand for the client-side session store; it is deliberately behind the gateway so server-owned state can replace it.
- TanStack Query is installed for future remote read/mutation caching. `HttpGameGateway` now calls the Go API for state, action start/stop/settlement and visage writes; set `VITE_GAME_API_MODE=local` to use the localStorage adapter instead.
- CSS is kept in `src/reference-ui.css` (the extracted supplied HTML stylesheet) and `src/styles.css` (the imported stylesheet plus small React integration rules).

## Boundaries

```text
src/app/App.tsx
  -> features/game/gameStore.ts
     -> domain/gameGateway.ts
        -> domain/game.ts (pure timestamp settlement rules)
  -> features/dashboard/Dashboard.tsx
     -> features/combat/CombatConsole.tsx
        -> domain/combatApi.ts -> domain/apiClient.ts
     -> features/crafting/ConsumableCrafting.tsx
        -> domain/consumableRecipesApi.ts -> domain/apiClient.ts
```

`LocalGameGateway` remains a deterministic localStorage adapter. The default `HttpGameGateway` uses the Go service through `domain/apiClient.ts`, which sends the saved session token as `Authorization: Bearer`. A 401 forgets the token and returns to the sign-in screen. `features/auth/AuthGate.tsx` wraps the app: sign in or create an account, then create the character (name and one of the six visages), then the game. `domain/accountApi.ts` holds the account and character calls; the landing navigation has a Sign out button. In local mode (`VITE_GAME_API_MODE=local`) there is no sign-in. The UI never awards progress from a client countdown; it asks the gateway to settle the timestamped action. Settlement polling is throttled to a 15-second interval while the displayed countdown updates locally.

The HTTP adapter uses the Go API's game routes for the logged-in character:

- `GET /v1/game/state`
- `POST /v1/game/actions/start`
- `POST /v1/game/actions/stop`
- `POST /v1/game/actions/settle`
- `PATCH /v1/profile/visage`

The production contract returns a server settlement checkpoint, inventory deltas, skill XP, and an idempotency/result token. Client clocks may preview progress but must not create rewards. See [BACKEND_API.md](BACKEND_API.md).

`CombatConsole` is a separate, typed API surface rather than an extension of the generic idle `GameGateway`. In API mode it reads combat metadata, zones, server-resolved loadout, active/reconnected battle state, healing options/loadout, active timed potions, Farm state and histories. Its only mutations are preview/fight/Farm start-status-stop, selected healing-consumable + threshold save, and manual timed-potion activation. It never submits a reward, countdown result, gear choice, selected encounter, seed, or calculation. In local mode it provides a clearly labelled non-authoritative static training preview and disables live mutations.

In API mode the Inventory is `features/inventory/ServerInventory.tsx`, built only from server data: owned equipment (`GET /character/equipment`), stack quantities from game state, healing amounts from `GET /character/healing-consumable-options`, and persistent health from `GET /character/health`. A row of seven slot chips (weapon, shield, helm, chest, legs, boots, amulet) shows what is worn; a filled chip opens that item. Selecting a weapon, armour piece or amulet shows its stat lines (`WeaponStatLines.tsx`: base, attribute, defense and offense lines coloured grey/white/blue/gold by roll band, with each line's range and a legend; tiles are tinted by the best line) and offers **Equip helm** (or the item's own slot) through `combatApi.equip(slot, id)`, plus **Unequip** for worn armour and amulets; equipping reloads health because Max HP can change; each gear tile shows its tier and, above level 1, its required level ("Lv 12", red when too high), the item window shows "Requires Strength 12 · you have 3" (a weapon's own attribute) or "Requires Combat level 18" (the highest of Strength, Agility, Dexterity and Intelligence, for any other item) from `combatLevels`, and Equip is disabled as "Needs Strength 12" until the level is reached (`gearRequirement` in `weaponLines.ts`; decision 74); selecting a consumable offers **Use** (`POST /character/consumables/use`). `weaponLines.ts` holds the pure formatting helpers (amounts, ranges, best quality, grouping, slot labels and headlines) and is unit-tested. The Marketplace (`features/shop/ShopView.tsx`) shows each weapon's, armour piece's or amulet's tier, base range and line counts from its `gear` summary, fixes its quantity at 1, and shows the rolled lines in the purchase receipt. `consumableUse.ts` only previews the button (capped heal, "Health is full", "None left"); the server decides. After use the component shows the server result, publishes the new HP to the sidebar Health meter, reloads game state and its own projections. The dashboard also seeds the sidebar Health meter from `GET /character/health` until a live Combat publishes its own timeline value.

In API mode the Skills page is `features/skills/SkillingPanel.tsx` (Gathering & Cooking: Fishing, Mining, Woodcutting and Cooking cards in a 2×2 grid, `GET /v1/game/skilling`): the active action with a live progress bar projected by the tested `skillingProgress.ts` helper (catches/batches since the last server credit, time to the next, out-of-ingredients), XP bars ("Level N / 99"; at max XP a gold Mastered badge with the placeholder mastery buff), unlocked spots/recipes plus the next two locked ones, region tags on ores and logs (home region highlighted), and Start/Stop. It refreshes from the server every 30 s while something runs. Starting while Combat runs is labelled "Start · ends Combat". The Combat healing picker links back here ("Catch & cook more food"), and the settlement pop-up's "Restock healing" opens it. Local (offline) mode keeps the old demo Skills view. `ServerInventory` labels stacks with canonical names from `GET /v1/game/items` (falling back to the id).

The Combat page's healing picker is `features/combat/HealingLoadoutPicker.tsx`: it lists every healing food/potion from `healing-consumable-options` (equipped first, then owned by strongest heal, then unowned greyed out), equips one with `PUT /character/healing-consumable-loadout` keeping the current threshold, and during a live run shows that the run is locked and a change applies next run. Combat History is cursor-paged 10 per page (`nextBeforeRunId`), with a Newer/Older pager that keeps a stack of cursors.

Zone boss challenges live in `features/combat/BossPanel.tsx`, under the healing picker on the Combat page (decision 76). It reads `GET /battle/bosses` and shows each boss with Sigils held, its stats, the win estimate with its range (`formatWinChance` in `combatReport.ts`), the trophy, equipment chances, the bad-luck count and, for the final boss, the zone it unlocks. While Combat runs the estimate is hidden and the panel offers Stop Combat. A challenge (`POST /battle/bosses/challenge`) opens a result window in the report style (health bars, gold, heals used, fight time, loot and equipment) and refreshes the game state and healing list. The Inventory item window shows the shop's buy price and Sell 1 / Sell all for items in `sellPrices`.

Combat reports live in `features/combat/CombatReports.tsx`: the durable Combat History list (server `GET /battle/farm/history`), the in-session Activity Log feed in the right rail, and the shared settlement pop-up opened at the end of a run or from either list. Dropped equipment (Farm `totals.equipment` and history `settlement.equipment`) appears in all three: History rows and Activity Log cards show it as chips before ordinary loot, tinted by the item's best line (grey/white/blue/gold), and the pop-up's "Equipment found" panel shows each item's slot, tier, roll quality and stat lines. `combatReport.ts` holds the pure presentation helpers (canonical item names, outcome tone/label, durations, relative times, `gearDrops`). Nothing in them computes rewards; they only display server settlements.

`ConsumableCrafting` is embedded below the Inventory presentation sheet. In API mode it reads `GET /v1/api/character/recipes/consumables`, displays the server-projected skill unlock and owned ingredient values, and sends only `recipeId`, selected `quantity`, and a generated request ID through `POST /v1/api/character/recipes/consumables/craft`. On success it renders the server response then re-reads the recipe projection; it never calculates output, mutates the client inventory, or treats local satchel state as authoritative. In local mode it renders an explicit unavailable notice with recipe listing and crafting disabled.

`Smelting` appears above Field Gear in Inventory. It reads canonical same-tier ore-to-bar conversions from `GET /v1/api/character/recipes/smelting`, shows server-projected Smelting unlock and ore quantities, and sends only `recipeId`, selected `quantity`, and a generated request ID to `POST /v1/api/character/recipes/smelting/smelt`. The server result is rendered, then recipes, game state and Inventory are refreshed. The UI cannot select mixed ore, output type, material quantities or XP.

`EquipmentCrafting` appears directly above consumable recipes in Inventory. It reads only the tier-1/tier-2 Field Gear recipe projection from `GET /v1/api/character/recipes/equipment`, shows canonical material quantities and Crafting unlock status, and sends only `recipeId`, selected `quantity`, and a generated request ID to `POST /v1/api/character/recipes/equipment/craft`. The success panel displays the returned unique equipment instances; it then refreshes server game state and publishes an inventory-change event so `ServerInventory` reloads the authoritative equipment list. The client never chooses gear stats, quality, materials or output template.

## Current scope

Implemented in this slice:

- exact supplied reference layout and palette, with Aether Dungeon copy;
- six local portrait assets in `ad-frontend/public/visages/`;
- classless character/profile HUD with level, XP, gold, action state and stop control;
- dedicated `#play` gameplay page reached from “Begin Journey”, “Playground” or “Enter the playground”, keeping the landing page focused on discovery;
- supplied in-game dashboard pattern implemented as `features/dashboard/Dashboard.tsx`: Sanctuary default, Combat & Zones, Skills & Gathering, Inventory & Gear, Marketplace, Guild Hall, sticky global HUD, and Activity Log / Realm Chat rail;
- reference-style Attributes view with grouped Character/Adventure/Realm sidebar navigation, a full-square visage/HP/Aether profile card, selectable 1–99 primary attributes, milestone cards, and filterable combat-stat groups;
- reference-style Inventory & Gear view with a seven-slot equipped loadout, 50-slot all-item satchel, rarity filters/search/sort, drag sorting, compatible gear swaps, and animated requirement rejection;
- server-authoritative consumable crafting in Inventory: canonical recipe list, server-owned ingredient quantities and unlock state, quantity selection, craft errors/results, and post-craft projection refresh;
- server-authoritative Smelting in Inventory: canonical one-ore-to-matching-bar conversions, separate Smelting unlocks, server-resolved XP, idempotent ledger updates, and inventory refresh;
- server-authoritative tier-1/tier-2 Field Gear crafting in Inventory: canonical recipe projection, server-owned low-quality gear rolls, durable unique-instance results, material requirements, and equipment-list refresh;
- combat, mining and alchemy idle actions (local demo values);
- live server-authoritative Combat dashboard: active-zone/monster discovery, preview, manual fight result/reconnect state, Farm start/status/stop/feed/history, automatic-healing consumable picker/threshold, and active/manual timed-potion controls with rendered server errors;
- 1–24 hour offline preview with the eight-hour game rule communicated in the landing chronometer and gameplay dashboard;
- visage selection persisted through the gateway;
- responsive CSS inherited from the supplied reference.

The dashboard intentionally reuses the current domain contract where appropriate. Sanctuary starts and stops the same timestamp-settled actions. The Combat dashboard now reads and mutates the dedicated combat endpoints instead of the generic idle gateway. The Attributes view remains reference/demo values because per-attribute persistence is not in `GameState`. Inventory uses reference/demo gear instances and local drag state; it does not claim to equip server gear. Its consumable-crafting panel is an explicit exception: only that panel reads and writes the server-owned recipe/inventory projections. Marketplace and guild panels are honest preview states until the Go transaction boundary exists.

Not claimed as complete:

- authentication, multiplayer, marketplace, guild operations or payments;
- production deployment, server-owned inventory/equipment UI mutations, or real inventory quantities in the broader satchel;
- durable equipment/satchel transactions, quest DAG runtime, or the complete three-year story;
- pixel-diff certification against the source HTML at every viewport.

## Local commands

```sh
cd frontend
npm install
npm run dev
npm run typecheck
npm run build
```

The app is served at `http://127.0.0.1:5173/` by default.
