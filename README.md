# Aetherdungeon

The public site now opens on a cinematic fantasy homepage at `/`, with separate sign-in (`/login`), registration (`/register`) and game (`/play`) routes. The user-requested original design remains viewable at `/reference/home` for comparison; its illustrative demo content is not a gameplay contract. See [homepage reference notes](docs/design/homepage-reference/README.md).


A desktop-browser idle fantasy RPG built with React/Vite and a Go API backed by PostgreSQL. This file owns the current development plan. Read [PROGRESS.md](PROGRESS.md) for the handoff and [docs/README.md](docs/README.md) for authoritative contracts. Earlier designs and completed task history are available in Git, not parallel v1 documents.

## Repositories

| Repository | Responsibility |
|---|---|
| ad-system | Requirements, canonical content, current artwork masters, content tools and retained legacy Python prototype |
| ad-framework | Shared PostgreSQL models, client and migrations |
| ad-backend | Go API, transactions, combat and idle settlement |
| ad-frontend | React/Vite client and compressed runtime artwork |

The parent workspace is not a repository. Its go.work connects the backend to the local framework. Commit changes separately in each repository. Python prototype code is historical and does not define the current product.

## Current implementation

The server owns accounts, characters, equipment, inventory, health, healing, combat rewards and timestamp-settled activities. Sanctuary is the home screen. Combat supports random zone hunts, regional boss challenges, party play and persisted history. All twelve combat zones have internal activation behind progression gates; this does not expand the first external playtest automatically. World Bosses are designed and illustrated but not playable. Worldbreaker is intended to be the strongest.

Gathering, timed Cooking/Alchemy, Crafting training, instant Smelting and equipment crafting have server contracts. All 280 existing crafted gear templates across tiers 1–20 have implemented output; higher tiers use specialist/masterwork acquisition and salvage. Nine cumulative Starweaving trees have persistent study and permanent ranked benefits. Skills cap independently at 99; combat attributes have their own faster XP curve.

Current artwork covers 528 equipment identities, 241 items and 220 monsters. Keep full-resolution masters here and compressed exports in the frontend. Branding, regional scenery, resource actors and character visages use the current painted designs.

Account recovery, soft email verification and hunt notifications are present in the current workspace. Mail delivery requires configured infrastructure. Source implementation and local tests do not prove production rollout; inspect the current handoff and deployment configuration.

## Next milestone

1. Close the documented boss-balance gaps and validate acquisition time, sustain and the economy using current gear, crafting and Starweaving.
2. Complete the narrow external playtest: one region, ten non-combat skills plus combat, quest chain and basic marketplace. Implemented catalogue breadth is not a launch promise.
3. Add direct trades/commissions and social progression after the basic loop is validated.
4. Implement public World Boss encounters, guild systems and permanent story releases according to their current contracts.
5. Prepare mail operations, support, deployment checks and cohort-based retention measurement before release.

Do not restart services, migrate live accounts or deploy merely because a content or artwork task is complete. Follow the current API runbook and explicit task authorization.
