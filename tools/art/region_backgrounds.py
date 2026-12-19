"""Region backgrounds for Aether Dungeon: flat layered landscapes in the
monster art's style (soft fills, dark plum outlines), one per zone, each
themed on that zone's monsters. Writes SVGs to the given folder."""
import math, random, sys, os

W, H = 1600, 520
INK = '#3a2530'
OUT = sys.argv[1]


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


class Svg:
    def __init__(self, title):
        self.defs, self.body, self.title = [], [], title
        self.gid = 0

    def grad(self, stops, vertical=True, radial=False):
        self.gid += 1
        gid = f'g{self.gid}'
        st = ''.join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity=\"{a}\"" if a is not None else ""}/>' for o, c, a in [(s + (None,))[:3] for s in stops])
        if radial:
            self.defs.append(f'<radialGradient id="{gid}">{st}</radialGradient>')
        else:
            x2, y2 = ('0', '1') if vertical else ('1', '0')
            self.defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>')
        return f'url(#{gid})'

    def add(self, s):
        self.body.append(s)

    def path(self, d, fill, stroke=INK, sw=3, extra=''):
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ''
        self.add(f'<path d="{d}" fill="{fill}"{st}{extra}/>')

    def write(self, name):
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{self.title}">'
             f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>')
        open(os.path.join(OUT, name + '.svg'), 'w').write(s)


def ridge(rng, base, amp, step, jag=False, x0=-40, x1=W + 40):
    pts, x = [], x0
    while x <= x1:
        pts.append((x, base - rng.uniform(0.2, 1) * amp))
        x += rng.uniform(step * 0.6, step * 1.3)
    pts.append((x1, base - rng.uniform(0.2, 1) * amp))
    if jag:
        d = f'M{f(x0)} {H + 10} ' + ' '.join(f'L{f(px)} {f(py)}' for px, py in pts) + f' L{f(x1)} {H + 10}Z'
    else:
        d = f'M{f(x0)} {H + 10} L{f(pts[0][0])} {f(pts[0][1])} '
        for i in range(1, len(pts)):
            (ax, ay), (bx, by) = pts[i - 1], pts[i]
            d += f'Q{f(ax + (bx - ax) / 2)} {f(min(ay, by) - amp * 0.15)} {f(bx)} {f(by)} '
        d += f'L{f(x1)} {H + 10}Z'
    return d


def sky(s, top, bottom):
    s.add(f'<rect width="{W}" height="{H}" fill="{s.grad([(0, top), (1, bottom)])}"/>')


def glow(s, x, y, r, color, a=0.55):
    s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{s.grad([(0, color, a), (1, color, 0)], radial=True)}"/>')


def disc(s, x, y, r, fill, sw=3):
    s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>')


def birds(s, rng, n, x0, x1, y0, y1, color=INK):
    for _ in range(n):
        x, y, w = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(8, 16)
        s.add(f'<path d="M{f(x - w)} {f(y)} Q{f(x - w / 2)} {f(y - w * .6)} {f(x)} {f(y)} Q{f(x + w / 2)} {f(y - w * .6)} {f(x + w)} {f(y)}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round"/>')


def stars(s, rng, n, ymax, color='#fff6d8'):
    for _ in range(n):
        x, y, r = rng.uniform(0, W), rng.uniform(0, ymax), rng.uniform(0.8, 2.4)
        s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{color}" opacity="{rng.uniform(.45, 1):.2f}"/>')


def sparkle(s, x, y, r, color='#fff6d8'):
    s.add(f'<path d="M{f(x)} {f(y - r)} Q{f(x + r * .15)} {f(y - r * .15)} {f(x + r)} {f(y)} Q{f(x + r * .15)} {f(y + r * .15)} {f(x)} {f(y + r)} Q{f(x - r * .15)} {f(y + r * .15)} {f(x - r)} {f(y)} Q{f(x - r * .15)} {f(y - r * .15)} {f(x)} {f(y - r)}Z" fill="{color}"/>')


def pine(s, x, y, h, fill, trunk='#6b4a3a'):
    w = h * 0.42
    s.path(f'M{f(x - 4)} {f(y)} L{f(x - 4)} {f(y - h * .18)} L{f(x + 4)} {f(y - h * .18)} L{f(x + 4)} {f(y)}Z', trunk, sw=2.5)
    d = ''
    for i, k in enumerate((1.0, 0.78, 0.55)):
        top = y - h * (0.42 + i * 0.22) - h * 0.2
        bot = y - h * (0.12 + i * 0.22)
        d += f'M{f(x)} {f(top)} L{f(x + w * k)} {f(bot)} L{f(x - w * k)} {f(bot)}Z '
    s.path(d, fill, sw=2.5)


