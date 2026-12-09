"""Server-owned progression, settled transactionally against a durable SQLite save."""
import bisect
import hashlib
import json
import math
import random
import secrets
import sqlite3
import time
import uuid
from pathlib import Path

from . import combat

ROOT = Path(__file__).resolve().parents[2]  # ad-system root
CONTENT = ROOT / 'data/content'
HOURS_8 = 8 * 60 * 60

def load(name):
    return json.loads((CONTENT / f'{name}.json').read_text())

RESOURCES = {r['id']: r for r in load('resources')}
GEAR = {g['id']: g for g in load('equipment')}
RECIPES = {r['id']: r for r in load('recipes')}
XP = [r['cumulative_xp'] for r in load('xp_curve')['levels']]
SKILLS = [s['id'] for s in load('skills')]
STARS = load('constellations')
# Prototype content subset: Starweaving constellations from the first two tiers.
CONSTELLATIONS = {c['id']: c for c in STARS['constellations'] if c['tier'] <= 2}
BONUS_CAP = STARS['bonus_cap_percent_per_skill_effect']
CRAFT_IDS = ['recipe_bar_01', 'recipe_craft_practice_01', 'recipe_enhance_practice_01', 'recipe_gear_sword_01']
ACTIONS = {}
for resource in RESOURCES.values():
    if resource['tier'] <= 2 and resource['family'] in ['ore', 'wood', 'fish', 'herb']:
        ACTIONS[resource['id']] = dict(id=resource['id'], name=resource['name'], skill=resource['required_skill'], level=resource['required_level'], seconds=resource['base_action_seconds'], xp=resource['xp_per_action'], inputs={}, output=resource['id'], verb={'ore':'Mine', 'wood':'Chop', 'fish':'Fish', 'herb':'Gather'}[resource['family']])
for family in ['food', 'potion']:
    r = RESOURCES[f'{family}_01']
    recipe = RECIPES[r['source']['recipe_id']]
    ACTIONS[r['id']] = dict(id=r['id'], name=r['name'], skill=recipe['skill'], level=1, seconds=r['base_action_seconds'], xp=recipe['skill_xp'], inputs={i['item_id']:i['quantity'] for i in recipe['inputs']}, output=r['id'], verb='Make')
for train in load('training'):
    if train['required_level'] == 1:
        ACTIONS[train['id']] = dict(id=train['id'], name=f"{train['skill'].title()} practice", skill=train['skill'], level=1, seconds=train['base_action_seconds'], xp=train['xp_per_action'], inputs={train['input_item']:1}, output=None, verb='Train')

for star in CONSTELLATIONS.values():
    ACTIONS[star['id']] = dict(id=star['id'], name=star['name'], skill='starweaving', level=star['required_level'], seconds=star['base_action_seconds'], xp=star['xp_per_action'], inputs={}, output=None, verb='Study', constellation=star['id'])

# Idle monster combat: one action per monster; its 'seconds' is the respawn delay between encounters.
for monster in combat.MONSTERS.values():
    ACTIONS[f"fight_{monster['id']}"] = dict(id=f"fight_{monster['id']}", name=monster['name'], skill='combat', level=monster['level'], seconds=combat.PROPOSED['respawn_seconds'], xp=monster['xp'], inputs={}, output=None, verb='Fight', monster=monster['id'])
FOODS = {r['id']: r['effect']['amount'] for r in RESOURCES.values() if r['family'] == 'food'}
STYLES = ['physical', 'magic']

class GameError(Exception):
    pass

def level(xp):
    return min(150, bisect.bisect_right(XP, xp))

def fresh():
    return dict(version=1, inventory={}, xp={s:0 for s in SKILLS}, gold=0, equipment=[], equipped=None, action=None, last_action=None, quest=0, offset=0, last_time=0, gathered={}, constellations={}, attributes={}, history=[])

def migrate(s):
    # Older saves predate Starweaving; new skills start at zero XP.
    for skill in SKILLS:
        s['xp'].setdefault(skill, 0)
    s.setdefault('gathered', {})
    s.setdefault('constellations', {})
    s.setdefault('attributes', {})
    return s

def attribute_points(s):
    """(earned, unspent) attribute points; earning per combat level is a proposal."""
    total = (level(s['xp']['combat']) - 1) * combat.PROPOSED['attribute_points_per_combat_level']
    return total, total - sum(s['attributes'].values())

