#!/usr/bin/env python3
"""Regression tests for the systematic monster-calibration transform."""

import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).with_name("calibrate_monsters.py")
spec = importlib.util.spec_from_file_location("calibrate_monsters", MODULE)
calibrate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calibrate)


class CalibrationTransformTests(unittest.TestCase):
    def test_zone_rank_means_follow_targets_but_keep_archetype_spread(self):
        monsters = [
            {"monster_id": "a", "zone_id": "hearthmeadow", "rank": "normal", "max_hp": 800, "physical_attack": 10, "magic_attack": 0},
            {"monster_id": "b", "zone_id": "hearthmeadow", "rank": "normal", "max_hp": 1200, "physical_attack": 30, "magic_attack": 0},
        ]
        calibrated = calibrate.calibrate(monsters, ["hearthmeadow"])
        self.assertEqual(862, round(sum(m["max_hp"] for m in calibrated) / 2))
        self.assertEqual(16.8, round(sum(max(m["physical_attack"], m["magic_attack"]) for m in calibrated) / 2, 1))
        self.assertGreater(calibrated[1]["max_hp"], calibrated[0]["max_hp"])
        self.assertGreater(calibrated[1]["physical_attack"], calibrated[0]["physical_attack"])

    def test_rank_multipliers_are_applied_from_one_shared_model(self):
        monsters = [
            {"monster_id": "normal", "zone_id": "hearthmeadow", "rank": "normal", "max_hp": 1000, "physical_attack": 10, "magic_attack": 0},
            {"monster_id": "elite", "zone_id": "hearthmeadow", "rank": "elite", "max_hp": 1000, "physical_attack": 10, "magic_attack": 0},
            {"monster_id": "boss", "zone_id": "hearthmeadow", "rank": "boss", "max_hp": 1000, "physical_attack": 10, "magic_attack": 0},
        ]
        calibrated = {m["rank"]: m for m in calibrate.calibrate(monsters, ["hearthmeadow"])}
        self.assertEqual(862, calibrated["normal"]["max_hp"])
        self.assertEqual(2327, calibrated["elite"]["max_hp"])
        self.assertEqual(4310, calibrated["boss"]["max_hp"])
        self.assertEqual(16.8, calibrated["normal"]["physical_attack"])
        self.assertEqual(20.2, calibrated["elite"]["physical_attack"])
        self.assertEqual(24.4, calibrated["boss"]["physical_attack"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
