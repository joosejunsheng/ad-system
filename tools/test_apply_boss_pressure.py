"""Unit fixtures only: these are not balance evidence."""
import copy
import unittest
from apply_boss_pressure import apply_profiles
from test_boss_pressure import boss


def runtime_profile():
    return {
        'monsterId': 'test_boss', 'zoneId': 'test_zone', 'rank': 'boss',
        'maxHp': 4321, 'physicalAttack': 123.5, 'magicAttack': 140,
        'defense': 100, 'magicResistance': 90, 'accuracy': 92, 'evasion': 1,
        'critChance': 23, 'critDamage': 175, 'critResistance': 12, 'attackSpeed': .8,
        'bossPressure': copy.deepcopy(boss()['boss_pressure']),
        'skills': [{'id': s['id'], 'channel': 'melee' if s['channel'] == 'physical' else s['channel'],
                    'coefficient': s['coefficient'], 'cooldownS': s['cooldown_s'],
                    'initialDelayS': 0, 'canCrit': True,
                    'effect': 'authored_boss_enrage' if s['id'] == 'phase_enrage' else 'none'}
                   for s in boss()['skills']],
    }


def audited_runtime_profile():
    # Exact Go-serialized calibrationStages[0].calibration.monster record from
    # pressure-actual-six.json; regression input, not acceptance/balance evidence.
    return {'monsterId': 'hearthmeadow_boss_01_mossback_the_pantry_thief',
     'name': 'Mossback the Pantry Thief',
     'zoneId': 'hearthmeadow',
     'zoneName': 'Hearthmeadow',
     'zoneK': 250,
     'rank': 'boss',
     'family': 'beast',
     'counterTags': ['mixed_pressure', 'phase_enrage'],
     'maxHp': 6476,
     'physicalAttack': 134.11,
     'magicAttack': 155.64,
     'defense': 175,
     'magicResistance': 170.23,
     'accuracy': 92,
     'evasion': 0.8,
     'critChance': 13.57,
     'critDamage': 146.36,
     'critResistance': 12,
     'attackSpeed': 0.76,
     'baseXp': 218.4,
     'skills': [{'id': 'basic_strike',
                 'channel': 'melee',
                 'coefficient': 0.64,
                 'cooldownS': 0,
                 'initialDelayS': 0,
                 'canCrit': False,
                 'effect': 'none'},
                {'id': 'boss_slam',
                 'channel': 'melee',
                 'coefficient': 2.17,
                 'cooldownS': 7.88,
                 'initialDelayS': 3.13,
                 'canCrit': True,
                 'effect': 'none'},
                {'id': 'boss_nova',
                 'channel': 'magic',
                 'coefficient': 2.63,
                 'cooldownS': 10.11,
                 'initialDelayS': 6.2,
                 'canCrit': True,
                 'effect': 'none'},
                {'id': 'phase_enrage',
                 'channel': 'melee',
                 'coefficient': 0,
                 'cooldownS': 0,
                 'initialDelayS': 0,
                 'canCrit': False,
                 'effect': 'authored_boss_enrage'}],
     'lootProfile': 'hearthmeadow_mossback_the_pantry_thief_loot',
     'bossPressure': {'woundPerHitPct': 24.44,
                      'woundCapPct': 61,
                      'woundDurationS': 33.13,
                      'enrageBelowHpPct': 30.56,
                      'enrageOutgoingPct': 22.2}}


