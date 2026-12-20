# Skill scenes and Sanctuary cards

Eight images generated with the built-in image tool on 2026-12-20. Exact prompts and original output locations are in generated.json. PNG masters remain here. Runtime landscapes use 1800px-wide WebP, and the two transparent tree PNGs use 512px thumbnails with alpha retained.

Fishing, Mining, Woodcutting, Cooking, Crafting and Alchemy share their respective scenery between the timed skill HUD and Sanctuary Now card. Starweaving reuses the existing ancient-observatory.webp. Hunting and boss fights reuse region artwork. Next Goal uses the objective's current region. Idle/completed goals use the Sanctuary courtyard.

Willow is wood_01 and Birch is wood_02. Their tree artwork replaces the generic actor for those resources in the woodcutting HUD and appears on the Now card. Other skill actor SVGs remain as existing fallbacks. All twenty wood and ore tiers now have resource-specific actors; see ../resource-actors/README.md. Replaced scene SVGs and generic tree/ore actors are removed; their history is in Git.

Preview: ad-frontend/test/skill-art-preview.html. It uses production components and isolated sample data, with live API access disabled.
