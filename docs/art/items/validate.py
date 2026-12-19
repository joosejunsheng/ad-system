"""Read-only checks for canonical item SVG or transparent PNG masters.

Checks every manifest row has exactly one SVG with the canonical title, a 256x256 viewBox, only the
safe elements the frontend validator allows (gradients and clip paths included), no event handlers,
styles or external references, and gradient/clip references that point inside the same file.
"""
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET
import struct
import zlib

root = Path(__file__).resolve().parent
rows = json.loads((root / 'manifest.json').read_text())['items']
assert len(rows) == len({r['id'] for r in rows}) == 241
assets = [p for p in (root / 'svg').iterdir() if p.suffix in {'.svg', '.png'}]
assert len(assets) == len(rows)
assert {p.stem for p in assets} == {r['id'] for r in rows}
ns = '{http://www.w3.org/2000/svg}'
allowed = {'svg', 'title', 'desc', 'defs', 'g', 'path', 'ellipse', 'circle', 'polygon', 'polyline', 'rect', 'line',
           'linearGradient', 'stop', 'clipPath'}
for row in rows:
    png = root / 'svg' / f"{row['id']}.png"
    if png.exists():
        data = png.read_bytes()
        assert data[:8] == b'\x89PNG\r\n\x1a\n', row['id']
        width, height = struct.unpack('>II', data[16:24])
        assert min(width, height) >= 256 and max(width, height) / min(width, height) <= 1.25 and data[25] == 6, row['id']
        offset = 8
        while offset < len(data):
            length = struct.unpack('>I', data[offset:offset+4])[0]
            chunk = data[offset+4:offset+8+length]
            crc = struct.unpack('>I', data[offset+8+length:offset+12+length])[0]
            assert zlib.crc32(chunk) == crc, row['id']
            offset += length + 12
        assert offset == len(data), row['id']
        continue
    raw = (root / 'svg' / f"{row['id']}.svg").read_bytes()
    assert b'<!DOCTYPE' not in raw and b'<!ENTITY' not in raw, row['id']
    tree = ET.fromstring(raw)
    title = tree.find(ns + 'title')
    assert title is not None and title.text == row['name'], row['id']
    assert tree.attrib['viewBox'] == '0 0 256 256' and tree.attrib['width'] == tree.attrib['height'] == '256', row['id']
    ids = {n.attrib['id'] for n in tree.iter() if 'id' in n.attrib}
    for node in tree.iter():
        assert node.tag.startswith(ns) and node.tag[len(ns):] in allowed, (row['id'], node.tag)
        for key, value in node.attrib.items():
            assert not key.lower().startswith('on') and key not in {'href', 'style'} and not key.startswith('{'), (row['id'], key)
            for ref in re.findall(r'url\(([^)]*)\)', value):
                assert ref.startswith('#') and ref[1:] in ids, (row['id'], ref)
print(json.dumps({'checked': len(rows), 'result': 'passed'}))
