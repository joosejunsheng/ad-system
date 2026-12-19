"""Drop-only silhouettes and boss treatment for the soft storybook equipment art (decision 128).

Monster drops get their own shapes, fancier than crafted gear: sabers, gladii, rapiers,
falchions, scimitars, greatswords and flamberges; stilettos, kukris, sickles, krises and
parrying dirks; double, crescent, bearded, cleaver and halberd axes; long, recurve, lyre,
bone and wing bows; brazier, crook, cage, crescent, crystal, branch, spire and trident
staves; round, kite, tower and spiked shields; great, crested and horned helms.

`lvl` (1-9) is the ornament level from region depth and rank. `boss` adds the oppressive
treatment: spikes, a spine of teeth, a heavier hilt and (applied by the caller) darker
metal and a dark aura behind the item.
"""
import math

import equipment_motifs as M
from equipment_metal_ladder import OUTLINE, band, circle, ellipse, ellipse_rev, hi, rrect, seam, shadow, wave


# ---------------------------------------------------------------- helpers
def strk(i, d, kind, w, light=0.0):
    i.raw(f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="{w + 7}"/>'
          f'<path d="{d}" fill="none" stroke="URL({kind})" stroke-width="{w}"/>')
    if light:
        i.raw(f'<path d="{d}" fill="none" stroke="HI" stroke-width="{max(2, w * 0.22):.1f}" stroke-opacity="{light}" '
              f'transform="translate(-{w * 0.18:.1f} -{w * 0.18:.1f})"/>')


def spike(i, x, y, ang, ln=16, w=8, kind="cuDeep"):
    i.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">')
    i.part(f"M{-w},0 Q{-w*0.3:.1f},{-ln*0.5:.1f} 0,{-ln} Q{w*0.3:.1f},{-ln*0.5:.1f} {w},0 Z", kind,
           hi(f"M{-w*0.45:.1f},{-ln*0.2:.1f} L{-w*0.15:.1f},{-ln*0.6:.1f}", 2.2, 0.7), sw=4.5)
    i.raw("</g>")


def behind(i, fn):
    body, i.body = i.body, []
    fn()
    i.body = i.body + body


def grip(i, top, bot, w=24, kind="slate"):
    x = 128 - w / 2
    d = "".join(seam(f"M{x},{y} L{x+w},{y-5}", 3.2, 0.55) for y in range(int(top) + 12, int(bot) - 2, 12))
    i.part(rrect(x, top, w, bot - top, min(9, w / 2.4)), kind, d)


def pommel(i, y, r, lvl, kind="cu", boss=False):
    i.part(circle(128, y, r), kind, hi(f"M{128-r*0.5:.1f},{y-r*0.4:.1f} Q{128-r*0.2:.1f},{y-r*0.8:.1f} {128+r*0.2:.1f},{y-r*0.8:.1f}", 4))
    if boss:
        for a in (130, 180, 230):
            spike(i, 128 + (r - 2) * math.sin(math.radians(a)), y - (r - 2) * math.cos(math.radians(a)), a, 10, 5)
    if lvl >= 5:
        i.gem(128, y, r * 0.45)


def blade_details(tip, left, right, bottom=150, lvl=0, curve=None):
    """Shading, fuller and highlight inside a roughly vertical blade."""
    mid = (left + right) / 2
    d = shadow(f"M{mid},{tip} L{right+20},{tip} L{right+20},{bottom} L{mid},{bottom} Z", 0.22)
    if curve is None:
        d += seam(f"M{mid},{tip+26} L{mid},{bottom-12}", 4, 0.5)
        if lvl >= 4:
            d += f'<path d="M{mid},{tip+34} L{mid},{bottom-18}" fill="none" stroke="URL(stone)" stroke-width="3.5"/>'
        d += hi(f"M{left+7},{tip+40} L{left+7},{bottom-14}", 5, 0.75)
    else:
        d += seam(curve, 4, 0.45)
        if lvl >= 4:
            d += f'<path d="{curve}" fill="none" stroke="URL(stone)" stroke-width="3" transform="translate(-5 0)"/>'
    return d


def guard_bar(i, y, half, th, lvl, boss, swept=0, kind="trim"):
    d = (f"M{128-half},{y-th/2-swept} Q{128-half*0.5},{y-th/2+2} 128,{y-th/2} Q{128+half*0.5},{y-th/2+2} {128+half},{y-th/2-swept} "
         f"Q{128+half+12},{y} {128+half},{y+th/2} Q128,{y+th/2+6} {128-half},{y+th/2} Q{128-half-12},{y} {128-half},{y-th/2-swept} Z")
    i.part(d, kind, hi(f"M{128-half+6},{y-th/2+3-swept*0.6:.1f} Q{128-half*0.6:.1f},{y-th/2+1} 118,{y-th/2+1}", 4.5, 0.85))
    if lvl >= 2:
        i.rivet(128 - half + 12, y, 4.5)
        i.rivet(128 + half - 12, y, 4.5)
    if boss:
        for x, a in ((128 - half - 6, -70), (128 + half + 6, 70)):
            spike(i, x, y - 2, a, 18, 8)
    if lvl >= 3:
        i.gem(128, y, min(10, th * 0.42))


def teeth_right(i, pts):
    for x, y in pts:
        spike(i, x, y, 70, 12, 6)


# ---------------------------------------------------------------- swords
def _sword_group(i, s=1.06):
    i.raw(f'<g transform="rotate(45 128 128) translate(128 132) scale({s}) translate(-128 -128)">')


def sword_saber(i, lvl, boss, motif):
    _sword_group(i)
    blade = "M116,150 C110,100 120,54 152,12 C156,42 148,98 142,150 Z"
    i.part(blade, "cu", blade_details(14, 116, 146, lvl=lvl, curve="M132,140 C128,104 134,66 150,30")
           + hi("M122,136 C118,102 126,66 146,30", 4.5, 0.8))
    if boss:
        teeth_right(i, [(146, 120), (148, 96), (150, 72)])
    M.emblem(i, motif, 130, 104, 0.6, "stone")
    grip(i, 164, 208, 22)
    strk(i, "M154,160 Q176,190 140,214", "cuDeep", 7)
    guard_bar(i, 156, 30, 18, lvl, boss)
    pommel(i, 216, 11, lvl, boss=boss)
    i.raw("</g>")


