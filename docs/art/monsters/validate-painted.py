"""Read-only checks for all current painted monster assets and final-batch provenance."""
from pathlib import Path
import hashlib,json,struct,zlib
ROOT=Path(__file__).resolve().parent
FRONT=ROOT.parents[3]/'ad-frontend'
rows=json.loads((ROOT/'manifest.json').read_text())['items']
jobs=json.loads((ROOT/'remaining-painted-prompts.json').read_text())
ids={r['id'] for r in rows};new={r['monster_id'] for r in jobs}
assert len(ids)==220 and len(new)==112
assert not list((ROOT/'svg').glob('*.svg'))
assert {p.stem for p in (ROOT/'svg').glob('*.png')}==ids
assert not list((FRONT/'public/items/monsters').glob('*.png'))
assert {p.stem for p in (FRONT/'public/items/monsters').glob('*.webp')}==ids
assert not list((FRONT/'public/items/monsters').glob('*.svg'))
records=json.loads((ROOT/'remaining-painted-generated.json').read_text())
assert set(records)==new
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
    assert minimum==0 and maximum==255,'missing transparent or opaque pixels'
    return bounds

cached={r['id']:r for r in json.loads((ROOT/'painted-verification.json').read_text()).get('assets',[])}
report=[]
for row in rows:
    item_id=row['id'];source=ROOT/'svg'/f'{item_id}.png';runtime=FRONT/'public/items/monsters'/source.name
    data=source.read_bytes()
    assert data[:8] == b'\x89PNG\r\n\x1a\n' and data[25] == 6,item_id
    size=struct.unpack('>II',data[16:24])
    assert min(size)>=256 and max(size)/min(size)<=1.25,(item_id,size)
    offset=8
    while offset<len(data):
        length=struct.unpack('>I',data[offset:offset+4])[0]
        chunk=data[offset+4:offset+8+length]
        assert zlib.crc32(chunk)==struct.unpack('>I',data[offset+8+length:offset+12+length])[0],item_id
        offset+=length+12
    assert offset==len(data),item_id
    webp=FRONT/'public/items/monsters'/f'{item_id}.webp'
    thumbnail=webp.read_bytes()
    assert thumbnail[:4]==b'RIFF' and thumbnail[8:12]==b'WEBP',item_id
    if item_id in new:
        assert Path(records[item_id]).read_bytes()==data,item_id

    previous=cached.get(item_id,{})
    bounds=previous['alpha_bounds'] if previous.get('sha256')==hashlib.sha256(data).hexdigest() else alpha_bounds(data)
    report.append(dict(id=item_id,width=size[0],height=size[1],alpha_bounds=bounds,sha256=hashlib.sha256(data).hexdigest(),webp_sha256=hashlib.sha256(webp.read_bytes()).hexdigest()))
assert len({r['sha256'] for r in report})==220,'duplicate paintings'
(ROOT/'painted-verification.json').write_text(json.dumps({'checked':220,'new':112,'result':'passed','assets':report},indent=2)+'\n')
print('PASS: 220 distinct RGBA paintings, 220 runtime WebPs, 112 provenance checks (alpha evidence reused only for identical master hashes).')
