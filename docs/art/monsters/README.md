# Current monsters artwork

All 220 canonical identities have individually painted transparent PNG masters in `svg/` (the directory name is retained for stable paths). `manifest.json` and [TRACKER.md](TRACKER.md) identify the current assets. Superseded SVGs, size exports, batch galleries and duplicate packages have been removed; Git history holds earlier work.

The frontend serves only 256px WebP exports from `public/items/monsters/`. Run `npm run monsters:sync` and `npm run monsters:check` in ad-frontend after editing a master; `cwebp` is required. Run `python3 validate.py` here to verify canonical coverage and source integrity. Do not copy full-resolution PNGs into the runtime directory.

Current generation prompts and records remain alongside the masters. They document provenance, not additional runtime assets. Art availability does not activate gameplay content or approve numerical balance. Crafted equipment retains its slot silhouette across tiers; monsters preserve identity and show progressively stronger elite/boss silhouettes. Worldbreaker uses the oppressive basalt-and-turquoise titan design and is intended to be the strongest World Boss; World Boss encounters remain future work.