def round_tree(s, x, y, r, fill, trunk='#6b4a3a'):
    s.path(f'M{f(x - 5)} {f(y)} L{f(x - 4)} {f(y - r)} L{f(x + 4)} {f(y - r)} L{f(x + 5)} {f(y)}Z', trunk, sw=2.5)
    s.path(f'M{f(x - r)} {f(y - r * 1.1)} a{f(r)} {f(r * .9)} 0 1 1 {f(2 * r)} 0 a{f(r * .7)} {f(r * .5)} 0 0 1 {f(-r)} {f(r * .55)} a{f(r * .7)} {f(r * .5)} 0 0 1 {f(-r)} {f(-r * .55)}Z', fill, sw=2.5)


def crystal(s, x, y, h, w, fill, hi='#ffffff', tilt=0):
    t = tilt
    s.path(f'M{f(x - w / 2)} {f(y)} L{f(x - w / 2 + t * .5)} {f(y - h * .72)} L{f(x + t)} {f(y - h)} L{f(x + w / 2 + t * .5)} {f(y - h * .72)} L{f(x + w / 2)} {f(y)}Z', fill, sw=2.5)
    s.add(f'<path d="M{f(x + t)} {f(y - h)} L{f(x + t * .3)} {f(y)} L{f(x - w / 2)} {f(y)} L{f(x - w / 2 + t * .5)} {f(y - h * .72)}Z" fill="{hi}" opacity=".28"/>')


def tomb(s, x, y, w, h, fill):
    s.path(f'M{f(x - w / 2)} {f(y)} L{f(x - w / 2)} {f(y - h + w / 2)} A{f(w / 2)} {f(w / 2)} 0 0 1 {f(x + w / 2)} {f(y - h + w / 2)} L{f(x + w / 2)} {f(y)}Z', fill, sw=2.5)
    s.add(f'<path d="M{f(x)} {f(y - h + w * .45)} v{f(h * .35)} M{f(x - w * .18)} {f(y - h + w * .65)} h{f(w * .36)}" stroke="{INK}" stroke-width="2" opacity=".5" fill="none"/>')


