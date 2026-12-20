import pathlib,json,struct,zlib,hashlib
art=pathlib.Path(__file__).resolve().parent.parent
runtime=art.parents[2]/'ad-frontend/public/items'
for kind,folder in [('items','materials'),('equipment','equipment')]:
 root=art/kind;rows=json.loads((root/'remaining-png-roster.json').read_text());hashes=set()
 for r in rows:
  id=r['id'];data=(root/'svg'/f'{id}.png').read_bytes();assert data==(runtime/folder/f'{id}.png').read_bytes(),id
  assert data[:8]==b'\x89PNG\r\n\x1a\n' and data[25]==6,id
  o=8
  while o<len(data):
   n=struct.unpack('>I',data[o:o+4])[0];body=data[o+4:o+8+n];assert zlib.crc32(body)==struct.unpack('>I',data[o+8+n:o+12+n])[0],id;o+=12+n
  assert o==len(data),id
  for label,d in [('source',root/'svg'),('frontend',runtime/folder)]:
   assert not (d/f'{id}.svg').exists(),id
   assert (root/'archive/remaining-svg-2026-12-20'/label/f'{id}.svg').exists(),id
  hashes.add(hashlib.sha256(data).hexdigest())
 assert len(hashes)==len(rows),kind
 print(kind,len(rows),'unique valid PNGs, identical runtime copies, archived SVGs')
