# First Forge — beginner weapon art study

Status: style proposal awaiting user feedback. Not integrated into the live inventory.

## Canonical mapping

| Asset | Catalogue item | Type |
|---|---|---|
| `gear_sword_01.svg` | Copper Sword | Tier-1 crafted sword |
| `gear_axe_01.svg` | Copper Axe | Tier-1 crafted axe |
| `gear_dagger_01.svg` | Copper Dagger | Tier-1 crafted dagger |

Names and identifiers checked against `data/content/equipment.json`. These are original vector illustrations created for this project, not stock icons or traced game assets.

## Proposed art direction

- Storybook medieval: chunky silhouettes, dark warm outlines, flat bevels and restrained wear.
- Transparent 256×256 SVG canvas; no tile/background, baked label, rarity frame, glow, script, external image or filter dependency.
- Copper palette: outline `#603d3c`, metal shadow `#b46e53`, body `#cf9069`, highlight `#f1c596`; leather `#8c5350` and wood `#a97652`.
- Approximately 4.5-unit outer contour; simple 3–3.5-unit accents. Lighting on the upper-left facet.
- Matching diagonal presentation, with distinct sword/axe/dagger silhouettes rather than recolouring one generic weapon.
- Beginner pieces deliberately have plain guards and wraps. Future items should earn identity through shape, material and construction—not simply extra particles or colour changes.
- The 40px/64px inventory read is the acceptance target; enlarged views are secondary. Review another equipment category before scaling this direction to the entire catalogue.

## Deliverables

- Three editable SVG source assets.
- Transparent PNG exports per asset at 40, 64, 128 and 256 pixels.
- `style-sheet.html`: self-contained visual comparison; images embedded.
- `style-sheet.png`: rendered comparison on parchment and dark surfaces.
- `render-checks.json`: actual canvas raster checks per asset/size.

## Verification

Parsed all three SVGs; matched the three source IDs; decoded all twelve contact-sheet images in Chromium; rendered all twelve PNG exports. Every export contains artwork and has zero nontransparent pixels on the outer canvas edge. The comparison was visually inspected at 1040px width. No gameplay state, item statistics, API bindings or background test servers were changed.
