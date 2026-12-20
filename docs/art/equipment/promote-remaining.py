import json,pathlib,shutil,struct
root=pathlib.Path(__file__).resolve().parent
runtime=root.parents[3]/'ad-frontend/public/items/equipment'
rows=json.loads((root/'remaining-png-roster.json').read_text())
for row in rows:
 id=row['id'];record=root/'remaining-generation'/f'{id}.json'
 if not record.exists():continue
 src=pathlib.Path(json.loads(record.read_text())['path']);data=src.read_bytes()
 assert data[:8]==b'\x89PNG\r\n\x1a\n' and data[25]==6,id
 assert min(struct.unpack('>II',data[16:24]))>=256,id
 for label,folder in [('source',root/'svg'),('frontend',runtime)]:
  png=folder/f'{id}.png';svg=folder/f'{id}.svg';backup=root/'archive/remaining-svg-2026-12-20'/label/svg.name
  assert not png.exists() or png.read_bytes()==data,id
  assert not (svg.exists() and backup.exists()),id
  shutil.copyfile(src,png)
  if svg.exists():
   backup.parent.mkdir(parents=True,exist_ok=True);svg.rename(backup)
 print(id)
