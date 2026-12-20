# Current artwork

Keep one current full-resolution master per identity in ad-system and the compressed runtime export in ad-frontend. Current item, equipment and monster exports are 256px WebP. The existing `svg/` source directory names are stable paths, not a format requirement. Brand PNGs and resource actor PNGs still used directly by the UI are intentional.

- [528 equipment paintings](equipment/README.md)
- [241 item paintings](items/README.md)
- [220 monster paintings](monsters/README.md)
- [Dark/light base backgrounds](backdrop/README.md)
- [Resource actors](resource-actors/README.md), [skill scenery](skill-scenes/README.md), region masters in `regions/`, [Sanctuary](sanctuary/README.md), visage masters in `visages/`, [brand](brand/README.md), [Starweaving](starweaving/README.md)

Keep exact prompts and current generation provenance. Delete replaced artwork, duplicate exports, obsolete galleries and packaged copies once the current replacement and callers are verified. Use Git history for earlier versions; do not restore old SVG generators over painted masters. Use the frontend art sync/check commands, followed by a production build, before committing artwork changes.
