"""Validation and exports for fixed, authored boss-pressure content."""
import math


def render_contracts(monsters):
    """Readable fixed stats from the same canonical records runtime loads."""
    lines = [
        '# Authored zone-boss contracts', '',
        'Generated from `data/content/monsters.json`. No player-dependent scaling.', '',
        'Slam/Nova damage is raw non-critical damage before mitigation, critical hits, and enrage. '
        'Each move shows damage / cooldown / first-ready time (casts wait for an attack turn). Enrage is a one-time outgoing-damage '
        'increase below the stated boss HP threshold. Wound stacks only on landed Slam/Nova; '
        'each hit refreshes its duration, expires completely, and reduces food and lifesteal healing. '
        'Normals and Farm elites never apply it.', '',
        '| Zone | Boss | HP | Physical attack | Magic attack | Basic / cadence | Crit chance / damage | Slam | Nova | Enrage | Wound per hit / cap / duration |',
        '|---|---|---:|---:|---:|---|---|---|---|---|---|',
    ]
    for monster in monsters:
        if monster['rank'] != 'boss':
            continue
        pressure = monster['boss_pressure']
        moves = {s['id']: s for s in monster['skills']}
        def move(name):
            skill = moves[name]
            attack = monster['magic_attack' if skill['channel'] == 'magic' else 'physical_attack']
            cooldown = skill['cooldown_s']
            delay = skill.get('initial_delay_s', 0)
            return f"{attack * skill['coefficient']:g} / {cooldown:g}s / {delay:g}s"
        basic = monster['skills'][0]
        basic_attack = monster['magic_attack' if basic['channel'] == 'magic' else 'physical_attack']
        basic_text = f"{basic_attack * basic['coefficient']:g} raw / {monster['attack_speed']:g} attacks/s"
        crit_text = f"{100 * monster['crit_chance']:g}% / {100 * monster['crit_damage']:g}%"
        cells = [monster['zone_name'], monster['name'], f"{monster['max_hp']:,}",
                 f"{monster['physical_attack']:g}", f"{monster['magic_attack']:g}",
                 basic_text, crit_text, move('boss_slam'), move('boss_nova'),
                 f"below {pressure['enrageBelowHpPct']:g}%: +{pressure['enrageOutgoingPct']:g}%",
                 f"{pressure['woundPerHitPct']:g}% / {pressure['woundCapPct']:g}% / {pressure['woundDurationS']:g}s"]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines) + '\n'



def _number(value, name, low, high, *, strict_low=False, strict_high=False):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not math.isfinite(value) or value < low or value > high
            or (strict_low and value == low) or (strict_high and value == high)):
        raise ValueError(f"{name}: invalid bounded number {value!r}")


def validate_contracts(monsters, expected_bosses=24):
    """Require complete, boss-only authored contracts before promotion.

    This is a content-integrity check, not evidence of encounter balance.
    Legacy snapshots may omit pressure; promoted catalogs may not.
    """
    bosses = [m for m in monsters if m['rank'] == 'boss']
    if len(bosses) != expected_bosses or len({m['monster_id'] for m in bosses}) != expected_bosses:
        raise ValueError(f"expected {expected_bosses} unique bosses")
    for monster in monsters:
        pressure = monster.get('boss_pressure')
        if monster['rank'] != 'boss':
            if pressure is not None:
                raise ValueError(f"{monster['monster_id']}: pressure is boss-only")
            continue
        if not isinstance(pressure, dict):
            raise ValueError(f"{monster['monster_id']}: missing authored pressure")
        for name in ('max_hp', 'physical_attack', 'magic_attack', 'attack_speed'):
            _number(monster.get(name), name, 0, math.inf, strict_low=True)
        for name, low, high in [('woundPerHitPct', 0, 80), ('woundCapPct', 0, 80),
                                ('woundDurationS', 0, math.inf)]:
            _number(pressure.get(name), name, low, high, strict_low=True)
        if pressure['woundPerHitPct'] > pressure['woundCapPct']:
            raise ValueError('wound increment exceeds cap')
        _number(pressure.get('enrageBelowHpPct'), 'enrage threshold', 0, 100,
                strict_low=True, strict_high=True)
        _number(pressure.get('enrageOutgoingPct'), 'enrage damage', 0, 50)
        skills = monster['skills']
        ids = [s['id'] for s in skills]
        if len(ids) != len(set(ids)) or not {'boss_slam', 'boss_nova', 'phase_enrage'} <= set(ids):
            raise ValueError('authored boss requires unique Slam, Nova and Enrage')
        basic = skills[0]
        # abilityDirect entries in combat.monsterAbilities (ValidateMonster).
        if basic['id'] not in ('basic_strike', 'basic_bolt', 'piercing_volley',
                                'crushing_blow', 'arc_burst', 'boss_slam', 'boss_nova'):
            raise ValueError('first skill must be a direct basic attack')
        _number(basic.get('cooldown_s'), 'basic cooldown', 0, 0)
        _number(basic.get('coefficient'), 'basic coefficient', 0, math.inf, strict_low=True)
        for skill in skills:
            if skill.get('channel') not in ('physical', 'magic'):
                raise ValueError('unsupported canonical channel')
            pressure_move = skill['id'] in ('boss_slam', 'boss_nova')
            _number(skill.get('coefficient'), 'ability coefficient', 0, math.inf,
                    strict_low=pressure_move)
            _number(skill.get('cooldown_s'), 'ability cooldown', 0, math.inf,
                    strict_low=pressure_move)
            _number(skill.get('initial_delay_s', 0), 'ability delay', 0, math.inf)