def reeds(s, rng, x0, x1, y, n, color):
    for _ in range(n):
        x, h = rng.uniform(x0, x1), rng.uniform(26, 60)
        b = rng.uniform(-10, 10)
        s.add(f'<path d="M{f(x)} {f(y)} Q{f(x + b * .3)} {f(y - h * .6)} {f(x + b)} {f(y - h)}" stroke="{color}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        if rng.random() < .4:
            s.add(f'<ellipse cx="{f(x + b * .85)}" cy="{f(y - h * .92)}" rx="3.5" ry="9" fill="#7a5137" stroke="{INK}" stroke-width="1.5" transform="rotate({f(b)} {f(x + b * .85)} {f(y - h * .92)})"/>')


def gear(s, x, y, r, teeth, fill):
    d = ''
    for i in range(teeth * 2):
        a0 = math.pi * 2 * i / (teeth * 2)
        a1 = math.pi * 2 * (i + 1) / (teeth * 2)
        rr = r if i % 2 == 0 else r * .8
        d += ('M' if i == 0 else 'L') + f'{f(x + rr * math.cos(a0))} {f(y + rr * math.sin(a0))} L{f(x + rr * math.cos(a1))} {f(y + rr * math.sin(a1))} '
    s.path(d + 'Z', fill, sw=2.5)
    disc(s, x, y, r * .3, '#00000022', sw=2.5)


def smoke(s, rng, x, y, n, color, rise=26):
    for i in range(n):
        r = 10 + i * 5
        s.add(f'<circle cx="{f(x + rng.uniform(-8, 14) + i * 9)}" cy="{f(y - i * rise)}" r="{f(r)}" fill="{color}" opacity="{.75 - i * .1:.2f}"/>')


def bat(s, x, y, w, color=INK):
    s.add(f'<path d="M{f(x)} {f(y)} q{f(-w * .3)} {f(-w * .35)} {f(-w)} {f(-w * .15)} q{f(w * .2)} {f(w * .1)} {f(w * .25)} {f(w * .35)} q{f(w * .25)} {f(-w * .1)} {f(w * .35)} {f(w * .12)} Z M{f(x)} {f(y)} q{f(w * .3)} {f(-w * .35)} {f(w)} {f(-w * .15)} q{f(-w * .2)} {f(w * .1)} {f(-w * .25)} {f(w * .35)} q{f(-w * .25)} {f(-w * .1)} {f(-w * .35)} {f(w * .12)} Z" fill="{color}"/>')


def wisp(s, x, y, r, color):
    glow(s, x, y, r * 4, color, .5)
    s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{color}"/>')
    s.add(f'<circle cx="{f(x - r * .3)}" cy="{f(y - r * .3)}" r="{f(r * .35)}" fill="#ffffff" opacity=".8"/>')


def ground_fade(s, color):
    s.add(f'<rect y="{H - 120}" width="{W}" height="120" fill="{s.grad([(0, color, 0), (1, color, .55)])}"/>')


# --- Regions -----------------------------------------------------------------

def hearthmeadow():
    rng = random.Random(1)
    s = Svg('Hearthmeadow: rolling meadows, thorn hedges and an old well')
    sky(s, '#bcd8d2', '#f3e4bd')
    glow(s, 1260, 120, 220, '#fff4c4', .8); disc(s, 1260, 120, 52, '#fbe7a0')
    for x, y, w in ((200, 90, 120), (520, 60, 90), (980, 110, 140)):
        s.add(f'<path d="M{x} {y} q{w * .2} -36 {w * .45} -10 q{w * .2} -30 {w * .45} 6 q{w * .2} 0 {w * .1} 14 Z" fill="#fffaf0" opacity=".85"/>')
    s.path(ridge(rng, 300, 60, 210), '#9ec29a', sw=0)
    s.path(ridge(rng, 360, 70, 170), '#86b27e')
    for x in range(-20, W + 40, 64):
        pine(s, x + rng.uniform(-14, 14), 360 + rng.uniform(-8, 18), rng.uniform(70, 110), '#5f8f62')
    s.path(ridge(rng, 430, 50, 260), '#a9c47a')
    # old well + cottage
    s.path('M1080 420 L1080 360 L1180 360 L1180 420Z', '#b9a58a')
    s.path('M1066 362 L1130 318 L1194 362Z', '#a2524a')
    s.path('M1100 400 h60 v-24 h-60Z', '#5b3c2c')
    s.path('M380 430 v-38 h70 v38Z', '#b9a58a'); s.path('M372 394 h86 l-10 -14 h-66Z', '#7c5a44')
    s.add('<path d="M384 392 v-46 M446 392 v-46 M380 346 h70" stroke="#3a2530" stroke-width="4" fill="none"/>')
    s.path(ridge(rng, 500, 40, 300), '#c7d38c')
    for x in range(30, W, 140):
        round_tree(s, x + rng.uniform(-30, 30), 520 - rng.uniform(0, 20), rng.uniform(26, 40), '#7aa66a')
    for _ in range(18):
        wisp(s, rng.uniform(0, W), rng.uniform(380, 500), 3, '#ffe9a8')
    birds(s, rng, 6, 150, 900, 70, 190)
    ground_fade(s, '#6d8a4f')
    s.write('hearthmeadow')


def ironroot():
    rng = random.Random(2)
    s = Svg('Ironroot Quarry: terraced rock, cranes, brass gears and furnace light')
    sky(s, '#d9b48c', '#f0d9b0')
    glow(s, 300, 140, 240, '#ffd18a', .6)
    s.path(ridge(rng, 260, 120, 160, jag=True), '#b18a6a')
    # terraces
    for i, (base, col) in enumerate(((330, '#9c7458'), (390, '#8a6249'), (450, '#7a553e'))):
        s.path(f'M-20 {H + 10} L-20 {base} ' + ' '.join(f'L{x} {base + (12 if (x // 200) % 2 else -12) + i * 4}' for x in range(0, W + 200, 200)) + f' L{W + 20} {H + 10}Z', col)
        s.add(f'<path d="M-20 {base + 18} H{W + 20}" stroke="#3a2530" stroke-width="2" opacity=".25"/>')
    # crane
    s.add('<path d="M1180 450 V170 M1180 180 H1420 M1180 240 L1300 180 M1400 180 V280" stroke="#3a2530" stroke-width="7" fill="none" stroke-linecap="round"/>')
    s.add('<path d="M1180 450 V170 M1180 180 H1420 M1180 240 L1300 180 M1400 180 V280" stroke="#c48a3a" stroke-width="3" fill="none" stroke-linecap="round"/>')
    s.path('M1380 280 h40 v32 h-40Z', '#6a6a72')
    gear(s, 260, 380, 58, 10, '#c99a46'); gear(s, 352, 340, 36, 8, '#b6823a')
    # mine entrance
    s.path('M640 460 V380 Q700 320 760 380 V460Z', '#2e1d22')
    s.path('M628 466 V376 Q700 300 772 376 V466 h-16 V384 Q700 330 644 384 V466Z', '#8a5a36')
    # rails + cart
    s.add('<path d="M560 500 L700 460 M840 500 L700 460" stroke="#3a2530" stroke-width="4"/>')
    for k in range(5):
        s.add(f'<path d="M{604 + k * 20} {488 - k * 6} h{184 - k * 40}" stroke="#6b4a3a" stroke-width="3" opacity=".8"/>')
    s.path('M860 470 h90 l-10 34 h-70Z', '#7d6f6a'); disc(s, 880, 506, 9, '#3a2530'); disc(s, 930, 506, 9, '#3a2530')
    for x in (870, 895, 925): disc(s, x, 466, 11, '#c46a3a', 2)
    for _ in range(14):
        x, y = rng.uniform(0, W), rng.uniform(330, 480)
        s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.5" fill="#ffcf6a"/>')
    s.path(ridge(rng, 520, 30, 200), '#5e4232')
    ground_fade(s, '#3a2620')
    s.write('ironroot_quarry')


def tideglass():
    rng = random.Random(3)
    s = Svg('Tideglass Coast: glass spires, sea stacks and tide pools')
    sky(s, '#9fd3dc', '#f6e6c6')
    glow(s, 820, 250, 300, '#fff1c8', .7); disc(s, 820, 250, 60, '#ffe7a6')
    s.add(f'<rect y="250" width="{W}" height="{H - 250}" fill="{s.grad([(0, "#5fb3bf"), (1, "#2f7d8c")])}"/>')
    for y in range(270, 400, 22):
        for _ in range(6):
            x = rng.uniform(0, W)
            s.add(f'<path d="M{f(x)} {y} q12 -6 24 0 t24 0" stroke="#d9f3f3" stroke-width="2" fill="none" opacity=".6"/>')
    # glass spires
    for x, h, w in ((180, 230, 60), (250, 160, 44), (1320, 260, 70), (1410, 180, 46), (1470, 120, 36)):
        crystal(s, x, 330, h, w, '#a8e4e6', tilt=rng.uniform(-10, 10))
    # sea stack arch
    s.path('M560 340 V240 Q610 190 660 240 V340 H630 V270 Q610 245 590 270 V340Z', '#8b7a6c')
    # beach
    s.path(ridge(rng, 430, 26, 260), '#f0d8a4')
    s.path(ridge(rng, 500, 22, 300), '#e2c288')
    # crab
    s.path('M1000 470 q30 -34 60 0Z', '#e0745a'); disc(s, 1018, 448, 5, '#fff'); disc(s, 1042, 448, 5, '#fff')
    s.add('<path d="M996 468 l-14 -12 m8 0 l-8 -12 M1064 468 l14 -12 m-8 0 l8 -12" stroke="#3a2530" stroke-width="3" fill="none"/>')
    for _ in range(9):
        x, y = rng.uniform(80, W - 80), rng.uniform(450, 510)
        s.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="18" ry="6" fill="#7fc6cf" stroke="#3a2530" stroke-width="2"/>')
    birds(s, rng, 7, 300, 1300, 80, 200, '#3a2530')
    for _ in range(10): sparkle(s, rng.uniform(100, W - 100), rng.uniform(80, 330), rng.uniform(5, 10), '#ffffff')
    ground_fade(s, '#b48e5a')
    s.write('tideglass_coast')


def thornwatch():
    rng = random.Random(4)
    s = Svg('Thornwatch Marsh: misty fens, dead trees and fenlight wisps')
    sky(s, '#8fa08a', '#d3d2a4')
    glow(s, 400, 150, 260, '#e9f2c2', .5)
    s.path(ridge(rng, 300, 50, 200), '#7c8f6e', sw=0)
    for x in range(40, W, 180):
        xx = x + rng.uniform(-30, 30); h = rng.uniform(110, 170)
        s.add(f'<path d="M{f(xx)} 360 V{f(360 - h)} M{f(xx)} {f(360 - h * .6)} l-34 -30 M{f(xx)} {f(360 - h * .75)} l30 -36 l14 6 M{f(xx - 34)} {f(360 - h * .6 - 30)} l-10 -14" stroke="#4a3b3a" stroke-width="7" stroke-linecap="round" fill="none"/>')
    s.add(f'<rect y="330" width="{W}" height="200" fill="{s.grad([(0, "#5e7a5c"), (1, "#3f5a46")])}"/>')
    for y in (350, 390, 440):
        s.add(f'<path d="M0 {y} H{W}" stroke="#a9c49a" stroke-width="2" opacity=".35"/>')
    # mist
    for _ in range(7):
        x, y = rng.uniform(0, W), rng.uniform(300, 380)
        s.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rng.uniform(160, 260))}" ry="22" fill="#eef0d6" opacity=".35"/>')
    # islands with reeds, a tortoise shell, lily pads
    for cx in (260, 760, 1250):
        s.path(f'M{cx - 150} 440 Q{cx} 400 {cx + 150} 440 Q{cx} 456 {cx - 150} 440Z', '#6d7c4a')
        reeds(s, rng, cx - 130, cx + 130, 438, 16, '#4f6a3a')
    s.path('M980 470 q50 -52 100 0Z', '#7d8d55'); s.add('<path d="M995 462 l20 -24 l25 10 l25 -10 l15 24" stroke="#3a2530" stroke-width="2" fill="none"/>')
    for _ in range(8):
        x, y = rng.uniform(0, W), rng.uniform(460, 510)
        s.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="20" ry="7" fill="#6f9a52" stroke="#3a2530" stroke-width="2"/>')
    for _ in range(9): wisp(s, rng.uniform(60, W - 60), rng.uniform(230, 420), rng.uniform(4, 7), '#d8f27a')
    ground_fade(s, '#26362a')
    s.write('thornwatch_marsh')


