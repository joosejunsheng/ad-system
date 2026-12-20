"""Verify generated transparency, coverage and protected originals."""
from pathlib import Path
import json,struct,zlib,hashlib
HERE=Path(__file__).resolve().parent
SYSTEM=HERE.parents[2]
ROOT=SYSTEM.parent
FRONT=ROOT/'ad-frontend'
def alpha_bounds(data):
    """Decode only RGBA8 alpha samples; PNG filters operate per byte channel."""
    width,height=struct.unpack('>II',data[16:24])
    assert data[24:29]==bytes([8,6,0,0,0]),'expected non-interlaced RGBA8'
    offset=8;compressed=[]
    while offset<len(data):
        length=struct.unpack('>I',data[offset:offset+4])[0]
        if data[offset+4:offset+8]==b'IDAT':compressed.append(data[offset+8:offset+8+length])
        offset+=length+12
    raw=zlib.decompress(b''.join(compressed));stride=width*4+1
    assert len(raw)==height*stride
    previous=[0]*width;minimum=255;maximum=0
    bounds=[width,height,0,0]
    for y in range(height):
        start=y*stride;kind=raw[start];row=list(raw[start+4:start+stride:4]);left=0;upper_left=0
        for x,value in enumerate(row):
            up=previous[x]
            if kind==1:value=(value+left)&255
            elif kind==2:value=(value+up)&255
            elif kind==3:value=(value+(left+up)//2)&255
            elif kind==4:
                pred=left+up-upper_left;a=abs(pred-left);b=abs(pred-up);c=abs(pred-upper_left)
                value=(value+(left if a<=b and a<=c else up if b<=c else upper_left))&255
            else:assert kind==0
            row[x]=value;left=value;upper_left=up
            minimum=min(minimum,value);maximum=max(maximum,value)
            if value>=16:
                bounds[0]=min(bounds[0],x);bounds[1]=min(bounds[1],y);bounds[2]=max(bounds[2],x+1);bounds[3]=max(bounds[3],y+1)
        previous=row
    # A generated painted surface may peak at 254/255 opacity; the background must still be fully transparent.
    assert minimum==0 and maximum>=250,f'alpha range {minimum}..{maximum}'
    return {'bounds':bounds,'min':minimum,'max':maximum}


def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
jobs=json.loads((HERE/'jobs.json').read_text())
installed=json.loads((HERE/'installed.json').read_text())
assert len(installed)==len(jobs)==68,(len(installed),len(jobs))
assert {r['id'] for r in installed}=={r['id'] for r in jobs}
for name,expected in json.loads((HERE/'protected.json').read_text()).items(): assert digest(ROOT/name)==expected,name
catalogue={r['id']:r for r in json.loads((SYSTEM/'data/content/equipment.json').read_text())}
manifest={r['id']:r for r in json.loads((SYSTEM/'docs/art/equipment/manifest.json').read_text())['items']}
cached={r['id']:r for r in json.loads((HERE/'verification.json').read_text()).get('assets',[])}
report=[]
for row in installed:
    id=row['id'];master=SYSTEM/row['master'];runtime=FRONT/row['runtime']
    record=json.loads((HERE/'records'/f'{id}.json').read_text())
    assert record['status']=='generated' and digest(master)==row['sha256']==digest(Path(record['path'])),id
    data=master.read_bytes()
    try:
        old=cached.get(id,{})
        bounds=old['alpha_bounds'] if old.get('sha256')==digest(master) else alpha_bounds(data)
    except AssertionError as e: raise AssertionError(f'{id}: {e}') from e

    if id.startswith('gear_'):
        assert manifest[id]['tier']==catalogue[id]['tier']==record['tier'],id
        assert manifest[id]['name']==catalogue[id]['name']==record['name'],id
        thumb=runtime.read_bytes()
        assert thumb[:4]==b'RIFF' and thumb[8:12]==b'WEBP',id
        assert not runtime.with_suffix('.png').exists(),id
        assert not master.with_suffix('.svg').exists() and not runtime.with_suffix('.svg').exists(),id
    else:
        alpha_bounds(runtime.read_bytes())
    report.append(dict(id=id,sha256=digest(master),alpha_bounds=bounds))
assert len({r['sha256'] for r in report})==68,'duplicate images'
for name in ['woodcutting-actor.svg','mining-actor.svg']:
    assert not (FRONT/'public/ui/skills'/name).exists()

(HERE/'verification.json').write_text(json.dumps({'result':'passed','generated':68,'preserved':4,'assets':report},indent=2)+'\n')
print('PASS: 68 unique transparent paintings, runtime images, provenance; Willow/Birch unchanged')
