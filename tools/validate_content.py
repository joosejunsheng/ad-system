"""Validate proposed catalogue integrity; not a game or economy simulation."""
import json
from collections import Counter
from datetime import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/content'
def read(name): return json.loads((DATA/f'{name}.json').read_text())

skills=read('skills'); resources=read('resources'); gear=read('equipment'); recipes=read('recipes'); bosses=read('bosses'); training=read('training'); schedule=read('boss_schedule'); curve_file=read('xp_curve'); curve=curve_file['levels']; tiers=read('tiers')
MAX=curve_file['max_level']; T=len(tiers); MILESTONES=[t['unlock_level'] for t in tiers]; REGIONS=list(dict.fromkeys(t['region'] for t in tiers))
skill_ids={x['id'] for x in skills}
assert MAX==99 and T==20 and MILESTONES[0]==1 and MILESTONES==sorted(set(MILESTONES)) and MILESTONES[-1]<MAX
assert len(skill_ids)==11 and {'starweaving', 'smelting'} <= skill_ids and all(x['min_level']==1 and x['max_level']==MAX and x['independent_xp'] for x in skills)
assert [x['level'] for x in curve]==list(range(1,MAX+1)) and curve_file['max_xp']==curve[-1]['cumulative_xp']
assert curve[0]['cumulative_xp']==0 and all(b['cumulative_xp']>a['cumulative_xp'] for a,b in zip(curve,curve[1:]))
steps=[b['cumulative_xp']-a['cumulative_xp'] for a,b in zip(curve,curve[1:])]
# Combat attributes level on their own curve (decision 159): same shape rules.
combat_curve_file=read('combat_xp_curve'); combat_curve=combat_curve_file['levels']
assert combat_curve_file['max_level']==MAX and [x['level'] for x in combat_curve]==list(range(1,MAX+1)) and combat_curve_file['max_xp']==combat_curve[-1]['cumulative_xp']
assert combat_curve[0]['cumulative_xp']==0 and all(b['cumulative_xp']>a['cumulative_xp'] for a,b in zip(combat_curve,combat_curve[1:]))
assert combat_curve_file['hours_to_level_with_default_emblem']['20']<=24, 'region 1 must be leavable within three days (decision 159)'
assert all(b>a for a,b in zip(steps,steps[1:])), 'XP per level must keep rising'
items=resources+gear
by_id={x['id']:x for x in items}; by_recipe={x['id']:x for x in recipes}; by_boss={x['id']:x for x in bosses}
assert len(by_id)==len(items) and len(by_recipe)==len(recipes) and len(by_boss)==len(bosses)
families=Counter(x['family'] for x in resources)
core_families = {'ore', 'wood', 'herb', 'fish', 'gem', 'hide', 'fibre', 'bar', 'food', 'potion'}
assert set(families) == core_families | {'crafting_essence','crafting_pattern','crafting_blueprint','crafting_component'}
assert all(families[f]==T for f in core_families)
assert {f:families[f] for f in families if f.startswith('crafting_')} == {'crafting_essence':20,'crafting_pattern':8,'crafting_blueprint':6,'crafting_component':6}
for family in core_families:
    levels=[x['required_level'] for x in resources if x['family']==family]
    assert levels==MILESTONES
# Resource regions intentionally overlap. Every material declares all regions
# where it can exist; the first is its canonical home. Each listed band must be
# contiguous in the progression order, and every region must expose enough raw
# material tiers to sustain gathering and Field Gear.
for r in resources:
    assert r['regions'][0]==r['region'] and r['regions'] and set(r['regions'])<=set(REGIONS), r['id']
    indices = [REGIONS.index(region) for region in r['regions']]
    assert indices == list(range(indices[0], indices[-1]+1)), r['id']
for region in REGIONS:
    for family in ['ore','wood','herb','fish','gem','hide','fibre']:
        assert sum(region in r['regions'] for r in resources if r['family']==family)>=3, f'{region} has too few {family}'
for r in resources:
    assert r['required_skill'] in skill_ids and 1<=r['required_level']<=MAX
    src=r['source']
    if src['type']=='recipe': assert src['recipe_id'] in by_recipe
    if src['type']=='boss_cache': assert src['boss_id'] in by_boss
    if src['type']=='combat_loot': assert src['tier'] == r['tier'] and set(src['ranks']) == {'normal', 'elite', 'boss'}