def sunken_archive():
    rng = random.Random(5)
    s = Svg('Sunken Archive: a drowned library of columns, shelves and drifting pages')
    sky(s, '#2f6f86', '#163a52')
    for x in (300, 800, 1300):
        s.add(f'<path d="M{x - 60} 0 L{x + 60} 0 L{x + 180} {H} L{x - 180} {H}Z" fill="#bfe9f0" opacity=".08"/>')
    # columns
    for x in range(80, W, 240):
        s.path(f'M{x} 470 V120 h44 V470Z', '#5b8b98')
        s.path(f'M{x - 10} 120 h64 v-18 h-64Z M{x - 10} 470 h64 v18 h-64Z', '#6f9fab')
        for k in range(1, 4): s.add(f'<path d="M{x + k * 11} 130 V462" stroke="#3a2530" stroke-width="1.5" opacity=".35"/>')
    s.path(f'M-20 104 H{W + 20} V70 H-20Z', '#4c7886')
    # shelves between columns
    cols = ['#b0563e', '#d8a84a', '#5c7fa8', '#7d5a9a', '#4f8a64', '#c47a3a']
    for x in range(124, W - 100, 240):
        s.path(f'M{x + 20} 460 V250 h156 V460Z', '#5a3c30')
        for row in range(4):
            y = 290 + row * 46
            s.add(f'<path d="M{x + 20} {y + 8} h156" stroke="#3a2530" stroke-width="3"/>')
            bx = x + 26
            while bx < x + 168:
                bw = rng.uniform(8, 14); bh = rng.uniform(26, 36)
                s.add(f'<rect x="{f(bx)}" y="{f(y + 8 - bh)}" width="{f(bw)}" height="{f(bh)}" fill="{rng.choice(cols)}" stroke="#3a2530" stroke-width="1.5"/>')
                bx += bw + 1
    s.path(ridge(rng, 500, 24, 180), '#2b4c52')
    for _ in range(12):
        x, y, a = rng.uniform(0, W), rng.uniform(120, 420), rng.uniform(-30, 30)
        s.add(f'<rect x="{f(x)}" y="{f(y)}" width="22" height="28" fill="#f3e7c8" stroke="#3a2530" stroke-width="1.5" transform="rotate({f(a)} {f(x + 11)} {f(y + 14)})"/>')
    for _ in range(40):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rng.uniform(2, 6))}" fill="none" stroke="#cdf2f5" stroke-width="1.5" opacity=".55"/>')
    for _ in range(6): wisp(s, rng.uniform(60, W - 60), rng.uniform(180, 420), 4, '#ffd98a')
    # ink eel
    s.add('<path d="M980 200 q60 -40 120 0 t120 0 t80 -10" stroke="#3a2530" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M980 200 q60 -40 120 0 t120 0 t80 -10" stroke="#2c3e66" stroke-width="7" fill="none" stroke-linecap="round"/>')
    ground_fade(s, '#0c1f2c')
    s.write('sunken_archive')


