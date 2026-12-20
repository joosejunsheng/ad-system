"""Placeholder art for the running-skill scenes (decision 155).

Writes, for each timed skill, `<skill>-scene.svg` (a wide backdrop) and
`<skill>-actor.svg` (the figure at work in the middle) into the given
folder, normally ad-frontend/public/ui/skills. They are deliberately simple:
a generated `<skill>-scene.webp` or `<skill>-actor.webp` dropped beside them
replaces each one with no code change. See docs/art/skills/prompts.json.

    python3 skill_placeholders.py ../ad-frontend/public/ui/skills
"""
import os
import sys

W, H = 1600, 534
INK = '#2a1c22'

SCENES = {
    'fishing': dict(sky=('#20324a', '#3d6f86'), far='#28485a', near='#1b3340', ground='#35553f', water='#2f6a80', glow='#9fd8e8'),
    'mining': dict(sky=('#1f1a22', '#3b2f33'), far='#3a3036', near='#2b2328', ground='#4a3a30', water=None, glow='#e8b874'),
    'woodcutting': dict(sky=('#1d2a24', '#3e5a3c'), far='#26402e', near='#1b2e21', ground='#3d5230', water=None, glow='#b8e090'),
    'cooking': dict(sky=('#2a1a16', '#4a2a1e'), far='#3a2620', near='#2a1b16', ground='#4a3226', water=None, glow='#ffb070'),
    'crafting': dict(sky=('#221616', '#47241a'), far='#38211c', near='#291815', ground='#3e2b24', water=None, glow='#ff8a50'),
    'alchemy': dict(sky=('#1c1628', '#3a2a4e'), far='#2e2340', near='#211a2e', ground='#3a2e40', water=None, glow='#c49af8'),
    'starweaving': dict(sky=('#0b0a1c', '#28224a'), far='#1c1a34', near='#14122a', ground='#2a2440', water=None, glow='#aabeff'),
}