for r in recipes:
    assert r['output_id'] in by_id and r['skill'] in skill_ids and 1<=r['required_level']<=MAX
    for ingredient in r['inputs']:
        assert ingredient['item_id'] in by_id and ingredient['quantity']>0
        assert by_id[ingredient['item_id']]['required_level']<=r['required_level']
    if r['method']=='instant' and r['skill'] in ['crafting','enhancing']: assert r['skill_xp']==0
    if r['unlock']['type']=='item':
        assert by_id[r['unlock']['item_id']]['family']=='crafting_blueprint'
    if r['unlock']['type']=='boss_blueprint':
        boss=by_boss[r['unlock']['boss_id']]
        assert boss['combat_level']<r['required_level'] and r['id'] in boss['blueprint_pool']
# Smelting is its own skill: each bar has one same-tier ore input, never an
# alloy or a mixed-tier recipe. Tanning, weaving and intermediate assembly are
# intentionally absent from the simplified material model.
assert not ({'leather', 'cloth', 'craft_practice', 'enhance_practice'} & set(families))
assert not any((ROOT / 'docs/catalogue/tables' / f'{name}.md').exists() for name in ('leather', 'cloth', 'craft_practice', 'enhance_practice'))
bars = [r for r in recipes if by_id[r['output_id']].get('family') == 'bar']
assert len(bars) == T
for r in bars:
    output = by_id[r['output_id']]
    assert r['skill'] == 'smelting' and r['method'] == 'instant' and r['skill_xp'] > 0
    assert len(r['inputs']) == 1 and r['inputs'][0]['quantity'] == 3
    ore = by_id[r['inputs'][0]['item_id']]
    assert ore['family'] == 'ore' and ore['tier'] == output['tier']

# A generated equipment tier must carry its complete same-tier resource chain:
# recipes can use that tier's bar, but the bar must resolve only to that tier's
# ore. This makes future equipment-tier expansion generate all prerequisites
# together and forbids accidental alloys, leather, cloth or assembly stages.
def recipe_resource_chain(output_id):
    item = by_id[output_id]
    if item['source']['type'] != 'recipe':
        return [item]
    result = []
    for ingredient in by_recipe[item['source']['recipe_id']]['inputs']:
        result.extend(recipe_resource_chain(ingredient['item_id']))
    return result
field_gear = [e for e in gear if e['source']['type'] == 'recipe' and e['tier'] <= 2]
assert field_gear and all(by_recipe[e['source']['recipe_id']]['unlock']['type'] == 'skill_level' for e in gear if e['source']['type'] == 'recipe' and e['tier'] <= 6)
for e in (e for e in gear if e['source']['type'] == 'recipe'):
    recipe_ = by_recipe[e['source']['recipe_id']]
    direct = [by_id[input_['item_id']] for input_ in recipe_['inputs']]
    assert all(item['tier'] == e['tier'] for item in direct), e['id']
    assert all(item['tier'] == e['tier'] for item in recipe_resource_chain(e['id'])), e['id']
for e in gear:
    if e['source']['type']=='recipe':
        assert e.get('craft_profile') == ('field' if e['tier']<=6 else 'specialist' if e['tier']<=14 else 'masterwork')
    assert e['equip_skill']=='combat' and 1<=e['equip_level']<=MAX
    assert 1<=e['initial_min']<=e['initial_max']<=e['absolute_cap']
    assert e.get('equipment_code') and e['equipment_code'].startswith('EQ-T') and 0.75<=e.get('roll_floor', 0)<1
    # Optional tier range (decision 74): ascending distinct tiers with positive
    # weights, the lowest equal to the template tier, each higher tier rarer.
    if 'tier_weights' in e:
        tw = e['tier_weights']
        tiers_ = [x['tier'] for x in tw]
        assert len(tw) >= 1 and tiers_ == sorted(set(tiers_)) and tiers_[0] == e['tier'] and tiers_[-1] <= T, e['id']
        assert all(x['weight'] > 0 for x in tw) and all(a_['weight'] > b_['weight'] for a_, b_ in zip(tw, tw[1:])), e['id']
    assert e['enhancement_attempts']>0 and e['enhancement_material'] in by_id
    assert 1<=e['enhancement_skill_required']<=MAX
    assert e['trade_policy'] in ['free','seal_eligible_bound']
    src=e['source']
    if src['type']=='recipe': assert by_recipe[src['recipe_id']]['output_id']==e['id']
    elif src['type']=='hidden_boss_drop': assert by_boss[src['boss_id']]['hidden_drop']['item_id']==e['id']
    else:
        assert src['type'] in {'monster_drop', 'zone_rank_drop'}
        if src['type'] == 'monster_drop': assert src['monster_id']
        else: assert src['zone_id'] and src['rank'] in {'normal','elite','boss'}
assert len({e['equipment_code'] for e in gear}) == len(gear), 'equipment codes must be unique'
for b in bosses:
    assert 1<=b['minimum_combat_level']==b['combat_level']<=MAX
