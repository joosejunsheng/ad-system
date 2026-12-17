#!/usr/bin/env python3
"""Refresh generated combat-balance averages from canonical monsters."""

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "data" / "content"
PAGE = ROOT / "docs" / "catalogue" / "tables" / "combat_balance.md"


def average(values):
    return round(sum(values) / len(values), 1)


def refresh(content=CONTENT, page=PAGE):
    balance_path = content / "combat_balance.json"
    balance = json.loads(balance_path.read_text())
    monsters = json.loads((content / "monsters.json").read_text())["monsters"]
    groups = defaultdict(list)
    for monster in monsters:
        groups[(monster["zone_id"], monster["rank"])].append(monster)
    for zone in balance["zones"]:
        for rank in ("normal", "elite", "boss"):
            group = groups[(zone["zone_id"], rank)]
            entry = zone["monster_ranks"][rank]
            entry["average_hp"] = average([m["max_hp"] for m in group])
            entry["average_outgoing_attack"] = average([max(m["physical_attack"], m["magic_attack"]) for m in group])
    balance_path.write_text(json.dumps(balance, indent=2) + "\n")
    rows = [
        "# Combat equipment and monster balance anchors",
        "",
        "Generated proposed validation anchors. Each row compares a zone's supplied monster averages with the highest equipment tier intended for that zone. It is not runtime activation or a player-facing power-score system.",
        "",
        "| Zone | Tier band | Equip level | Weapon base max | Full armour defense max | Normal HP / attack | Elite HP / attack | Boss HP / attack |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for zone in balance["zones"]:
        ranks = zone["monster_ranks"]
        def cell(rank):
            r = ranks[rank]
            return f"{r['average_hp']:.0f} / {r['average_outgoing_attack']:.1f}"
        reference = zone["reference_player"]
        rows.append("| {} | {}–{} | {} | {} | {} | {} | {} | {} |".format(
            zone["zone_id"], zone["tier_min"], zone["tier_max"], reference["equip_level"],
            reference["weapon_base_max"], reference["armour_set_defense_max"], cell("normal"), cell("elite"), cell("boss")))
    page.write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    refresh()
