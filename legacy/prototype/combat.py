"""Deterministic legacy idle combat, following docs/gameplay/COMBAT_STATS.md.

Every number comes from data/balance/combat.json. Percentages are stored as percentage
points (6 means 6%). Intermediate values stay floating point; only final damage and HP
changes are rounded. Encounters are seeded so retries and split settlements agree.
"""
import json
import math
import random
from pathlib import Path

BALANCE = json.loads((Path(__file__).resolve().parents[2] / 'data/balance/combat.json').read_text())
ATTRIBUTES = BALANCE['attributes']
PROPOSED = BALANCE['proposed']
MONSTERS = {m['id']: {**BALANCE['monster_defaults'], **m} for m in BALANCE['monsters']}


def clamp(value, low, high):
    return max(low, min(high, value))


def round_half_up(value):
    return math.floor(value + 0.5)


def derive(allocated, gear_flats=None):
    """Layers 1-3: base values, then attributes (base 10 + allocated) exactly once, then gear, then caps."""
    stats = dict(BALANCE['base'])
    attributes = {a: BALANCE['attribute_base'] + allocated.get(a, 0) for a in ATTRIBUTES}
    for attribute, points in attributes.items():
        for stat, rate in BALANCE['per_point'][attribute].items():
            stats[stat] += points * rate
    for stat, value in (gear_flats or {}).items():
        stats[stat] += value
    for stat, cap in BALANCE['caps'].items():
        stats[stat] = min(stats[stat], cap)
    return {k: round(v, 6) for k, v in stats.items()}, attributes


def attack(attacker, defender, defender_hp, rng):
    """Layer 4 for one basic attack, in the specification's calculation order."""
    hit_roll, crit_roll = rng.random(), rng.random()  # always draw both so the stream never shifts
    hit = clamp(attacker['accuracy'] - defender['evasion'], BALANCE['hit_chance_min'], BALANCE['hit_chance_max'])
    if hit_roll * 100 >= hit:
        return dict(miss=True, crit=False, damage=0)
    magic = attacker['attack_type'] == 'magic'
    damage = (attacker['magic_attack'] if magic else attacker['physical_attack']) * BALANCE['basic_attack_coefficient']
    damage *= 1 + (attacker['magic_damage_bonus'] if magic else attacker['physical_damage_bonus']) / 100
    if defender.get('boss'):
        damage *= 1 + attacker['boss_damage'] / 100
    crit_chance = clamp(attacker['crit_chance'] - defender['crit_resistance'], 0, BALANCE['caps']['crit_chance'])
    crit = crit_roll * 100 < crit_chance
    if crit:
        damage *= attacker['crit_damage'] / 100
    if magic:
        effective = defender['magic_resistance'] * (1 - attacker['magic_penetration'] / 100)
    else:
        effective = defender['defense'] * (1 - attacker['armor_penetration'] / 100)
    damage *= BALANCE['mitigation_constant'] / (BALANCE['mitigation_constant'] + effective)
    damage *= 1 - defender['damage_reduction'] / 100
    damage = max(PROPOSED['minimum_damage_per_hit'], round_half_up(damage))
    return dict(miss=False, crit=crit, damage=min(damage, defender_hp))


def encounter(player, monster, hp, food_left, food_heal, rng, record=False):
    """Fight one monster to the end. Attacks happen at multiples of each side's interval; the player acts first on ties."""
    max_hp, threshold = player['max_hp'], player['max_hp'] * PROPOSED['auto_eat_below_hp_percent'] / 100
    monster_hp, eaten, events = monster['max_hp'], 0, []

    def eat(t):
        nonlocal hp, eaten
        if hp <= threshold and eaten < food_left and food_heal > 0:
            healed = min(max_hp, hp + food_heal) - hp
            hp += healed
            eaten += 1
            if record:
                events.append(dict(t=t, by='food', heal=healed, hp=hp, mhp=monster_hp))

    eat(0)
    p_interval, m_interval = 1 / player['attack_speed'], 1 / monster['attack_speed']
    p_count = m_count = 1
    for _ in range(PROPOSED['max_attacks_per_encounter']):
        p_time, m_time = p_count * p_interval, m_count * m_interval
        if p_time <= m_time:
            hit = attack(player, monster, monster_hp, rng)
            monster_hp -= hit['damage']
            healed = 0
            if hit['damage'] and player['lifesteal']:
                healed = min(max_hp - hp, round_half_up(hit['damage'] * player['lifesteal'] / 100))
                hp += healed
            p_count += 1
            if record:
                events.append(dict(t=round(p_time, 4), by='player', heal=healed, hp=hp, mhp=monster_hp, **hit))
            if monster_hp <= 0:
                return dict(won=True, duration=p_time, hp=hp, eaten=eaten, events=events)
        else:
            hit = attack(monster, player, hp, rng)
            hp -= hit['damage']
            m_count += 1
            if record:
                events.append(dict(t=round(m_time, 4), by='monster', heal=0, hp=hp, mhp=monster_hp, **hit))
            if hp <= 0:
                return dict(won=False, duration=m_time, hp=0, eaten=eaten, events=events)
            eat(round(m_time, 4))
    raise RuntimeError('Encounter exceeded the attack limit; check monster balance.')


def encounter_rng(seed, index, purpose='fight'):
    return random.Random(f'{seed}:{index}:{purpose}')


def roll_loot(monster, rng):
    gold = rng.randint(*monster['gold'])
    items = {}
    for drop in monster['drops']:
        if rng.random() < drop['chance']:
            items[drop['item']] = items.get(drop['item'], 0) + drop['quantity']
    return gold, items