class ApplyPressureTests(unittest.TestCase):
    def test_actual_audit_monster_id_and_runtime_fields_map_to_canonical(self):
        from apply_boss_pressure import FIELDS, RATES
        profile = audited_runtime_profile()
        source = boss() | {'monster_id': profile['monsterId'], 'zone_id': profile['zoneId']}
        before = copy.deepcopy(source)
        converted = apply_profiles([source], [profile], expected_bosses=1)[0]
        self.assertEqual(source, before)
        self.assertEqual(converted['monster_id'], profile['monsterId'])
        for runtime, canonical in FIELDS.items():
            self.assertEqual(converted[canonical], profile[runtime])
        for runtime, canonical in RATES.items():
            self.assertAlmostEqual(converted[canonical] * 100, profile[runtime])
        self.assertEqual(converted['boss_pressure'], profile['bossPressure'])
        for actual, expected in zip(converted['skills'], profile['skills'], strict=True):
            self.assertEqual(actual, {
                'id': expected['id'],
                'channel': 'physical' if expected['channel'] == 'melee' else 'magic',
                'coefficient': expected['coefficient'], 'cooldown_s': expected['cooldownS'],
                'initial_delay_s': expected['initialDelayS'],
                'can_crit': expected['canCrit'], 'effect': expected['effect'],
            })

    def test_exact_runtime_contract_maps_units_and_preserves_farm_and_loot(self):
        original = boss() | {'zone_id': 'test_zone', 'loot_profile': 'original-loot'}
        normal = {'monster_id': 'normal', 'rank': 'normal', 'max_hp': 12}
        source = [original, normal]
        before = copy.deepcopy(source)
        result = apply_profiles(source, [runtime_profile()], expected_bosses=1)
        self.assertEqual(source, before)
        self.assertEqual(result[1], normal)
        self.assertEqual(result[0]['max_hp'], 4321)
        self.assertEqual(result[0]['crit_chance'], .23)
        self.assertEqual(result[0]['crit_damage'], 1.75)
        self.assertEqual(result[0]['boss_pressure'], runtime_profile()['bossPressure'])
        self.assertEqual(result[0]['skills'][1]['channel'], 'physical')
        self.assertEqual(result[0]['skills'][1]['initial_delay_s'], 0)
        self.assertEqual(result[0]['loot_profile'], 'original-loot')

    def test_default_promotion_requires_all_24_unique_runtime_profiles(self):
        source = [boss() | {'monster_id': f'boss_{index}', 'zone_id': 'test_zone'}
                  for index in range(24)]
        source.extend([{'monster_id': 'normal', 'rank': 'normal', 'max_hp': 12},
                       {'monster_id': 'elite', 'rank': 'elite', 'max_hp': 24}])
        profiles = [runtime_profile() | {'monsterId': f'boss_{index}'} for index in range(24)]
        before = copy.deepcopy(source)
        result = apply_profiles(source, profiles)
        self.assertEqual(source, before)
        self.assertEqual(result[-2:], source[-2:])
        self.assertEqual(len(result), len(source))
        self.assertEqual({m['monster_id'] for m in result if m['rank'] == 'boss'},
                         {p['monsterId'] for p in profiles})
        for invalid in (profiles[:-1], profiles[:-1] + [profiles[0]]):
            with self.assertRaisesRegex(ValueError, 'complete unique boss coverage'):
                apply_profiles(source, invalid)
        self.assertEqual(source, before)

    def test_runtime_ranged_channel_is_rejected_without_mutating_source(self):
        source = [boss() | {'zone_id': 'test_zone'}]
        before = copy.deepcopy(source)
        for index in range(len(runtime_profile()['skills'])):
            profile = runtime_profile()
            profile['skills'][index]['channel'] = 'ranged'
            with self.subTest(index=index), self.assertRaisesRegex(ValueError, 'channel'):
                apply_profiles(source, [profile], expected_bosses=1)
            self.assertEqual(source, before)

    def test_legacy_median_solver_cannot_overwrite_authored_contract(self):
        from set_boss_targets import apply
        sample = boss()
        old_plan = {'zones': [{'bosses': [{'monsterId': sample['monster_id'],
                    'maxHp': sample['max_hp'], 'newMaxHp': 9999,
                    'reachable': True, 'damageFactor': 2, 'winAfter': .5}]}]}
        with self.assertRaisesRegex(ValueError, 'authored'):
            apply([sample], old_plan)

    def test_partial_duplicate_and_changed_identity_cannot_be_promoted(self):
        source = [boss() | {'zone_id': 'test_zone'}]
        for profiles in [[], [runtime_profile(), runtime_profile()],
                         [runtime_profile() | {'zoneId': 'other'}],
                         [runtime_profile() | {'rank': 'elite'}]]:
            with self.subTest(profiles=profiles), self.assertRaises(ValueError):
                apply_profiles(source, profiles, expected_bosses=1)


if __name__ == '__main__':
    unittest.main()
