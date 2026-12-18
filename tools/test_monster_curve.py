#!/usr/bin/env python3
"""Tests for smooth_monster_curve.py, set_boss_targets.py and monster_content.py."""

import importlib.util
import unittest
from pathlib import Path


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


curve_tool = load("smooth_monster_curve")
boss_tool = load("set_boss_targets")
monster_content = load("monster_content")
damage_tool = load("smooth_monster_damage")


def monster(monster_id, zone, rank, hp, xp=10.0):
    return {"monster_id": monster_id, "zone_id": zone, "rank": rank, "max_hp": hp, "base_xp": xp, "physical_attack": 100, "magic_attack": 50.5}


class SmoothCurveTests(unittest.TestCase):
    def setUp(self):
        self.monsters = [
            monster("h_n", "hearthmeadow", "normal", 800),
            monster("t_n1", "tideglass_coast", "normal", 4000, 40.0),
            monster("t_n2", "tideglass_coast", "normal", 6000, 60.0),
            monster("t_e", "tideglass_coast", "elite", 30000, 200.0),
            monster("t_b", "tideglass_coast", "boss", 90000, 700.0),
        ]
        rows = {"t_n1": (4000, 100, 0), "t_n2": (6000, 100, 0), "t_e": (30000, 200, 0.428571), "h_n": (800, 50, 0)}
        self.curve = {"zones": [
            {"zoneId": "hearthmeadow", "monsters": [{"monsterId": "h_n", "maxHp": 800, "dps": 50, "shieldPercentPerSecond": 0}]},
            {"zoneId": "ironroot_quarry", "monsters": []},
            {"zoneId": "tideglass_coast", "monsters": [{"monsterId": k, "maxHp": v[0], "dps": v[1], "shieldPercentPerSecond": v[2]} for k, v in rows.items() if k != "h_n"]},
        ]}

    def test_first_smoothed_zone_hits_the_target_times(self):
        out, _ = curve_tool.smooth(self.monsters, self.curve)
        by = {m["monster_id"]: m for m in out}
        # Weights 0.8 and 1.2 average to 1: 38 x 0.8 x 100 and 38 x 1.2 x 100.
        self.assertEqual(3040, by["t_n1"]["max_hp"])
        self.assertEqual(4560, by["t_n2"]["max_hp"])
        # A lone elite: 38 x 5.5 = 209 s at 200 dps, less what its barrier restores.
        self.assertEqual(round(209 * 200 / (1 + 0.00428571 * 209)), by["t_e"]["max_hp"])

    def test_xp_follows_health_and_anchors_and_bosses_stay(self):
        out, _ = curve_tool.smooth(self.monsters, self.curve)
        by = {m["monster_id"]: m for m in out}
        self.assertEqual(30.4, by["t_n1"]["base_xp"])
        self.assertEqual(800, by["h_n"]["max_hp"])
        self.assertEqual(90000, by["t_b"]["max_hp"])

    def test_rejects_a_curve_measured_on_other_health(self):
        self.curve["zones"][2]["monsters"][0]["maxHp"] = 1
        with self.assertRaises(ValueError):
            curve_tool.smooth(self.monsters, self.curve)


class BossTargetTests(unittest.TestCase):
    def setUp(self):
        self.monsters = [monster("t_n", "tideglass_coast", "normal", 5000), monster("t_b", "tideglass_coast", "boss", 90000, 700.0)]
        self.targets = {"zones": [{"bosses": [{"monsterId": "t_b", "maxHp": 90000, "newMaxHp": 20000, "damageFactor": 0.25, "winAfter": 0.51, "reachable": True}]}]}

    def test_sets_health_and_scales_damage(self):
        out, _ = boss_tool.apply(self.monsters, self.targets)
        boss = out[1]
        self.assertEqual((20000, 25, 12.6, 700.0), (boss["max_hp"], boss["physical_attack"], boss["magic_attack"], boss["base_xp"]))
        self.assertEqual(5000, out[0]["max_hp"])

    def test_rejects_unreachable_or_stale_targets(self):
        self.targets["zones"][0]["bosses"][0]["reachable"] = False
        with self.assertRaises(ValueError):
            boss_tool.apply(self.monsters, self.targets)
        self.targets["zones"][0]["bosses"][0].update(reachable=True, maxHp=1)
        with self.assertRaises(ValueError):
            boss_tool.apply(self.monsters, self.targets)


