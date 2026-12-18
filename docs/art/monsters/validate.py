"""Read-only checks for completed creature artwork and its raster evidence."""
from pathlib import Path
import hashlib
import json
import struct
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest.json').read_text())
rows = manifest['items']
assert len(rows) == len({r['id'] for r in rows}) == 220
finished = [r for r in rows if r['art_status'] == 'render_verified']
assert len(finished) == 220
report = json.loads((root / 'verification.json').read_text())
assert len(report['sha256']) == 1100
for relative, expected in report['sha256'].items():
    path = (root / relative).resolve()
    assert path.is_relative_to(root.resolve())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, relative
baseline = json.loads((root / 'remaining-selection.json').read_text())['prior_sha256']
assert all(hashlib.sha256((root / p).read_bytes()).hexdigest() == h for p, h in baseline.items())
checks = {(r['id'], r['size']): r for p in sorted(root.glob('render-checks-*.json')) for r in json.loads(p.read_text())}
assert len(checks) == len(finished) * 4
assert {p.stem for p in (root / 'svg').glob('*.svg')} == {r['id'] for r in finished}
ns = '{http://www.w3.org/2000/svg}'
allowed = {'svg', 'title', 'desc', 'g', 'path', 'ellipse', 'circle', 'polygon', 'polyline', 'rect', 'line'}
for row in finished:
    raw = (root / row['svg']).read_bytes()
    assert b'<!DOCTYPE' not in raw and b'<!ENTITY' not in raw
    tree = ET.fromstring(raw)
    title = tree.find(ns + 'title')
    assert title is not None and title.text == row['name']
    assert tree.attrib['viewBox'] == '0 0 256 256'
    for node in tree.iter():
        assert node.tag.startswith(ns) and node.tag[len(ns):] in allowed
        for key, value in node.attrib.items():
            assert not key.lower().startswith('on')
            assert key not in {'href', 'style'} and not key.startswith('{')
            assert 'url(' not in value.lower()
    assert row['png_sizes'] == [40, 64, 128, 256]
    for size in row['png_sizes']:
        data = (root / f"png/{size}/{row['id']}.png").read_bytes()
        assert data[:8] == b'\x89PNG\r\n\x1a\n'
        assert struct.unpack('>II', data[16:24]) == (size, size)
        assert data[25] == 6
        check = checks[row['id'], size]
        assert check['opaque'] > 0 and check['edge'] == 0
        assert hashlib.sha256(raw).hexdigest() == check['svg_sha256']
        assert hashlib.sha256(data).hexdigest() == check['png_sha256']
print(json.dumps({'completed': len(finished), 'remaining': len(rows)-len(finished), 'pngs': len(checks), 'result': 'passed'}))