def stormpeak():
    rng = random.Random(6)
    s = Svg('Stormpeak Range: snowy peaks under thunderclouds')
    sky(s, '#6f7f9a', '#cdd6df')
    for x in range(-100, W, 260):
        s.add(f'<ellipse cx="{x + 130}" cy="{rng.uniform(50, 90):.0f}" rx="200" ry="50" fill="#4f5a72" opacity=".75"/>')
    s.add('<path d="M980 70 L950 170 L985 165 L950 260" stroke="#fff3a0" stroke-width="8" fill="none" stroke-linejoin="round"/><path d="M980 70 L950 170 L985 165 L950 260" stroke="#ffffff" stroke-width="3" fill="none"/>')
    glow(s, 960, 160, 160, '#fff6c2', .35)
    for base, amp, col, snow in ((330, 220, '#8b98ad', True), (400, 170, '#6f7d93', True), (470, 90, '#5a667a', False)):
        pts = []; x = -60
        while x < W + 60:
            pts.append((x, base - rng.uniform(.3, 1) * amp)); x += rng.uniform(140, 260)
            pts.append((x, base - rng.uniform(0, .25) * amp)); x += rng.uniform(80, 160)
        s.path(f'M-60 {H + 10} ' + ' '.join(f'L{f(a)} {f(b)}' for a, b in pts) + f' L{W + 60} {H + 10}Z', col)
        if snow:
            for i in range(0, len(pts) - 1, 2):
                px, py = pts[i]
                if py < base - amp * .45:
                    s.path(f'M{f(px - 46)} {f(py + 50)} L{f(px)} {f(py)} L{f(px + 46)} {f(py + 50)} l-14 -8 l-12 12 l-12 -12 l-12 10 l-12 -10 l-12 8Z', '#f4f8fb', sw=2.5)
    for x in range(20, W, 90):
        pine(s, x + rng.uniform(-20, 20), 520, rng.uniform(60, 90), '#3f6a62')
    birds(s, rng, 4, 200, 700, 150, 230)
    for _ in range(70):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rng.uniform(1.2, 3))}" fill="#ffffff" opacity=".8"/>')
    ground_fade(s, '#e8eef3')
    s.write('stormpeak_range')