# Weapon stat lines (decision 68): one rule set for every weapon template.
weapons=read('weapon_stats')
bands=weapons['bands']
assert [b['id'] for b in bands]==['grey','white','blue','gold'] and abs(sum(b['chance'] for b in bands)-1)<1e-9
assert bands[0]['from']==0 and bands[-1]['to']==1 and all(a['to']==b['from'] for a,b in zip(bands,bands[1:]))
offense_ids=[o['id'] for o in weapons['offense_stats']]
assert len(set(offense_ids))==len(offense_ids) and all(o['weight']>0 and o['unit'] in ('flat','percent') for o in weapons['offense_stats'])
weights={o['id']:o['weight'] for o in weapons['offense_stats']}
assert weights['flatAttack']>weights['critChance']>weights['bossDamage'] and weights['penetration']>weights['critDamage'] and weights['accuracy']>weights['critChance']
COMBAT_WEAPONS={'heavy_melee','dagger_light','ranged','magic'}
OFFENSIVE_ATTRIBUTES={'strength','agility','dexterity','intelligence','luck'}
for kind,spec in weapons['types'].items():
    assert spec['combat_weapon'] in COMBAT_WEAPONS and spec['base_multiplier']>0
    assert set(spec['attributes'])<=OFFENSIVE_ATTRIBUTES and len(spec['attributes'])>=2 and all(w>0 for w in spec['attributes'].values())
    assert set(spec['weight_multipliers'])<=set(offense_ids)
assert [w['tier'] for w in weapons['tiers']]==list(range(1,T+1)) and [w['level'] for w in weapons['tiers']]==MILESTONES
previous=None
for w in weapons['tiers']:
    assert 1<=w['attribute_lines']<=2 and 1<=w['offense_lines']<=len(offense_ids)
    assert w['offense_lines']+w['attribute_lines']>=(previous['offense_lines']+previous['attribute_lines'] if previous else 0)
    ranges=[w['attribute'],*w['base'].values(),*w['offense'].values()]
    assert all(0<r['min']<=r['max'] for r in ranges) and set(w['base'])==set(weapons['types']) and set(w['offense'])==set(offense_ids)
    if previous:
        assert w['attribute']['max']>=previous['attribute']['max'] and all(w['offense'][k]['max']>=previous['offense'][k]['max'] for k in offense_ids)
        assert all(w['base'][k]['max']>previous['base'][k]['max'] for k in w['base'])
    previous=w
# Armour and amulet stat lines (decision 69): same floor and bands as weapons.
armour=read('armour_stats')
assert armour['bands']==bands and armour['floor']==weapons['floor']
defense_ids=[d['id'] for d in armour['defense_stats']]
assert len(set(defense_ids))==len(defense_ids) and all(d['weight']>0 and d['unit'] in ('flat','percent') for d in armour['defense_stats'])
defense_weights={d['id']:d['weight'] for d in armour['defense_stats']}
assert defense_weights['flatMaxHP']>defense_weights['critResistance']>defense_weights['damageReduction'] and defense_weights['flatDefense']>defense_weights['healingReceived']
assert [o['id'] for o in armour['amulet_offense_stats']]==offense_ids
ALL_ATTRIBUTES={'strength','agility','dexterity','intelligence','vitality','wisdom','luck'}
assert set(armour['slots'])=={'shield','helm','chest','legs','gloves','boots','amulet','ring','earring'}
for slot,spec in armour['slots'].items():
    assert set(spec['attributes'])<=ALL_ATTRIBUTES and len(spec['attributes'])>=2 and all(w>0 for w in spec['attributes'].values())
    assert set(spec['weight_multipliers'])<=set(defense_ids) and spec['base_stat']==('flatMaxHP' if slot in {'amulet','ring','earring'} else 'flatDefense')
    if slot not in {'amulet','ring','earring'}:
        assert set(spec['attributes'])<={'vitality','agility','wisdom'}
assert [a['tier'] for a in armour['tiers']]==list(range(1,T+1)) and [a['level'] for a in armour['tiers']]==MILESTONES
previous=None
for a in armour['tiers']:
    assert 1<=a['armour_lines']['attribute']<=2 and 1<=a['armour_lines']['defense']<=len(defense_ids)
    assert 1<=a['amulet_lines']['attribute']<=2 and 1<=a['amulet_lines']['bonus']<=len(defense_ids)+len(offense_ids)
    assert 1<=a['accessory_lines']['attribute']<=2 and a['accessory_lines']['bonus']>=1
    assert a['attribute']==weapons['tiers'][a['tier']-1]['attribute']
    ranges=[a['attribute'],*a['base'].values(),*a['defense'].values(),*a['amulet_defense'].values(),*a['amulet_offense'].values(),*(r for pool in a['accessory_defense'].values() for r in pool.values()),*(r for pool in a['accessory_offense'].values() for r in pool.values())]
    assert all(0<r['min']<=r['max'] for r in ranges) and set(a['base'])==set(armour['slots']) and set(a['defense'])==set(defense_ids)==set(a['amulet_defense']) and set(a['amulet_offense'])==set(offense_ids)
    if previous:
        assert a['zone_k']>=previous['zone_k'] and a['set_defense_max']>previous['set_defense_max']
        assert all(a['base'][k]['max']>=previous['base'][k]['max'] for k in a['base']) and all(a['defense'][k]['max']>=previous['defense'][k]['max'] for k in defense_ids)
    previous=a
