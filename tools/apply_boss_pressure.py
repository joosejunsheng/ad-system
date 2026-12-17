"""Map an audited fixed runtime boss contract into canonical content.

Pure transformation only; this function does not assert balance or write files.
Promotion must separately require complete boss and Farm acceptance evidence.
"""
import copy
from boss_pressure import validate_contracts


FIELDS = {
    'maxHp': 'max_hp', 'physicalAttack': 'physical_attack', 'magicAttack': 'magic_attack',
    'defense': 'defense', 'magicResistance': 'magic_resistance', 'attackSpeed': 'attack_speed',
}
RATES = {'accuracy': 'accuracy', 'evasion': 'evasion', 'critChance': 'crit_chance',
         'critDamage': 'crit_damage', 'critResistance': 'crit_resistance'}


def apply_profiles(monsters, profiles, expected_bosses=24):
    expected = {m['monster_id']: m for m in monsters if m['rank'] == 'boss'}
    authored = {m['monsterId']: m for m in profiles}
    if (len(expected) != expected_bosses or len(profiles) != expected_bosses
            or len(authored) != expected_bosses or set(expected) != set(authored)):
        raise ValueError('complete unique boss coverage required')
    output = copy.deepcopy(monsters)
    for monster in output:
        if monster['rank'] != 'boss':
            continue
        profile = authored[monster['monster_id']]
        if profile['rank'] != 'boss' or profile['zoneId'] != monster['zone_id']:
            raise ValueError('boss identity changed')
        for engine, canonical in FIELDS.items():
            monster[canonical] = profile[engine]
        for engine, canonical in RATES.items():
            monster[canonical] = profile[engine] / 100
        monster['boss_pressure'] = copy.deepcopy(profile['bossPressure'])
        monster['skills'] = []
        for skill in profile['skills']:
            channel = skill['channel']
            if channel not in ('melee', 'magic'):
                raise ValueError('unsupported runtime channel')
            monster['skills'].append({
                'id': skill['id'], 'channel': 'physical' if channel == 'melee' else channel,
                'coefficient': skill['coefficient'], 'cooldown_s': skill['cooldownS'],
                'initial_delay_s': skill.get('initialDelayS', 0),
                'can_crit': skill.get('canCrit', False), 'effect': skill.get('effect', ''),
            })
    validate_contracts(output, expected_bosses=expected_bosses)
    return output
