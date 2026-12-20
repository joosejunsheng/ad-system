"""Complete the existing crafted equipment catalogue without replacing identities.

Imported by build_catalogue; --apply reconciles only this slice in edited data.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/content'
LEVELS = [1,3,6,9,12,16,20,24,28,32,37,42,47,52,58,64,71,78,86,95]
EQUIP = {t:max(LEVELS[t-1],38+4*(t-7)+(4 if t>=15 else 0)) for t in range(7,21)}
EQUIP[20] = 99
# Source zones carry the matching raw materials/gear; elite fragments do not
# require a boss kill. Masterwork knowledge/components come from named bosses.
ZONE_INDEX = {7:4,8:4,9:5,10:5,11:6,12:6,13:7,14:7,15:8,16:8,17:9,18:9,19:10,20:11}

def apply(resources, equipment, recipes, challenges):
    resources[:] = [r for r in resources if r.get('family') not in {'crafting_essence','crafting_pattern','crafting_blueprint','crafting_component'}]
    by_recipe = {r['id']:r for r in recipes}
    base = {r['id']:r for r in resources}
    def resource(item_id,name,family,tier,source,use):
        home=base[f'gem_{tier:02}']
        resources.append(dict(id=item_id,name=name,family=family,tier=tier,required_skill='crafting',required_level=LEVELS[tier-1],region=home['region'],regions=home['regions'],use=use,trade_policy='bound',status='implemented_initial_tuning',source=source))
    for tier in range(1,21):
        resource(f'crafting_essence_{tier:02}',f'Tier {tier} Crafting Essence','crafting_essence',tier,dict(type='equipment_salvage',tier=tier),'Salvage unequipped same-tier gear; consumed by advanced crafting')
    for tier in range(7,21):
        zone=challenges['zones'][ZONE_INDEX[tier]]
        if tier<=14:
            resource(f'crafting_pattern_{tier:02}',f'Tier {tier} Specialist Pattern Fragment','crafting_pattern',tier,dict(type='crafting_drop',zone_id=zone['zone_id'],rank='elite',chance=0.25),'Two fragments are consumed for each specialist craft')
        else:
            boss=next(b for b in zone['bosses'] if b['monster_id']==zone['first_boss_id'])
            source=dict(type='crafting_drop',monster_id=boss['monster_id'],chance=1.0)
            resource(f'crafting_blueprint_{tier:02}',f'Tier {tier} Masterwork Blueprint','crafting_blueprint',tier,source,'Keep one to unlock all same-tier masterwork recipes; never consumed')
            resource(f'crafting_component_{tier:02}',f'Tier {tier} Masterwork Core','crafting_component',tier,source,'Named-boss component consumed by masterwork crafting')
    for item in equipment:
        if item['source']['type']!='recipe':continue
        tier=item['tier'];recipe=by_recipe[item['source']['recipe_id']]
        item['craft_profile']='field' if tier<=6 else 'specialist' if tier<=14 else 'masterwork'
        if tier<=6:continue
        item['equip_level']=EQUIP[tier]
        recipe['inputs']=[x for x in recipe['inputs'] if not x['item_id'].startswith('crafting_')]
        recipe['inputs'].append(dict(item_id=f'crafting_essence_{tier:02}',quantity=10 if tier<=14 else 20))
        if tier<=14:
            recipe['unlock']={'type':'skill_level'}
            recipe['inputs'].append(dict(item_id=f'crafting_pattern_{tier:02}',quantity=2))
        else:
            recipe['unlock']={'type':'item','item_id':f'crafting_blueprint_{tier:02}'}
            recipe['inputs'].append(dict(item_id=f'crafting_component_{tier:02}',quantity=2))
        zone=challenges['zones'][ZONE_INDEX[tier]]
        zone_name=zone['zone_id'].replace('_',' ').title()
        boss_name=zone['first_boss_id'].split('_boss_')[1].split('_',1)[1].replace('_',' ').title()
        recipe['acquisition_hint']=(f'Pattern fragments: elites in {zone_name} (25% per win). ' if tier<=14 else f'Blueprint and cores: {boss_name} in {zone_name} (one each per win). ')+f'Essence: salvage tier {tier} equipment.'
        recipe['status']='implemented_initial_tuning'

def write_tables(resources,equipment,recipes):
    names={r['id']:r['name'] for r in resources+equipment}
    p=ROOT/'docs/catalogue/tables/recipes.md'
    lines=p.read_text().splitlines(); by_id={r['id']:r for r in recipes}
    for i,line in enumerate(lines):
        c=line.split('|')
        if len(c)>7 and c[1].strip() in by_id:
            r=by_id[c[1].strip()]
            c[4]=' '+', '.join(f"{x['quantity']} × {names[x['item_id']]}" for x in r['inputs'])+' '
            c[6]=' '+(names[r['unlock']['item_id']]+' (kept)' if r['unlock']['type']=='item' else r['unlock'].get('boss_id','automatic at skill level'))+' '
            lines[i]='|'.join(c)
    p.write_text('\n'.join(lines)+'\n')
    p=ROOT/'docs/catalogue/tables/equipment.md';lines=p.read_text().splitlines();by_id={e['id']:e for e in equipment}
    for i,line in enumerate(lines):
        c=line.split('|')
        if len(c)>4 and c[2].strip() in by_id:c[4]=' '+str(by_id[c[2].strip()]['equip_level'])+' ';lines[i]='|'.join(c)
    p.write_text('\n'.join(lines)+'\n')
    rows=['# Advanced crafting materials','','Implemented initial tuning; gear identities and artwork are reused. No new regions are activated.','','| Material | Tier | Source | Use |','|---|---:|---|---|']
    for r in resources:
        if r['family'].startswith('crafting_'):
            s=r['source'];source=s.get('monster_id',s.get('zone_id','Same-tier equipment salvage'))
            rows.append(f"| {r['name']} | {r['tier']} | {source} | {r['use']} |")
    (ROOT/'docs/catalogue/tables/crafting_materials.md').write_text('\n'.join(rows)+'\n')

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
    if not args.apply:parser.error('use --apply for targeted reconciliation')
    read=lambda name:json.loads((DATA/f'{name}.json').read_text())
    resources,equipment,recipes=read('resources'),read('equipment'),read('recipes')
    apply(resources,equipment,recipes,read('boss_challenges'))
    for name,values in [('resources',resources),('equipment',equipment),('recipes',recipes)]:
        (DATA/f'{name}.json').write_text(json.dumps(values,indent=2,ensure_ascii=False)+'\n')
    write_tables(resources,equipment,recipes)