for e in gear:
    # The disclosed base range runs from the lowest tier's minimum to the
    # highest rollable tier's maximum (one tier unless tier_weights is set).
    top=(e.get('tier_weights') or [{'tier': e['tier']}])[-1]['tier']
    if e['slot'] in weapons['types']:
        low_rules,high_rules=weapons['tiers'][e['tier']-1],weapons['tiers'][top-1]
        assert e.get('stat_rules')=='weapon_stats'
    else:
        low_rules,high_rules=armour['tiers'][e['tier']-1],armour['tiers'][top-1]
        assert e['slot'] in armour['slots'] and e.get('stat_rules')=='armour_stats'
    assert (e['initial_min'],e['initial_max'])==(low_rules['base'][e['slot']]['min'],high_rules['base'][e['slot']]['max']), e['id']
    assert b['hidden_drop']['item_id'] in by_id and 0<b['hidden_drop']['probability_per_eligible_clear']<1
    for item in b['material_cache']: assert item['item_id'] in by_id
    # Legacy boss pools remain historical; the live recipe unlock owns acquisition.
    for rid in b['blueprint_pool']: assert rid in by_recipe
for t in training:
    assert t['skill'] in ['crafting','enhancing'] and t['uses_primary_action_slot']
    assert t['input_item'] in by_id and t['required_level']==by_id[t['input_item']]['required_level']
    assert t['xp_per_action']>0 and t['base_action_seconds']>0
# Starweaving constellations: valid targets and effects, milestone levels, and the per-skill bonus cap.
stars=read('constellations'); cap=stars['bonus_cap_percent_per_skill_effect']; totals=Counter()
assert len({c['id'] for c in stars['constellations']})==len(stars['constellations'])
assert sum(c['required_level']==1 for c in stars['constellations'])>=3
for c in stars['constellations']:
    assert c['target_skill'] in skill_ids-{'starweaving'} and 1<=c['required_level']<=MAX and c['required_level'] in MILESTONES
    assert c['effect'] in stars['effects'] and (c['effect']!='yield' or c['target_skill'] in ['mining','woodcutting','fishing','herbalism'])
    assert c['uses_primary_action_slot'] and c['bonus_permanent'] and c['ranks']>0 and c['cycles_per_rank']>0 and c['base_action_seconds']>0 and c['xp_per_action']>0 and c['per_rank_percent']>0
    totals[(c['target_skill'],c['effect'])]+=c['per_rank_percent']*c['ranks']
assert all(v<=cap+1e-9 for v in totals.values()), f'Constellation bonus over cap: {totals.most_common(1)}'
# Detect ingredient cycles and validate that recipe input chains reach gather/cache sources.
visiting=set(); done=set()
def visit(item_id):
    assert item_id not in visiting, f'Circular recipe at {item_id}'
    if item_id in done: return
    visiting.add(item_id)
    src=by_id[item_id]['source']
    if src['type']=='recipe':
        for ingredient in by_recipe[src['recipe_id']]['inputs']: visit(ingredient['item_id'])
    visiting.remove(item_id); done.add(item_id)
for item_id in by_id: visit(item_id)
slots=schedule['slots']
assert schedule['spawns_per_day']==len(slots)==36
minutes=[]
for s in slots:
    stamp=time.fromisoformat(s['spawn_utc'])
    minutes.append(stamp.hour*60+stamp.minute)
    assert s['day_zero_boss_id'] in by_boss
    assert 0<s['entry_window_minutes']<s['resolution_minutes_after_spawn']<40
assert minutes==list(range(0,1440,40))
q,extra=divmod(36,T)
for d in range(T):
    counts=Counter((s+d)%T+1 for s in range(36))
    assert len(counts)==T and sorted(counts.values())==[q]*(T-extra)+[q+1]*extra
for s in range(36): assert len({(s+d)%T+1 for d in range(T)})==T
# Resolve relative document links in generated Markdown and the project index.
import re
for path in (ROOT/'docs').rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)',path.read_text()):
        if '://' not in target and not target.startswith('#'):
            assert (path.parent/target.split('#')[0]).exists(), f'Broken link: {path}: {target}'