class SmoothDamageTests(unittest.TestCase):
    def test_late_farm_damage_scales_by_zone_and_boss_moves_gain_spike_identity(self):
        monsters = [
            {**monster("m_n", "moonveil_necropolis", "normal", 100), "physical_attack": 100, "magic_attack": 50, "skills": []},
            {**monster("v_n", "verdant_expanse", "normal", 100), "physical_attack": 100, "magic_attack": 50, "skills": []},
            {**monster("c_e", "crystal_rift", "elite", 100), "physical_attack": 100, "magic_attack": 50, "skills": []},
            {**monster("a_n", "astral_wastes", "normal", 100), "physical_attack": 100, "magic_attack": 50, "skills": []},
            {**monster("a_b", "astral_wastes", "boss", 100), "physical_attack": 100, "magic_attack": 50, "skills": [{"id": "boss_slam", "coefficient": 1.5}, {"id": "boss_nova", "coefficient": 1.6}]},
        ]
        out, report = damage_tool.smooth(monsters)
        by = {entry["monster_id"]: entry for entry in out}
        self.assertEqual((90, 45), (by["m_n"]["physical_attack"], by["m_n"]["magic_attack"]))
        self.assertEqual((80, 40), (by["v_n"]["physical_attack"], by["v_n"]["magic_attack"]))
        self.assertEqual((70, 35), (by["c_e"]["physical_attack"], by["c_e"]["magic_attack"]))
        self.assertEqual((35, 18), (by["a_n"]["physical_attack"], by["a_n"]["magic_attack"]))
        self.assertEqual((100, 50), (by["a_b"]["physical_attack"], by["a_b"]["magic_attack"]))
        self.assertEqual([1.8, 2.0], [skill["coefficient"] for skill in by["a_b"]["skills"]])
        self.assertEqual({"moonveil_necropolis": 0.9, "verdant_expanse": 0.8, "crystal_rift": 0.7, "voidborne_citadel": 0.5, "astral_wastes": 0.35}, report["farm_damage_factors"])


class MonsterContentTests(unittest.TestCase):
    def sample(self):
        return {
            "monster_id": "elite_a", "name": "Elite A", "zone_name": "Tideglass Coast", "rank": "elite", "family": "undead",
            "counter_tags": ["mixed_defense", "physical_pressure"], "max_hp": 3000, "physical_attack": 278, "magic_attack": 170.5,
            "defense": 455, "magic_resistance": 455, "accuracy": 0.932, "evasion": 0.027, "crit_resistance": 0.086,
            "attack_speed": 0.772, "base_xp": 226.8, "coop_allowed": True,
            "skills": [{"id": "basic_strike", "channel": "physical", "coefficient": 1.0, "cooldown_s": 0}],
        }

    def test_csv_rows_follow_the_monsters_and_keep_line_endings(self):
        text = 'monster_id,max_hp,counter_tags,skills\r\nelite_a,6000,"[""x""]",[]\nelite_b,4000,[],[]\r\n'
        monsters = [dict(self.sample()), {"monster_id": "elite_b", "max_hp": 4000, "counter_tags": [], "skills": []}]
        out = monster_content.render_csv(text, monsters)
        self.assertEqual(
            'monster_id,max_hp,counter_tags,skills\r\n'
            'elite_a,3000,"[""mixed_defense"", ""physical_pressure""]","[{""id"":""basic_strike"",""channel"":""physical"",""coefficient"":1.0,""cooldown_s"":0}]"\n'
            'elite_b,4000,[],[]\r\n', out)

    def test_catalogue_tables_are_regenerated(self):
        page = "## 3. Tideglass Coast\n\nTheme\n\n| Rank | Monster |\n|---|---|\n| Elite | Old Name | stale |\n| Normal | Gone |\n\n## 4. Elsewhere\n"
        out = monster_content.render_catalogue_page(page, [self.sample()])
        self.assertIn("| Elite | Elite A | undead | mixed_defense, physical_pressure | 3,000 | 278 | 170.5 | 455 | 455 | 93.2% | 2.7% | 8.6% | 0.772 | 226.8 | Solo or party 2–6 | basic_strike (physical, 1.00×, 0s) |\n\n## 4. Elsewhere", out)
        self.assertNotIn("Old Name", out)
        self.assertNotIn("Gone", out)

    def test_versions_must_fit_the_battle_record(self):
        with self.assertRaises(ValueError):
            monster_content.check_version("v" * 64)
        monster_content.check_version("monsters_v4_2026_12_17")


if __name__ == "__main__":
    unittest.main(verbosity=2)
