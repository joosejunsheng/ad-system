#!/usr/bin/env python3
"""Read-only catalogue/art coverage checks. Run from any directory."""
from pathlib import Path
import argparse
import collections
import hashlib
import json
import struct
import zlib
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument('--expected-complete', type=int)
args = parser.parse_args()
root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest.json').read_text())
catalogue = json.loads((root / manifest['catalogue']).read_text())
rows = manifest['items']
assert len(rows) == len(catalogue)
assert len({r['id'] for r in rows}) == len(rows)
assert [r['id'] for r in rows] == [r['id'] for r in catalogue]
checks = {}
for path in sorted(root.glob('render-checks-*.json')):
    for row in json.loads(path.read_text()):
        checks[(row['id'], row['size'])] = row
complete = []
hashes = {}
# Kept in step with ad-frontend/scripts/svg-validation.mjs, which gates what ships.
allowed = {'svg', 'title', 'desc', 'g', 'path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline',
           'defs', 'linearGradient', 'stop', 'clipPath'}
for index, (row, item) in enumerate(zip(rows, catalogue), 1):
    assert row['index'] == index
    for field in ['id', 'name', 'tier', 'slot']:
        assert row[field] == item[field], (row['id'], field)
    assert row['art_status'] in {'pending', 'drawn_pending_render', 'render_verified'}
    generated_png = root / 'svg' / (row['id'] + '.png')
    if generated_png.exists():
        assert not (root / 'svg' / (row['id'] + '.svg')).exists(), row['id']
        data = generated_png.read_bytes()
        assert data[:8] == b'\x89PNG\r\n\x1a\n' and data[25] == 6, row['id']
        width, height = struct.unpack('>II', data[16:24])
        assert min(width, height) >= 256 and max(width, height) / min(width, height) <= 1.25, row['id']
        offset = 8
        while offset < len(data):
            length = struct.unpack('>I', data[offset:offset+4])[0]
            chunk = data[offset+4:offset+8+length]
            crc = struct.unpack('>I', data[offset+8+length:offset+12+length])[0]
            assert zlib.crc32(chunk) == crc, row['id']
            offset += length + 12
        assert offset == len(data), row['id']
        hashes[str(generated_png.relative_to(root))] = hashlib.sha256(data).hexdigest()
        complete.append(row['id'])
        continue
    if row['art_status'] == 'pending':
        assert row['svg'] is None and row['png_sizes'] == []
        continue
    path = root / row['svg']
    assert path.resolve().is_relative_to(root)
    tree = ET.fromstring(path.read_text())
    assert tree.attrib['viewBox'] == '0 0 256 256'
    title = tree.find('{http://www.w3.org/2000/svg}title')
    assert title is not None and title.text == row['name']
    for element in tree.iter():
        assert element.tag.split('}')[-1] in allowed
        assert not any(k.lower().startswith('on') or k.endswith('href') for k in element.attrib)
    hashes[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    if row['art_status'] != 'render_verified':
        continue
    assert row['png_sizes'] == [40, 64, 128, 256]
    for size in row['png_sizes']:
        png = root / 'png' / str(size) / (row['id'] + '.png')
        data = png.read_bytes()
        assert data[:8] == b'\x89PNG\r\n\x1a\n'
        assert struct.unpack('>II', data[16:24]) == (size, size)
        assert data[25] == 6, 'PNG must have an alpha channel'
        record = checks[(row['id'], size)]
        assert record['opaque'] > 0 and record['edge'] == 0
        hashes[str(png.relative_to(root))] = hashlib.sha256(data).hexdigest()
    complete.append(row['id'])
if args.expected_complete is not None:
    assert len(complete) == args.expected_complete
masters = [p for p in (root / 'svg').iterdir() if p.suffix in {'.svg', '.png'}]
assert len(masters) == len({p.stem for p in masters})
assert {p.stem for p in masters} == {r['id'] for r in rows if r['svg']}
summary = {'catalogue_total': len(rows), 'render_verified': len(complete), 'remaining': len(rows)-len(complete), 'percent': round(100*len(complete)/len(rows), 2), 'png_exports': sum(len(r['png_sizes']) for r in rows), 'review_status': dict(collections.Counter(r['review_status'] for r in rows)), 'integration_status': dict(collections.Counter(r['integration_status'] for r in rows)), 'complete_ids': complete, 'next_pending': next((r['id'] for r in rows if r['art_status'] == 'pending'), None), 'sha256': hashes}
print(json.dumps(summary, indent=2))
