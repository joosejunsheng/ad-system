# Frontend architecture

Status: frontend local slice plus Go API foundation, 2026-12-09 (Asia/Singapore). Online account/authentication and production deployment remain future work.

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
```

`LocalGameGateway` remains a deterministic localStorage adapter. The default `HttpGameGateway` uses the Go service through `domain/apiClient.ts`, which sends the saved session token as `Authorization: Bearer`. A 401 forgets the token and returns to the sign-in screen. `features/auth/AuthGate.tsx` wraps the app: sign in or create an account, then create the character (name and one of the six visages), then the game. `domain/accountApi.ts` holds the account and character calls; the landing navigation has a Sign out button. In local mode (`VITE_GAME_API_MODE=local`) there is no sign-in. The UI never awards progress from a client countdown; it asks the gateway to settle the timestamped action. Settlement polling is throttled to a 15-second interval while the displayed countdown updates locally.

The HTTP adapter uses the Go API's game routes for the logged-in character:

- `GET /v1/game/state`
- `POST /v1/game/actions/start`
- `POST /v1/game/actions/stop`
- `POST /v1/game/actions/settle`
- `PATCH /v1/profile/visage`

The production contract returns a server settlement checkpoint, inventory deltas, skill XP, and an idempotency/result token. Client clocks may preview progress but must not create rewards. See [BACKEND_API.md](BACKEND_API.md).

## Current scope

Implemented in this slice:

- exact supplied reference layout and palette, with Aether Dungeon copy;
- six local portrait assets in `ad-frontend/public/visages/`;
- classless character/profile HUD with level, XP, gold, action state and stop control;
- dedicated `#play` gameplay page reached from “Begin Journey”, “Playground” or “Enter the playground”, keeping the landing page focused on discovery;
- supplied in-game dashboard pattern implemented as `features/dashboard/Dashboard.tsx`: Sanctuary default, Combat & Zones, Skills & Gathering, Inventory & Gear, Marketplace, Guild Hall, sticky global HUD, and Activity Log / Realm Chat rail;
- reference-style Attributes view with grouped Character/Adventure/Realm sidebar navigation, a full-square visage/HP/Aether profile card, selectable 1–99 primary attributes, milestone cards, and filterable combat-stat groups;
- reference-style Inventory & Gear view with a seven-slot equipped loadout, 50-slot all-item satchel, rarity filters/search/sort, drag sorting, compatible gear swaps, and animated requirement rejection;
- combat, mining and alchemy idle actions (local demo values);
- 1–24 hour offline preview with the eight-hour game rule communicated in the landing chronometer and gameplay dashboard;
- visage selection persisted through the gateway;
- responsive CSS inherited from the supplied reference.

The dashboard intentionally reuses the current domain contract. Sanctuary starts and stops the same timestamp-settled actions; combat and the Attributes view surface the latest seven-attribute/stat vocabulary from `docs/gameplay/COMBAT_SYSTEM_DESIGN.md`; the attribute sheet currently uses reference/demo values because per-attribute persistence is not yet in `GameState`. Inventory uses reference/demo gear instances and local drag state because server-owned equipment instances, requirement checks and atomic swap transactions are not yet in the Go API. Marketplace and guild panels are honest preview states until the Go transaction boundary exists.

Not claimed as complete:

- authentication, multiplayer, marketplace, guild operations or payments;
- authenticated identity, production deployment, or server-authoritative combat/equipment mutations;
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