def gear_flats(s):
    item = next((e for e in s['equipment'] if e['id'] == s['equipped']), None)
    if not item:
        return {}
    return {combat.BALANCE['gear_stat_map'][GEAR[item['template']]['primary_stat']]: item['stat']}

def player_stats(s, style='physical'):
    stats, attributes = combat.derive(s['attributes'], gear_flats(s))
    return dict(stats, attack_type=style), attributes

def settle_combat(s, now):
    """Credit every encounter that finished by now, in order. Seeds make split settlements identical to one long one."""
    action, rule = s['action'], s['action']['rule']
    monster, player = rule['monster_stats'], rule['player']
    limit, rewards = min(now, action['deadline']), {}
    while action['cursor'] < limit:
        food_left = s['inventory'].get(rule['food'], 0) if rule['food'] else 0
        fight = combat.encounter(player, monster, action['hp'], food_left, rule['food_heal'], combat.encounter_rng(action['seed'], action['index']))
        if action['cursor'] + fight['duration'] > limit:
            break
        if fight['eaten']:
            add(s, rule['food'], -fight['eaten'])
            action['eaten'] += fight['eaten']
        action['hp'], action['index'] = fight['hp'], action['index'] + 1
        if not fight['won']:
            s['last_action'] = dict(name=rule['name'], reason=f"Defeated by the {monster['name']}", cycles=action['credited'])
            s['action'] = None
            record(s, now, f"Defeated by the {monster['name']} after {action['credited']} victories. Your equipment is safe.")
            return rewards
        action['credited'] += 1
        gold, items = combat.roll_loot(monster, combat.encounter_rng(action['seed'], action['index'] - 1, 'loot'))
        s['gold'] += gold
        action['gold'] += gold
        rewards['gold'] = rewards.get('gold', 0) + gold
        for item, count in items.items():
            add(s, item, count)
            rewards[item] = rewards.get(item, 0) + count
            action['loot'][item] = action['loot'].get(item, 0) + count
        earned = math.floor(action['credited'] * rule['xp'] + 1e-9)
        s['xp']['combat'] += earned - action['xp_paid']
        action['xp_paid'] = earned
        action['cursor'] += fight['duration'] + rule['seconds']
    if now >= action['deadline']:
        s['last_action'] = dict(name=rule['name'], reason='Eight-hour limit reached', cycles=action['credited'])
        s['action'] = None
        record(s, now, f"{rule['name']}: eight-hour limit reached after {action['credited']} victories.")
    return rewards

def battle_view(s):
    """Replay of the encounter in progress, for display only; settlement recomputes the same seeded result."""
    action = s['action']
    if not action or not action['rule'].get('monster'):
        return None
    rule = action['rule']
    food_left = s['inventory'].get(rule['food'], 0) if rule['food'] else 0
    fight = combat.encounter(rule['player'], rule['monster_stats'], action['hp'], food_left, rule['food_heal'], combat.encounter_rng(action['seed'], action['index']), record=True)
    return dict(start=action['cursor'], hp=action['hp'], max_hp=rule['player']['max_hp'], monster_hp=rule['monster_stats']['max_hp'], won=fight['won'], duration=fight['duration'], events=fight['events'], food_left=food_left)