def sword_gladius(i, lvl, boss, motif):
    _sword_group(i, 1.1)
    blade = "M128,40 Q156,72 154,112 Q152,140 148,152 L108,152 Q104,140 102,112 Q100,72 128,40 Z"
    i.part(blade, "cu", blade_details(40, 102, 154, 152, lvl))
    if boss:
        teeth_right(i, [(152, 132), (154, 110), (150, 88)])
    M.emblem(i, motif, 128, 108, 0.62, "stone")
    i.part(rrect(116, 166, 24, 40, 10), "slate",
           "".join(seam(f"M116,{y} Q128,{y+5} 140,{y}", 3.5, 0.6) for y in (178, 190, 200)))
    guard_bar(i, 158, 32, 18, lvl, boss)
    i.part(ellipse(128, 214, 22, 13), "cu", hi("M112,210 Q118,204 128,203", 4))
    if lvl >= 5:
        i.gem(128, 214, 6)
    i.raw("</g>")


def sword_rapier(i, lvl, boss, motif):
    _sword_group(i, 1.02)
    blade = "M128,4 Q134,60 135,150 L121,150 Q122,60 128,4 Z"
    i.part(blade, "cu", seam("M128,20 L128,140", 2.5, 0.45) + hi("M124,40 L124,138", 3, 0.75))
    strk(i, "M104,156 Q86,184 116,200", "cuDeep", 6)
    strk(i, "M152,156 Q170,184 140,200", "cuDeep", 6)
    i.part(rrect(80, 146, 96, 10, 5), "trim", hi("M88,149 L112,149", 3, 0.8), sw=5.5)
    for x in (80, 176):
        i.part(circle(x, 151, 7), "cu", "", sw=4.5, sheen=False)
    i.part(ellipse(128, 160, 26, 13), "cuDeep", hi("M108,156 Q116,150 126,149", 3.5, 0.8))
    if boss:
        for x, a in ((72, -90), (184, 90)):
            spike(i, x, 151, a, 16, 6)
    M.emblem(i, motif, 128, 160, 0.42, "stone")
    grip(i, 170, 208, 18)
    pommel(i, 216, 11, lvl, boss=boss)
    if lvl >= 3:
        i.gem(80, 151, 4)
        i.gem(176, 151, 4)
    i.raw("</g>")


def sword_falchion(i, lvl, boss, motif):
    _sword_group(i)
    blade = "M110,150 L108,62 Q108,42 122,32 L160,20 Q166,40 160,72 L150,150 Z"
    i.part(blade, "cu", blade_details(30, 108, 158, lvl=lvl) + seam("M112,60 Q130,40 158,28", 3, 0.4))
    if boss:
        teeth_right(i, [(156, 120), (158, 96), (162, 72)])
    M.emblem(i, motif, 132, 100, 0.65, "stone")
    grip(i, 166, 208, 24)
    guard_bar(i, 158, 36, 18, lvl, boss, swept=-8)
    pommel(i, 216, 12, lvl, boss=boss)
    i.raw("</g>")


def sword_scimitar(i, lvl, boss, motif):
    _sword_group(i)
    blade = "M116,150 C100,96 112,40 170,8 C166,30 160,48 156,60 C150,90 146,120 142,150 Z"
    i.part(blade, "cu", blade_details(10, 112, 160, lvl=lvl, curve="M130,140 C122,100 130,60 162,22")
           + hi("M120,138 C112,100 122,60 160,22", 4.5, 0.8))
    if boss:
        teeth_right(i, [(146, 126), (150, 100), (156, 74)])
    M.emblem(i, motif, 134, 96, 0.6, "stone")
    grip(i, 164, 206, 22)
    guard_bar(i, 156, 34, 18, lvl, boss, swept=10)
    pommel(i, 214, 12, lvl, boss=boss)
    i.raw("</g>")


def sword_greatsword(i, lvl, boss, motif):
    _sword_group(i, 0.98)
    blade = "M100,150 L100,44 Q100,18 128,2 Q156,18 156,44 L156,150 Z"
    i.part(blade, "cu", blade_details(4, 100, 156, lvl=max(lvl, 4)) + seam("M108,128 L148,128", 3, 0.5))
    if boss:
        teeth_right(i, [(156, 132), (158, 108), (158, 84), (156, 60)])
    i.part(rrect(98, 126, 60, 24, 8), "cuDeep", seam("M98,138 L106,138 M150,138 L158,138", 3, 0.6))
    M.emblem(i, motif, 128, 92, 0.85, "stone")
    grip(i, 168, 218, 24)
    wing = ("M70,132 Q98,152 128,150 Q158,152 186,132 Q198,150 184,168 Q128,174 72,168 Q58,150 70,132 Z")
    i.part(wing, "trim", hi("M76,142 Q98,154 116,153", 4.5, 0.85))
    for x in (88, 168):
        i.rivet(x, 158, 5)
    if boss:
        for x, a in ((64, -110), (192, 110)):
            spike(i, x, 146, a, 20, 8)
    i.gem(128, 158, 11)
    pommel(i, 228, 14, lvl, boss=boss)
    i.raw("</g>")


def sword_flamberge(i, lvl, boss, motif):
    _sword_group(i, 0.98)
    left, right = [], []
    for k, y in enumerate(range(150, 30, -20)):
        dx = 6 if k % 2 else 0
        left.append(f"Q{100-dx},{y-10} {104+dx/2},{y-20}")
        right.append((156 + dx, y - 10, 152 - dx / 2, y - 20))
    d = "M104,150 " + " ".join(left) + " Q110,10 128,2 Q146,10 152,30 "
    d += " ".join(f"Q{x},{yy} {x2},{y2}" for x, yy, x2, y2 in reversed([(156 + (6 if k % 2 else 0), y + 10, 152, y)
                                                                         for k, y in enumerate(range(30, 150, 20))]))
    d += " L152,150 Z"
    i.part(d, "cu", blade_details(4, 104, 152, lvl=max(lvl, 4)))
    if boss:
        teeth_right(i, [(160, 120), (162, 84), (160, 48)])
    M.emblem(i, motif, 128, 96, 0.75, "stone")
    grip(i, 168, 216, 24)
    guard_bar(i, 158, 52, 22, lvl, boss, swept=14)
    pommel(i, 226, 14, lvl, boss=boss)
    i.raw("</g>")