# Final supplied encounter content is kept beside the generated catalogue. It is
# validated separately from the proposed level-99 economy so generator reruns
# cannot silently replace it.
monsters_catalog = read('monsters')
monsters = monsters_catalog['monsters']
# Legacy content may omit pressure, but an authored catalogue must be complete.
if any(monster.get('boss_pressure') is not None for monster in monsters):
    from boss_pressure import validate_contracts
    validate_contracts(monsters)
monster_ids = {monster['monster_id'] for monster in monsters}
for entry in gear:
    if entry['source']['type'] == 'monster_drop':
        assert entry['source']['monster_id'] in monster_ids, entry['id']
monster_validation = read('monsters.validation')
assert monster_validation['status'] == 'PASS' and monster_validation['monster_count'] == len(monsters)
assert monsters_catalog['schema_version'] == '2.0' and monsters_catalog['monster_count'] == len(monsters) == 216
assert Counter(m['rank'] for m in monsters) == Counter({'normal': 144, 'elite': 48, 'boss': 24})
assert len({m['monster_id'] for m in monsters}) == len(monsters)
assert len({m['zone_id'] for m in monsters}) == 12 and all(sum(m['zone_id'] == zone for m in monsters) == 18 for zone in {m['zone_id'] for m in monsters})
for monster in monsters:
    assert monster['solo_ready'] is True
    if monster['rank'] == 'normal':
        assert monster['coop_allowed'] is False
        assert monster['party_hp_multiplier_per_extra_member'] == 0.0
        assert monster['party_outgoing_damage_multiplier_per_extra_member'] == 0.0
    else:
        assert monster['coop_allowed'] is True
        assert monster['party_hp_multiplier_per_extra_member'] == 0.6
        assert monster['party_outgoing_damage_multiplier_per_extra_member'] == 0.06
    assert monster['max_hp'] > 0 and monster['base_xp'] > 0 and monster['skills']

world_bosses = read('world_bosses')
assert world_bosses['schema_version'] == '3.0'
assert world_bosses['starts_utc'] == ['00:00', '12:00']
assert world_bosses['event_duration_minutes'] == 60 and world_bosses['rally_minutes'] == 5
assert world_bosses['no_personal_scaling'] is True
assert world_bosses['personal_scaling_rule'] is None
assert world_bosses['integrity_rule'] is None and world_bosses['assault_power_rule'] is None
assert 'no personal scaling' in world_bosses['design_model'].lower()
assert len(world_bosses['bosses']) == 4 and len(world_bosses['tiers']) == 5
assert sum(t['roll_weight'] for t in world_bosses['tiers']) == 100
world_boss_ids = {b['world_boss_id'] for b in world_bosses['bosses']}
assert len(world_boss_ids) == 4
for boss in world_bosses['bosses']:
    assert boss['personal_scaling'] is False and boss['qualification_percent'] == 0.0005
    assert set(boss['phase_skills']).issubset(world_bosses['skills'])
    assert boss['map_location'] == world_bosses['map_locations'][boss['world_boss_id']]
for tier in world_bosses['tiers']:
    assert tier['world_hp'] > 0 and tier['boss_stat_multiplier'] >= 1
    assert set(tier['extra_war_caches']) == {'rank_1', 'rank_2_5', 'rank_6_10', 'rank_11_25', 'rank_26_50', 'rank_51_plus'}

# Loot tables and development-only mock monsters. Loot must use canonical
# resource IDs so combat rewards can be spent by server-authoritative recipes.
resource_ids = {r['id'] for r in resources}
boss_challenges = read('boss_challenges')
challenge_items = set()
for zone in boss_challenges['zones']:
    challenge_items.add(zone['sigil_item_id'])
    challenge_items.update(boss['trophy_item_id'] for boss in zone['bosses'])
assert not challenge_items & resource_ids, challenge_items & resource_ids
loot_tables = read('loot_tables')['loot_tables']
for profile, table in loot_tables.items():
    assert 0 <= table['gold']['min'] <= table['gold']['max'], profile
    for drop in table['drops']:
        assert drop['item'] in resource_ids or drop['item'] in challenge_items, (profile, drop['item'])
        assert 0 < drop['chance'] <= 1 and 1 <= drop['min'] <= drop['max'], (profile, drop)
    for drop in table.get('equipment_drops', []):
        assert drop['template_id'] in by_id and by_id[drop['template_id']]['source']['type'] in {'monster_drop', 'zone_rank_drop'}, (profile, drop)
        assert by_id[drop['template_id']].get('line_rank') in {'normal', 'elite', 'boss'}, (profile, drop)
        assert 0 < drop['chance'] <= 1, (profile, drop)

