#!/usr/bin/env python3
"""Smooth the normal and elite health curve in kill time (decision 90).

Input is the backend's measurement of how fast the reference builds (mixed
gear, every weapon kind and emblem, each zone's entry level) kill every Farm
monster:

    cd ad-backend && go run ./cmd/balanceaudit -mode curve -kinds mixed > curve.json

The curve is set in what a player feels, kill time, not raw health:

- Hearthmeadow and Ironroot Quarry are anchors and do not change (decisions
  77 and 79 tuned them).
- From Tideglass Coast a normal takes NORMAL_SECONDS, growing
  NORMAL_GROWTH per zone, and an elite takes ELITE_MULTIPLE times as long.
- Each monster keeps its place within its rank: its time is the rank's time
  times its old health relative to the rank's mean, clamped to
  [MIN_WEIGHT, MAX_WEIGHT] and renormalised to mean 1.
- Health is solved from the builds' damage per second against that monster,
  counting its barrier: a shield restoring s of max health per second needs
  health = time x dps / (1 + s x time).
- base_xp scales with health, so XP per second of fighting, and therefore
  decision 79's pace to 99, is unchanged.

Bosses are left to set_boss_targets.py. Damage is not changed.
"""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from monster_content import CATALOGUE_PAGE, CONTENT, write_monsters  # noqa: E402

ANCHOR_ZONES = ("hearthmeadow", "ironroot_quarry")
NORMAL_SECONDS = 38.0
NORMAL_GROWTH = 0.02
ELITE_MULTIPLE = 5.5
MIN_WEIGHT = 0.8
MAX_WEIGHT = 1.25


def rank_seconds(zone_offset, rank):
    """Target median kill time of a rank, zone_offset zones after the first
    smoothed zone."""
    normal = NORMAL_SECONDS * (1 + NORMAL_GROWTH) ** zone_offset
    return normal * (ELITE_MULTIPLE if rank == "elite" else 1)


def solve_health(seconds, dps, shield_share_per_second):
    return seconds * dps / (1 + shield_share_per_second * seconds)


def smooth(monsters, curve):
    """Return (new monsters, report). Bosses and anchor zones are untouched."""
    measured = {}
    order = []
    for zone in curve["zones"]:
        order.append(zone["zoneId"])
        for row in zone["monsters"]:
            measured[row["monsterId"]] = row
    output = [dict(monster) for monster in monsters]
    groups = defaultdict(list)
    for monster in output:
        if monster["rank"] != "boss" and monster["zone_id"] not in ANCHOR_ZONES:
            groups[(monster["zone_id"], monster["rank"])].append(monster)
    first = next(index for index, zone in enumerate(order) if zone not in ANCHOR_ZONES)
    report = []
    for (zone, rank), group in groups.items():
        mean = sum(m["max_hp"] for m in group) / len(group)
        weights = [min(MAX_WEIGHT, max(MIN_WEIGHT, m["max_hp"] / mean)) for m in group]
        weight_mean = sum(weights) / len(weights)
        target = rank_seconds(order.index(zone) - first, rank)
        for monster, weight in zip(group, weights):
            row = measured.get(monster["monster_id"])
            if row is None:
                raise ValueError(f"curve has no row for {monster['monster_id']}")
            if row["maxHp"] != monster["max_hp"]:
                raise ValueError(f"curve for {monster['monster_id']} was measured at {row['maxHp']} HP, content has {monster['max_hp']}")
            seconds = target * weight / weight_mean
            old_hp, old_xp = monster["max_hp"], monster["base_xp"]
            monster["max_hp"] = max(1, round(solve_health(seconds, row["dps"], row["shieldPercentPerSecond"] / 100)))
            monster["base_xp"] = max(1.0, round(old_xp * monster["max_hp"] / old_hp, 1))
            report.append({"monster_id": monster["monster_id"], "rank": rank, "seconds": round(seconds, 1), "hp": [old_hp, monster["max_hp"]], "xp": [old_xp, monster["base_xp"]]})
    return output, report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--curve", type=Path, required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--content", type=Path, default=CONTENT)
    parser.add_argument("--catalogue-page", type=Path, default=CATALOGUE_PAGE)
    args = parser.parse_args()
    source = json.loads((args.content / "monsters.json").read_text())
    source["monsters"], report = smooth(source["monsters"], json.loads(args.curve.read_text()))
    write_monsters(source, args.version, args.content, args.catalogue_page)
    print(json.dumps({"balance_version": args.version, "changed": len(report)}))


if __name__ == "__main__":
    main()