# ---------------------------------------------------------------- daggers
def _dagger_group(i, s=1.12, rot=45):
    i.raw(f'<g transform="rotate({rot} 128 128) translate(128 130) scale({s}) translate(-128 -128)">')


def dagger_stiletto(i, lvl, boss, motif):
    _dagger_group(i)
    i.part("M128,22 Q135,90 137,150 L119,150 Q121,90 128,22 Z", "cu", seam("M128,40 L128,142", 2.5, 0.45) + hi("M123,60 L122,140", 3.5, 0.75))
    M.emblem(i, motif, 128, 120, 0.45, "stone")
    grip(i, 162, 204, 20)
    i.part(ellipse(128, 156, 30, 9), "trim", hi("M104,153 Q114,149 124,148", 3.5, 0.8))
    if boss:
        for x, a in ((96, -80), (160, 80)):
            spike(i, x, 156, a, 16, 6)
    ring = circle(128, 216, 13) + " " + ellipse_rev(128, 216, 6, 6)
    i.part(ring, "cu", hi("M118,210 Q122,205 128,204", 3.5))
    if lvl >= 3:
        i.gem(128, 156, 6)
    i.raw("</g>")


def dagger_kukri(i, lvl, boss, motif):
    _dagger_group(i, 1.1)
    blade = "M114,150 Q106,112 120,84 Q134,58 162,42 Q174,48 166,64 Q150,98 146,150 Z"
    i.part(blade, "cu", shadow("M140,60 Q170,50 166,64 Q150,98 146,150 L132,150 Z", 0.2)
           + seam("M126,138 Q122,104 140,76", 3.5, 0.45) + hi("M120,130 Q114,104 128,82", 4.5, 0.8))
    i.part("M140,150 Q146,140 152,150 Z", "void", "", sw=3.5, sheen=False)
    if boss:
        teeth_right(i, [(150, 120), (154, 96), (162, 72)])
    M.emblem(i, motif, 134, 104, 0.55, "stone")
    i.part("M116,162 L140,162 L144,204 Q146,214 134,214 L122,214 Q110,214 112,204 Z", "wood",
           seam("M116,176 L140,176 M115,190 L141,190", 3, 0.5) + hi("M120,168 L119,200", 3.5, 0.6, "#fff2dc"))
    guard_bar(i, 156, 22, 14, lvl, boss)
    i.raw("</g>")


def dagger_sickle(i, lvl, boss, motif):
    _dagger_group(i, 1.0, 20)
    i.part("M116,150 L116,122 Q108,56 160,30 Q196,16 206,46 Q180,38 158,56 Q134,82 140,122 L140,150 Z", "cu",
           shadow("M160,34 Q196,20 206,46 Q180,38 158,56 L150,48 Z", 0.2) + seam("M126,120 Q120,70 160,44", 3.5, 0.45)
           + hi("M122,118 Q116,74 150,46", 4.5, 0.8))
    if boss:
        for x, y, a in ((112, 100, -90), (118, 72, -60), (138, 46, -30)):
            spike(i, x, y, a, 14, 6)
    M.emblem(i, motif, 128, 104, 0.5, "stone")
    i.part(rrect(114, 160, 28, 62, 12), "wood", seam("M114,176 L142,174 M114,192 L142,190 M114,208 L142,206", 3, 0.5))
    i.part(rrect(110, 150, 36, 14, 7), "trim", "", sw=5)
    if lvl >= 3:
        i.gem(128, 157, 5)
    i.raw("</g>")


def dagger_kris(i, lvl, boss, motif):
    _dagger_group(i, 1.1)
    d = "M110,150 Q104,136 112,124 Q120,112 112,98 Q104,84 114,70 Q122,56 128,30 Q138,54 140,70 Q148,84 140,98 Q132,112 142,124 Q150,136 146,150 Z"
    i.part(d, "cu", shadow("M128,30 Q138,54 140,70 Q148,84 140,98 Q132,112 142,124 Q150,136 146,150 L128,150 Z", 0.2)
           + seam("M128,44 Q122,70 130,96 Q136,120 128,142", 3.5, 0.45) + hi("M116,140 Q110,124 118,112", 4, 0.7))
    if lvl >= 4:
        i.raw('<path d="M128,50 Q122,72 130,96 Q136,120 128,140" fill="none" stroke="URL(stone)" stroke-width="3"/>')
    if boss:
        teeth_right(i, [(146, 128), (146, 100), (142, 76)])
    M.emblem(i, motif, 128, 110, 0.45, "stone")
    grip(i, 164, 206, 22, "wood")
    i.part("M94,150 Q128,140 166,148 Q178,154 166,166 Q128,170 98,166 Q84,158 94,150 Z", "trim", hi("M98,154 Q112,148 124,147", 4, 0.85))
    if lvl >= 3:
        i.gem(134, 157, 6)
    i.part("M114,206 Q128,198 142,206 Q150,222 128,230 Q106,222 114,206 Z", "cu", hi("M120,210 L127,207", 3.5))
    i.raw("</g>")


def dagger_parrying(i, lvl, boss, motif):
    _dagger_group(i)
    i.part("M128,26 Q156,74 148,150 L108,150 Q100,74 128,26 Z", "cu", blade_details(26, 104, 152, lvl=lvl))
    for d in ("M106,152 Q80,124 90,92 Q98,120 116,140 Z", "M150,152 Q176,124 166,92 Q158,120 140,140 Z"):
        i.part(d, "cuDeep", "", sw=5)
    if boss:
        teeth_right(i, [(150, 124), (150, 96)])
    M.emblem(i, motif, 128, 106, 0.55, "stone")
    grip(i, 166, 206, 22)
    guard_bar(i, 158, 30, 16, lvl, boss)
    pommel(i, 214, 12, lvl, boss=boss)
    i.raw("</g>")


# ---------------------------------------------------------------- axes
def _axe_group(i, s=0.95):
    i.raw(f'<g transform="rotate(38 128 128) translate(130 132) scale({s}) translate(-128 -128)">')


