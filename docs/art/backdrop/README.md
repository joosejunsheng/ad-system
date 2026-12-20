# Current fantasy base backgrounds

Two companion paintings show the same ruined citadel, mountain valley, river and arched bridge. Dark uses moonlit teal/navy; light uses pearl morning mist, sage and warm limestone. Quiet central composition keeps interface panels readable.

- fantasy-dark.png: current master for login/register and dark gameplay.
- fantasy-light.png: current master for light gameplay.
- generation.json: exact generation/edit prompts, provenance, hashes and dimensions.

The frontend serves only compressed WebPs in public/ui/backgrounds (quality 82, about 260 KiB combined). Subtle CSS overlays preserve contrast. Authentication remains dark; the saved gameplay theme selects its matching painting. Region, skill and Sanctuary-specific artwork is separate and unchanged.

These replace the stone-wall/petroglyph base backgrounds and old authentication map. The replaced wall exports, masters and one-off generator were removed. Current masters live here once; do not copy PNGs into public assets. Browser-verified on login, registration, both gameplay themes, and phone-width registration. No authentication, gameplay, data or deployment change.
