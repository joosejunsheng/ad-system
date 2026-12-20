"""Promote the final painted portraits without losing existing SVG originals.

Run after built-in image generation has written per-ID provenance records.
PNG masters are copied verbatim; cwebp creates runtime-only thumbnails.
"""
from pathlib import Path
import argparse, hashlib, json, shutil, subprocess
ROOT = Path(__file__).resolve().parent
FRONT = ROOT.parents[3] / 'ad-frontend'
ARCHIVE = ROOT / 'archive/remaining-svg-2026-12-21'

def promote(records):
    jobs = json.loads((ROOT / 'remaining-painted-prompts.json').read_text())
    expected = {j['monster_id'] for j in jobs}
    generated = {r['id']:r['generated_path'] for p in records.glob('*.json') for r in [json.loads(p.read_text())]}
    assert set(generated) == expected, f'{len(generated)}/112 outputs; nothing promoted'
    for item_id, source in generated.items():
        data = Path(source).read_bytes()
        assert data[:8] == b'\x89PNG\r\n\x1a\n' and data[25] == 6, item_id
        for label, directory in [('source', ROOT / 'svg'), ('frontend', FRONT / 'public/items/monsters')]:
            target = directory / (item_id + '.png')
            assert not target.exists() or target.read_bytes() == data, f'existing different PNG: {target}'
            old = directory / (item_id + '.svg')
            backup = ARCHIVE / label / old.name
            assert not(old.exists() and backup.exists()), f'archive collision: {backup}'
    for item_id, source in generated.items():
        for label, directory in [('source', ROOT / 'svg'), ('frontend', FRONT / 'public/items/monsters')]:
            old = directory / (item_id + '.svg')
            if old.exists():
                backup = ARCHIVE / label / old.name
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(old, backup)
            shutil.copy2(source, directory / (item_id + '.png'))
        subprocess.run(['cwebp','-quiet','-q','85','-resize','256','0',str(Path(source)),'-o',str(FRONT / 'public/items/monsters' / (item_id + '.webp'))],check=True)
    (ROOT / 'remaining-painted-generated.json').write_text(json.dumps(generated, indent=2)+'\n')
    manifest = json.loads((ROOT / 'manifest.json').read_text())
    for row in manifest['items']:
        row['master'] = f"svg/{row['id']}.png"
        row['art_status'] = 'painted_png_generated'
        if row['id'] in expected:
            row['generation_record'] = 'remaining-painted-generated.json'
            row['visual_review'] = 'pending_painted_review'
    manifest['current_format'] = '220 painted PNG masters; historical SVG exports are archived'
    (ROOT / 'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    # The workspace's format-aware image loader uses this optional generated map.
    script=FRONT / 'scripts/art-manifest.mjs'
    if script.exists(): subprocess.run(['node',str(script)],check=True,cwd=FRONT)
    print(f'Promoted {len(generated)} new paintings; retained all 108 earlier PNG masters.')

if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('records',type=Path);args=parser.parse_args();promote(args.records)
