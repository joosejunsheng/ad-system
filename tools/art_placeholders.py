#!/usr/bin/env python3
"""Placeholder icons for boss Sigils and trophies without final art (decision 120).

Writes one restricted 256x256 SVG per missing Sigil or trophy into
docs/art/items/svg and registers it in docs/art/items/manifest.json with
art_status "placeholder", so the frontend's art sync can map it. Final art
replaces the SVG and flips the status; this script never overwrites an item
whose art_status is not "placeholder".

Shapes only (the art validator allows no text):
- Sigil: Hearthmeadow's token outline in the zone's metal, with one stud per
  zone number around the rim (Ironroot = 2 ... Astral Wastes = 12).
- Trophy: a mounted plaque in the zone's colour with a centre gem; one bar
  under the gem for the first boss, two for the final boss.
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / 'docs' / 'art' / 'items'
CHALLENGES = ROOT / 'data' / 'content' / 'boss_challenges.json'

# (metal, light, dark) per zone; Hearthmeadow keeps its illustrated art.
ZONE_COLOURS = {
    'ironroot_quarry': ('#8a7f73', '#b3a898', '#4e463f'),
    'tideglass_coast': ('#6fa3a8', '#a6d0d2', '#35585c'),
    'thornwatch_marsh': ('#6d7a4a', '#a0ad73', '#3a4226'),
    'sunken_archive': ('#4f6b8a', '#8aa5c2', '#283a4e'),
    'stormpeak_range': ('#8fa3b8', '#c8d6e3', '#4a5868'),
    'obsidian_foundry': ('#6a5050', '#a07a6a', '#2e2222'),
    'moonveil_necropolis': ('#9a93bd', '#cbc6e2', '#504a6e'),
    'verdant_expanse': ('#5e8f4e', '#97c086', '#2f4a27'),
    'crystal_rift': ('#7fb4cf', '#c0e1ef', '#3d6478'),
    'voidborne_citadel': ('#5b4a7a', '#8f7db0', '#2c2340'),
    'astral_wastes': ('#c2a85e', '#e6d59a', '#6b5a2c'),
}
OUTLINE = '#603d3c'


def sigil_svg(name, zone_number, colours):
    metal, light, dark = colours
    studs = []
    for i in range(zone_number):
        angle = -math.pi / 2 + 2 * math.pi * i / zone_number
        studs.append(f'<circle cx="{128 + 58 * math.cos(angle):.1f}" cy="{128 + 58 * math.sin(angle):.1f}" r="6" fill="{light}" stroke-width="2.5"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">
<title>{name}</title>
<desc>PLACEHOLDER pending final art: zone-tinted boss token with {zone_number} rim studs for zone {zone_number}.</desc>
<g stroke="{OUTLINE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="128,31 186,54 218,110 204,174 157,218 93,216 45,173 36,110 68,57" fill="{metal}"/><polygon points="128,42 181,64 205,111 193,168 152,205 98,205 57,166 48,112 77,67" fill="{light}" stroke-width="0"/><circle cx="128" cy="128" r="70" fill="{metal}" stroke-width="3"/><circle cx="128" cy="128" r="34" fill="{dark}" stroke-width="3"/><path d="M128 104 L146 128 L128 152 L110 128 Z" fill="{light}" stroke-width="3"/>{''.join(studs)}</g>
</svg>
'''


def trophy_svg(name, final, colours):
    metal, light, dark = colours
    bars = ['<rect x="100" y="178" width="56" height="9" rx="3" fill="{0}" stroke-width="2.5"/>'.format(light)]
    if final:
        bars.append('<rect x="100" y="194" width="56" height="9" rx="3" fill="{0}" stroke-width="2.5"/>'.format(light))
    role = 'final boss (two bars)' if final else 'first boss (one bar)'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">
<title>{name}</title>
<desc>PLACEHOLDER pending final art: zone-tinted mounted plaque with a centre gem; {role}.</desc>
<g stroke="{OUTLINE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><path d="M64 40 H192 V150 Q192 206 128 226 Q64 206 64 150 Z" fill="{dark}"/><path d="M78 54 H178 V148 Q178 194 128 210 Q78 194 78 148 Z" fill="{metal}" stroke-width="3"/><circle cx="128" cy="116" r="38" fill="{light}" stroke-width="3"/><path d="M128 88 L150 116 L128 144 L106 116 Z" fill="{dark}" stroke-width="3"/>{''.join(bars)}<circle cx="64" cy="40" r="7" fill="{light}" stroke-width="2.5"/><circle cx="192" cy="40" r="7" fill="{light}" stroke-width="2.5"/></g>
</svg>
'''


def main():
    manifest_path = ART / 'manifest.json'
    manifest = json.loads(manifest_path.read_text())
    items = {row['id']: row for row in manifest['items']}
    zones = json.loads(CHALLENGES.read_text())['zones']
    order = [zone['zone_id'] for zone in zones]
    added = 0
    for zone in zones:
        colours = ZONE_COLOURS.get(zone['zone_id'])
        if colours is None:
            continue
        number = order.index(zone['zone_id']) + 1
        wanted = [(zone['sigil_item_id'], zone['sigil_name'], 'sigil', sigil_svg(zone['sigil_name'], number, colours))]
        for boss in zone['bosses']:
            final = boss['monster_id'] == zone['final_boss_id']
            wanted.append((boss['trophy_item_id'], boss['trophy_name'], 'trophy', trophy_svg(boss['trophy_name'], final, colours)))
        for item_id, name, family, svg in wanted:
            row = items.get(item_id)
            if row is not None and row.get('art_status') != 'placeholder':
                continue  # final art exists: never overwrite it
            (ART / 'svg' / f'{item_id}.svg').write_text(svg)
            if row is None:
                row = {'index': len(manifest['items']) + 1, 'id': item_id}
                manifest['items'].append(row)
                items[item_id] = row
                added += 1
            row.update({'name': name, 'family': family, 'tier': None, 'zone_id': zone['zone_id'],
                        'source': 'data/content/boss_challenges.json', 'art_status': 'placeholder',
                        'svg': f'svg/{item_id}.svg', 'png_sizes': [],
                        'integration_status': 'frontend_mapped_placeholder',
                        'review_status': 'needs_final_art'})
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    placeholders = sum(1 for row in manifest['items'] if row.get('art_status') == 'placeholder')
    print(f'{added} placeholder items added; {placeholders} placeholders; {len(manifest["items"])} items in manifest')


if __name__ == '__main__':
    main()