def _haft(i, top=30, bot=230, lvl=0):
    i.part(rrect(118, top, 20, bot - top, 10), "wood", hi(f"M123,{top+90} L123,{top+140}", 4, 0.7, "#fff2dc"))
    gd = "".join(seam(f"M115,{y} L141,{y-5}", 3.2, 0.55) for y in range(bot - 44, bot - 6, 12))
    i.part(rrect(115, bot - 50, 26, 42, 9), "slate", gd)
    i.part(rrect(113, bot - 10, 30, 14, 7), "cuDeep", "", sw=5)


def _socket(i, lvl, boss, y=46, h=84):
    i.part(rrect(108, y, 40, h, 13), "trim", hi(f"M116,{y+10} L116,{y+h-16}", 4.5, 0.85))
    if lvl >= 2:
        i.rivet(128, y + 16, 5)
        i.rivet(128, y + h - 16, 5)
    if lvl >= 3:
        i.gem(128, y + h / 2, 9)
    if boss:
        i.part(f"M116,{y} Q116,{y-30} 128,{y-38} Q140,{y-30} 140,{y} Z", "cuDeep", hi(f"M122,{y-14} Q124,{y-24} 128,{y-28}", 3.5, 0.8), sw=5.5)


def _blade_left(i, d, lvl, motif, ex=78, ey=96, es=0.7):
    i.part(d, "cu", shadow("M30,100 Q36,150 62,160 Q84,128 120,108 L120,92 Z", 0.18) + hi("M60,62 Q50,78 48,100", 6))
    if lvl >= 4:
        i.raw(f'<path d="M72,60 Q56,94 70,128" fill="none" stroke="URL(stone)" stroke-width="3.5"/>')
    M.emblem(i, motif, ex, ey, es, "stone")


def axe_double(i, lvl, boss, motif):
    _axe_group(i, 0.9)
    _haft(i)
    left = "M120,70 L104,72 Q84,58 70,36 Q42,48 36,94 Q38,140 60,156 Q80,126 104,110 L120,108 Z"
    _blade_left(i, left, lvl, motif)
    right = "M136,70 L152,72 Q172,58 186,36 Q214,48 220,94 Q218,140 196,156 Q176,126 152,110 L136,108 Z"
    i.part(right, "cu", shadow("M196,60 Q222,100 196,156 L176,140 Z", 0.2) + hi("M190,52 Q206,66 210,86", 5, 0.6))
    if boss:
        for x, y, a in ((40, 70, -40), (30, 118, -100), (216, 70, 40), (226, 118, 100)):
            spike(i, x, y, a, 14, 6)
    _socket(i, lvl, boss)
    i.raw("</g>")


def axe_crescent(i, lvl, boss, motif):
    _axe_group(i, 0.92)
    _haft(i)
    blade = ("M120,58 Q78,30 50,48 Q24,70 26,112 Q30,150 56,176 Q58,146 72,128 Q90,112 120,118 L120,100 "
             "Q96,96 80,108 Q66,92 74,72 Q90,60 120,76 Z")
    i.part(blade, "cu", shadow("M26,112 Q30,150 56,176 Q58,146 72,128 L50,110 Z", 0.2) + hi("M44,66 Q32,86 32,110", 6))
    M.emblem(i, motif, 52, 100, 0.55, "stone")
    if boss:
        for x, y, a in ((48, 40, -30), (22, 90, -90), (40, 150, -140)):
            spike(i, x, y, a, 14, 6)
    i.part("M136,74 L170,82 Q178,86 170,92 L136,98 Z", "cuDeep", "", sw=5.5)
    _socket(i, lvl, boss)
    i.raw("</g>")


def axe_bearded(i, lvl, boss, motif):
    _axe_group(i)
    _haft(i)
    blade = "M120,64 L104,66 Q80,52 66,34 Q38,62 38,112 Q42,164 80,196 Q90,162 104,130 L120,122 Z"
    _blade_left(i, blade, lvl, motif, 74, 104, 0.7)
    if boss:
        for x, y, a in ((60, 34, -20), (36, 86, -90), (44, 150, -120), (80, 196, -160)):
            spike(i, x, y, a, 14, 6)
    i.part("M136,62 L154,62 Q166,62 166,74 L166,104 Q166,116 154,116 L136,116 Z", "cuDeep", hi("M144,68 L156,68", 3.5, 0.8), sw=6)
    _socket(i, lvl, boss)
    i.raw("</g>")


def axe_cleaver(i, lvl, boss, motif):
    _axe_group(i)
    _haft(i)
    blade = "M120,50 L58,44 Q42,44 42,60 L44,128 Q44,144 60,144 L120,136 Z"
    i.part(blade, "cu", shadow("M42,100 L44,128 Q44,144 60,144 L120,136 L120,100 Z", 0.18)
           + hi("M54,56 L54,120", 6) + seam("M50,62 L50,128", 3, 0.4))
    i.part(circle(66, 64, 7), "void", "", sw=4, sheen=False)
    M.emblem(i, motif, 82, 100, 0.7, "stone")
    if boss:
        for x, y, a in ((38, 70, -90), (38, 104, -90), (40, 136, -100)):
            spike(i, x, y, a, 14, 6)
    _socket(i, lvl, boss, 42, 98)
    i.raw("</g>")


def axe_halberd(i, lvl, boss, motif):
    _axe_group(i, 0.9)
    i.part("M118,40 Q128,-6 138,40 Z", "cu", hi("M124,30 L127,12", 3.5, 0.8), sw=6)
    _haft(i, 36, 236)
    blade = "M120,64 L100,64 Q72,54 56,40 Q38,70 40,104 Q44,130 58,144 Q78,124 100,118 L120,118 Z"
    _blade_left(i, blade, lvl, motif, 80, 92, 0.62)
    i.part("M136,70 Q170,64 186,44 Q186,74 160,92 L136,100 Z", "cuDeep", hi("M146,76 Q166,68 176,58", 3.5, 0.8), sw=6)
    if boss:
        for x, y, a in ((52, 42, -40), (38, 94, -90), (190, 40, 40)):
            spike(i, x, y, a, 14, 6)
    _socket(i, lvl, boss, 50, 76)
    i.raw("</g>")


