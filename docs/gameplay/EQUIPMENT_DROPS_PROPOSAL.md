# Current equipment acquisition contract

The filename is retained for existing links; this is the current contract, not an earlier proposal. Canonical equipment and loot definitions live in data/content/equipment.json and the encounter loot content. Runtime ownership, equip validation, combat snapshots and source-compatible roll rules are server-owned.

Equipment includes weapon, shield, helm, chest, legs, gloves, boots, amulet, two ring positions, earrings and the training emblem. Two different ring instances may be equipped, but the same unique-equipped named template cannot occupy both positions. Accessories are channel-neutral. Gear changes are blocked during active activities and boss playback locks; snapshots preserve the start loadout.

Normal and elite monster equipment are targeted drops; bosses have distinctive equipment and acquisition gates. Current canonical tier ranges and named templates supersede the original first-region sample lists. Boss drops improve between regions, with the latest Ironroot/Tideglass correction documented in [balance status](COMBAT_REBALANCE.md). Natural authored regional names preserve immutable IDs.

All 280 existing crafted identities through tier 20 now have output. Tiers 1–6 provide fallback gear; tiers 7–20 use specialist/masterwork profiles, compatible attribute selection, elite fragments, retained blueprints, consumed cores and same-tier salvage. See [crafting](EQUIPMENT_CRAFTING.md) for exact acquisition and equip requirements. Instant crafting grants no Crafting XP.

Weapon and armour/accessory rolls follow [weapon lines](WEAPON_STATS.md) and [armour lines](ARMOUR_STATS.md). New drops use current templates; existing owned rolls are not silently rerolled. Content migration must preserve stable identities and frozen-run compatibility; see [migration](../architecture/EQUIPMENT_CATALOGUE_MIGRATION.md). Actual drop odds, tiers and roll ranges must be read from canonical current content rather than historical simulation tables.
