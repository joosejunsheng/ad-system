# Resource HUD actors and regional gear redraws

Requested scope: all remaining standing trees and all mineable ore deposits, plus the 30 listed Ironroot Quarry/Tideglass Coast gear pieces. No new resources, progression changes or gameplay tuning.

- 18 new trees cover wood_03 through wood_20. Existing Willow and Birch masters and runtime PNGs are protected by protected.json.
- 20 new ore deposits cover ore_01 through ore_20.
- 30 gear paintings follow the canonical names and current tiers in equipment.json. Old source paintings, runtime PNG/WebP files and existing PNG thumbnails are preserved under archive/ with their repository-relative paths. Earlier SVG gear archives remain intact.
- The generic woodcutting-actor.svg and mining-actor.svg are archived after all resource sprites are installed.

Each image is generated separately with the built-in image tool and a transparent background. jobs.json contains the planned prompts; records/ retains the exact executed prompt, output location and result for every ID. Resource masters are in png/. Gear masters use the existing docs/art/equipment/svg/<id>.png convention.

Runtime resource PNGs are 512px. Gear uses full PNG fallback plus 256px WebP and refreshed 40/64/128/256 PNG previews. Runtime tree selection preserves the original Willow/Birch paths and maps the other wood/ore IDs through shared/skills/skillArt.ts. The timed HUD and Sanctuary Now card share this mapping. Unknown resource IDs fall back to a skill icon without requesting the archived generic SVGs.

The equipment art manifest is updated for the 30 current names/tiers and no longer describes these identities as provisional. Paintings still await player aesthetic review.

Use promote.py to resume installing generated records. It archives originals before replacement and skips already installed masters. validate.py checks all 68 distinct paintings, decoded alpha, runtime files, archives, provenance and unchanged Willow/Birch hashes. Final results are saved in verification.json.

Local visual review: http://127.0.0.1:5173/test/resource-art.html. It uses production EquipmentIcon and SkillScene components, supports light/dark inspection, and blocks live API requests. Click a resource to inspect it in its running skill HUD.

## Verification

Completed: all 68 generations and installations, 70/70 browser image decodes and visual review, representative mining/woodcutting HUD selection, frontend production build and all 40 canonical resource mappings. Alpha/provenance/archive audit passed with Willow/Birch unchanged. The initial strict 255 body-opacity check flagged Silver Ore at 254; the background is fully transparent. The final validator requires background alpha zero and painted content at least 250/255 and records the actual range. Existing bundle/import build warnings are unchanged. No deployment or live account was used.
