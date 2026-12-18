#!/usr/bin/env python3
"""Smooth late-Farm outgoing damage and make boss spikes explicit.

The health curve in ``smooth_monster_curve.py`` already proved that normal and
elite clear time is smooth. Real-engine loadout probes then showed that the
last three zones still fail from incoming damage, not health: Crystal Rift
passes at 80% of current Farm outgoing damage, Voidborne Citadel at 60%, and
Astral Wastes at 40%. Those are rank-wide, zone-owned factors, so each
monster keeps its family, physical/magic mix, and relative threat.

Boss base attacks are not changed here. ``set_boss_targets.py`` remains the
single solver for their sustained pressure and health. Boss slam/nova
coefficients are strengthened so a boss has visibly larger periodic hits than
an elite without forcing a raw-stat comparison that ignores cooldowns,
mitigation, food, and boss duration.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from monster_content import CATALOGUE_PAGE, CONTENT, write_monsters  # noqa: E402

FARM_DAMAGE_FACTORS = {
    "moonveil_necropolis": 0.9,
    "verdant_expanse": 0.8,
    "crystal_rift": 0.7,
    "voidborne_citadel": 0.5,
    "astral_wastes": 0.35,
}
BOSS_SKILL_COEFFICIENTS = {"boss_slam": 1.8, "boss_nova": 2.0}


def _scale(value, factor):
    scaled = value * factor
    return round(scaled) if isinstance(value, int) else round(scaled, 1)


def smooth(monsters):
    """Return transformed monsters and the deterministic transformation report."""
    output = []
    changed = []
    for source in monsters:
        monster = dict(source)
        monster["skills"] = [dict(skill) for skill in source["skills"]]
        if monster["rank"] in {"normal", "elite"}:
            factor = FARM_DAMAGE_FACTORS.get(monster["zone_id"], 1.0)
            if factor != 1.0:
                old = (monster["physical_attack"], monster["magic_attack"])
                monster["physical_attack"] = _scale(monster["physical_attack"], factor)
                monster["magic_attack"] = _scale(monster["magic_attack"], factor)
                changed.append({"monster_id": monster["monster_id"], "rank": monster["rank"], "factor": factor, "attack": [*old, monster["physical_attack"], monster["magic_attack"]]})
        elif monster["rank"] == "boss":
            for skill in monster["skills"]:
                coefficient = BOSS_SKILL_COEFFICIENTS.get(skill["id"])
                if coefficient is not None:
                    skill["coefficient"] = coefficient
                    changed.append({"monster_id": monster["monster_id"], "rank": "boss", "skill": skill["id"], "coefficient": coefficient})
        output.append(monster)
    return output, {"farm_damage_factors": FARM_DAMAGE_FACTORS, "boss_skill_coefficients": BOSS_SKILL_COEFFICIENTS, "changed": len(changed), "entries": changed}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    parser.add_argument("--content", type=Path, default=CONTENT)
    parser.add_argument("--catalogue-page", type=Path, default=CATALOGUE_PAGE)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    source = json.loads((args.content / "monsters.json").read_text())
    source["monsters"], report = smooth(source["monsters"])
    write_monsters(source, args.version, args.content, args.catalogue_page)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"balance_version": args.version, "changed": report["changed"]}))


if __name__ == "__main__":
    main()