# ---------------------------------------------------------------- bows
def _bow_group(i, s=0.97):
    i.raw(f'<g transform="rotate(45 128 128) translate(124 128) scale({s}) translate(-128 -128)">')


def _bow_finish(i, limb, lvl, boss, motif, grip_x=88, string=(154, 26, 154, 230), w=16, kind="wood"):
    i.raw(f'<path d="M{string[0]},{string[1]} L{string[2]},{string[3]}" fill="none" stroke="{OUTLINE}" stroke-width="7"/>'
          f'<path d="M{string[0]},{string[1]} L{string[2]},{string[3]}" fill="none" stroke="#f3e6cf" stroke-width="3"/>')
    strk(i, limb, kind, w, 0.6)
    if lvl >= 2:
        for y in (84, 172):
            i.part(rrect(grip_x - 14, y - 6, 28, 12, 6), "trim", "", sw=4.5)
    i.part(rrect(grip_x - 16, 104, 32, 48, 11), "slate",
           seam(f"M{grip_x-16},118 L{grip_x+16},116 M{grip_x-16},138 L{grip_x+16},136", 3.5, 0.55))
    M.emblem(i, motif, grip_x, 128, 0.62, "stone")
    if boss:
        for y, a in ((60, -120), (196, -60), (100, -95), (156, -85)):
            spike(i, grip_x - 18 + (6 if y in (60, 196) else 0), y, a, 14, 6)


def bow_longbow(i, lvl, boss, motif):
    _bow_group(i, 0.95)
    _bow_finish(i, "M150,16 Q86,70 90,128 Q86,186 150,240", lvl, boss, motif, 92, (152, 18, 152, 238), 14)
    for y in (16, 240):
        i.part(circle(150, y, 7), "cuDeep", "", sw=4.5, sheen=False)
    i.raw("</g>")


def bow_recurve(i, lvl, boss, motif):
    _bow_group(i)
    limb = "M176,30 Q158,24 146,40 Q86,72 84,128 Q86,184 146,216 Q158,232 176,226"
    _bow_finish(i, limb, lvl, boss, motif, 88, (150, 40, 150, 216), 18)
    for x, y in ((176, 30), (176, 226)):
        i.part(circle(x, y, 7), "cuDeep", "", sw=4.5, sheen=False)
    i.raw("</g>")


def bow_lyre(i, lvl, boss, motif):
    _bow_group(i)
    limb = "M160,22 Q100,26 116,74 Q128,108 90,128 Q128,148 116,182 Q100,230 160,234"
    _bow_finish(i, limb, lvl, boss, motif, 92, (160, 24, 160, 232), 15)
    for x, y in ((160, 22), (160, 234)):
        i.part(circle(x, y, 9), "cu", hi(f"M{x-4},{y-3} L{x-2},{y-6}", 2.5), sw=5)
        i.part(circle(x, y, 4), "gem", "", sw=3, sheen=False)
    i.raw("</g>")


def bow_bone(i, lvl, boss, motif):
    _bow_group(i)
    limb = "M150,22 Q78,62 86,128 Q78,194 150,234"
    _bow_finish(i, limb, lvl, boss, motif, 90, (152, 24, 152, 232), 18, "bone")
    for y in (40, 58, 76, 180, 198, 216):
        tt = (y - 22) / 212
        x = (1 - tt) ** 2 * 150 + 2 * tt * (1 - tt) * 82 + tt * tt * 150
        i.raw(seam(f"M{x-10:.1f},{y} L{x+10:.1f},{y}", 3.5, 0.55))
    i.raw("</g>")


def bow_wing(i, lvl, boss, motif):
    _bow_group(i, 0.95)
    for top in (True, False):
        sgn = 1 if top else -1
        y0 = 128
        d = (f"M92,{y0} Q84,{y0-sgn*50} 120,{y0-sgn*86} Q140,{y0-sgn*104} 160,{y0-sgn*104} Q150,{y0-sgn*92} 156,{y0-sgn*86} "
             f"Q140,{y0-sgn*84} 146,{y0-sgn*72} Q130,{y0-sgn*70} 134,{y0-sgn*58} Q118,{y0-sgn*54} 118,{y0-sgn*40} Q108,{y0-sgn*20} 108,{y0} Z")
        i.part(d, "cuDeep", seam(f"M100,{y0-sgn*30} Q110,{y0-sgn*70} 146,{y0-sgn*96}", 3, 0.45)
               + hi(f"M96,{y0-sgn*40} Q100,{y0-sgn*70} 122,{y0-sgn*90}", 3.5, 0.7))
    _bow_finish(i, "M156,26 Q90,70 92,128 Q90,186 156,230", lvl, boss, motif, 96, (156, 26, 156, 230), 12)
    i.raw("</g>")


# ---------------------------------------------------------------- staves
def _staff_group(i, s=1.0):
    i.raw(f'<g transform="rotate(35 128 128) translate(128 132) scale({s}) translate(-128 -128)">')


def _shaft(i, lvl, top=84):
    i.part(rrect(119, top, 18, 228 - top, 9), "wood", hi(f"M123,{top+20} L123,{top+60}", 4, 0.7, "#fff2dc"))
    gd = "".join(seam(f"M116,{y} L140,{y-2}", 3.2, 0.55) for y in (150, 164))
    i.part(rrect(116, 138, 24, 40, 9), "slate", gd)
    i.part(rrect(116, 212, 24, 18, 7), "cuDeep", "", sw=5)
    if lvl >= 2:
        i.part(rrect(112, top - 2, 32, 14, 7), "trim", "", sw=5)
    if lvl >= 4:
        i.part(rrect(114, top + 22, 28, 10, 5), "cuDeep", "", sw=4.5)


