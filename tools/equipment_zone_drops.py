#!/usr/bin/env python3
"""Zone drop and hidden boss drop gear in the soft storybook style (decision 128).

Covers every `zone_rank_drop` (Ironroot Quarry through Astral Wastes) and the hidden boss
drops hidden_03..hidden_20. Each item is its slot's soft-style shape in its zone's palette,
detailed by rank (normal < elite < boss) and zone tier, with one emblem chosen from its name
(fang, wing, crown, flame, shell, quill, skull, bolt, ...) or the zone's default emblem.
Wing names add swept fins to armour and shields; deep zones and bosses add fins too.

Usage (from ad-system root):
  python3 tools/equipment_zone_drops.py [--out DIR] [--preview-dir DIR]
Then `npm run art:sync` in ad-frontend.
"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import equipment_metal_ladder as L  # noqa: E402
import equipment_motifs as M  # noqa: E402
import equipment_drop_shapes as S  # noqa: E402

ROOT = L.ROOT
FIN_SLOTS = set(M.FIN_ANCHORS)

# zone: metal, deep metal, accent stone, strap, wood, highlight, default emblem
ZONES = {
    "hearthmeadow": (L.METALS[1][0], L.METALS[1][1], ("#d6f0b0", "#86bc62", "#4e7c3a"), L.SLATE,
                     ("#c09a78", "#8e664c", "#5c4030"), "#ffe2c8", "leaves"),
    "ironroot_quarry": (("#ddd6ca", "#a69d8e", "#6e6658"), ("#cf9066", "#9a5c3c", "#6a3c28"),
                        ("#ffd08a", "#f0903a", "#b0502a"), L.SLATE, ("#d0aa80", "#9c7450", "#64462e"), "#fff4e6", "gem"),
    "tideglass_coast": (("#d8f2ec", "#86c4bc", "#4e8a88"), ("#f6b6a6", "#d0786a", "#8e4a48"),
                        ("#fffaf4", "#e8dcd4", "#b8a8a8"), ("#8aa0c8", "#5a6e9c", "#3a4670"),
                        ("#e6d2b0", "#b49a78", "#7a6448"), "#f4fffc", "wave"),
    "thornwatch_marsh": (("#ccd8a4", "#8a9c62", "#5a6a40"), ("#ae9ebe", "#6e5c84", "#463a58"),
                         ("#ecfaa8", "#b4d050", "#6e8a2a"), ("#c09070", "#8a5c40", "#5a3a28"),
                         ("#a8a080", "#76704e", "#4a4632"), "#f6ffe4", "bubbles"),
    "sunken_archive": (("#f8eed8", "#d8c49c", "#a08a66"), ("#808ebc", "#46547e", "#2a3254"),
                       ("#aee4e4", "#4ea4a8", "#2c6670"), L.OXBLOOD, ("#c89a70", "#8e6448", "#5a3c2c"), "#fffaf0", "book"),
    "stormpeak_range": (("#f4f9fc", "#c4d8e8", "#8aa4bc"), ("#a0aabc", "#646e88", "#3e465c"),
                        ("#fff6b0", "#f0d050", "#b09030"), ("#c8c0b4", "#968c80", "#645a50"),
                        ("#d8ccb4", "#a2947a", "#6c604c"), "#ffffff", "bolt"),
    "obsidian_foundry": (("#958e9e", "#4a4452", "#2a2630"), L.EMBER, ("#ffd08a", "#f07a3a", "#a83a22"),
                         ("#a09488", "#6c6258", "#423a34"), ("#8a7a70", "#5a4c44", "#3a302a"), "#f0e6f4", "flame"),
    "moonveil_necropolis": (("#f6f2e6", "#d4ccb8", "#9a917e"), ("#aea6cc", "#6e6894", "#46405e"),
                            ("#ecf2ff", "#a8b8e0", "#6a7aa8"), ("#7a7088", "#4c4458", "#2e2836"),
                            ("#c8c0d0", "#8e86a0", "#5c5670"), "#ffffff", "crescent"),
    "verdant_expanse": (("#c8e2a4", "#7aae5a", "#4a7838"), ("#cc9c74", "#8e5e40", "#5a3a28"),
                        ("#ffccdc", "#e078a0", "#a04468"), ("#7a9a5a", "#4e6e3a", "#324a26"),
                        ("#b8a070", "#7e6a44", "#52442a"), "#f4ffe6", "leaves"),
    "crystal_rift": (("#f8f4ff", "#d4c8f0", "#9a88c8"), ("#aecaf2", "#6a8ad0", "#3e5498"),
                     ("#e4fcff", "#9ae0f0", "#5aa0c0"), L.SLATE, ("#d8d0ec", "#a498c8", "#6c6294"), "#ffffff", "crystal"),
    "voidborne_citadel": (("#a29ab0", "#5a5068", "#322a40"), ("#cc6a7e", "#8a3448", "#541c2c"),
                          ("#ccaef2", "#8a5ad0", "#4e2c88"), ("#c0a890", "#8a7058", "#5a4636"),
                          ("#7e7094", "#4c4060", "#2c2440"), "#f0e8fa", "voideye"),
    "astral_wastes": (("#d6ddf6", "#8a98cc", "#4e5a90"), ("#8272bc", "#4a3a84", "#2a2050"),
                      ("#fff6c4", "#f0d070", "#b09038"), L.OXBLOOD, ("#b6bce0", "#7a80b0", "#4a4e7a"), "#f8faff", "star"),
}

REGION_ZONE = {"Hearthmeadow": "hearthmeadow", "Ironroot Quarry": "ironroot_quarry", "Tideglass Coast": "tideglass_coast",
               "Thornwatch Marsh": "thornwatch_marsh", "Sunken Archive": "sunken_archive",
               "Stormpeak Range": "stormpeak_range", "Obsidian Foundry": "obsidian_foundry",
               "Moonveil Necropolis": "moonveil_necropolis", "Verdant Expanse": "verdant_expanse",
               "Crystal Rift": "crystal_rift"}

# first match wins; "wings" adds fins on armour/shields, else a feather emblem
KEYWORDS = [
    ("amber", "gem"), ("frost", "snowflake"), ("saltforged", "wave"), ("plague", "bubbles"), ("drowned", "wave"),
    ("wing", "wings"), ("feather", "wings"), ("eye", "eye"), ("lens", "eye"), ("oracle", "eye"), ("seer", "eye"),
    ("fang", "fangs"), ("tooth", "fangs"), ("maw", "fangs"), ("hunger", "fangs"), ("claw", "claws"),
    ("panther", "claws"), ("varkhoss", "claws"), ("crown", "crown"), ("king", "crown"), ("regent", "crown"),
    ("sovereign", "crown"), ("signet", "crown"), ("commander", "crown"), ("emperor", "crown"), ("word", "crown"),
    ("moon", "crescent"), ("eclipse", "crescent"), ("pale", "crescent"), ("singularity", "voideye"),
    ("horizon", "voideye"), ("last light", "sun"), ("sun", "sun"), ("constellation", "star"), ("star", "star"),
    ("astral", "star"), ("wisp", "star"), ("flame", "flame"), ("ember", "flame"), ("cinder", "flame"),
    ("ash", "flame"), ("forge", "flame"), ("anvil", "flame"), ("hammer", "flame"), ("spark", "flame"),
    ("bellows", "flame"), ("crucible", "flame"), ("slag", "flame"), ("soot", "flame"), ("obsidian", "flame"),
    ("testament", "flame"), ("shell", "shell"), ("carapace", "shell"), ("tortoise", "shell"), ("crab", "shell"),
    ("coral", "shell"), ("pearl", "pearl"), ("abyssal", "pearl"), ("scale", "scales"), ("hydra", "scales"),
    ("heartwood", "tree"), ("root", "tree"), ("seed", "tree"), ("roads", "tree"), ("thorn", "leaves"),
    ("briar", "leaves"), ("vine", "leaves"), ("bloom", "leaves"), ("petal", "leaves"), ("bark", "leaves"),
    ("overgrowth", "leaves"), ("nymph", "leaves"), ("howl", "leaves"), ("crystal", "crystal"), ("shard", "crystal"),
    ("prism", "crystal"), ("facet", "crystal"), ("glint", "crystal"), ("quartz", "crystal"),
    ("refraction", "crystal"), ("glass", "crystal"), ("rift", "voideye"), ("storm", "bolt"), ("thunder", "bolt"),
    ("static", "bolt"), ("tempest", "bolt"), ("squall", "bolt"), ("frost", "snowflake"), ("snow", "snowflake"),
    ("whiteout", "snowflake"), ("avalanche", "snowflake"), ("quill", "quill"), ("letter", "quill"),
    ("tome", "book"), ("ink", "book"), ("vellum", "book"), ("origami", "book"), ("catalogue", "book"),
    ("index", "book"), ("marginalia", "book"), ("lecturer", "book"), ("curator", "book"), ("librarian", "book"),
    ("stacks", "book"), ("skull", "skull"), ("grave", "skull"), ("crypt", "skull"), ("tomb", "skull"),
    ("bone", "skull"), ("mausoleum", "skull"), ("necromancer", "skull"), ("wailing", "skull"),
    ("void", "voideye"), ("null", "voideye"), ("dread", "voideye"), ("shadow", "voideye"), ("night", "voideye"),
    ("phase", "swirl"), ("coil", "swirl"), ("horn", "horns"), ("tide", "wave"), ("wave", "wave"),
    ("undertow", "wave"), ("kelp", "wave"), ("salt", "wave"), ("siren", "wave"), ("wake", "wave"),
    ("drowned", "wave"), ("waterlogged", "wave"), ("well", "wave"), ("pelt", "paw"), ("fur", "paw"),
    ("hide", "paw"), ("hex", "bubbles"), ("witch", "bubbles"), ("rot", "bubbles"), ("bile", "bubbles"),
    ("plague", "bubbles"), ("brood", "bubbles"), ("mire", "bubbles"), ("mercy", "bubbles"), ("bell", "bell"),
    ("song", "bell"), ("hymn", "bell"), ("choir", "bell"), ("cantor", "bell"), ("echo", "bell"), ("joke", "bell"),
    ("prayer", "arch"), ("heart", "heart"), ("antler", "antlers"), ("amber", "gem"),
]


def motif_for(name, default):
    low = name.lower()
    for key, motif in KEYWORDS:
        if key in low:
            return motif
    return default


def feature_tier(tier, rank):
    bump = {"normal": 1, "elite": 3, "boss": 5, "hidden": 6}[rank]
    return max(3, min(10, tier + bump))


ZONE_ORDER = ["hearthmeadow", "ironroot_quarry", "tideglass_coast", "thornwatch_marsh", "sunken_archive",
              "stormpeak_range", "obsidian_foundry", "moonveil_necropolis", "verdant_expanse", "crystal_rift",
              "voidborne_citadel", "astral_wastes"]


def ornament_level(zone, rank):
    """1-9: rises with region depth; elites +1, bosses +3, hidden boss drops +4."""
    base = 1 + ZONE_ORDER.index(zone) // 2
    return min(9, base + {"normal": 0, "elite": 1, "boss": 3, "hidden": 4}[rank])


def darken(c, f):
    def one(h):
        r, g, b = (int(h[k:k + 2], 16) for k in (1, 3, 5))
        return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f * 1.04 if b * f * 1.04 < 255 else 255))
    return tuple(one(h) for h in c)


def drop_body(item, zone, rank, prefix):
    cu, deep, stone, strap, wood, hic, default = ZONES[zone]
    tier, slot, name = item["tier"], item["slot"], item["name"]
    boss = rank in ("boss", "hidden")
    if boss:   # oppressive: darker metal, bright stones stay bright
        f = 0.62 if rank == "hidden" else 0.72
        cu, deep = darken(cu, f), darken(deep, f * 0.9)
    st = L.Style(min(tier, 20), {"cu": cu, "cuDeep": deep, "trim": deep, "stone": stone, "gem": stone,
                                 "slate": strap, "wood": wood, **M.EXTRA}, hic)
    st.palette.setdefault("cloth", ("#f6ead0", "#dcc69c", "#a68e68"))
    st.hi_strap = "#f0e8dc"
    i = L.Icon(prefix, st)
    lvl = ornament_level(zone, rank)
    motif = motif_for(name, default)
    wings = motif == "wings"
    if wings:
        motif = "feather" if slot not in FIN_SLOTS else default
    variant = S.pick_variant(slot, name, boss)
    escale = 1.0 + 0.04 * lvl
    if variant and slot in ("shield", "helm") and not boss and sum(map(ord, name)) % 4 == 0:
        variant = None   # a quarter of non-boss shields and helms keep the classic silhouette
    if variant:
        S.WEAPONS[slot][variant](i, lvl, boss, motif)
        if slot == "helm" and boss and variant != "great":
            S.boss_spikes(i, "helm")
    else:
        L.DRAW[slot](i, feature_tier(tier, rank))
        if slot in FIN_SLOTS and (wings or lvl >= 6 or boss):
            M.place_fins(i, slot)
        M.place_emblem(i, slot, motif, escale)
        if boss:
            S.boss_spikes(i, slot)
            if slot == "amulet":
                S.spiked_halo(i, 128, 166, 46)
            elif slot == "ring":
                S.spiked_halo(i, 128, 88, 36, 8)
    return i.render(L.tier_scale(tier) * S.FIT.get(variant, 1.0)), f"{motif}/{variant or slot}"


def items():
    cat = json.load(open(L.CATALOGUE))
    bosses = json.load(open(os.path.join(ROOT, "data/content/bosses.json")))
    bosses = {b["id"]: b for b in (bosses if isinstance(bosses, list) else bosses["bosses"])}
    out = []
    for e in cat:
        s = e["source"]
        if s["type"] == "zone_rank_drop":
            out.append((e, s["zone_id"], s["rank"]))
        elif s["type"] == "hidden_boss_drop" and e["id"] not in ("hidden_01", "hidden_02"):
            out.append((e, REGION_ZONE[bosses[s["boss_id"]]["region"]], "hidden"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=L.SVG_DIR)
    ap.add_argument("--preview-dir")
    a = ap.parse_args()
    rows = items()
    groups = {}
    for e, zone, rank in rows:
        body, motif = drop_body(e, zone, rank, "")
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" '
               f'role="img" aria-labelledby="title desc"><title id="title">{e["name"]}</title>'
               f'<desc id="desc">Soft storybook drop illustration ({zone.replace("_", " ")}, {rank}); '
               f'transparent background. Catalogue ID {e["id"]}.</desc>{body}</svg>\n')
        with open(os.path.join(a.out, f"{e['id']}.svg"), "w") as f:
            f.write(svg)
        groups.setdefault("hidden" if rank == "hidden" else zone, []).append((e, zone, rank, motif))
    print(f"wrote {len(rows)} SVGs to {a.out}")
    if a.preview_dir:
        for g, its in groups.items():
            cell, cols = 150, 10
            nrows = math.ceil(len(its) / cols)
            W, H = cols * (cell + 16) + 16, nrows * (cell + 86) + 16
            parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
                     f'<rect width="{W}" height="{H}" fill="#f7ecd6"/>']
            for k, (e, zone, rank, motif) in enumerate(its):
                x, y = 16 + (k % cols) * (cell + 16), 16 + (k // cols) * (cell + 86)
                parts.append(f'<svg x="{x}" y="{y}" width="{cell}" height="{cell}" viewBox="0 0 256 256">'
                             f'{drop_body(e, zone, rank, f"a{k}")[0]}</svg>')
                parts.append(f'<rect x="{x}" y="{y+cell+2}" width="52" height="52" rx="8" fill="#e9dcc2"/>')
                parts.append(f'<svg x="{x+2}" y="{y+cell+4}" width="48" height="48" viewBox="0 0 256 256">'
                             f'{drop_body(e, zone, rank, f"b{k}")[0]}</svg>')
                nm = e["name"].replace("&", "and").replace("’", "'")
                parts.append(f'<text x="{x+58}" y="{y+cell+20}" font-family="sans-serif" font-size="11" fill="#6b2a35">{nm[:16]}</text>'
                             f'<text x="{x+58}" y="{y+cell+34}" font-family="sans-serif" font-size="11" fill="#6b2a35">{nm[16:32]}</text>'
                             f'<text x="{x+58}" y="{y+cell+50}" font-family="sans-serif" font-size="10" fill="#9a6a60">{rank[0].upper()} · {motif}</text>')
            parts.append("</svg>")
            with open(os.path.join(a.preview_dir, f"drops_{g}.svg"), "w") as f:
                f.write("".join(parts))


if __name__ == "__main__":
    main()
