#!/usr/bin/env python3
"""Apply the versioned shared combat-calibration curve to monster content.

This tool preserves each monster's rank, skills, loot and relative archetype
identity. It changes only max_hp and outgoing physical/magic attack through one
zone/rank formula. Use --output for a reviewable candidate; never edit entries
by hand.
"""

import argparse
import copy
import json
import math
from collections import defaultdict
from pathlib import Path

CALIBRATION_VERSION = "combat_calibration_v1"
NORMAL_HP_START = 862.0
NORMAL_HP_END = 11000.0
NORMAL_DPS_START = 16.8
NORMAL_DPS_END = 30.0
# Elite and boss health carry their intended gear-check identity. Outgoing
# damage is deliberately restrained: long Farm/boss fights already amplify
# incoming pressure, while monster source-rank gear creates player-power
# variance. Health, not arbitrary one-shots, should be the primary check.
RANK_HP = {"normal": 1.0, "elite": 7.0, "boss": 10.0}
RANK_OUTGOING = {"normal": 1.0, "elite": 1.05, "boss": 1.20}
MIN_ARCHETYPE_FACTOR = 0.70
MAX_ARCHETYPE_FACTOR = 1.35


def geometric(start, end, coordinate):
    return start * ((end / start) ** coordinate)


def target(zone_index, zone_count, rank):
    coordinate = 0 if zone_count <= 1 else zone_index / (zone_count - 1)
    return (
        geometric(NORMAL_HP_START, NORMAL_HP_END, coordinate) * RANK_HP[rank],
        geometric(NORMAL_DPS_START, NORMAL_DPS_END, coordinate) * RANK_OUTGOING[rank],
    )


def calibrate(monsters, zones):
    """Return calibrated copies using only zone order and monster rank."""
    output = copy.deepcopy(monsters)
    by_group = defaultdict(list)
    for monster in output:
        by_group[(monster["zone_id"], monster["rank"])].append(monster)

    for zone_index, zone_id in enumerate(zones):
        for rank in ("normal", "elite", "boss"):
            group = by_group[(zone_id, rank)]
            if not group:
                continue
            source_hp = sum(monster["max_hp"] for monster in group) / len(group)
            source_outgoing = sum(max(monster["physical_attack"], monster["magic_attack"]) for monster in group) / len(group)
            if source_hp <= 0 or source_outgoing <= 0:
                raise ValueError(f"{zone_id}/{rank} has nonpositive scaling source")
            target_hp, target_outgoing = target(zone_index, len(zones), rank)
            hp_weights = [min(MAX_ARCHETYPE_FACTOR, max(MIN_ARCHETYPE_FACTOR, monster["max_hp"] / source_hp)) for monster in group]
            outgoing_weights = [min(MAX_ARCHETYPE_FACTOR, max(MIN_ARCHETYPE_FACTOR, max(monster["physical_attack"], monster["magic_attack"]) / source_outgoing)) for monster in group]
            hp_weight_mean = sum(hp_weights) / len(hp_weights)
            outgoing_weight_mean = sum(outgoing_weights) / len(outgoing_weights)
            for monster, hp_weight, outgoing_weight in zip(group, hp_weights, outgoing_weights):
                monster["max_hp"] = max(1, round(target_hp * hp_weight / hp_weight_mean))
                multiplier = (target_outgoing * outgoing_weight / outgoing_weight_mean) / max(monster["physical_attack"], monster["magic_attack"])
                monster["physical_attack"] = round(monster["physical_attack"] * multiplier, 1)
                monster["magic_attack"] = round(monster["magic_attack"] * multiplier, 1)
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--zones", nargs="+", required=True)
    args = parser.parse_args()

    source = json.loads(args.input.read_text())
    source["monsters"] = calibrate(source["monsters"], args.zones)
    source["balance_version"] = CALIBRATION_VERSION
    args.output.write_text(json.dumps(source, indent=2) + "\n")
    summary = {"balance_version": CALIBRATION_VERSION, "monsters": len(source["monsters"]), "zones": len(args.zones), "output": str(args.output)}
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