# Early Field Gear cannot be boss-gated. Hearthmeadow carries tiers 1-3 and
# every tier-1/tier-2 recipe input is present in that region or below. Combat
# hides and gems have normal/elite sources, while bosses remain better bundles.
def combat_drop(profile, item):
    return next(drop for drop in loot_tables[profile]['drops'] if drop['item'] == item)
first_region_zone = 'hearthmeadow'
profiles_by_rank = {
    rank: {m['loot_profile'] for m in monsters if m['zone_id'] == first_region_zone and m['rank'] == rank}
    for rank in ('normal', 'elite', 'boss')
}
assert all(profiles_by_rank.values())
def profiles_with(rank, item):
    return [profile for profile in profiles_by_rank[rank] if any(drop['item'] == item for drop in loot_tables[profile]['drops'])]
for item in ('hide_01', 'gem_01', 'hide_02', 'gem_02'):
    assert profiles_with('normal', item) or profiles_with('elite', item), item
    family, tier = by_id[item]['family'], by_id[item]['tier']
    boss_tiers = [by_id[drop['item']]['tier'] for profile in profiles_by_rank['boss'] for drop in loot_tables[profile]['drops'] if by_id.get(drop['item'], {}).get('family') == family]
    assert boss_tiers and max(boss_tiers) >= tier, item
field_gear_inputs = {
    ingredient['item_id']
    for recipe in recipes
    if recipe['output_id'] in by_id and by_id[recipe['output_id']].get('source', {}).get('type') == 'recipe' and by_id[recipe['output_id']].get('tier', 99) <= 2
    for ingredient in recipe['inputs']
}
assert all('Hearthmeadow' in by_id[item]['regions'] for item in field_gear_inputs), field_gear_inputs

# The currently active first-region backend zone is Hearthmeadow. Equipment is
# deliberate target farming: four named normals have one template, each elite
# has two and the bosses have four/three. Every reference keeps its source.
first_region_monsters = [m for m in monsters if m['zone_id'] == first_region_zone]
assert first_region_monsters, first_region_zone
targeted_normal_monsters = {
    'hearthmeadow_normal_04_thornback_boar',
    'hearthmeadow_normal_05_copper_beetle',
    'hearthmeadow_normal_07_willow_rootlurker',
    'hearthmeadow_normal_11_young_drakelet',
}
first_region_equipment_template_count = 0
for monster in first_region_monsters:
    assert monster['loot_profile'] in loot_tables, (monster['monster_id'], monster['loot_profile'])
    table = loot_tables[monster['loot_profile']]
    assert table['gold']['min'] > 0 and table['gold']['max'] >= table['gold']['min'], monster['monster_id']
    assert table['drops'], monster['monster_id']
    equipment_drops = table.get('equipment_drops', [])
    expected = 0
    if monster['rank'] == 'normal' and monster['monster_id'] in targeted_normal_monsters:
        expected = 1
    elif monster['rank'] == 'elite':
        expected = 2
    elif monster['rank'] == 'boss':
        expected = 4 if monster['monster_id']=='hearthmeadow_boss_01_mossback_the_pantry_thief' else 3
    assert len(equipment_drops) == expected, (monster['monster_id'], equipment_drops)
    assert all(by_id[drop['template_id']]['source']['monster_id'] == monster['monster_id'] for drop in equipment_drops), monster['monster_id']
    assert all(by_id[drop['template_id']]['line_rank'] == monster['rank'] for drop in equipment_drops), monster['monster_id']
    first_region_equipment_template_count += len(equipment_drops)
assert first_region_equipment_template_count == 19, first_region_equipment_template_count

# Every one of the 12 supplied zones has rank-weighted target farming. Four
# normal templates remain rare; all elites and both bosses carry the larger,
# stronger pools. Boss chance, not raw template count, must exceed elite chance.
zone_rank_profiles = {}
for monster in monsters:
    table = loot_tables[monster['loot_profile']]
    zone_rank_profiles.setdefault((monster['zone_id'], monster['rank']), set()).add(monster['loot_profile'])
    for drop in table.get('equipment_drops', []):
        template = by_id[drop['template_id']]
        source = template['source']
        if source['type'] == 'monster_drop':
            assert source['monster_id'] == monster['monster_id']
        else:
            assert source['zone_id'] == monster['zone_id'] and source['rank'] == monster['rank']
            # Decision 118: a zone-rank template with an owner drops only from it.
            assert source.get('monster_id', monster['monster_id']) == monster['monster_id'], (template['id'], monster['monster_id'])
