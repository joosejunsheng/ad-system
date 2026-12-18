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

    def test_tideglass_challenge_chain_and_rewards(self):
        content = load("boss_challenges.json")
        zones = {z["zone_id"]: z for z in content["zones"]}
        self.assertEqual(len(zones), 12)
        self.assertEqual(zones["ironroot_quarry"]["unlocks_zone_id"], "tideglass_coast")
        zone = zones["tideglass_coast"]
        salt = "tideglass_coast_boss_01_the_salt_leviathan"
        glass = "tideglass_coast_boss_02_the_glass_reaper"
        self.assertEqual((zone["first_boss_id"], zone["final_boss_id"], zone["unlocks_zone_id"]),
                         (salt, glass, "thornwatch_marsh"))
        self.assertEqual((zone["sigil_item_id"], zone["sigil_name"], zone["sigil_chance"]),
                         ("sigil_tideglass_coast", "Tideglass Coast Boss Sigil", 0.20))
        self.assertEqual(content["sell_prices"][zone["sigil_item_id"]], 30)
        self.assertEqual([(b["monster_id"], b["trophy_item_id"], b["trophy_name"],
                           content["sell_prices"].get(b["trophy_item_id"])) for b in zone["bosses"]],
                         [(salt, "trophy_salt_leviathan_scale", "Salt Leviathan Scale", 80),
                          (glass, "trophy_glass_reaper_shard", "Glass Reaper Shard", 120)])

    def test_thornwatch_challenge_chain_and_rewards(self):
        """Decision 119: Thornwatch opens behind a Glass Reaper win."""
        content = load("boss_challenges.json")
        zone = next(z for z in content["zones"] if z["zone_id"] == "thornwatch_marsh")
        hydra = "thornwatch_marsh_boss_01_the_bog_hydra"
        king = "thornwatch_marsh_boss_02_the_thorn_king"
        self.assertEqual((zone["first_boss_id"], zone["final_boss_id"], zone["unlocks_zone_id"]),
                         (hydra, king, "sunken_archive"))
        self.assertEqual((zone["sigil_item_id"], zone["sigil_chance"]), ("sigil_thornwatch_marsh", 0.20))
        self.assertEqual(content["sell_prices"][zone["sigil_item_id"]], 50)
        self.assertEqual([(b["monster_id"], b["trophy_item_id"], content["sell_prices"].get(b["trophy_item_id"]))
                          for b in zone["bosses"]],
                         [(hydra, "trophy_bog_hydra_fang", 120), (king, "trophy_thorn_king_crown", 180)])

    def test_every_zone_has_named_per_monster_gear(self):
        """Decisions 118 and 120: every zone names its gear and drops it only from its monster."""
        monsters = {row["monster_id"]: row for row in load("monsters.json")["monsters"]}
        loot = load("loot_tables.json")["loot_tables"]
        gear = [row for row in load("equipment.json") if row["source"]["type"] in ("monster_drop", "zone_rank_drop")]
        self.assertEqual(len(gear), 12 * 19)
        self.assertEqual(len({row["name"] for row in gear}), len(gear))
        owners = {}
        for monster in monsters.values():
            for drop in loot[monster["loot_profile"]].get("equipment_drops", []):
                owners.setdefault(drop["template_id"], []).append(monster["monster_id"])
        for row in gear:
            self.assertNotIn("Placeholder", row["name"])
            self.assertEqual(owners.get(row["id"]), [row["source"]["monster_id"]], row["id"])
        profiles = [m["loot_profile"] for m in monsters.values()]
        self.assertEqual(len(profiles), len(set(profiles)))

    def test_challenge_chain_reaches_astral_wastes(self):
        """Decision 120: each final boss opens the next zone; Astral Wastes ends the chain."""
        zones = load("boss_challenges.json")["zones"]
        order = list(dict.fromkeys(m["zone_id"] for m in load("monsters.json")["monsters"]))
        self.assertEqual([z["zone_id"] for z in zones], order)
        for zone, following in zip(zones, order[1:] + [""]):
            self.assertEqual(zone["unlocks_zone_id"], following, zone["zone_id"])
            self.assertEqual(zone["sigil_chance"], 0.20, zone["zone_id"])
        self.assertEqual(zones[-1]["final_boss_id"], "astral_wastes_boss_02_the_last_star")

    def test_gear_chance_per_kill_never_falls_zone_to_zone(self):
        """Decision 120: deeper zones drop gear at least as often, rank by rank."""
        monsters = load("monsters.json")["monsters"]
        loot = load("loot_tables.json")["loot_tables"]
        order = list(dict.fromkeys(m["zone_id"] for m in monsters))
        previous = {}
        for zone in order:
            for rank in ("normal", "elite", "boss"):
                chances = []
                for m in monsters:
                    drops = loot[m["loot_profile"]].get("equipment_drops", []) if m["zone_id"] == zone and m["rank"] == rank else []
                    if drops:
                        miss = 1.0
                        for drop in drops:
                            miss *= 1 - drop["chance"]
                        chances.append(1 - miss)
                self.assertTrue(chances, (zone, rank))
                self.assertGreaterEqual(min(chances) + 1e-9, previous.get(rank, 0), (zone, rank))
                previous[rank] = min(chances)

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


    def test_everything_sells(self):
        """Decision 127: every stack item and gear template has a price; crafting adds value; no shop resale profit."""
        content = load("boss_challenges.json")
        stack, gear = content["sell_prices"], content["equipment_sell_prices"]
        self.assertEqual((stack["ore_05"], stack["bar_05"], stack["food_05"], stack["potion_05"]), (10, 36, 12, 36))
        self.assertEqual((stack["potion_02"], gear["gear_sword_01"], gear["gear_helm_01"]), (5, 25, 15))
        self.assertEqual(stack["aether_dust"], 1)
        self.assertNotIn("emblem_bulwark", gear)
        for zone in content["zones"]:
            self.assertGreater(stack[zone["sigil_item_id"]], 0)
        self.assertEqual(stack["trophy_last_star_ember"], 600)


if __name__ == "__main__":
    unittest.main()