def obsidian():
    rng = random.Random(7)
    s = Svg('Obsidian Foundry: a black-glass volcano, chimneys and lava channels')
    sky(s, '#4a2630', '#c45a34')
    glow(s, 800, 230, 380, '#ff9a4a', .5)
    s.path('M380 380 L702 128 Q760 140 818 128 L1180 380Z', '#2f2228')
    s.add('<ellipse cx="760" cy="128" rx="58" ry="14" fill="#ff9a3a" stroke="#3a2530" stroke-width="3"/><ellipse cx="760" cy="126" rx="34" ry="7" fill="#ffe08a"/>')
    glow(s, 760, 120, 120, '#ffb14a', .55)
    smoke(s, rng, 760, 90, 5, '#6a4a50', rise=30)
    s.add('<path d="M760 150 Q740 240 700 300 Q680 340 690 380" stroke="#ffb14a" stroke-width="10" fill="none"/><path d="M760 150 Q740 240 700 300 Q680 340 690 380" stroke="#ffe08a" stroke-width="3" fill="none"/>')
    # foundry buildings & chimneys
    for x, h in ((120, 220), (220, 170), (1280, 240), (1400, 190)):
        s.path(f'M{x} 420 V{420 - h} h40 V420Z', '#3f3036')
        s.path(f'M{x - 6} {420 - h} h52 v-14 h-52Z', '#5a464c')
        smoke(s, rng, x + 20, 400 - h, 4, '#5e454b')
    s.path('M60 430 V330 h340 V430Z M1220 430 V320 h320 V430Z', '#4a383e')
    for x in list(range(90, 380, 60)) + list(range(1250, 1520, 60)):
        s.path(f'M{x} 380 v-26 h26 v26Z', '#ffb04a', sw=2)
    s.path(ridge(rng, 470, 40, 180, jag=True), '#241a1e')
    for _ in range(4):
        x = rng.uniform(100, W - 200)
        s.add(f'<path d="M{f(x)} 520 Q{f(x + 60)} 470 {f(x + 160)} 490 T{f(x + 300)} 470" stroke="#ff8a3a" stroke-width="10" fill="none"/>')
    gear(s, 620, 470, 34, 8, '#6b5258')
    s.path('M900 490 h110 l-14 -24 h-30 v-12 h40 l10 -12 h-110 l8 12 h28 v12 h-28Z', '#4f4248')
    for _ in range(45):
        x, y = rng.uniform(0, W), rng.uniform(80, 500)
        s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rng.uniform(1.5, 3.5))}" fill="#ffc35a" opacity="{rng.uniform(.5, 1):.2f}"/>')
    ground_fade(s, '#1a1014')
    s.write('obsidian_foundry')


def moonveil():
    rng = random.Random(8)
    s = Svg('Moonveil Necropolis: a great moon over tombs, a mausoleum and bats')
    sky(s, '#22203f', '#5e5a86')
    stars(s, rng, 110, 300)
    glow(s, 1150, 150, 260, '#e9e6ff', .55); disc(s, 1150, 150, 92, '#f1edd8')
    for x, y, r in ((1120, 130, 14), (1180, 180, 10), (1170, 110, 7)): s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9d2b8"/>')
    s.path(ridge(rng, 330, 60, 200), '#3a3760', sw=0)
    # mausoleum
    s.path('M640 400 V250 H900 V400Z', '#6c6890')
    s.path('M620 254 L770 170 L920 254Z', '#5a5680')
    for x in range(660, 900, 50): s.path(f'M{x} 400 V266 h20 V400Z', '#8f8bb0', sw=2)
    s.path('M748 400 V330 Q770 300 792 330 V400Z', '#2a2440')
    wisp(s, 770, 360, 6, '#bfe8ff')
    # dead trees
    for x in (180, 1400):
        s.add(f'<path d="M{x} 420 V260 M{x} 320 l-50 -40 M{x} 290 l46 -50 l16 4 M{x - 50} 280 l-8 -20" stroke="#2a2440" stroke-width="9" fill="none" stroke-linecap="round"/>')
    s.path(ridge(rng, 450, 34, 220), '#45426c')
    for _ in range(22):
        x = rng.uniform(40, W - 40)
        if 600 < x < 940: continue
        if rng.random() < .3:
            s.add(f'<path d="M{f(x)} 470 v-52 M{f(x - 16)} 438 h32" stroke="#3a2530" stroke-width="9" stroke-linecap="round"/><path d="M{f(x)} 470 v-52 M{f(x - 16)} 438 h32" stroke="#a7a3c4" stroke-width="4" stroke-linecap="round"/>')
        else:
            tomb(s, x, 476 + rng.uniform(-6, 8), rng.uniform(30, 42), rng.uniform(46, 64), '#a7a3c4')
    s.path(ridge(rng, 530, 30, 240), '#2c2a4a')
    for _ in range(7): bat(s, rng.uniform(300, 1500), rng.uniform(60, 260), rng.uniform(16, 26))
    for _ in range(8): wisp(s, rng.uniform(60, W - 60), rng.uniform(300, 470), 3, '#bfe8ff')
    for _ in range(5):
        x, y = rng.uniform(0, W), rng.uniform(380, 460)
        s.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="220" ry="18" fill="#c9c4ef" opacity=".18"/>')
    ground_fade(s, '#151326')
    s.write('moonveil_necropolis')