for zone_id in {m['zone_id'] for m in monsters}:
    counts, chances = Counter(), Counter()
    for rank in ['normal','elite','boss']:
        for profile in zone_rank_profiles[(zone_id, rank)]:
            drops = loot_tables[profile].get('equipment_drops', [])
            counts[rank] += len(drops)
            chances[rank] += sum(drop['chance'] for drop in drops)
    assert counts['normal'] == 4 and counts['elite'] == 8 and counts['boss'] == 7, (zone_id, counts)
    # Challenge zones are exempt from boss > elite: their bosses are fought
    # once per Sigil, and Hearthmeadow's per-boss pools are small (decision 117).
    challenge_zone = zone_id in {zone['zone_id'] for zone in boss_challenges['zones']}
    assert chances['elite'] > chances['normal'] and (challenge_zone or chances['boss'] > chances['elite']), (zone_id, chances)
# Decision 117: every challenge zone's elites drop its Sigil 20% of the time,
# and Hearthmeadow's per-monster gear odds are the first step of the pooled
# curve: expected items per kill, by rank, stay at or below Ironroot Quarry's.
def expected_gear(table):
    return sum(drop['chance'] for drop in table.get('equipment_drops', []))
for zone in boss_challenges['zones']:
    assert zone['sigil_chance'] == 0.20, (zone['zone_id'], zone['sigil_chance'])
    if zone['zone_id'] == 'hearthmeadow':
        for monster in monsters:
            if monster['zone_id'] != 'hearthmeadow' or monster['rank'] != 'elite':
                continue
            sigils = [drop for drop in loot_tables[monster['loot_profile']]['drops'] if drop['item'] == zone['sigil_item_id']]
            assert len(sigils) == 1 and sigils[0]['chance'] == 0.20, (monster['monster_id'], sigils)
rank_odds = {}
for monster in monsters:
    if monster['zone_id'] in ('hearthmeadow', 'ironroot_quarry'):
        odds = expected_gear(loot_tables[monster['loot_profile']])
        key = (monster['zone_id'], monster['rank'])
        rank_odds[key] = max(rank_odds.get(key, 0.0), odds)
for rank in ['normal', 'elite', 'boss']:
    first, second = rank_odds[('hearthmeadow', rank)], rank_odds[('ironroot_quarry', rank)]
    assert 0.5 * second <= first <= second + 1e-9, (rank, first, second)
endgame_unique = [e for e in gear if e['tier']>=19 and e['slot'] in weapons['types'] and (e['source']['type']=='zone_rank_drop' and e['source']['rank']=='boss' or e['source']['type']=='monster_drop' and '_boss_' in e['source']['monster_id'])]
assert endgame_unique and all(e['roll_floor']>=0.94 for e in endgame_unique)
endgame_hidden = [e for e in gear if e['source']['type']=='hidden_boss_drop' and e['tier']>=19]
assert len(endgame_hidden) == 2 and all(e['roll_floor']>=0.93 for e in endgame_hidden)

# Generated balance anchors bind monster progression to the zone's intended
# equipment tier without rewriting the supplied monster catalog.
combat_balance = read('combat_balance')
assert combat_balance['schema_version'] == 1 and len(combat_balance['zones']) == 12
previous = None
for zone in combat_balance['zones']:
    player, ranks = zone['reference_player'], zone['monster_ranks']
    assert 1 <= zone['tier_min'] <= zone['tier_max'] <= T and player['equip_level'] == MILESTONES[zone['tier_max']-1]
    assert player['weapon_base_max'] > 0 and player['armour_set_defense_max'] > 0 and 0.75 <= player['accessory_roll_floor_max'] < 1
    assert ranks['normal']['count'] == 12 and ranks['elite']['count'] == 4 and ranks['boss']['count'] == 2
    assert ranks['elite']['average_hp'] > ranks['normal']['average_hp']
    assert ranks['elite']['average_outgoing_attack'] >= ranks['normal']['average_outgoing_attack']
    # Bosses are not ordered against elites: each is solved for its own
    # difficulty target under the 30-heal, 5-minute challenge rules
    # (decision 90), so later bosses can hit softer than Farm elites.
    assert ranks['boss']['average_hp'] > 0 and ranks['boss']['average_outgoing_attack'] > 0
    if previous:
        assert zone['tier_max'] >= previous['tier_max'] and player['weapon_base_max'] >= previous['reference_player']['weapon_base_max'] and player['armour_set_defense_max'] >= previous['reference_player']['armour_set_defense_max']
    previous = zone

