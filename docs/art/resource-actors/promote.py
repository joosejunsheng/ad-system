"""Install completed, individually generated resource/gear images. Safe to resume."""
from pathlib import Path
import json,shutil,subprocess as sp,hashlib
HERE=Path(__file__).resolve().parent
SYSTEM=HERE.parents[2]
FRONT=SYSTEM.parent/'ad-frontend'
ARCHIVE=HERE/'archive'

def preserve(path):
    if path.exists():
        relative=path.relative_to(SYSTEM.parent)
        backup=ARCHIVE/relative
        backup.parent.mkdir(parents=True,exist_ok=True)
        if not backup.exists(): shutil.copy2(path,backup)

def encode(source,dest,size):
    sp.run(['/opt/homebrew/bin/cwebp','-quiet','-q','90','-resize',str(size),str(size),str(source),'-o',str(dest)],check=True)

previous={r['id']:r for r in json.loads((HERE/'installed.json').read_text())} if (HERE/'installed.json').exists() else {}
installed=[]
for record in sorted((HERE/'records').glob('*.json')):
    row=json.loads(record.read_text())
    if row['status']!='generated': continue
    item=row['id'];source=Path(row['path'])
    if item in previous and previous[item]['sha256']==hashlib.sha256(source.read_bytes()).hexdigest():
        installed.append(previous[item]);continue
    if row['kind']=='gear':
        dest=SYSTEM/'docs/art/equipment/svg'/f'{item}.png'
        runtime=FRONT/'public/items/equipment'/f'{item}.png'
        webp=runtime.with_suffix('.webp')
        for p in [dest,runtime,webp]: preserve(p)
        shutil.copy2(source,dest);shutil.copy2(source,runtime)
        encode(source,webp,256)
        for size in [40,64,128,256]:
            thumb=SYSTEM/f'docs/art/equipment/png/{size}/{item}.png'
            preserve(thumb)
            thumb.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source,thumb)
            sp.run(['sips','-Z',str(size),str(thumb)],stdout=sp.DEVNULL,check=True)
        for p in [dest.with_suffix('.svg'),runtime.with_suffix('.svg')]:
            if p.exists(): preserve(p);p.unlink()
    else:
        dest=HERE/'png'/f'{item}.png';dest.parent.mkdir(exist_ok=True)
        runtime=FRONT/'public/ui/skills/resources'/dest.name;runtime.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(source,dest);shutil.copy2(source,runtime)
        sp.run(['sips','-Z','512',str(runtime)],stdout=sp.DEVNULL,check=True)
    installed.append({'id':item,'master':str(dest.relative_to(SYSTEM)),'runtime':str(runtime.relative_to(FRONT)),'sha256':hashlib.sha256(source.read_bytes()).hexdigest()})
if len([x for x in installed if x['id'].startswith(('wood_','ore_'))])==38:
    for name in ['woodcutting-actor.svg','mining-actor.svg']:
        for p in [FRONT/'public/ui/skills'/name,SYSTEM/'docs/art/skills'/name]:
            if p.exists(): preserve(p);p.unlink()
(HERE/'installed.json').write_text(json.dumps(installed,indent=2)+'\n')
print(f'Installed {len(installed)} of 68 images')