def verdant():
    rng = random.Random(9)
    s = Svg('Verdant Expanse: a deep jungle of giant leaves, vines and drifting spores')
    sky(s, '#bfe3a6', '#f1f0b8')
    glow(s, 800, 60, 360, '#fff9c8', .7)
    for x in range(0, W + 120, 120):
        s.add(f'<path d="M{x} 0 V{f(rng.uniform(120, 260))}" stroke="#4d7a3c" stroke-width="3" opacity=".6"/>')
    s.path(ridge(rng, 260, 80, 120), '#8cbf6a', sw=0)
    for x in range(-40, W + 80, 110):
        round_tree(s, x + rng.uniform(-20, 20), 380 + rng.uniform(-20, 10), rng.uniform(46, 70), '#5f9a4e', trunk='#5a3e2c')
    s.path(ridge(rng, 440, 50, 160), '#4f8a43')
    # giant leaves in foreground
    for x, y, a, sc, col in ((90, 520, -30, 1.4, '#3f7a3a'), (260, 540, 20, 1.1, '#4f9442'), (1380, 530, 30, 1.4, '#3f7a3a'), (1520, 520, -10, 1.2, '#55a04a'), (760, 560, 0, .9, '#4f9442')):
        s.add(f'<g transform="translate({x} {y}) rotate({a}) scale({sc})"><path d="M0 0 Q-70 -80 0 -190 Q70 -80 0 0Z" fill="{col}" stroke="{INK}" stroke-width="3"/><path d="M0 -6 V-180 M0 -60 l-30 -26 M0 -60 l30 -26 M0 -110 l-24 -22 M0 -110 l24 -22" stroke="{INK}" stroke-width="2" opacity=".5" fill="none"/></g>')
    # big bloom
    for k in range(6):
        a = k * 60
        s.add(f'<ellipse cx="1100" cy="430" rx="16" ry="34" fill="#e0607a" stroke="{INK}" stroke-width="2.5" transform="rotate({a} 1100 460) translate(0 -2)"/>')
    disc(s, 1100, 460, 14, '#f6c84a')
    # vines
    for x in (420, 980, 1250):
        s.add(f'<path d="M{x} 0 Q{x + 30} 120 {x - 10} 230" stroke="#3f6a32" stroke-width="5" fill="none"/>')
        for k in range(5): s.add(f'<ellipse cx="{x + 10 + (k % 2) * 14 - 7}" cy="{30 + k * 42}" rx="9" ry="5" fill="#6fb05a" stroke="{INK}" stroke-width="1.5"/>')
    for _ in range(30):
        x, y = rng.uniform(0, W), rng.uniform(60, 470)
        s.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rng.uniform(2, 5))}" fill="#fff2a0" opacity=".85"/>')
    ground_fade(s, '#24451f')
    s.write('verdant_expanse')


def crystal_rift():
    rng = random.Random(10)
    s = Svg('Crystal Rift: a glowing chasm ringed by prism crystals')
    sky(s, '#3b2f6e', '#8d6fc4')
    stars(s, rng, 50, 220, '#e8ddff')
    glow(s, 800, 420, 360, '#9ff0ff', .6)
    s.path(ridge(rng, 320, 80, 160, jag=True), '#4f3f86')
    s.path('M560 520 L700 380 L800 400 L900 370 L1040 520Z', '#140c2a')
    s.add('<path d="M700 380 L800 400 L900 370" stroke="#aef6ff" stroke-width="5" fill="none"/>')
    s.path(ridge(rng, 470, 60, 140, jag=True), '#3a2d6a')
    cols = ['#9ad8ff', '#c69cff', '#ff9ad6', '#a8ffe0']
    for x in list(range(40, 560, 70)) + list(range(1060, W, 70)):
        for k in range(rng.randint(1, 3)):
            crystal(s, x + rng.uniform(-24, 24), 500 + rng.uniform(-30, 20), rng.uniform(70, 190), rng.uniform(28, 46), rng.choice(cols), tilt=rng.uniform(-24, 24))
    for x, y, h in ((650, 260, 70), (940, 230, 90), (800, 180, 50)):
        crystal(s, x, y, h, h * .4, '#e8f7ff')
        glow(s, x, y - h / 2, h, '#ffffff', .35)
    for k in range(6):
        x = 820 + (k - 3) * 40
        s.add(f'<path d="M{x} 520 L{x + (k - 3) * 30} 0" stroke="{cols[k % 4]}" stroke-width="10" opacity=".12"/>')
    for _ in range(16): sparkle(s, rng.uniform(40, W - 40), rng.uniform(60, 420), rng.uniform(5, 11), rng.choice(['#ffffff', '#c8fbff']))
    ground_fade(s, '#120a26')
    s.write('crystal_rift')