def scene(skill, c):
    parts = [f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["sky"][0]}"/><stop offset="1" stop-color="{c["sky"][1]}"/></linearGradient>'
             f'<radialGradient id="g" cx=".5" cy=".75" r=".5"><stop offset="0" stop-color="{c["glow"]}" stop-opacity=".35"/><stop offset="1" stop-color="{c["glow"]}" stop-opacity="0"/></radialGradient></defs>',
             f'<rect width="{W}" height="{H}" fill="url(#s)"/>',
             f'<path d="M0 300 Q200 220 420 280 T860 250 T1300 270 T1600 240 V{H} H0Z" fill="{c["far"]}"/>']
    if skill == 'fishing':
        parts += [f'<path d="M0 360 H{W} V{H} H0Z" fill="{c["water"]}"/>',
                  *[f'<path d="M{x} {y} q30 -8 60 0" stroke="{c["glow"]}" stroke-opacity=".35" stroke-width="3" fill="none"/>' for x, y in [(200, 400), (520, 430), (900, 390), (1220, 450), (1400, 410), (700, 480)]],
                  f'<path d="M0 470 Q300 430 560 470 L560 {H} H0Z M1100 480 Q1350 430 1600 470 V{H} H1100Z" fill="{c["ground"]}"/>',
                  f'<path d="M1180 480 l10 -60 M1210 480 l-4 -70 M1240 480 l12 -50" stroke="{c["near"]}" stroke-width="6" stroke-linecap="round"/>']
    elif skill == 'mining':
        parts += [f'<path d="M0 200 L180 120 L320 210 L520 90 L700 230 L0 260Z M1000 230 L1180 80 L1380 200 L1600 110 V280 L1000 280Z" fill="{c["near"]}"/>',
                  f'<path d="M640 470 L640 300 Q800 210 960 300 L960 470Z" fill="#120d10" stroke="{INK}" stroke-width="6"/>',
                  f'<path d="M620 300 Q800 190 980 300" stroke="#6a5038" stroke-width="22" fill="none"/>',
                  f'<path d="M0 450 H{W} V{H} H0Z" fill="{c["ground"]}"/>',
                  *[f'<path d="M{x} 470 l40 -36 l44 22 l20 30z" fill="#5d4a3e" stroke="{INK}" stroke-width="3"/>' for x in (180, 330, 1150, 1330)]]
    elif skill == 'woodcutting':
        trees = ''.join(f'<path d="M{x} 460 V{380 - h} M{x - 60} {390 - h} L{x} {250 - h} L{x + 60} {390 - h}Z" fill="{c["near"]}" stroke="{c["near"]}" stroke-width="14"/>' for x, h in [(120, 20), (300, 60), (1260, 40), (1460, 10), (1080, 70)])
        parts += [trees, f'<path d="M0 450 H{W} V{H} H0Z" fill="{c["ground"]}"/>',
                  f'<ellipse cx="560" cy="470" rx="70" ry="22" fill="#6b4e32" stroke="{INK}" stroke-width="4"/><ellipse cx="560" cy="466" rx="52" ry="14" fill="#a07a4c"/>']
    elif skill == 'cooking':
        parts += [f'<path d="M0 0 H{W} V200 Q800 140 0 200Z" fill="{c["near"]}" opacity=".6"/>',
                  f'<path d="M0 440 H{W} V{H} H0Z" fill="{c["ground"]}"/>',
                  f'<path d="M1180 440 V300 H1460 V440Z" fill="#3a2a24" stroke="{INK}" stroke-width="6"/><path d="M1230 440 V360 Q1320 300 1410 360 V440Z" fill="#170d0c"/>',
                  f'<path d="M1270 440 q50 -90 100 0Z" fill="{c["glow"]}" opacity=".7"/>',
                  f'<path d="M140 300 H420 M180 300 V240 M380 300 V240" stroke="#5a4232" stroke-width="10"/>']
    elif skill == 'alchemy':
        parts += [f'<path d="M0 440 H{W} V{H} H0Z" fill="{c["ground"]}"/>',
                  f'<path d="M140 440 V250 H460 V440 M140 320 H460" fill="none" stroke="#4a3a50" stroke-width="10"/>',
                  *[f'<path d="M{x} 316 v-30 h16 v30 q14 4 14 -4" fill="{col}" stroke="{INK}" stroke-width="3"/>' for x, col in [(180, '#7ad0a0'), (250, '#e07a8a'), (330, '#8ab0f0'), (400, '#e0c070')]],
                  f'<path d="M1180 440 q120 -40 240 0" fill="#2a2030"/><ellipse cx="1300" cy="400" rx="110" ry="34" fill="#2c2433" stroke="{INK}" stroke-width="6"/><ellipse cx="1300" cy="394" rx="86" ry="20" fill="{c["glow"]}" opacity=".7"/>',
                  f'<path d="M1270 370 q10 -50 -6 -90 M1320 370 q14 -60 0 -110" stroke="{c["glow"]}" stroke-opacity=".5" stroke-width="7" fill="none"/>']
    elif skill == 'starweaving':
        stars = [(180, 80), (260, 140), (340, 70), (420, 150), (1180, 90), (1260, 60), (1330, 130), (1420, 80), (760, 50), (840, 110)]
        parts += [*[f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" fill-opacity=".85"/>' for x, y in stars],
                  f'<path d="M180 80 L260 140 L340 70 L420 150 M1180 90 L1260 60 L1330 130 L1420 80 M760 50 L840 110" stroke="{c["glow"]}" stroke-opacity=".5" stroke-width="2" fill="none"/>',
                  f'<path d="M0 450 Q400 380 800 420 T1600 430 V{H} H0Z" fill="{c["ground"]}"/>',
                  f'<path d="M1240 430 l-20 -90 h40z" fill="#3a3256" stroke="{INK}" stroke-width="4"/><circle cx="1240" cy="330" r="26" fill="none" stroke="#8a80b0" stroke-width="5"/>']
    else:  # crafting
        parts += [f'<path d="M0 440 H{W} V{H} H0Z" fill="{c["ground"]}"/>',
                  f'<path d="M1200 440 V250 H1480 V440Z" fill="#3a2622" stroke="{INK}" stroke-width="6"/><path d="M1260 440 V330 H1420 V440Z" fill="{c["glow"]}" opacity=".55"/>',
                  f'<path d="M180 330 H420 L400 360 H300 V430 H350 V450 H220 V430 H270 V360 H200Z" fill="#4a4448" stroke="{INK}" stroke-width="5"/>',
                  f'<path d="M140 240 L170 200 M200 250 L230 190 M1500 230 L1530 190" stroke="#5a4a3e" stroke-width="8" stroke-linecap="round"/>']
    parts += [f'<rect width="{W}" height="{H}" fill="url(#g)"/>',
              f'<text x="{W - 24}" y="{H - 20}" text-anchor="end" font-family="Georgia, serif" font-size="22" fill="#ffffff" fill-opacity=".35">Placeholder · {skill}-scene</text>']
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"><title>{skill} scene placeholder</title>{"".join(parts)}</svg>'


TOOLS = {
    # Each tool is drawn in the figure's right hand (around x 300, y 260 of a 512 box).
    'fishing': '<path d="M300 300 L440 90" stroke="#7a5a3a" stroke-width="10" stroke-linecap="round"/><path d="M440 90 Q470 250 450 420" stroke="#d8e8f0" stroke-width="2" fill="none"/><circle cx="450" cy="424" r="8" fill="#e05a4a"/>',
    'mining': '<path d="M300 300 L400 120" stroke="#7a5a3a" stroke-width="12" stroke-linecap="round"/><path d="M330 120 Q400 70 470 130" stroke="#9aa0a8" stroke-width="16" fill="none" stroke-linecap="round"/>',
    'woodcutting': '<path d="M300 300 L400 120" stroke="#7a5a3a" stroke-width="12" stroke-linecap="round"/><path d="M385 110 L440 100 Q460 150 420 175 L392 150Z" fill="#a8adb4" stroke="#2a1c22" stroke-width="4"/>',
    'cooking': '<path d="M300 300 L400 280" stroke="#5a4232" stroke-width="10" stroke-linecap="round"/><ellipse cx="440" cy="276" rx="56" ry="16" fill="#3a3438" stroke="#2a1c22" stroke-width="4"/><path d="M420 250 q8 -30 0 -50 M450 252 q8 -30 0 -54" stroke="#ffffff" stroke-opacity=".5" stroke-width="5" fill="none"/>',
    'crafting': '<path d="M300 300 L390 150" stroke="#7a5a3a" stroke-width="12" stroke-linecap="round"/><path d="M350 130 H440 V175 H350Z" fill="#7d7880" stroke="#2a1c22" stroke-width="4"/><path d="M455 120 l16 -16 M462 150 l22 0 M455 182 l16 16" stroke="#ffb070" stroke-width="5" stroke-linecap="round"/>',
    'alchemy': '<path d="M300 300 L360 250" stroke="#e8c7a8" stroke-width="14" stroke-linecap="round"/><path d="M360 190 h28 v40 l34 60 q6 18 -14 18 h-68 q-20 0 -14 -18 l34 -60z" fill="#b98cf0" fill-opacity=".75" stroke="#2a1c22" stroke-width="4"/><path d="M380 170 q10 -24 0 -44 M398 176 q14 -30 4 -60" stroke="#c49af8" stroke-opacity=".6" stroke-width="5" fill="none"/>',
    'starweaving': '<path d="M300 300 L380 170" stroke="#7a5a3a" stroke-width="10" stroke-linecap="round"/><circle cx="400" cy="140" r="40" fill="none" stroke="#c9b46a" stroke-width="6"/><ellipse cx="400" cy="140" rx="40" ry="14" fill="none" stroke="#c9b46a" stroke-width="4"/><circle cx="400" cy="140" r="8" fill="#aabeff"/><path d="M440 80 l6 -14 l6 14 l14 6 l-14 6 l-6 14 l-6 -14 l-14 -6z" fill="#fff" fill-opacity=".8"/>',
}


def actor(skill):
    body = ('<ellipse cx="256" cy="470" rx="120" ry="18" fill="#000" opacity=".35"/>'
            '<path d="M170 460 Q176 320 256 300 Q336 320 342 460Z" fill="#5a3f4a" stroke="#2a1c22" stroke-width="6"/>'
            '<path d="M200 330 Q256 360 312 330 L300 300 Q256 316 212 300Z" fill="#7a5562"/>'
            '<path d="M196 230 Q196 140 256 130 Q316 140 316 230 Q316 300 256 304 Q196 300 196 230Z" fill="#4a3240" stroke="#2a1c22" stroke-width="6"/>'
            '<ellipse cx="256" cy="236" rx="36" ry="44" fill="#e8c7a8"/>'
            '<path d="M220 222 Q256 186 292 222" stroke="#4a3240" stroke-width="14" fill="none"/>'
            '<path d="M300 330 Q320 316 300 300" stroke="#e8c7a8" stroke-width="18" stroke-linecap="round" fill="none"/>')
    label = f'<text x="256" y="505" text-anchor="middle" font-family="Georgia, serif" font-size="18" fill="#ffffff" fill-opacity=".45">Placeholder · {skill}-actor</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512"><title>{skill} figure placeholder</title>{body}{TOOLS[skill]}{label}</svg>'


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for skill, colours in SCENES.items():
        with open(os.path.join(out, f'{skill}-scene.svg'), 'w') as handle:
            handle.write(scene(skill, colours))
        with open(os.path.join(out, f'{skill}-actor.svg'), 'w') as handle:
            handle.write(actor(skill))


if __name__ == '__main__':
    main()
