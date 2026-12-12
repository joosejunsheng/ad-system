"""Seed proposed game content and matching Markdown tables. Standard library only."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/content'
CATALOGUE = ROOT / 'docs/catalogue'
DOC = CATALOGUE / 'tables'
DATA.mkdir(parents=True, exist_ok=True)
DOC.mkdir(parents=True, exist_ok=True)

LEVELS = [1] + list(range(6, 151, 6))
ORE = 'Copper|Tin|Iron|Coalstone|Silver|Gold|Cobalt|Nickel|Chromite|Titanium|Mithril|Adamant|Orichalcum|Froststeel|Embersteel|Stormsilver|Mooniron|Sunsteel|Duskmetal|Dawnmetal|Voidiron|Astralite|Dragonite|Godglass|Aetherium|Worldheart'.split('|')
WOOD = 'Willow|Birch|Pine|Oak|Maple|Ash|Cedar|Walnut|Yew|Ironwood|Amberwood|Witchhazel|Silverbark|Frostpine|Emberash|Stormcedar|Moonwillow|Sunwood|Duskelm|Dawnbeech|Voidroot|Starbough|Dragonwood|Godroot|Aetherbloom|Worldtree'.split('|')
HERB = 'Dewmint|Meadowleaf|Bitterroot|Honeybell|Foxsage|Riverbalm|Thornmoss|Cinderfern|Bluecap|Silvernettle|Amberlotus|Witchbloom|Spiritreed|Frostlily|Emberthorn|Stormsage|Moonpetal|Sunorchid|Duskshade|Dawnclover|Voidmoss|Starflower|Dragonbasil|Godtear|Aetherlotus|Worldseed'.split('|')
FISH = 'Pond Minnow|Brook Perch|River Trout|Silver Carp|Redfin Bass|Marsh Eel|Lake Salmon|Stone Catfish|Bluegill Bream|Ironjaw Pike|Amber Koi|Witchwater Loach|Ghostfin|Frost Char|Ember Snapper|Stormray|Moon Carp|Sunscale Tuna|Dusk Angler|Dawn Sturgeon|Void Eel|Starfin|Dragon Gar|Sacred Marlin|Aether Skate|Worldsea Leviathan Fry'.split('|')
GEM = 'Quartz|Agate|Jasper|Carnelian|Citrine|Garnet|Amethyst|Aquamarine|Sapphire|Ruby|Amber|Opal|Spirit Pearl|Frost Diamond|Ember Topaz|Storm Tourmaline|Moonstone|Sunstone|Dusk Onyx|Dawn Zircon|Void Obsidian|Astral Beryl|Dragon Garnet|Divine Prism|Aether Crystal|Worldheart Diamond'.split('|')
HIDE = 'Mossrat|Bramble Hare|Grove Boar|Hill Wolf|Reed Stag|Marsh Crocodile|Cave Bear|Ash Jackal|Lake Drake|Ironhide Bison|Amber Manticore|Hex Panther|Spirit Elk|Frost Wyvern|Ember Salamander|Storm Roc|Moon Lynx|Sun Lion|Dusk Basilisk|Dawn Griffin|Void Stalker|Star Wyrm|Ancient Dragon|Temple Chimera|Aether Serpent|Worldroot Behemoth'.split('|')
FIBRE = 'Flax|Nettle|Hemp|Cotton|River Reed|Marsh Silk|Cave Floss|Ashgrass|Blue Linen|Ironvine|Amber Silk|Witch Thread|Spirit Cotton|Frost Flax|Ember Silk|Storm Floss|Moon Linen|Sun Cotton|Dusk Thread|Dawn Silk|Void Fibre|Star Silk|Dragon Floss|Sacred Linen|Aether Thread|Worldweave'.split('|')
REGIONS = 'Hearthmeadow|Briarwood Hills|Reedwater Marsh|Cinderfall Pass|Azure Basin|Amberfen|Whispering Vale|Frostfire March|Moonlit Coast|Twilight Highlands|Hollow Between|Dragonspire|Worldroot Crown'.split('|')
BOSS_NAMES = 'Mossback the Pantry Thief|Bramblehorn|The Orchard Howler|Warden of the Old Well|Reedcrown Stag|Mother of the Mire|The Bellless Bear|Cinderjaw|Keeper of the Drowned Gate|Ironhide Regent|The Amber Widow|The Laughing Hex|The Nameless Shepherd|Winterwing|The Furnace Pilgrim|Tempest Beak|The Moonbound Hunter|Lion of the Empty Sun|The Dusk Librarian|Herald of First Light|The Mouth Between|The Fallen Constellation|Varkhoss the Ancient|The Unanswered Prayer|The Aether Coil|Guardian of the First Root'.split('|')
HIDDEN = 'Pantry Keyblade|Briar Oath|Howl Between Leaves|Wellkeeper’s Promise|Antler of Returning|Miremother’s Mercy|Silent Bell|Ashen Testament|Drowned Horizon|Regent’s Last Word|Amber Farewell|The Unkind Joke|Shepherd of Names|Winter’s Apology|Pilgrim’s Ember|Thunder Without Rain|Hunter’s Lost Moon|Sunless Crownblade|Index of the Forgotten|Firstlight Vow|Hunger Beyond|Constellation’s Fall|Varkhoss’s Regret|Prayer Without a God|Coil of Becoming|Root of All Roads'.split('|')
CONSTELLATIONS = 'The Lantern-Bearer|The Willow Crown|The Patient Heron|The Dewdrop Hare|The Iron Kettle|The Twin Vials|The Anvil Star|The Whetstone|The Shield-Maiden|The Deep Pick|The Felling Axe|The Silver Net|The Thorn Rose|The Hearth Ember|The Alembic|The Weaver’s Loom|The Burning Rune|The Wolf Rider|The Ore Serpent|The Elder Oak|The Leviathan|The Moon Garden|The Feast Table|The Philosopher’s Eye|The Forge Giant|The Crowned Gem|The Dragon Herald|The Worldroot'.split('|')
assert all(len(v) == 26 for v in [ORE, WOOD, HERB, FISH, GEM, HIDE, FIBRE, BOSS_NAMES, HIDDEN]) and len(CONSTELLATIONS) == 28

def save(name, obj):
    (DATA / f'{name}.json').write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n')

def table(headers, rows):
    return '| ' + ' | '.join(headers) + ' |\n|' + '|'.join('---' for _ in headers) + '|\n' + ''.join('| ' + ' | '.join(str(x).replace('|', '/') for x in row) + ' |\n' for row in rows)

def page(name, title, intro, headers, rows):
    (DOC / f'{name}.md').write_text(f'# {title}\n\n{intro}\n\n' + table(headers, rows))

skills = [{'id': x, 'name': x.title(), 'min_level': 1, 'max_level': 150, 'independent_xp': True} for x in ['mining', 'woodcutting', 'fishing', 'cooking', 'herbalism', 'alchemy', 'crafting', 'enhancing', 'combat', 'starweaving']]
save('skills', skills)
save('xp_curve', {'status':'proposed_unbalanced','shared_curve_independent_skill_xp':True,'formula':'round(100 * (level - 1) ** 2.4)','levels':[{'level':level,'cumulative_xp':round(100*(level-1)**2.4)} for level in range(1,151)],'at_max_level':'display mastery level 150; excess XP grants no extra level or item cap'})
tiers = [{'tier': i+1, 'unlock_level': level, 'region': REGIONS[i//2], 'status': 'proposed'} for i, level in enumerate(LEVELS)]
save('tiers', tiers)

resources, recipes = [], []
def rid(family, i): return f'{family}_{i+1:02}'
def recipe(output, skill, level, inputs, method='instant', xp=0, unlock=None):
    entry = {'id': f'recipe_{output}', 'output_id': output, 'output_quantity': 1, 'skill': skill, 'required_level': level, 'inputs': [{'item_id': item, 'quantity': qty} for item, qty in inputs], 'method': method, 'skill_xp': xp, 'unlock': unlock or {'type': 'skill_level'}, 'status': 'proposed'}
    recipes.append(entry)
    return entry['id']

for i, level in enumerate(LEVELS):
    t = i+1
    families = {
        'ore': (f'{ORE[i]} Ore', 'mining', 'Gather at a mineral seam; bars and practice materials'),
        'wood': (f'{WOOD[i]} Log', 'woodcutting', 'Gather at a tree stand; bows, staves, and practice materials'),
        'herb': (HERB[i], 'herbalism', 'Gather at a herb patch; alchemy and enhancement practice'),
        'fish': (FISH[i], 'fishing', 'Catch at a fishing spot; food production'),
        'gem': (GEM[i], 'combat', 'Boss material cache; jewellery and enhancement'),
        'hide': (f'{HIDE[i]} Hide', 'combat', 'Boss material cache; leather production'),
        'fibre': (FIBRE[i], 'herbalism', 'Gather at a fibre patch; cloth production'),
        'bar': (f'{ORE[i]} Bar', 'crafting', 'Instant refining; no crafting XP'),
        'leather': (f'{HIDE[i]} Leather', 'crafting', 'Instant tanning; no crafting XP'),
        'cloth': (f'{FIBRE[i]} Cloth', 'crafting', 'Instant weaving; no crafting XP'),
        'food': (f'{FISH[i]} '+['Broth','Skewers','Stew','Pie'][i%4], 'cooking', 'Timed cooking; combat recovery food'),
        'potion': (f'{HERB[i]} '+['Tonic','Elixir','Draught','Essence'][i%4], 'alchemy', 'Timed alchemy; temporary consumable'),
        'craft_practice': (f'{ORE[i]} Practice Assembly', 'crafting', 'Instant preparation; consumed by idle crafting training'),
        'enhance_practice': (f'{HERB[i]} Practice Matrix', 'enhancing', 'Instant preparation; consumed by idle enhancing training'),
    }
    for family, (name, skill, use) in families.items():
        row = {'id': rid(family,i), 'name': name, 'family': family, 'tier': t, 'required_skill': skill, 'required_level': level, 'region': REGIONS[i//2], 'use': use, 'trade_policy': 'free', 'status': 'proposed'}
        if family in ['ore','wood','herb','fish','fibre']:
            row.update({'source': {'type': 'gather', 'skill': skill, 'level': level}, 'base_action_seconds': 10+2*i, 'xp_per_action': 8+4*i, 'output_per_action': 1})
        elif family in ['gem','hide']:
            row['source'] = {'type': 'boss_cache', 'boss_id': f'boss_{t:02}', 'quantity': 1}
        else:
            inputs = {
                'bar': [(rid('ore',i),3)], 'leather': [(rid('hide',i),2)], 'cloth': [(rid('fibre',i),3)],
                'food': [(rid('fish',i),1)], 'potion': [(rid('herb',i),3)],
                'craft_practice': [(rid('ore',i),2),(rid('wood',i),1)],
                'enhance_practice': [(rid('herb',i),2),(rid('ore',i),1)],
            }[family]
            method = 'idle_production' if family in ['food','potion'] else 'instant'
            r = recipe(row['id'], skill, level, inputs, method, 12+6*i if method == 'idle_production' else 0)
            row['source'] = {'type': 'recipe', 'recipe_id': r}
            if method == 'idle_production': row['base_action_seconds'] = 15+2*i
        if family == 'food': row['effect'] = {'type': 'restore_health', 'amount': 150+150*t}  # HP scale of the 2026-12-08 combat spec (1,200 HP at level 1)
        if family == 'potion':
            # Potion 02 is the canonical direct-health potion. Direct-health
            # consumables use the same automatic threshold path as food;
            # every other potion remains a timed manual buff for a later slice.
            if i == 1:
                row['effect'] = {'type': 'restore_health', 'amount': 450}
            else:
                row['effect'] = {'type': ['attack_bonus','defence_bonus','gather_yield_bonus','healing_bonus'][i%4], 'percent': round(1+t*0.2,1), 'duration_seconds': 1800, 'stacking': 'highest_only_per_effect'}
        resources.append(row)

training = []
for i, level in enumerate(LEVELS):
    for skill, family in [('crafting','craft_practice'),('enhancing','enhance_practice')]:
        training.append({'id': f'train_{skill}_{i+1:02}', 'skill': skill, 'required_level': level, 'input_item': rid(family,i), 'input_quantity': 1, 'base_action_seconds': 20+2*i, 'xp_per_action': 15+8*i, 'uses_primary_action_slot': True, 'status': 'proposed'})
save('training', training)

# Starweaving: an idle skill whose study actions grant permanent, capped bonuses to other idle-trained skills.
# Three constellations at level 1, then one per later milestone. All numbers are proposals.
GATHERING = ['mining', 'woodcutting', 'fishing', 'herbalism']
EFFECT_CYCLE = {'gathering': ['yield', 'speed', 'xp'], 'production': ['speed', 'xp'], 'combat': ['xp', 'speed']}
GATHER_OFFSET = {'mining': 0, 'woodcutting': 1, 'fishing': 2, 'herbalism': 0}
TARGETS = ['mining', 'woodcutting', 'fishing'] + [['herbalism', 'cooking', 'alchemy', 'crafting', 'enhancing', 'combat', 'mining', 'woodcutting', 'fishing'][k % 9] for k in range(25)]
BONUS_CAP_PERCENT = 25
constellations, seen = [], Counter()
for k, (name, target) in enumerate(zip(CONSTELLATIONS, TARGETS)):
    t = 0 if k < 3 else k - 2
    group = 'gathering' if target in GATHERING else 'combat' if target == 'combat' else 'production'
    cycle = EFFECT_CYCLE[group]
    effect = cycle[(seen[target] + GATHER_OFFSET.get(target, 0)) % len(cycle)]
    seen[target] += 1
    constellations.append({'id': f'const_{k+1:02}', 'name': name, 'tier': t+1, 'required_level': LEVELS[t], 'target_skill': target, 'effect': effect, 'per_rank_percent': round(1 + 0.08*k, 1), 'ranks': 5, 'cycles_per_rank': 120 + 40*t, 'base_action_seconds': 30 + 3*t, 'xp_per_action': 24 + 12*t, 'uses_primary_action_slot': True, 'bonus_permanent': True, 'status': 'proposed'})
save('constellations', {'status': 'proposed', 'bonus_cap_percent_per_skill_effect': BONUS_CAP_PERCENT, 'effects': {'yield': 'extra output per gathering cycle, carried fractionally so no randomness is involved', 'speed': 'shorter action cycle: seconds x (1 - bonus)', 'xp': 'more skill XP per cycle: XP x (1 + bonus)'}, 'rules': ['Bonuses apply only to idle training actions, never to instant crafting or enhancing rolls, item caps, attempts, or probabilities.', 'A running action keeps the bonuses it started with; new ranks apply from the next start.', 'Rank progress comes from completed study cycles of that constellation and is never lost.'], 'constellations': constellations})

equipment = []
types = [('sword','attack',12),('axe','attack',14),('dagger','attack',10),('bow','attack',12),('staff','magic',12),('shield','defence',10),('helm','defence',6),('chest','defence',12),('legs','defence',8),('boots','defence',5),('amulet','magic',6)]
for i, level in enumerate(LEVELS):
    t=i+1
    for kind, stat, scale in types:
        material = WOOD[i] if kind in ['bow','staff'] else GEM[i] if kind == 'amulet' else ORE[i]
        item_id=f'gear_{kind}_{t:02}'
        cap=scale*t
        inputs = [(rid('bar',i),3),(rid('wood',i),1)]
        if kind in ['bow','staff']: inputs=[(rid('wood',i),3),(rid('cloth',i),1)]
        elif kind in ['helm','chest','legs','boots']: inputs=[(rid('bar',i),3),(rid('leather',i),1)]
        elif kind == 'amulet': inputs=[(rid('gem',i),1),(rid('bar',i),1)]
        gated = t>=4 and (t%3==0 or kind in ['staff','amulet'])
        unlock={'type':'boss_blueprint','boss_id':f'boss_{t-1:02}','roll_policy':'use_boss_shared_blueprint_pool'} if gated else {'type':'skill_level'}
        recipe_id=recipe(item_id,'crafting',level,inputs,unlock=unlock)
        equipment.append({'id':item_id,'name':f'{material} {kind.title()}','tier':t,'slot':kind,'equip_skill':'combat','equip_level':level,'primary_stat':stat,'initial_min':max(1,int(cap*.50)),'initial_max':int(cap*.80),'absolute_cap':cap,'enhancement_attempts':3+i//6,'enhancement_skill_required':level,'enhancement_material':rid('gem',i),'enhancement_material_quantity':1,'trade_policy':'seal_eligible_bound' if t>=21 else 'free','source':{'type':'recipe','recipe_id':recipe_id},'status':'proposed'})
    kind,stat,scale=types[i%5]
    cap=round(scale*t*1.15)
    equipment.append({'id':f'hidden_{t:02}','name':HIDDEN[i],'tier':t,'slot':kind,'equip_skill':'combat','equip_level':level,'primary_stat':stat,'initial_min':int(cap*.65),'initial_max':int(cap*.85),'absolute_cap':cap,'enhancement_attempts':4+i//6,'enhancement_skill_required':level,'enhancement_material':rid('gem',i),'enhancement_material_quantity':2,'trade_policy':'seal_eligible_bound','source':{'type':'hidden_boss_drop','boss_id':f'boss_{t:02}'},'status':'proposed'})

bosses=[]
for i, level in enumerate(LEVELS):
    t=i+1
    blueprints=[r['id'] for r in recipes if r['unlock'].get('boss_id')==f'boss_{t:02}']
    bosses.append({'id':f'boss_{t:02}','name':BOSS_NAMES[i],'combat_level':level,'minimum_combat_level':level,'region':REGIONS[i//2],'theme':['A stolen household treasure conceals an older oath.','A local guardian has forgotten the people it protects.','An ancient pact resurfaces through ordinary livelihoods.'][i%3],'material_cache':[{'item_id':rid('gem',i),'quantity':1},{'item_id':rid('hide',i),'quantity':2},{'item_id':rid('ore',i),'quantity':3}],'hidden_drop':{'item_id':f'hidden_{t:02}','probability_per_eligible_clear':0.005,'pity':None},'blueprint_pool':blueprints,'blueprint_roll':{'probability_any':0.05 if blueprints else 0,'selection':'uniform_one_from_pool'},'status':'proposed'})

schedule=[]
for slot in range(36):
    minute=slot*40
    # Day offset rotates ALL slots, so the same level is not always tied to the same clock time.
    idx=slot%26
    schedule.append({'slot':slot+1,'spawn_utc':f'{minute//60:02}:{minute%60:02}','day_zero_boss_id':f'boss_{idx+1:02}','daily_boss_index_formula':f'(({slot} + day_index) % 26) + 1','entry_window_minutes':20,'resolution_minutes_after_spawn':25,'status':'proposed'})

save('resources',resources)
save('equipment',equipment)
save('recipes',recipes)
save('bosses',bosses)
save('boss_schedule',{'timezone':'UTC','epoch':'2026-12-05','day_index_definition':'whole UTC calendar days since epoch, modulo rotation; convert to local time only for display','spawns_per_day':36,'rotation_days':26,'slots':schedule})
save('trade_items',[{'id':'trade_writ','name':'Trade Writ','source':'real_money_shop','price':None,'status':'proposed_policy_for_confirmed_paid_unlock_requirement','effect':'grant_one_successful_transfer_permission_on_seal_eligible_bound_instance','on_transfer':'consume_permission_and_bind_to_recipient','on_cancelled_listing':'permission_retained_on_item','restores_enhancement_attempts':False,'changes_stats':False,'bypasses_equip_requirements':False,'tradable':False}])

names={r['id']:r['name'] for r in resources+equipment}
for family in sorted(set(r['family'] for r in resources)):
    group=[r for r in resources if r['family']==family]
    page(family, family.replace('_',' ').title()+' catalogue','Proposed content. Each skill has 150 levels; these 26 entries mark unlock milestones. Source and level refer to the named skill, not total character level.', ['ID','Name','Skill level','Region','Use'], [(r['id'],r['name'],f"{r['required_skill']} {r['required_level']}",r['region'],r['use']) for r in group])
page('equipment','Equipment and weapons','Proposed single-primary-stat templates. Initial min/max are baseline rolls; skill modifies the minimum and distribution but never the initial maximum or absolute cap. All enhancement gains remain inside the absolute cap. Armour uses combat-level equip requirements.', ['ID','Name','Combat level','Stat','Initial range','Absolute cap','Attempts','Trade policy','Source'], [(e['id'],e['name'],e['equip_level'],e['primary_stat'],f"{e['initial_min']}–{e['initial_max']}",e['absolute_cap'],e['enhancement_attempts'],e['trade_policy'],e['source'].get('recipe_id',e['source'].get('boss_id'))) for e in equipment])
page('recipes','Production and equipment recipes','Proposed ingredients and unlocks. Instant crafting/enhancing preparation grants no skill XP. Boss blueprint entries reference a previous-tier encounter; they do not require the crafted output. Blueprint 5% is the chance of any blueprint from that boss pool, not 5% independently per recipe.', ['Recipe','Output','Skill level','Inputs','Method','Unlock'],[(r['id'],names[r['output_id']],f"{r['skill']} {r['required_level']}",', '.join(f"{x['quantity']} × {names[x['item_id']]}" for x in r['inputs']),r['method'],r['unlock'].get('boss_id','automatic at skill level')) for r in recipes])
page('training','Crafting and enhancing training','Proposed balance. Each action consumes one practice material. Only one primary idle action can run; maximum session duration is eight hours.', ['ID','Skill level','Material','Seconds','XP'],[(r['id'],f"{r['skill']} {r['required_level']}",names[r['input_item']],r['base_action_seconds'],r['xp_per_action']) for r in training])
page('constellations','Starweaving constellations','Proposed balance. Studying a constellation is an idle action in the one action slot. Each completed study cycle charts its stars; every rank adds a permanent bonus to the target skill. Total bonus per skill and effect is capped at '+str(BONUS_CAP_PERCENT)+'%. See ../../gameplay/STARWEAVING.md.', ['ID','Name','Starweaving level','Target skill','Effect','Per rank','Ranks','Cycles per rank','Seconds','XP'],[(c['id'],c['name'],c['required_level'],c['target_skill'],c['effect'],f"+{c['per_rank_percent']}%",c['ranks'],c['cycles_per_rank'],c['base_action_seconds'],c['xp_per_action']) for c in constellations])
page('bosses','Legacy world bosses and hidden weapons','Superseded 26-boss proposal retained for history. The final supplied encounter contract is in ../encounters/README.md.', ['Boss ID','Name','Combat level','Region','Hidden weapon','Blueprints'],[(b['id'],b['name'],b['combat_level'],b['region'],names[b['hidden_drop']['item_id']],len(b['blueprint_pool'])) for b in bosses])
page('boss_schedule','Legacy daily world boss spawn slots','Superseded 36-spawn proposal retained for history. The final supplied World Boss contract is in ../encounters/README.md.', ['Slot','UTC spawn','Day zero boss','Daily rotation formula'],[(s['slot'],s['spawn_utc'],s['day_zero_boss_id'],s['daily_boss_index_formula']) for s in schedule])
index = '# Content catalogue index\n\nGenerated economy tables are proposed and editable. Every individual skill has 150 levels; there are 26 item tiers, not 26 skill levels. The final supplied monster and World Boss encounter contract is indexed below but kept in `catalogue/encounters/`.\n\n'
index += table(['Family','Entries','Catalogue'],[(f,len([r for r in resources if r['family']==f]),f'[{f}](tables/{f}.md)') for f in sorted(set(r['family'] for r in resources))])
index += '\n' + table(['Content','Count','Catalogue'], [('Craftable equipment',286,'[Equipment](tables/equipment.md)'),('Hidden boss weapons',26,'[Equipment](tables/equipment.md)'),('All recipes',len(recipes),'[Recipes](tables/recipes.md)'),('Training actions',len(training),'[Training](tables/training.md)'),('Starweaving constellations',len(constellations),'[Constellations](tables/constellations.md)'),('Legacy proposed world bosses',26,'[Legacy bosses](tables/bosses.md)'),('Legacy daily boss spawns',36,'[Legacy schedule](tables/boss_schedule.md)'),('Final catalog monsters',216,'[Encounter catalogue](encounters/README.md)'),('Final World Bosses',4,'[World Boss system](encounters/WORLD_BOSS_SYSTEM.md)')])
index += '\n## Per-skill milestones\n\n' + table(['Tier','Relevant skill level','Region'], [(t['tier'],t['unlock_level'],t['region']) for t in tiers])
(CATALOGUE/'INDEX.md').write_text(index)
print(json.dumps({'resources':len(resources),'equipment':len(equipment),'recipes':len(recipes),'bosses':len(bosses),'spawns_per_day':len(schedule),'independent_skills':len(skills)}))
