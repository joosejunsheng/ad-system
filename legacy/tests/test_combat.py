import json
import random
import sqlite3
import tempfile
import time
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

from prototype import combat
from prototype.game import Game, GameError, HOURS_8, XP


class FixedRolls:
    """Feeds attack() exact hit and crit rolls."""
    def __init__(self, *rolls): self.rolls = list(rolls)
    def random(self): return self.rolls.pop(0)


def fighter(**overrides):
    stats, _ = combat.derive({})
    return {**stats, 'attack_type': 'physical', **overrides}


def monster(**overrides):
    return {**combat.BALANCE['monster_defaults'], 'max_hp': 100000, **overrides}


class FormulaTests(unittest.TestCase):
    def test_level_one_stats_match_specification(self):
        stats, attributes = combat.derive({})
        self.assertEqual(set(attributes.values()), {10})
        expected = dict(physical_attack=120, magic_attack=120, max_hp=1200, defense=120, magic_resistance=120, attack_speed=1.1,
                        accuracy=102, crit_chance=6, crit_damage=160, evasion=6, armor_penetration=1, magic_penetration=1,
                        crit_resistance=1, proc_chance=1, boss_damage=0, lifesteal=0, damage_reduction=0, cooldown_reduction=0, movement_speed=100)
        for stat, value in expected.items():
            self.assertAlmostEqual(stats[stat], value, msg=stat)

    def test_specification_examples(self):
        stats, _ = combat.derive({'strength': 90, 'intelligence': 90, 'agility': 40, 'luck': 40, 'dexterity': 40})
        self.assertAlmostEqual(stats['armor_penetration'], 10)   # STR 100 -> 10%
        self.assertAlmostEqual(stats['magic_penetration'], 10)
        self.assertAlmostEqual(stats['attack_speed'], 1.5)       # AGI 50
        self.assertAlmostEqual(stats['crit_damage'], 200)        # LUK 50
        self.assertAlmostEqual(stats['crit_chance'], 10)         # 5% + DEX 50 x 0.1
        self.assertAlmostEqual(stats['proc_chance'], 5)          # LUK 50 x 0.1 (base proc chance comes from the item)

    def test_caps_apply_after_attributes_and_gear(self):
        stats, _ = combat.derive({'dexterity': 2000, 'agility': 2000}, {'lifesteal': 90, 'damage_reduction': 90})
        self.assertEqual((stats['crit_chance'], stats['evasion'], stats['lifesteal'], stats['damage_reduction']), (75, 50, 20, 60))

    def test_hit_chance_is_accuracy_minus_evasion_with_floor(self):
        attacker = fighter(physical_attack=1000)
        self.assertTrue(combat.attack(attacker, monster(evasion=10), 10**6, FixedRolls(0.919, 0.99))['damage'] > 0)  # 92% hit
        self.assertTrue(combat.attack(attacker, monster(evasion=10), 10**6, FixedRolls(0.92, 0.99))['miss'])
        self.assertFalse(combat.attack(attacker, monster(evasion=500), 10**6, FixedRolls(0.049, 0.99))['miss'])     # 5% floor

    def test_damage_follows_the_calculation_order(self):
        attacker = fighter(physical_attack=1000, physical_damage_bonus=20, boss_damage=30, crit_chance=100, crit_damage=200, armor_penetration=10)
        boss = monster(defense=500, damage_reduction=20, boss=True, crit_resistance=0)
        hit = combat.attack(attacker, boss, 10**6, FixedRolls(0, 0))
        # 1000 x 1.2 x 1.3 x 2.0 x 1000/(1000+450) x 0.8 = 1721.38 -> 1721
        self.assertTrue(hit['crit'])
        self.assertEqual(hit['damage'], 1721)
        self.assertEqual(combat.attack(attacker, dict(boss, boss=False), 10**6, FixedRolls(0, 0))['damage'], 1324)  # boss damage only vs bosses

    def test_magic_uses_magic_attack_resistance_and_penetration(self):
        attacker = fighter(attack_type='magic', magic_attack=600, physical_attack=1, magic_penetration=10)
        hit = combat.attack(attacker, monster(defense=0, magic_resistance=500), 10**6, FixedRolls(0, 0.99))
        self.assertEqual(hit['damage'], round(600 * 1000 / 1450))

    def test_crit_resistance_reduces_crit_chance(self):
        attacker = fighter(crit_chance=10)
        self.assertTrue(combat.attack(attacker, monster(crit_resistance=2), 10**6, FixedRolls(0, 0.079))['crit'])
        self.assertFalse(combat.attack(attacker, monster(crit_resistance=2), 10**6, FixedRolls(0, 0.08))['crit'])

    def test_lifesteal_heals_from_damage_dealt_without_overhealing(self):
        player = fighter(physical_attack=100000, lifesteal=5, max_hp=1000, accuracy=1000)
        result = combat.encounter(player, monster(max_hp=1000, attack_speed=0.0001), 990, 0, 0, random.Random(1), record=True)
        self.assertTrue(result['won'])
        self.assertEqual(result['events'][0]['heal'], 10)  # 5% of 1000 actual damage is 50, capped at max HP
        self.assertEqual(result['hp'], 1000)

    def test_auto_eat_below_threshold(self):
        player = fighter(max_hp=1000, physical_attack=1)
        enemy = monster(max_hp=10**7, physical_attack=392, attack_speed=1)  # about 350 damage per hit
        result = combat.encounter(player, enemy, 400, 3, 300, random.Random(1))
        self.assertFalse(result['won'])
        self.assertEqual(result['eaten'], 3)  # eats at the start (40%) and after each surviving hit until food runs out


class IdleCombatTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / 'save.sqlite3'
        self.now = 1000000
        self.game = Game(self.path, clock=lambda: self.now, dev_tools=True, rng=random.Random(1))

    def tearDown(self): self.temp.cleanup()

    def act(self, op, payload=None):
        return self.game.transact(op, payload or {}, str(uuid.uuid4()))

    def hunt(self, monster_id, **payload):
        current = self.game.transact()['action']
        return self.act('start', dict(action=f'fight_{monster_id}', expected_action=current['id'] if current else None, **payload))

    def edit(self, **changes):
        with sqlite3.connect(self.path) as db:
            s = json.loads(db.execute('SELECT body FROM save').fetchone()[0])
            for key, value in changes.items():
                s[key].update(value) if isinstance(value, dict) else s.__setitem__(key, value)
            db.execute('UPDATE save SET body=?', (json.dumps(s),))

    def test_hunting_pays_xp_gold_and_hides_the_seed(self):
        self.edit(inventory={'food_01': 500})
        s = self.hunt('mossrat', food='food_01')
        self.assertNotIn('seed', s['action'])
        self.assertEqual(s['battle']['hp'], s['battle']['max_hp'])
        self.now += 3600
        s = self.game.transact()
        self.assertGreater(s['action']['credited'], 300)
        combat_skill = next(k for k in s['skills'] if k['id'] == 'combat')
        self.assertEqual(combat_skill['xp'], s['action']['credited'] * 6)
        self.assertEqual(s['gold'], s['action']['credited'])

    def test_split_settlement_matches_one_long_settlement(self):
        results = []
        for steps in [1, 60]:
            self.setUp()
            self.edit(inventory={'food_01': 60})  # runs out part-way, so the defeat path is compared too
            with patch('prototype.game.secrets.token_hex', return_value='fixed-seed'):
                self.hunt('mossrat', food='food_01')
            for _ in range(steps):
                self.now += 7200 // steps
                self.game.transact()
            s = self.game.transact()
            combat_xp = next(k['xp'] for k in s['skills'] if k['id'] == 'combat')
            results.append((s['last_action'], s['inventory'], s['gold'], combat_xp, s['history'][0]['message']))
            self.tearDown()
        self.assertEqual(results[0], results[1])

    def test_defeat_stops_hunting_and_keeps_equipment(self):
        self.edit(xp={'combat': XP[11]}, equipment=[dict(id='sword', template='gear_sword_01', stat=8, cap=12, attempts=3)], equipped='sword')
        self.hunt('bramble_warden')
        self.now += 3600
        s = self.game.transact()
        self.assertIsNone(s['action'])
        self.assertTrue(s['last_action']['reason'].startswith('Defeated by'))
        self.assertEqual(len(s['equipment']), 1)
        self.assertEqual(s['equipped'], 'sword')

    def test_food_extends_the_hunt_and_is_consumed(self):
        self.edit(xp={'combat': XP[11]}, inventory={'food_01': 100})
        self.hunt('bramble_warden', food='food_01')
        self.now += 300
        s = self.game.transact()
        self.assertIsNotNone(s['action'])
        self.assertGreater(s['action']['eaten'], 0)
        self.assertEqual(s['inventory']['food_01'], 100 - s['action']['eaten'])

    def test_eight_hour_limit_ends_the_hunt(self):
        self.edit(inventory={'food_01': 5000})
        self.hunt('mossrat', food='food_01')
        self.now += HOURS_8 + 600
        started = time.perf_counter()
        s = self.game.transact()
        self.assertLess(time.perf_counter() - started, 5)
        self.assertIsNone(s['action'])
        self.assertEqual(s['last_action']['reason'], 'Eight-hour limit reached')

    def test_level_gate_and_validation(self):
        with self.assertRaises(GameError): self.hunt('hollow_wisp')
        with self.assertRaises(GameError): self.hunt('mossrat', style='holy')
        with self.assertRaises(GameError): self.hunt('mossrat', food='ore_01')

    def test_attribute_allocation_snapshot_and_reset(self):
        with self.assertRaises(GameError): self.act('allocate', {'points': {'strength': 1}})
        self.edit(xp={'combat': XP[2]})  # level 3: six points
        s = self.act('allocate', {'points': {'strength': 4, 'vitality': 2}})
        self.assertEqual(s['fighter']['points_unspent'], 0)
        self.assertEqual(s['fighter']['stats']['physical_attack'], 128)
        self.assertEqual(s['fighter']['stats']['max_hp'], 1240)
        with self.assertRaises(GameError): self.act('allocate', {'points': {'luck': 1}})
        s = self.hunt('mossrat')
        self.assertEqual(s['action']['rule']['player']['physical_attack'], 128)
        s = self.act('reset_attributes')
        self.assertEqual(s['fighter']['stats']['physical_attack'], 120)
        self.assertEqual(s['action']['rule']['player']['physical_attack'], 128)  # running fight keeps its snapshot

    def test_dev_food_grant_requires_dev_tools(self):
        self.assertEqual(self.act('grant_food')['inventory']['food_01'], 20)
        locked = Game(self.path, clock=lambda: self.now)
        with self.assertRaises(GameError): locked.transact('grant_food', {}, str(uuid.uuid4()))


if __name__ == '__main__':
    unittest.main()
