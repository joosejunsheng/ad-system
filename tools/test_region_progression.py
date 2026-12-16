#!/usr/bin/env python3
"""Regression tests for overlapping regions and first-region materials."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "content"


def load(name):
    with (DATA / name).open() as handle:
        return json.load(handle)


class RegionProgressionTest(unittest.TestCase):
    def test_hearthmeadow_exposes_all_tier_one_to_three_raw_families(self):
        resources = load("resources.json")
        raw_families = {"ore", "wood", "herb", "fish", "gem", "hide", "fibre"}
        for tier in (1, 2, 3):
            rows = [row for row in resources if row["tier"] == tier and row["family"] in raw_families]
            self.assertEqual(raw_families, {row["family"] for row in rows})
            for row in rows:
                self.assertIn("Hearthmeadow", row["regions"], row["id"])

    def test_ironroot_exposes_all_tier_two_to_five_raw_families(self):
        resources = load("resources.json")
        raw_families = {"ore", "wood", "herb", "fish", "gem", "hide", "fibre"}
        for tier in (2, 3, 4, 5):
            rows = [row for row in resources if row["tier"] == tier and row["family"] in raw_families]
            self.assertEqual(raw_families, {row["family"] for row in rows})
            for row in rows:
                self.assertIn("Ironroot Quarry", row["regions"], row["id"])

    def test_first_region_field_gear_inputs_are_all_available_in_hearthmeadow(self):
        resources = {row["id"]: row for row in load("resources.json")}
        equipment = {row["id"]: row for row in load("equipment.json")}
        field_recipes = [
            recipe for recipe in load("recipes.json")
            if recipe["output_id"] in equipment
            and equipment[recipe["output_id"]]["source"]["type"] == "recipe"
            and equipment[recipe["output_id"]]["tier"] <= 2
        ]
        self.assertTrue(field_recipes)
        for recipe in field_recipes:
            for ingredient in recipe["inputs"]:
                self.assertIn("Hearthmeadow", resources[ingredient["item_id"]]["regions"], (recipe["id"], ingredient))

    def test_hearthmeadow_monsters_have_distinct_material_profiles(self):
        monsters = [row for row in load("monsters.json")["monsters"] if row["zone_id"] == "hearthmeadow"]
        loot = load("loot_tables.json")["loot_tables"]
        normals = [row for row in monsters if row["rank"] == "normal"]
        signatures = {
            tuple((drop["item"], drop["chance"], drop["min"], drop["max"]) for drop in loot[row["loot_profile"]]["drops"])
            for row in normals
        }
        self.assertGreaterEqual(len(signatures), 6)


if __name__ == "__main__":
    unittest.main()