def star_rank(s, star):
    return min(star['ranks'], s['constellations'].get(star['id'], 0) // star['cycles_per_rank'])

def bonuses(s):
    """Permanent Starweaving bonuses in percent, keyed by (skill, effect), each capped."""
    total = {}
    for star in CONSTELLATIONS.values():
        key = (star['target_skill'], star['effect'])
        total[key] = total.get(key, 0) + star_rank(s, star) * star['per_rank_percent']
    return {key: round(min(BONUS_CAP, value), 3) for key, value in total.items() if value > 0}

def apply_bonuses(s, rule):
    """Snapshot bonuses onto a rule at start; later ranks apply from the next start."""
    rule = rule.copy()
    found = bonuses(s)
    speed, xp_bonus = found.get((rule['skill'], 'speed'), 0), found.get((rule['skill'], 'xp'), 0)
    rule['seconds'] = round(rule['seconds'] * (1 - speed / 100), 3)
    rule['xp'] = rule['xp'] * (1 + xp_bonus / 100)
    rule['yield'] = found.get((rule['skill'], 'yield'), 0) / 100 if rule['output'] and not rule['inputs'] else 0
    rule['bonuses'] = {effect: value for (skill, effect), value in found.items() if skill == rule['skill']}
    return rule

def record(s, now, message):
    s['history'].insert(0, dict(at=now, message=message))
    del s['history'][20:]

def add(s, item, quantity):
    s['inventory'][item] = s['inventory'].get(item, 0) + quantity
    if s['inventory'][item] < 0:
        raise GameError('Not enough materials.')

def spend(s, inputs):
    if any(s['inventory'].get(item, 0) < count for item, count in inputs.items()):
        raise GameError('Gather the required materials first.')
    for item, count in inputs.items():
        add(s, item, -count)

def settle(s, now):
    action = s['action']
    if not action:
        return {}
    # An action stores its complete rules snapshot, independent of future catalogue edits.
    rule = action['rule']
    if rule.get('monster'):
        return settle_combat(s, now)
    total = max(0, math.floor((min(now, action['deadline']) - action['started']) / rule['seconds']))
    due = max(0, total - action['credited'])
    count = due
    for item, cost in rule['inputs'].items():
        count = min(count, s['inventory'].get(item, 0) // cost)
    rewards = {}
    if count:
        spend(s, {item:cost*count for item,cost in rule['inputs'].items()})
        # XP and yield bonuses can be fractional: pay whole units against the cumulative total.
        paid_xp = action.get('xp_paid', math.floor(action['credited'] * rule['xp'] + 1e-9))
        action['credited'] += count
        if rule['output']:
            extra = 0
            if rule.get('yield'):
                target = math.floor(action['credited'] * rule['yield'] + 1e-9)
                extra = target - action.get('yield_paid', 0)
                action['yield_paid'] = target
            add(s, rule['output'], count + extra)
            rewards[rule['output']] = count + extra
            if not rule['inputs']:
                s['gathered'][rule['output']] = s['gathered'].get(rule['output'], 0) + count + extra
        if rule.get('constellation'):
            star = rule['constellation']
            s['constellations'][star] = s['constellations'].get(star, 0) + count
        earned = math.floor(action['credited'] * rule['xp'] + 1e-9)
        s['xp'][rule['skill']] += earned - paid_xp
        action['xp_paid'] = earned
    depleted = any(s['inventory'].get(item, 0) < cost for item,cost in rule['inputs'].items())
    if depleted or now >= action['deadline']:
        reason = 'Supplies exhausted' if depleted else 'Eight-hour limit reached'
        s['last_action'] = dict(name=rule['name'], reason=reason, cycles=action['credited'])
        s['action'] = None
        record(s, now, f'{rule["name"]}: {reason.lower()}.')
    return rewards

class Game:
    def __init__(self, path, clock=time.time, dev_tools=False, rng=None):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.clock, self.dev_tools = clock, dev_tools
        self.rng = rng or random.SystemRandom()
        db = self.connect()
        try:
            db.execute('PRAGMA journal_mode=WAL')
            db.execute('CREATE TABLE IF NOT EXISTS save (id INTEGER PRIMARY KEY CHECK(id=1), body TEXT NOT NULL)')
            db.execute('CREATE TABLE IF NOT EXISTS operations (id TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, message TEXT NOT NULL)')
            db.execute('INSERT OR IGNORE INTO save VALUES (1, ?)', (json.dumps(fresh()),))
        finally:
            db.close()

    def connect(self):
        db = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        db.execute('PRAGMA synchronous=FULL')
        return db

    def transact(self, operation=None, payload=None, request_id=None):
        payload = payload or {}
        if operation and (not isinstance(request_id, str) or not 8 <= len(request_id) <= 100):
            raise GameError('A valid operation ID is required.')
        db = self.connect()
        try:
            db.execute('BEGIN IMMEDIATE')
            s = migrate(json.loads(db.execute('SELECT body FROM save WHERE id=1').fetchone()[0]))
            now = max(self.clock() + s['offset'], s['last_time'])
            gained = settle(s, now)
            message = ''
            if operation:
                fingerprint = hashlib.sha256(json.dumps([operation,payload], sort_keys=True).encode()).hexdigest()
                previous = db.execute('SELECT fingerprint, message FROM operations WHERE id=?', (request_id,)).fetchone()
                if previous:
                    if previous[0] != fingerprint:
                        raise GameError('Operation ID was already used for a different request.')
                    message = previous[1]
                else:
                    message = self.mutate(s, now, operation, payload)
                    now = max(self.clock() + s['offset'], now)
                    extra = settle(s, now)
                    for item, count in extra.items():
                        gained[item] = gained.get(item, 0) + count
                    db.execute('INSERT INTO operations VALUES (?, ?, ?)', (request_id, fingerprint, message))
            s['last_time'] = now
            db.execute('UPDATE save SET body=? WHERE id=1', (json.dumps(s),))
            db.execute('COMMIT')
            return self.view(s, now, gained, message)
        except BaseException:
            if db.in_transaction:
                db.execute('ROLLBACK')
            raise
        finally:
            db.close()

    def mutate(self, s, now, op, p):
        if op in ['start','stop']:
            current = s['action']['id'] if s['action'] else None
            if p.get('expected_action') != current:
                raise GameError('Your activity changed. Refresh and try again.')
        if op == 'start':
            rule = ACTIONS.get(p.get('action'))
            if not rule:
                raise GameError('Unknown activity.')
            if level(s['xp'][rule['skill']]) < rule['level']:
                raise GameError(f"Requires {rule['skill']} level {rule['level']}.")
            if s['action'] and s['action']['rule']['id'] == rule['id']:
                raise GameError('Already active. Stop first to begin a new session.')
            if any(s['inventory'].get(item,0) < cost for item,cost in rule['inputs'].items()):
                raise GameError('Prepare enough materials for one cycle first.')
            rule = apply_bonuses(s, rule)
            action = dict(id=str(uuid.uuid4()), started=now, deadline=now+HOURS_8, credited=0, xp_paid=0, yield_paid=0, rule=rule)
            if rule.get('monster'):
                style, food = p.get('style', 'physical'), p.get('food')
                if style not in STYLES:
                    raise GameError('Choose a physical or magic attack style.')
                if food is not None and food not in FOODS:
                    raise GameError('That is not food.')
                # Snapshot fighter, monster and food so later edits never change this session's outcome.
                rule['player'], _ = player_stats(s, style)
                rule['monster_stats'] = dict(combat.MONSTERS[rule['monster']])
                rule['food'], rule['food_heal'] = food, FOODS.get(food, 0)
                action.update(seed=secrets.token_hex(16), index=0, cursor=now, hp=rule['player']['max_hp'], gold=0, loot={}, eaten=0)
            s['action'] = action
            s['last_action'] = None
            message = f"Hunting the {rule['name']}." if rule.get('monster') else f"Started {rule['name']}."
        elif op == 'stop':
            if not s['action']:
                raise GameError('No activity is running.')
            s['last_action'] = dict(name=s['action']['rule']['name'], reason='Stopped by you', cycles=s['action']['credited'])
            s['action'] = None
            message = 'Activity stopped. Completed cycles are saved.'
        elif op == 'craft':
            rid = p.get('recipe')
            if rid not in CRAFT_IDS:
                raise GameError('This recipe is not available in the prototype.')
            count = p.get('count',1)
            if type(count) is not int or not 1 <= count <= 20:
                raise GameError('Craft between 1 and 20 items.')
            r = RECIPES[rid]
            if level(s['xp'][r['skill']]) < r['required_level']:
                raise GameError('Your skill level is too low.')
            spend(s, {i['item_id']:i['quantity']*count for i in r['inputs']})
            output = r['output_id']
            if output in GEAR:
                template = GEAR[output]
                u = (level(s['xp']['crafting'])-1)/149
                low = math.floor(template['initial_min']+.5*u*(template['initial_max']-template['initial_min']))
                for _ in range(count):
                    stat = self.rng.randint(low,template['initial_max'])
                    if self.rng.random() < u:
                        stat = max(stat,self.rng.randint(low,template['initial_max']))
                    s['equipment'].append(dict(id=str(uuid.uuid4()), template=output, stat=stat, cap=template['absolute_cap'], attempts=template['enhancement_attempts']))
            else:
                add(s,output,count)
            message = f"Crafted {count} × {(GEAR.get(output) or RESOURCES[output])['name']}."
        elif op in ['equip','enhance']:
            item = next((e for e in s['equipment'] if e['id']==p.get('item')),None)
            if not item:
                raise GameError('Equipment not found.')
            template = GEAR[item['template']]
            if op == 'equip':
                if level(s['xp']['combat']) < template['equip_level']:
                    raise GameError('Combat level is too low.')
                s['equipped'] = item['id']
                message = f"Equipped {template['name']}."
            else:
                if level(s['xp']['enhancing']) < template['enhancement_skill_required']:
                    raise GameError('Enhancing level is too low.')
                if item['attempts']<=0 or item['stat']>=item['cap']:
                    raise GameError('No useful enhancement attempts remain.')
                spend(s, {template['enhancement_material']:template['enhancement_material_quantity']})
                item['attempts'] -= 1
                u=(level(s['xp']['enhancing'])-1)/149
                if self.rng.random() < .55+.4*u:
                    gain=self.rng.randint(max(1,math.floor(.02*item['cap'])), max(1,math.floor((.04+.04*u)*item['cap'])))
                    old=item['stat']; item['stat']=min(item['cap'],old+gain)
                    message=f"Enhancement succeeded: +{item['stat']-old} attack."
                else:
                    message='Enhancement failed. One attempt used; your equipment is safe.'
        elif op == 'quest':
            if s['quest']==0:
                spend(s, {'ore_01':6,'wood_01':4})
                s['gold']+=50; add(s,'gem_01',3); s['quest']=1
                message='Mara gave you 50 gold and 3 quartz. A strange mark waits beneath the copper.'
            elif s['quest']==1:
                if not any(e['template']=='gear_sword_01' for e in s['equipment']):
                    raise GameError('Craft a Copper Sword first. You keep the sword.')
                s['gold']+=100; s['quest']=2
                message='Chapter complete. The mark on your blade points toward the old well.'
            else:
                raise GameError('This chapter is already complete.')
        elif op == 'allocate':
            spend_points = p.get('points')
            if not isinstance(spend_points, dict) or not spend_points or any(a not in combat.ATTRIBUTES or type(n) is not int or n < 1 for a, n in spend_points.items()):
                raise GameError('Choose attributes and a whole number of points.')
            if sum(spend_points.values()) > attribute_points(s)[1]:
                raise GameError('Not enough unspent attribute points.')
            for a, n in spend_points.items():
                s['attributes'][a] = s['attributes'].get(a, 0) + n
            message = 'Attributes raised: ' + ', '.join(f'{a.title()} +{n}' for a, n in spend_points.items()) + '. Applies from your next fight.'
        elif op == 'reset_attributes':
            if not s['attributes']:
                raise GameError('No attribute points are allocated.')
            s['attributes'] = {}
            message = 'Attribute points returned. Applies from your next fight.'
        elif op == 'grant_food':
            if not self.dev_tools:
                raise GameError('Supply grants are disabled in this save.')
            grant = combat.PROPOSED['dev_food_grant']
            add(s, grant['item'], grant['quantity'])
            message = f"Testing supplies: +{grant['quantity']} {RESOURCES[grant['item']]['name']}."
        elif op == 'advance':
            if not self.dev_tools:
                raise GameError('Time travel is disabled in this save.')
            seconds = p.get('seconds')
            if type(seconds) is not int or seconds not in [60,3600,28800]:
                raise GameError('Choose one minute, one hour, or eight hours.')
            s['offset']+=seconds
            message=f'Prototype clock advanced by {seconds//60} minutes.'
        else:
            raise GameError('Unknown operation.')
        record(s, now, message)
        return message

    def view(self,s,now,gained,message):
        skills=[]
        for skill,xp in s['xp'].items():
            lvl=level(xp)
            skills.append(dict(id=skill,level=lvl,xp=xp,floor=XP[lvl-1],next=XP[lvl] if lvl<150 else None))
        action = {k: v for k, v in s['action'].items() if k != 'seed'} if s['action'] else None
        stats, attributes = player_stats(s)
        earned, unspent = attribute_points(s)
        fighter = dict(stats=stats, attributes=attributes, allocated=s['attributes'], points_earned=earned, points_unspent=unspent)
        return dict(now=now,dev_tools=self.dev_tools,inventory=s['inventory'],skills=skills,gold=s['gold'],equipment=s['equipment'],equipped=s['equipped'],action=action,fighter=fighter,battle=battle_view(s),last_action=s['last_action'],quest=s['quest'],history=s['history'],gained=gained,message=message,constellations=s['constellations'],bonuses=[dict(skill=k[0],effect=k[1],percent=v) for k,v in bonuses(s).items()])

def catalogue():
    return dict(actions=list(ACTIONS.values()),resources=RESOURCES,gear={'gear_sword_01':GEAR['gear_sword_01']},recipes=[RECIPES[r] for r in CRAFT_IDS],constellations=list(CONSTELLATIONS.values()),bonus_cap=BONUS_CAP,monsters=list(combat.MONSTERS.values()),foods=FOODS,combat=dict(attributes=combat.ATTRIBUTES,per_point=combat.BALANCE['per_point'],caps=combat.BALANCE['caps'],proposed=combat.PROPOSED,attribute_base=combat.BALANCE['attribute_base']))
