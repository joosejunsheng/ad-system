"""Authored boss contracts reject partial/unsafe content before promotion."""
import copy
import csv
import io
import json
from monster_content import render_csv
import math
import unittest

from boss_pressure import validate_contracts, render_contracts


def boss() -> dict:
    return {
        "monster_id": "test_boss", "rank": "boss", "max_hp": 12000,
        "physical_attack": 200, "magic_attack": 180, "attack_speed": .8,
        "boss_pressure": {"woundPerHitPct": 12, "woundCapPct": 60,
                          "woundDurationS": 24, "enrageBelowHpPct": 35,
                          "enrageOutgoingPct": 12},
        "skills": [
            {"id": "basic_strike", "channel": "physical", "coefficient": 1, "cooldown_s": 0},
            {"id": "boss_slam", "channel": "physical", "coefficient": 1.8, "cooldown_s": 12},
            {"id": "boss_nova", "channel": "magic", "coefficient": 2, "cooldown_s": 18},
            {"id": "phase_enrage", "channel": "physical", "coefficient": 0, "cooldown_s": 0},
        ],
    }


class BossPressureTests(unittest.TestCase):
    def test_csv_carries_exact_boss_pressure_without_giving_farm_pressure(self):
        sample = boss()
        normal = {'monster_id': 'normal', 'rank': 'normal', 'max_hp': 100}
        text = 'monster_id,max_hp\ntest_boss,1\nnormal,1\n'
        rows = list(csv.DictReader(io.StringIO(render_csv(text, [sample, normal]))))
        self.assertIn('boss_pressure', rows[0])
        self.assertEqual(sample['boss_pressure'], json.loads(rows[0]['boss_pressure']))
        self.assertEqual('', rows[1]['boss_pressure'])

    def test_export_uses_authored_raw_damage_not_player_scaled_damage(self):
        sample = boss()
        sample['name'] = 'Test boss'
        sample['attack_speed'] = .8
        sample['crit_chance'] = .23
        sample['crit_damage'] = 1.75
        sample['skills'][0]['coefficient'] = .4
        sample['zone_name'] = 'Test zone'
        text = render_contracts([sample])
        self.assertIn('0.8 attacks/s', text)
        self.assertIn('80 raw', text)
        self.assertIn('23% / 175%', text)
        self.assertIn('360', text)  # Slam = 200 * 1.8, Nova = 180 * 2
        self.assertIn('12s', text)
        self.assertIn('18s', text)
        self.assertIn('360 / 12s / 0s', text)
        self.assertIn('60%', text)
        self.assertIn('35%', text)
        self.assertIn('before mitigation', text)
        self.assertNotIn('None', text)

    def test_explicit_contract_is_bounded_and_boss_only(self):
        sample = boss()
        validate_contracts([sample], expected_bosses=1)
        for field, value in [("woundCapPct", 81), ("woundPerHitPct", 61),
                             ("woundDurationS", 0), ("enrageBelowHpPct", 100),
                             ("enrageOutgoingPct", 51), ("woundCapPct", math.nan)]:
            invalid = copy.deepcopy(sample)
            invalid["boss_pressure"][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                validate_contracts([invalid], expected_bosses=1)
        for rank in ("normal", "elite"):
            invalid = copy.deepcopy(sample)
            invalid["rank"] = rank
            with self.assertRaises(ValueError):
                validate_contracts([invalid], expected_bosses=0)

    def test_main_content_validator_rejects_malformed_authored_pressure(self):
        from pathlib import Path
        import runpy
        from unittest.mock import patch
        from contextlib import redirect_stdout
        root = Path(__file__).resolve().parents[1]
        path = root / 'data/content/monsters.json'
        original_read = Path.read_text
        catalog = json.loads(original_read(path))
        for monster in catalog['monsters']:
            if monster['rank'] == 'boss':
                monster['boss_pressure'] = copy.deepcopy(boss()['boss_pressure'])
        next(m for m in catalog['monsters'] if m['rank'] == 'boss')['boss_pressure']['woundCapPct'] = 81
        def altered_read(file, *args, **kwargs):
            return json.dumps(catalog) if file == path else original_read(file, *args, **kwargs)
        with patch.object(Path, 'read_text', altered_read), redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, 'woundCapPct'):
                runpy.run_path(str(root / 'tools/validate_content.py'))

    def test_full_24_boss_catalog_requires_every_complete_pressure_contract(self):
        catalog = [boss() | {'monster_id': f'boss_{index}'} for index in range(24)]
        validate_contracts(catalog)
        for index in range(24):
            invalid = copy.deepcopy(catalog)
            del invalid[index]['boss_pressure']
            with self.subTest(index=index), self.assertRaisesRegex(ValueError, 'missing authored pressure'):
                validate_contracts(invalid)
        for field in boss()['boss_pressure']:
            invalid = copy.deepcopy(catalog)
            del invalid[-1]['boss_pressure'][field]
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_contracts(invalid)

    def test_main_validator_preserves_legacy_none_and_rejects_partial_authorship(self):
        from pathlib import Path
        import runpy
        from unittest.mock import patch
        from contextlib import redirect_stdout
        root = Path(__file__).resolve().parents[1]
        path = root / 'data/content/monsters.json'
        original_read = Path.read_text
        catalog = json.loads(original_read(path))
        for monster in catalog['monsters']:
            monster.pop('boss_pressure', None)
        def altered_read(file, *args, **kwargs):
            return json.dumps(catalog) if file == path else original_read(file, *args, **kwargs)
        with patch.object(Path, 'read_text', altered_read), redirect_stdout(io.StringIO()):
            runpy.run_path(str(root / 'tools/validate_content.py'))
            for monster in catalog['monsters']:
                monster['boss_pressure'] = None
            runpy.run_path(str(root / 'tools/validate_content.py'))
            first = next(m for m in catalog['monsters'] if m['rank'] == 'boss')
            first.update({key: value for key, value in boss().items()
                          if key not in ('monster_id', 'rank')})
            with self.assertRaisesRegex(ValueError, 'missing authored pressure'):
                runpy.run_path(str(root / 'tools/validate_content.py'))

    def test_complete_unique_contracts_required(self):
        with self.assertRaises(ValueError):
            validate_contracts([boss()])
        with self.assertRaises(ValueError):
            validate_contracts([boss(), boss()], expected_bosses=2)
        invalid = boss()
        del invalid["boss_pressure"]
        with self.assertRaises(ValueError):
            validate_contracts([invalid], expected_bosses=1)

    def test_first_skill_must_be_a_positive_cooldown_free_direct_attack(self):
        for first in (
            boss()['skills'][1],  # Slam first: positive cooldown, not a basic.
            boss()['skills'][3],  # Phase passive cannot act as the basic.
            boss()['skills'][0] | {'id': 'unknown_ability'},
            boss()['skills'][0] | {'id': 'short_barrier'},
            *[boss()['skills'][0] | {key: value}
              for key, values in [('coefficient', (0, -1, math.nan, math.inf, None, True)),
                                  ('cooldown_s', (1, -1, math.nan, math.inf, None, False))]
              for value in values],
        ):
            invalid = boss()
            invalid['skills'] = [copy.deepcopy(first)] + [
                s for s in invalid['skills'][1:] if s['id'] != first['id']]
            with self.subTest(first=first), self.assertRaisesRegex(ValueError, 'basic'):
                validate_contracts([invalid], expected_bosses=1)
        for basic_id in ('basic_strike', 'basic_bolt', 'piercing_volley',
                         'crushing_blow', 'arc_burst'):
            valid = boss()
            valid['skills'][0]['id'] = basic_id
            validate_contracts([valid], expected_bosses=1)

    def test_all_skills_require_finite_nonnegative_timing_and_coefficients(self):
        for index in range(len(boss()['skills'])):
            for key in ('coefficient', 'cooldown_s', 'initial_delay_s'):
                for value in (-1, math.nan, math.inf, None, True):
                    invalid = boss()
                    invalid['skills'][index][key] = value
                    with self.subTest(index=index, key=key, value=value), self.assertRaises(ValueError):
                        validate_contracts([invalid], expected_bosses=1)

    def test_every_skill_requires_a_supported_canonical_channel(self):
        for index in range(len(boss()['skills'])):
            for channel in ('ranged', 'melee', '', None):
                invalid = boss()
                invalid['skills'][index]['channel'] = channel
                with self.subTest(index=index, channel=channel), self.assertRaisesRegex(ValueError, 'channel'):
                    validate_contracts([invalid], expected_bosses=1)

    def test_attack_speed_must_be_present_positive_and_finite(self):
        for value in (None, 0, -1, math.inf, -math.inf, math.nan, True, '0.8'):
            invalid = boss()
            invalid['attack_speed'] = value
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'attack_speed'):
                validate_contracts([invalid], expected_bosses=1)
        invalid = boss()
        del invalid['attack_speed']
        with self.assertRaisesRegex(ValueError, 'attack_speed'):
            validate_contracts([invalid], expected_bosses=1)

    def test_authored_moves_and_finite_stats_required(self):
        for key in ("max_hp", "physical_attack", "magic_attack"):
            invalid = boss()
            invalid[key] = math.inf
            with self.assertRaises(ValueError):
                validate_contracts([invalid], expected_bosses=1)
        invalid = boss()
        invalid["skills"] = invalid["skills"][:-1]
        with self.assertRaises(ValueError):
            validate_contracts([invalid], expected_bosses=1)
        invalid = boss()
        invalid["skills"][1]["cooldown_s"] = 0
        with self.assertRaises(ValueError):
            validate_contracts([invalid], expected_bosses=1)


if __name__ == "__main__":
    unittest.main()