def voidborne():
    rng = random.Random(11)
    s = Svg('Voidborne Citadel: a floating fortress before a swirling void gate')
    sky(s, '#12091f', '#3c1d52')
    stars(s, rng, 70, 400, '#d9c8ff')
    # void portal
    for k, (r, col, a) in enumerate(((210, '#7a3cff', .25), (160, '#a45cff', .35), (110, '#2a0d46', 1), (80, '#0a0412', 1))):
        s.add(f'<ellipse cx="420" cy="220" rx="{r}" ry="{r * .9:.0f}" fill="{col}" opacity="{a}"/>')
    for k in range(5):
        s.add(f'<path d="M{420 - 100 + k * 10} 220 a{100 - k * 14} {90 - k * 12} 0 1 1 {200 - k * 28} 0" stroke="#c18cff" stroke-width="3" fill="none" opacity="{.7 - k * .1:.2f}" transform="rotate({k * 37} 420 220)"/>')
    # floating citadel
    s.path('M1000 300 L1080 420 L1160 460 L1240 420 L1320 300Z', '#2b1f3a')
    for x, h in ((1030, 140), (1090, 220), (1160, 280), (1230, 210), (1290, 150)):
        s.path(f'M{x - 22} 300 V{300 - h} h44 V300Z', '#4a3a66')
        s.path(f'M{x - 30} {300 - h} L{x} {300 - h - 46} L{x + 30} {300 - h}Z', '#6a4f8f')
        s.path(f'M{x - 6} {320 - h + 40} h12 v22 h-12Z', '#c18cff', sw=2)
    glow(s, 1160, 260, 220, '#a45cff', .3)
    for x, y in ((960, 360), (1360, 380), (900, 260)):
        s.path(f'M{x - 30} {y} L{x} {y + 34} L{x + 30} {y} L{x + 10} {y - 14}Z', '#3a2b52')
    s.path(ridge(rng, 460, 70, 150, jag=True), '#21152f')
    for x in (180, 700, 1480):
        s.path(f'M{x - 18} 500 V380 l18 -30 l18 30 V500Z', '#3a2b52')
    s.path(ridge(rng, 530, 30, 220), '#140b1f')
    for _ in range(12): wisp(s, rng.uniform(60, W - 60), rng.uniform(260, 480), 3, '#c18cff')
    ground_fade(s, '#07030c')
    s.write('voidborne_citadel')


def astral():
    rng = random.Random(12)
    s = Svg('Astral Wastes: starlit dunes, a nebula, comets and a fallen star')
    sky(s, '#0e1638', '#5a3d78')
    s.add(f'<ellipse cx="500" cy="150" rx="420" ry="110" fill="{s.grad([(0, "#ff8ad0", .45), (1, "#ff8ad0", 0)], radial=True)}"/>')
    s.add(f'<ellipse cx="1150" cy="120" rx="360" ry="90" fill="{s.grad([(0, "#7ad8ff", .4), (1, "#7ad8ff", 0)], radial=True)}"/>')
    stars(s, rng, 180, 380)
    for x, y in ((1300, 70), (300, 110)):
        s.add(f'<path d="M{x} {y} l-220 120" stroke="#fff3c8" stroke-width="4" opacity=".5" stroke-linecap="round"/>')
        disc(s, x, y, 9, '#fff3c8', 2)
    # planet
    disc(s, 1420, 230, 70, '#c98ad8'); s.add('<ellipse cx="1420" cy="232" rx="120" ry="20" fill="none" stroke="#3a2530" stroke-width="5"/><ellipse cx="1420" cy="232" rx="120" ry="20" fill="none" stroke="#f3d2a0" stroke-width="2.5"/>')
    # constellation
    pts = [(820, 90), (880, 130), (950, 110), (1000, 170), (930, 210)]
    s.add('<path d="M' + ' L'.join(f'{x} {y}' for x, y in pts) + '" stroke="#e6e0ff" stroke-width="1.5" fill="none" opacity=".7"/>')
    for x, y in pts: sparkle(s, x, y, 8)
    s.path(ridge(rng, 400, 60, 240), '#6b4f86', sw=0)
    s.path(ridge(rng, 450, 60, 260), '#8a6a9a')
    # obelisks
    for x, h in ((260, 130), (330, 90), (1180, 150)):
        s.path(f'M{x - 18} 440 L{x - 12} {440 - h} L{x} {440 - h - 22} L{x + 12} {440 - h} L{x + 18} 440Z', '#4a3a66')
        sparkle(s, x, 440 - h + 30, 7, '#a8f0ff')
    # fallen star crater
    s.path('M640 500 Q780 430 920 500Z', '#5a416e')
    crystal(s, 780, 470, 70, 50, '#fff0b0'); glow(s, 780, 450, 150, '#fff0b0', .45)
    s.path(ridge(rng, 520, 34, 300), '#b48ca0')
    for _ in range(10):
        x = rng.uniform(40, W - 40)
        s.add(f'<ellipse cx="{f(x)}" cy="{f(rng.uniform(470, 510))}" rx="{f(rng.uniform(8, 18))}" ry="6" fill="#6b4f86" stroke="#3a2530" stroke-width="2"/>')
    ground_fade(s, '#2a1838')
    s.write('astral_wastes')


os.makedirs(OUT, exist_ok=True)
for fn in (hearthmeadow, ironroot, tideglass, thornwatch, sunken_archive, stormpeak, obsidian, moonveil, verdant, crystal_rift, voidborne, astral):
    fn()
print('done')