# Every canonical ingredient for the implemented consumable craft slice has a
# first-region combat source. This is reachability, not a balance assertion.
implemented_consumable_recipe_ids = {'recipe_food_01', 'recipe_potion_01', 'recipe_potion_02'}
consumable_ingredients = {
    ingredient['item_id']
    for recipe in recipes if recipe['id'] in implemented_consumable_recipe_ids
    for ingredient in recipe['inputs']
}
first_region_loot_items = {
    drop['item']
    for monster in first_region_monsters if monster['rank'] in {'normal', 'elite'}
    for drop in loot_tables[monster['loot_profile']]['drops']
}
assert consumable_ingredients <= first_region_loot_items, consumable_ingredients - first_region_loot_items
# Boss challenges: every challenge boss is a boss of its zone, each elite of
# a challenge zone drops that zone's Sigil, each boss always drops its trophy,
# the unlocked zone is the next supplied zone, and sell prices are positive.
rules = boss_challenges['rules']
assert rules['heal_cap'] > 10 and rules['time_limit_seconds'] > 0 and rules['sigil_cap'] >= 1 and rules['pity_after_dry_wins'] >= 1 and rules['estimate_seeds'] >= 10000, rules
zone_order = list(dict.fromkeys(m['zone_id'] for m in monsters))
by_monster = {m['monster_id']: m for m in monsters}
for zone in boss_challenges['zones']:
    zone_bosses = {m['monster_id'] for m in monsters if m['zone_id'] == zone['zone_id'] and m['rank'] == 'boss'}
    assert {boss['monster_id'] for boss in zone['bosses']} == zone_bosses and zone['first_boss_id'] in zone_bosses and zone['final_boss_id'] in zone_bosses, zone['zone_id']
    # The last supplied zone ends the chain and unlocks nothing (decision 120).
    if zone['zone_id'] == zone_order[-1]:
        assert zone['unlocks_zone_id'] == '', zone['zone_id']
    else:
        assert zone_order.index(zone['unlocks_zone_id']) == zone_order.index(zone['zone_id']) + 1, zone['zone_id']
    assert 0 < zone['sigil_chance'] <= 1, zone['zone_id']
    # Missing configured rewards are supplied by Catalog.ApplyChallengeLoot;
    # validate authored entries exactly without changing frozen base tables.
    from challenge_reward_validation import validate_challenge_reward
    for monster in monsters:
        if monster['zone_id'] != zone['zone_id'] or monster['rank'] == 'normal':
            continue
        drops = loot_tables[monster['loot_profile']]['drops']
        if monster['rank'] == 'elite':
            validate_challenge_reward(drops, zone['sigil_item_id'], zone['sigil_chance'])
        else:
            trophy = next(boss['trophy_item_id'] for boss in zone['bosses'] if boss['monster_id'] == monster['monster_id'])
            validate_challenge_reward(drops, trophy, 1.0)
assert [zone['zone_id'] for zone in boss_challenges['zones']] == zone_order, 'every zone needs a boss challenge, in zone order'
for item, price in boss_challenges['sell_prices'].items():
    assert (item in resource_ids or item in challenge_items or item == 'aether_dust') and isinstance(price, int) and price > 0, (item, price)
# Decision 127: the shop buys every stack item and every gear template.
assert set(boss_challenges['sell_prices']) == set(resource_ids) | set(challenge_items) | {'aether_dust'}, 'every stack item needs a sell price'
equipment_prices = boss_challenges['equipment_sell_prices']
assert set(equipment_prices) == {item['id'] for item in gear}, 'every gear template needs a sell price'
assert all(isinstance(price, int) and price > 0 for price in equipment_prices.values())
for zone in boss_challenges['zones']:
    first, final = (boss_challenges['sell_prices'][boss['trophy_item_id']] for boss in zone['bosses'])
    assert final > first, (zone['zone_id'], 'the final boss trophy is worth more')
trophy_prices = [max(boss_challenges['sell_prices'][boss['trophy_item_id']] for boss in zone['bosses']) for zone in boss_challenges['zones']]
assert trophy_prices == sorted(trophy_prices) and trophy_prices[0] < trophy_prices[-1], 'trophy prices rise with zone depth'
mock = read('mock_monsters')
assert mock['monster_count'] == len(mock['monsters'])
catalog_ids = {m['monster_id'] for m in monsters}
for monster in mock['monsters']:
    assert monster['monster_id'] not in catalog_ids and monster['zone_id'] not in {m['zone_id'] for m in monsters}, monster['monster_id']
    assert monster['loot_profile'] in loot_tables, monster['loot_profile']

print(f'PASS: {len(skills)} independent {MAX}-level skills; {len(resources)} resources in {len(families)} families; {len(gear)} equipment templates ({len(weapons['tiers'])}-tier weapon, armour and amulet stat lines); {len(recipes)} recipes; {len(training)} training actions; {len(stars["constellations"])} constellations (bonus cap {cap}%); {len(bosses)} legacy proposed bosses; {len(monsters)} final catalog monsters; {len(world_bosses["bosses"])} World Bosses across {len(world_bosses["tiers"])} tiers; {len(loot_tables)} loot table(s); {len(mock["monsters"])} mock monster(s). References, recipe acyclicity, caps, XP thresholds, encounter counts, and links validated.')
