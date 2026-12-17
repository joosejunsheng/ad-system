#!/usr/bin/env python3
"""Apply every boss's difficulty target (decision 91).

Input is the backend's boss solver:

    cd ad-backend && go run ./cmd/balanceaudit -mode boss -kinds elite \
        -emblems vitality -boss-hours 8,72 -boss-heals 25 > bosses.json

Each zone's first boss becomes a likely (50%) win after about 8 hours of
Combat in that zone, its second after about 72, for the reference build
(elite drops, no boss drops, Vitality Emblem, median of the weapon kinds).
Damage was solved so a full-length fight eats about 25 of the 30 heals, then
health for the 50% win. This tool sets health and scales physical and magic
attack; nothing else changes. The 8- and 72-hour targets are where decision
79 placed Hearthmeadow's bosses for elite drops, so Hearthmeadow is solved
like every other zone and moves only a little. Run smooth_monster_curve.py
first: the curve and the targets are both measured on that content.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from monster_content import CATALOGUE_PAGE, CONTENT, write_monsters  # noqa: E402

def _scale(value, factor):
    scaled = value * factor
    return round(scaled) if isinstance(value, int) else round(scaled, 1)


def apply(monsters, targets):
    """Return (new monsters, report)."""
    if any(m.get("boss_pressure") is not None for m in monsters):
        raise ValueError("legacy median solver cannot overwrite authored boss contracts")
    solved = {}
    for zone in targets["zones"]:
        for boss in zone["bosses"]:
            solved[boss["monsterId"]] = boss
    output = [dict(monster) for monster in monsters]
    report = []
    for monster in output:
        if monster["rank"] != "boss":
            continue
        target = solved.get(monster["monster_id"])
        if target is None:
            raise ValueError(f"no boss target for {monster['monster_id']}")
        if target["maxHp"] != monster["max_hp"]:
            raise ValueError(f"target for {monster['monster_id']} was solved at {target['maxHp']} HP, content has {monster['max_hp']}")
        if not target["reachable"]:
            raise ValueError(f"{monster['monster_id']} has no reachable target")
        monster["max_hp"] = target["newMaxHp"]
        monster["physical_attack"] = _scale(monster["physical_attack"], target["damageFactor"])
        monster["magic_attack"] = _scale(monster["magic_attack"], target["damageFactor"])
        report.append({"monster_id": monster["monster_id"], "hp": [target["maxHp"], target["newMaxHp"]], "damage": target["damageFactor"], "win": target["winAfter"]})
    return output, report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--targets", type=Path, required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--content", type=Path, default=CONTENT)
    parser.add_argument("--catalogue-page", type=Path, default=CATALOGUE_PAGE)
    args = parser.parse_args()
    source = json.loads((args.content / "monsters.json").read_text())
    source["monsters"], report = apply(source["monsters"], json.loads(args.targets.read_text()))
    write_monsters(source, args.version, args.content, args.catalogue_page)
    print(json.dumps({"balance_version": args.version, "bosses": len(report)}))


if __name__ == "__main__":
    main()
