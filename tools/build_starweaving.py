"""Build the cumulative star catalogue and backend embedded copy (independent of legacy constellations)."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
stars=[]
ids=['fishing','mining','woodcutting','herbalism','cooking','alchemy','crafting','enhancing','combat']
names=['The Heron','The Lantern-Bearer','The Willow Crown','The Bloom','The Hearth','The Chalice','The Anvil','The Prism','The Shield-Maiden']
for id,name in zip(ids,names):
    nodes=[]
    def add(key,name,branch,effect,amount,requires=None):
        node=dict(id=f'{id}.{key}',name=name,branch=branch,effect=effect,perRank=amount)
        if requires: node['requires']=f'{id}.{requires}'
        nodes.append(node)
    if id=='combat':
        add('weapon','Battle Study','Weapon XP','weaponXP',2)
        add('weapon_proc','Battle Insight','Weapon XP','weaponProc',1,'weapon')
        add('relic','Ancient Lessons','Relic XP','relicXP',2)
        add('relic_proc','Relic Insight','Relic XP','relicProc',1,'relic')
        add('might','Celestial Force','Might','damage',.5)
        add('might2','Astral Power','Might','damage',.5,'might')
    else:
        add('speed','Steady Hands','Swiftness','speed',1)
        add('speed2','Practised Rhythm','Swiftness','speed',1,'speed')
        prod=id in ['cooking','alchemy','crafting','enhancing']
        if prod: add('preserve','Careful Practice','Thrift','preserve',1)
        else: add('output','Abundance','Bounty','output',1)
        if id not in ['crafting','enhancing']:
            add('signature','Motherlode' if id=='mining' else 'Double Harvest','Thrift' if prod else 'Bounty','tripleProc' if id=='mining' else 'outputProc',.5 if id=='mining' else 1,'preserve' if prod else 'output')
        add('xp','Clear Understanding','Insight','xp',2)
        add('xp_proc','Brilliant Discovery','Insight','xpProc',1,'xp')
    stars.append(dict(id=id,name=name,nodes=nodes))
raw=json.dumps(dict(stars=stars,rankLevels=[1,15,35,60,85],rankCosts=[2000,6000,20000,60000,150000]),indent=2)+'\n'
for path in [ROOT/'data/content/starweaving_trees.json',ROOT.parent/'ad-backend/internal/domain/starweaving_catalog.json']:
    path.write_text(raw)