def staff_brazier(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    i.part("M128,10 Q150,30 146,50 Q144,62 128,62 Q112,62 110,50 Q106,32 128,10 Z", "stone", hi("M118,44 Q118,32 124,26", 3.5, 0.9, "#ffffff"))
    i.part("M98,54 L158,54 Q154,86 128,90 Q102,86 98,54 Z", "cu", hi("M106,60 Q110,74 120,80", 4, 0.85) + seam("M102,64 L154,64", 3, 0.5))
    if boss:
        for x, a in ((98, -60), (158, 60), (128, 0)):
            spike(i, x, 56 if x != 128 else 52, a, 14, 6)
    M.emblem(i, motif, 128, 72, 0.42, "stone")
    i.raw("</g>")


def staff_crook(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    strk(i, "M128,90 L128,52 Q128,22 154,22 Q180,24 178,48 Q176,64 160,64", "wood", 16, 0.5)
    i.raw(f'<path d="M160,64 L160,76" stroke="{OUTLINE}" stroke-width="4" fill="none"/>')
    i.part(ellipse(160, 88, 11, 14), "stone", hi("M155,82 L157,78", 2.5, 0.9, "#ffffff"), sw=5)
    i.part(rrect(150, 72, 20, 8, 4), "cu", "", sw=4)
    if boss:
        for x, y, a in ((134, 22, -20), (176, 30, 40), (120, 60, -90)):
            spike(i, x, y, a, 12, 6)
    M.emblem(i, motif, 128, 110, 0.45, "stone")
    i.raw("</g>")


def staff_cage(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    i.part(circle(128, 48, 20), "stone", M_stone_hi(128, 48, 20))
    strk(i, "M128,22 Q160,24 158,48 Q156,74 128,76 Q100,74 98,48 Q96,24 128,22", "cu", 5)
    strk(i, "M128,18 L128,80", "cu", 4)
    if boss:
        for x, y, a in ((128, 18, 0), (100, 28, -45), (156, 28, 45)):
            spike(i, x, y, a, 14, 6)
    M.emblem(i, motif, 128, 104, 0.42, "stone")
    i.raw("</g>")


def M_stone_hi(cx, cy, r):
    return hi(f"M{cx-r*0.55:.1f},{cy-r*0.2:.1f} Q{cx-r*0.45:.1f},{cy-r*0.55:.1f} {cx-r*0.1:.1f},{cy-r*0.62:.1f}", 4, 0.9, "#ffffff")


def staff_crescent(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    i.part(circle(128, 44, 14), "stone", M_stone_hi(128, 44, 14))
    i.part("M96,22 Q92,78 128,84 Q164,78 160,22 Q152,64 128,66 Q104,64 96,22 Z", "cu", hi("M100,36 Q102,58 116,64", 4, 0.85))
    if boss:
        for x, y, a in ((96, 22, -20), (160, 22, 20), (128, 84, 180)):
            spike(i, x, y, a, 14, 6)
    M.emblem(i, motif, 128, 110, 0.42, "stone")
    i.raw("</g>")


def staff_crystal(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    for a, h in ((-24, 0.7), (24, 0.7), (0, 1.0)):
        i.raw(f'<g transform="rotate({a} 128 84)">')
        i.part(f"M128,{84-70*h:.0f} L{140},{84-48*h:.0f} L136,84 L120,84 L{116},{84-48*h:.0f} Z", "stone",
               seam(f"M128,{84-64*h:.0f} L128,82", 2, 0.35) + hi(f"M121,{84-44*h:.0f} L125,{84-60*h:.0f}", 3, 0.9, "#ffffff"), sw=5)
        i.raw("</g>")
    i.part(rrect(110, 80, 36, 14, 7), "cu", "", sw=5)
    if boss:
        for x, a in ((106, -70), (150, 70)):
            spike(i, x, 70, a, 14, 6)
    M.emblem(i, motif, 128, 110, 0.42, "stone")
    i.raw("</g>")


def staff_branch(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    strk(i, "M128,90 L128,50 M128,70 Q110,58 100,30 M128,62 Q148,48 156,24", "wood", 10, 0.5)
    i.part(circle(128, 42, 12), "stone", M_stone_hi(128, 42, 12))
    for x, y, a in ((100, 30, -120), (156, 24, -60), (112, 60, 200)):
        i.raw(f'<g transform="translate({x} {y}) rotate({a})">')
        i.part("M0,0 Q10,-8 20,0 Q10,8 0,0 Z", "moss" if "moss" in i.st.palette else "cuDeep", "", sw=4)
        i.raw("</g>")
    if boss:
        for x, y, a in ((100, 30, -30), (156, 24, 30)):
            spike(i, x, y, a, 12, 5)
    M.emblem(i, motif, 128, 110, 0.42, "stone")
    i.raw("</g>")


def staff_spire(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    i.part("M120,30 Q128,0 136,30 Z", "cu", "", sw=5)
    i.part(rrect(114, 28, 28, 18, 7), "cuDeep", "", sw=5)
    i.part(rrect(108, 44, 40, 22, 9), "cu", hi("M114,50 L126,50", 3.5, 0.8), sw=5.5)
    i.part(rrect(102, 64, 52, 22, 10), "cuDeep", seam("M112,64 L112,86 M128,64 L128,86 M144,64 L144,86", 3, 0.5), sw=5.5)
    i.gem(128, 55, 6)
    if boss:
        for x, a in ((102, -80), (154, 80), (108, -60), (148, 60)):
            spike(i, x, 70 if abs(a) == 80 else 48, a, 14, 6)
    M.emblem(i, motif, 128, 112, 0.42, "stone")
    i.raw("</g>")


def staff_trident(i, lvl, boss, motif):
    _staff_group(i)
    _shaft(i, lvl)
    i.part("M100,80 Q96,40 104,20 Q110,40 112,64 L144,64 Q146,40 152,20 Q160,40 156,80 Z", "cu",
           hi("M104,30 L104,60", 3.5, 0.8))
    i.part("M120,66 L120,24 Q128,0 136,24 L136,66 Z", "cu", hi("M125,24 L125,50", 3.5, 0.8))
    i.part(circle(128, 74, 9), "stone", "", sw=4.5)
    if boss:
        for x, a in ((96, -70), (160, 70)):
            spike(i, x, 70, a, 14, 6)
    M.emblem(i, motif, 128, 110, 0.42, "stone")
    i.raw("</g>")


# ---------------------------------------------------------------- shields
def _shield_common(i, outer, inner, lvl, boss, motif, boss_xy=(128, 120), studs=()):
    i.part(outer, "trim", hi("M60,66 Q90,56 120,50", 6, 0.8))
    det = f'<path d="M128,20 L128,236" fill="none" stroke="URL(cu)" stroke-width="20"/>' + seam("M118,20 L118,236") + seam("M138,20 L138,236")
    if lvl >= 3:
        det += f'<path d="M20,{boss_xy[1]} L236,{boss_xy[1]}" fill="none" stroke="URL(cu)" stroke-width="18"/>'
    det += hi("M80,80 Q78,110 86,140", 6, 0.55, "#f0e8dc")
    i.part(inner, "slate", det, sw=6)
    if lvl >= 5:
        i.part(circle(*boss_xy, 34), "cuDeep", "", sw=5.5)
    i.part(circle(*boss_xy, 25), "cu", shadow(f"M{boss_xy[0]+8},{boss_xy[1]-18} Q{boss_xy[0]+28},{boss_xy[1]} {boss_xy[0]},{boss_xy[1]+24} Z", 0.2), sw=6)
    M.emblem(i, motif, boss_xy[0], boss_xy[1], 0.9, "stone")
    for x, y in studs[: 3 + lvl]:
        i.rivet(x, y, 5)


def shield_round(i, lvl, boss, motif):
    studs = [(128 + 82 * math.cos(math.radians(a)), 128 + 82 * math.sin(math.radians(a))) for a in range(-90, 270, 36)]
    if boss:
        behind(i, lambda: [spike(i, 128 + 90 * math.cos(math.radians(a)), 128 + 90 * math.sin(math.radians(a)), a + 90, 20, 9)
                           for a in range(-90, 270, 45)])
    _shield_common(i, circle(128, 128, 92), circle(128, 128, 70), lvl, boss, motif, (128, 128), studs)


def shield_kite(i, lvl, boss, motif):
    outer = "M128,20 Q200,26 206,78 Q204,158 128,238 Q52,158 50,78 Q56,26 128,20 Z"
    inner = "M128,40 Q182,44 186,82 Q184,148 128,212 Q72,148 70,82 Q74,44 128,40 Z"
    if boss:
        behind(i, lambda: [spike(i, x, y, a, 22, 9) for x, y, a in ((64, 34, -45), (192, 34, 45), (42, 90, -90), (214, 90, 90))])
    _shield_common(i, outer, inner, lvl, boss, motif, (128, 108), [(128, 30), (60, 76), (196, 76), (128, 226), (84, 172), (172, 172), (52, 110), (204, 110)])


def shield_tower(i, lvl, boss, motif):
    outer = "M68,30 Q128,14 188,30 Q200,34 200,48 L200,196 Q200,222 128,238 Q56,222 56,196 L56,48 Q56,34 68,30 Z"
    inner = "M78,48 Q128,36 178,48 L180,190 Q180,210 128,220 Q76,210 76,190 Z"
    if boss:
        behind(i, lambda: [spike(i, x, y, a, 22, 9) for x, y, a in ((70, 28, -30), (186, 28, 30), (128, 18, 0), (52, 130, -90), (204, 130, 90))])
    _shield_common(i, outer, inner, lvl, boss, motif, (128, 124), [(66, 44), (190, 44), (66, 196), (190, 196), (66, 120), (190, 120), (128, 30), (128, 228)])


# ---------------------------------------------------------------- helms
def helm_great(i, lvl, boss, motif):
    if boss:
        behind(i, lambda: [spike(i, x, y, a, 24, 9) for x, y, a in ((70, 54, -40), (186, 54, 40), (128, 34, 0))])
    shell = "M58,204 L58,84 Q58,40 128,36 Q198,40 198,84 L198,204 Q198,218 184,218 L72,218 Q58,218 58,204 Z"
    det = (shadow("M160,44 Q198,60 198,100 L198,218 L160,218 Z", 0.18) + seam("M128,40 L128,214", 4, 0.45)
           + hi("M74,80 Q80,54 110,44", 7) + band("M40,104 L216,104 L216,126 L40,126 Z", "void", 5)
           + seam("M58,150 L198,150", 3.5, 0.5))
    if lvl >= 2:
        det += "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="URL(void)"/>' for x in (140, 152, 164, 176) for y in (166, 180))
    i.part(shell, "cu", det)
    i.part(rrect(52, 196, 152, 22, 10), "trim", hi("M62,202 L100,202", 4, 0.8))
    if lvl >= 3:
        for x in (74, 182):
            i.rivet(x, 115, 5)
    M.emblem(i, motif, 92, 168, 0.75, "stone")
    if lvl >= 5 or boss:
        for x in (96, 160):
            i.part(ellipse(x, 115, 9, 4), "stone", "", sw=3, sheen=False)


def helm_crested(i, lvl, boss, motif):
    import equipment_metal_ladder as L
    crest = "M100,46 Q110,6 150,8 Q190,12 204,40 Q180,32 164,40 Q146,30 130,52 Z"
    i.part(crest, "cloth" if "cloth" in i.st.palette else "stone", seam("M118,36 Q140,16 176,20", 3, 0.4) + hi("M118,30 Q132,16 150,14", 4, 0.8, "#ffffff"), sw=6)
    L.helm(i, 9)
    M.emblem(i, motif, 128, 92, 0.9, "stone")


def helm_horned(i, lvl, boss, motif):
    import equipment_metal_ladder as L
    for f in (-1, 1):
        x0 = 128 + f * 66
        d = (f"M{x0},{120} Q{x0+f*40},{110} {x0+f*46},{70} Q{x0+f*48},{44} {x0+f*30},{24} "
             f"Q{x0+f*30},{50} {x0+f*22},{70} Q{x0+f*14},{92} {x0-f*4},{96} Z")
        i.part(d, "bone", seam(f"M{x0+f*20},{100} L{x0+f*28},{92} M{x0+f*30},{80} L{x0+f*38},{76}", 2.5, 0.45), sw=6)
    L.helm(i, 9)
    M.emblem(i, motif, 128, 92, 0.9, "stone")


# ---------------------------------------------------------------- generic boss spikes for other slots
BOSS_SPIKES = {
    "chest": [(44, 70, -60), (58, 52, -30), (212, 70, 60), (198, 52, 30)],
    "legs": [(92, 140, 0), (164, 140, 0)],
    "gloves": [(100, 96, -10), (128, 92, 0), (156, 96, 10)],
    "boots": [(160, 152, 70), (150, 60, 30)],
    "helm": [(84, 50, -30), (172, 50, 30), (128, 36, 0)],
    "amulet": [],
    "ring": [],
    "earring": [],
    "shield": [],
}


def boss_spikes(i, slot):
    pts = BOSS_SPIKES.get(slot, [])
    if not pts:
        return
    if slot == "gloves":
        i.raw('<g transform="rotate(-8 128 140)">')
        for x, y, a in pts:
            spike(i, x, y, a, 18, 7)
        i.raw("</g>")
        return
    behind(i, lambda: [spike(i, x, y, a, 22, 9) for x, y, a in pts])


def spiked_halo(i, cx, cy, r, n=10):
    behind(i, lambda: [spike(i, cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n),
                             math.degrees(2 * math.pi * k / n) + 90, 16, 7) for k in range(n)])


def aura(i, r=108, col="#2a1030", op=0.2, n=11, rim=None):
    """Jagged dark halo behind boss items: a heavy, oppressive presence with a faint ominous rim."""
    def star(rr, inner, rot):
        pts = []
        for k in range(2 * n):
            ang = math.pi * k / n + rot
            rad = rr if k % 2 == 0 else rr * inner
            pts.append(f"{128 + rad * math.cos(ang):.1f},{128 + rad * math.sin(ang):.1f}")
        return "M" + " L".join(pts) + " Z"
    rim_svg = (f'<path d="{star(r, 0.74, -math.pi / 2)}" fill="none" stroke="{rim}" stroke-opacity="0.45" '
               f'stroke-width="4" stroke-linejoin="round"/>') if rim else ""
    i.body.insert(0, f'<path d="{star(r, 0.74, -math.pi / 2)}" fill="{col}" fill-opacity="{op}" stroke="{col}" '
                     f'stroke-opacity="{op}" stroke-width="8" stroke-linejoin="round"/>{rim_svg}'
                     f'<path d="{star(r * 0.78, 0.8, -math.pi / 2 + math.pi / n)}" fill="{col}" fill-opacity="{op}"/>'
                     f'<circle cx="128" cy="128" r="{r * 0.52:.1f}" fill="{col}" fill-opacity="{op}"/>')


# ---------------------------------------------------------------- registry and selection
WEAPONS = {
    "sword": {"saber": sword_saber, "gladius": sword_gladius, "rapier": sword_rapier, "falchion": sword_falchion,
              "scimitar": sword_scimitar, "greatsword": sword_greatsword, "flamberge": sword_flamberge},
    "dagger": {"stiletto": dagger_stiletto, "kukri": dagger_kukri, "sickle": dagger_sickle, "kris": dagger_kris,
               "parrying": dagger_parrying},
    "axe": {"double": axe_double, "crescent": axe_crescent, "bearded": axe_bearded, "cleaver": axe_cleaver,
            "halberd": axe_halberd},
    "bow": {"longbow": bow_longbow, "recurve": bow_recurve, "lyre": bow_lyre, "bone": bow_bone, "wing": bow_wing},
    "staff": {"brazier": staff_brazier, "crook": staff_crook, "cage": staff_cage, "crescent": staff_crescent,
              "crystal": staff_crystal, "branch": staff_branch, "spire": staff_spire, "trident": staff_trident},
    "shield": {"round": shield_round, "kite": shield_kite, "tower": shield_tower},
    "helm": {"great": helm_great, "crested": helm_crested, "horned": helm_horned},
}
BOSS_ONLY = {"greatsword", "flamberge"}
# Shapes that reach further than the base silhouette are drawn a little smaller to keep a 7 px margin.
FIT = {"scimitar": 0.88, "crescent": 0.88, "bearded": 0.88, "crested": 0.9, "horned": 0.94, "branch": 0.95,
       "halberd": 0.95, "tower": 0.96, "kite": 0.96}
NAME_VARIANT = [
    ("sabre", "saber"), ("saber", "saber"), ("razor", "falchion"), ("executioner", "greatsword"),
    ("fang", "scimitar"), ("claw", "scimitar"), ("needle", "rapier"), ("marginalia", "rapier"), ("crownblade", "longbow"),
    ("stiletto", "stiletto"), ("spike", "stiletto"), ("knife", "kukri"), ("sickle", "sickle"), ("dread", "kris"),
    ("dirk", "parrying"), ("howl", "kukri"), ("testament", "kris"), ("prayer", "parrying"),
    ("maw", "double"), ("splitter", "double"), ("reap", "crescent"), ("moon", "crescent"), ("thorn", "bearded"),
    ("librarian", "cleaver"), ("whiteout", "bearded"), ("herald", "halberd"), ("joke", "cleaver"), ("bell", "bearded"),
    ("varkhoss", "double"), ("last light", "halberd"), ("cinder", "double"),
    ("longbow", "longbow"), ("hymn", "lyre"), ("choir", "lyre"), ("echo", "lyre"), ("bone", "bone"), ("star", "wing"),
    ("frost", "recurve"), ("promise", "lyre"), ("horizon", "recurve"), ("coil", "wing"),
    ("rod", "spire"), ("coral", "branch"), ("rot", "crook"), ("tempest", "cage"), ("obsidian", "crystal"),
    ("mausoleum", "crook"), ("ironbark", "branch"), ("prism", "crystal"), ("citadel", "spire"), ("eclipse", "crescent"),
    ("flame", "brazier"), ("antler", "branch"), ("regent", "spire"), ("hunger", "trident"), ("root", "branch"),
    ("buckler", "round"), ("targe", "round"), ("bulwark", "tower"), ("tome", "tower"), ("wall", "tower"),
    ("skull", "horned"), ("horn", "horned"), ("tooth", "horned"), ("kelpcrown", "crested"), ("vellum", "crested"),
    ("glint", "crested"), ("riftstalker", "great"), ("slagshell", "great"),
]


def pick_variant(slot, name, boss):
    opts = WEAPONS.get(slot)
    if not opts:
        return None
    low = name.lower()
    for key, var in NAME_VARIANT:
        if key in low and var in opts and (boss or var not in BOSS_ONLY):
            return var
    if boss and slot == "sword":
        return "greatsword" if sum(map(ord, name)) % 2 else "flamberge"
    pool = [v for v in opts if boss or v not in BOSS_ONLY]
    return pool[sum(map(ord, name)) % len(pool)]
