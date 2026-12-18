#!/usr/bin/env python3
"""Read-only packaged item-art integrity verification; stdlib only."""
import hashlib
import json
import struct
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest.json').read_text())
report = json.loads((root / 'verification.json').read_text())
rows = manifest['items']
assert len(rows) == len({r['id'] for r in rows}) == 208
assert {p.stem for p in (root / 'svg').glob('*.svg')} == {r['id'] for r in rows}
checks = {}
for path in sorted(root.glob('render-checks-*.json')):
    for record in json.loads(path.read_text()):
        checks[record['id'], record['size']] = record
for relative, expected in report['sha256'].items():
    path = (root / relative).resolve()
    assert path.is_relative_to(root)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, relative
assert len(report['sha256']) == 1040
for row in rows:
    svg = root / row['svg']
    tree = ET.fromstring(svg.read_bytes())
    assert tree.attrib['viewBox'] == '0 0 256 256'
    if 'preserved_legacy_asset' not in row:
        title = tree.find('{http://www.w3.org/2000/svg}title')
        assert title is not None and title.text == row['name']
    assert row['art_status'] == 'render_verified'
    assert row['png_sizes'] == [40, 64, 128, 256]
    for size in row['png_sizes']:
        relative = f"png/{size}/{row['id']}.png"
        data = (root / relative).read_bytes()
        assert data[:8] == b'\x89PNG\r\n\x1a\n'
        assert struct.unpack('>II', data[16:24]) == (size, size)
        assert data[25] == 6
        check = checks[row['id'], size]
        assert check['edge'] == 0 and check['opaque'] > 0
        assert check['svg_sha256'] == report['sha256'][row['svg']]
        assert check['png_sha256'] == report['sha256'][relative]
print(json.dumps({'templates': len(rows), 'png_exports': sum(len(r['png_sizes']) for r in rows), 'asset_hashes': len(report['sha256']), 'result': 'passed'}))
