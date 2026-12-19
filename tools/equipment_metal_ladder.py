#!/usr/bin/env python3
"""Soft storybook metal equipment ladder: tiers 1-10 x 7 slots.

Writes the canonical SVG masters for gear_{sword,shield,helm,chest,legs,gloves,boots}_01..10
into docs/art/equipment/svg/ (same IDs and filenames, so no remapping is needed), then run
`npm run art:sync` in ad-frontend.

Each tier recolours the set to its ore and adds one small cumulative detail; tier 10 is
capped (no glow, wings, horns, crowns or large gems) so higher-tier gear still reads stronger.

Usage (from ad-system root):
  python3 tools/equipment_metal_ladder.py              # write masters
  python3 tools/equipment_metal_ladder.py --preview P  # also write a review sheet SVG to P
"""
import argparse
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG_DIR = os.path.join(ROOT, "docs/art/equipment/svg")
CATALOGUE = os.path.join(ROOT, "data/content/equipment.json")

SLOTS = ["sword", "axe", "dagger", "bow", "staff", "shield", "helm", "chest", "legs", "gloves", "boots",
         "amulet", "ring", "earring"]
TIERS = range(1, 21)

OUTLINE = "#6b2a35"
SW = 7

SLATE = ("#8f93b8", "#6c7099", "#4f5178")
OXBLOOD = ("#c06a62", "#94434a", "#6a2b33")
IVORY = ("#fbf1df", "#f0dccb", "#dcb3ab")
VOID = ("#4a3a55", "#3a2c46", "#2b2036")
GEM = ("#f2b5bd", "#c97a8a", "#8f4a5e")
EMBER = ("#f3ac62", "#d9783a", "#a8502a")

# metal (light, mid, dark), deep metal, highlight colour, strap colours — from the ore bar icons
METALS = {
    1: (("#eeaa82", "#c97650", "#9a4f37"), ("#cf855d", "#a85a3d", "#7d3d2d"), "#ffe2c8", SLATE),     # Copper
    2: (("#eef1e6", "#bcc2bf", "#899a99"), ("#aeb7b2", "#8c9b99", "#687872"), "#fdfff5", SLATE),     # Tin
    3: (("#c3c9ce", "#8a9299", "#626e7c"), ("#949ca4", "#6d7783", "#4c5562"), "#f0f3f1", OXBLOOD),   # Iron
    4: (("#aaa3a3", "#6e6976", "#484856"), ("#807986", "#58535f", "#3a3946"), "#e3dbd6", SLATE),     # Coalstone
    5: (("#fdfefd", "#d3d8da", "#929fae"), ("#c9d0d7", "#a3adb9", "#7a8696"), "#ffffff", SLATE),     # Silver
    6: (("#ffe6a8", "#d6a74e", "#ab743e"), ("#dca553", "#b5823a", "#8a5a2c"), "#fff5d6", SLATE),     # Gold
    7: (("#bccfe8", "#667cba", "#414e83"), ("#7d91c9", "#55679f", "#36416e"), "#e8effa", OXBLOOD),   # Cobalt
    8: (("#e2e7d5", "#abb8a7", "#788b7f"), ("#a6b3a2", "#86958a", "#62726a"), "#f6f8ee", SLATE),     # Nickel
    9: (("#a6b0af", "#555a61", "#363e48"), ("#737a80", "#474c54", "#2c323a"), "#dde3e2", OXBLOOD),   # Chromite
    10: (("#f2f5ee", "#c8d4d7", "#859da5"), ("#b8c7cc", "#93a8ae", "#6c838b"), "#ffffff", SLATE),   # Titanium
    # tiers 11-20: fantasy metals; each also carries a signature emblem (TIER_MOTIF)
    11: (("#f2f8f4", "#bddbe1", "#7fa6b2"), ("#a6c8d2", "#86aebb", "#5e8796"), "#ffffff", SLATE),    # Mithril
    12: (("#a8d8c0", "#4f8f78", "#2e5a4c"), ("#6aa892", "#3e7462", "#244a3e"), "#e4f6ec", OXBLOOD),  # Adamant
    13: (("#eceaf8", "#aeaccf", "#706e98"), ("#b4b2d4", "#8e8cb4", "#5c5a82"), "#ffffff", OXBLOOD),  # Mooniron
    14: (("#ffe9ae", "#f0b04a", "#b8702c"), ("#f2b860", "#d08a36", "#9a5a24"), "#fff6dc", SLATE),    # Sunsteel
    15: (("#a492c0", "#54447a", "#2c2244"), ("#7a68a0", "#4a3a6c", "#2a2040"), "#e8dcfa", OXBLOOD),  # Voidiron
    16: (("#c0cef6", "#5c70c4", "#2e3a7c"), ("#8496d8", "#4a5aa4", "#2a346a"), "#eef2ff", OXBLOOD),  # Astralite
    17: (("#f6a898", "#c44e40", "#7c2428"), ("#d86a5a", "#a03a34", "#661e22"), "#ffe4de", SLATE),    # Dragonite
    18: (("#fffcf2", "#ece0c4", "#bca67c"), ("#e4d4ac", "#c8b07e", "#94784c"), "#ffffff", SLATE),    # Godglass
    19: (("#d0f8f2", "#62cac4", "#2a7e86"), ("#8ad8d2", "#44a8a8", "#26686e"), "#f0fffc", OXBLOOD),  # Aetherium
    20: (("#e2f4b4", "#86bc52", "#406e2e"), ("#e6c060", "#b88a34", "#7e5a22"), "#f8ffe8", OXBLOOD),  # Worldheart
}

TIER_MOTIF = {11: "leafswoosh", 12: "chevron", 13: "crescent", 14: "sun", 15: "voideye", 16: "star",
              17: "claws", 18: "arch", 19: "swirl", 20: "tree"}


# wood (light, mid, dark) for bows/staves, from the log icons
WOODS = {
    1: ("#e8d2a2", "#c4a06e", "#8e6c48"),   # Willow
    2: ("#f6eacf", "#dcc7a4", "#a8906f"),   # Birch
    3: ("#f0c58a", "#cf9a5e", "#9e6950"),   # Pine
    4: ("#d9b07c", "#a9825a", "#705448"),   # Oak
    5: ("#f4ca94", "#d79a62", "#a86a48"),   # Maple
    6: ("#e9dab9", "#b8ab90", "#857a66"),   # Ash
    7: ("#eab186", "#b8705a", "#7e4538"),   # Cedar
    8: ("#c69c74", "#8a6248", "#563c30"),   # Walnut
    9: ("#efc492", "#c0805c", "#8a4a3c"),   # Yew
    10: ("#c8bd97", "#7e7e70", "#4f5048"),  # Ironwood
    11: ("#f8cc78", "#d08a2e", "#8a5418"),  # Amberwood
    12: ("#dcc4b0", "#9a7a8e", "#5e4458"),  # Witchhazel
    13: ("#ecebf6", "#b6b6ce", "#7a7a98"),  # Moonwillow
    14: ("#ffdc96", "#e09a40", "#a0602a"),  # Sunwood
    15: ("#9484aa", "#4c3e62", "#281e38"),  # Voidroot
    16: ("#c6cdea", "#7282b8", "#3c4478"),  # Starbough
    17: ("#e6987a", "#a24a3a", "#602420"),  # Dragonwood
    18: ("#fff6e0", "#e2cea2", "#a89068"),  # Godroot
    19: ("#ccf2ea", "#72c0b8", "#3a7c7c"),  # Aetherbloom
    20: ("#cce4a0", "#7a9e4a", "#4a6a2c"),  # Worldtree
}
# gem stones for jewellery and staff heads, from the gem icons
GEMS = {
    1: ("#f8faf6", "#d8dcd6", "#a2b1b6"),   # Quartz
    2: ("#f3d6b8", "#b78b71", "#886760"),   # Agate
    3: ("#e3ab84", "#aa6952", "#784a40"),   # Jasper
    4: ("#f5aa7c", "#ce754c", "#974a30"),   # Carnelian
    5: ("#fce38e", "#e0a838", "#ac7c30"),   # Citrine
    6: ("#e47c94", "#a9455a", "#6e2a3c"),   # Garnet
    7: ("#dfc8e8", "#9a7bb3", "#69547e"),   # Amethyst
    8: ("#d8f0e8", "#7bbac1", "#4d8c9a"),   # Aquamarine
    9: ("#b4cfea", "#577eae", "#35477d"),   # Sapphire
    10: ("#f3949e", "#c65b64", "#83303c"),  # Ruby
    11: ("#ffdc90", "#e8a030", "#a86418"),  # Amber
    12: ("#fbf4ff", "#d4cbea", "#9aa6c8"),  # Opal
    13: ("#f6f6ff", "#c8cce8", "#8890b8"),  # Moonstone
    14: ("#ffd4a4", "#f08a40", "#b0502a"),  # Sunstone
    15: ("#9a8ab8", "#3e3056", "#1c1630"),  # Void Obsidian
    16: ("#cce2ff", "#6a9ae0", "#3a5aa8"),  # Astral Beryl
    17: ("#ffa090", "#d0403a", "#801c24"),  # Dragon Garnet
    18: ("#ffffff", "#f2ead8", "#c8b898"),  # Divine Prism
    19: ("#d4fff8", "#6ad8d0", "#2a8a90"),  # Aether Crystal
    20: ("#f2fff2", "#b8f0c8", "#68b088"),  # Worldheart Diamond
}


class Style:
    def __init__(self, tier, overrides=None, hi=None):
        self.t = tier
        cu, deep, hi, strap = METALS[tier]
        self.palette = {"cu": cu, "cuDeep": deep, "slate": strap, "ivory": IVORY, "void": VOID,
                        "gem": GEM, "trim": EMBER if tier == 4 else deep}
        self.hi = hi
        self.hi_strap = "#c9cbe4" if strap is SLATE else "#f0b8ae"
        self.palette["wood"] = WOODS[tier]
        self.palette["stone"] = GEMS[tier]
        self.palette.update(overrides or {})
        if hi:
            self.hi = hi


def defs(p, st, used=None):
    out = []
    for k, (a, b, c) in st.palette.items():
        if used is not None and f"url(#{p}{k})" not in used:
            continue
        out.append(
            f'<linearGradient id="{p}{k}" x1="0.15" y1="0" x2="0.85" y2="1">'
            f'<stop offset="0" stop-color="{a}"/><stop offset="0.5" stop-color="{b}"/>'
            f'<stop offset="1" stop-color="{c}"/></linearGradient>')
    out.append(
        f'<linearGradient id="{p}sheen" x1="0" y1="0" x2="0.75" y2="0.85">'
        '<stop offset="0" stop-color="#fff6ea" stop-opacity="0.5"/>'
        '<stop offset="0.45" stop-color="#fff6ea" stop-opacity="0.1"/>'
        '<stop offset="0.6" stop-color="#fff6ea" stop-opacity="0"/></linearGradient>')
    out.append(
        f'<linearGradient id="{p}shade" x1="0.2" y1="0.1" x2="0.95" y2="1">'
        '<stop offset="0.5" stop-color="#4a1a28" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#4a1a28" stop-opacity="0.38"/></linearGradient>')
    return "<defs>" + "".join(out) + "</defs>"


class Icon:
    def __init__(self, p, st):
        self.p, self.st, self.n, self.body = p, st, 0, []

    def sub(self, s):
        return s.replace("URL(", f"url(#{self.p}").replace("HI", self.st.hi)

    def part(self, d, kind="cu", details="", sw=SW, sheen=True):
        p = self.p
        self.n += 1
        cid = f"{p}c{self.n}"
        inner = (f'<path d="{d}" fill="url(#{p}sheen)"/>' if sheen else "")
        inner += f'<path d="{d}" fill="url(#{p}shade)"/>' + self.sub(details)
        self.body.append(
            f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="url(#{p}{kind})"/>'
            f'<g clip-path="url(#{cid})">{inner}</g>'
            f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="{sw}"/>')

    def raw(self, s):
        self.body.append(self.sub(s))

    def rivet(self, cx, cy, r=6, kind="cu"):
        self.part(circle(cx, cy, r), kind, hi(f"M{cx-r*0.45:.1f},{cy-r*0.35:.1f} L{cx-r*0.15:.1f},{cy-r*0.55:.1f}", 2.5),
                  sw=3.5, sheen=False)

    def gem(self, cx, cy, r=9):
        self.part(circle(cx, cy, r), "gem", hi(f"M{cx-r*0.5:.1f},{cy-r*0.3:.1f} L{cx-r*0.2:.1f},{cy-r*0.55:.1f}", 3, 0.9, "#fff0f2"),
                  sw=5, sheen=False)

    def render(self, scale):
        s = (f'<g stroke-linecap="round" stroke-linejoin="round" '
             f'transform="translate(128 128) scale({scale:.3f}) translate(-128 -128)">')
        body = "".join(self.body)
        return defs(self.p, self.st, body) + s + body + "</g>"


def rrect(x, y, w, h, r):
    return (f"M{x+r},{y} H{x+w-r} Q{x+w},{y} {x+w},{y+r} V{y+h-r} Q{x+w},{y+h} {x+w-r},{y+h} "
            f"H{x+r} Q{x},{y+h} {x},{y+h-r} V{y+r} Q{x},{y} {x+r},{y} Z")


def ellipse(cx, cy, rx, ry):
    return f"M{cx-rx},{cy} A{rx},{ry} 0 1 0 {cx+rx},{cy} A{rx},{ry} 0 1 0 {cx-rx},{cy} Z"


def circle(cx, cy, r):
    return ellipse(cx, cy, r, r)


def hi(d, w=7, op=0.9, col="HI"):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}"/>'


def seam(d, w=4.5, op=0.75):
    return f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="{w}" stroke-opacity="{op}"/>'


def shadow(d, op=0.22):
    return f'<path d="{d}" fill="#4a1a28" fill-opacity="{op}"/>'


def band(d, kind="trim", w=5):
    return f'<path d="{d}" fill="URL({kind})" stroke="{OUTLINE}" stroke-width="{w}"/>'


def wave(x0, x1, y, amp=6, n=6, sag=10):
    """Scalloped seam from x0 to x1, sagging in the middle."""
    step = (x1 - x0) / n
    d = f"M{x0},{y}"
    for k in range(n):
        xa, xb = x0 + k * step, x0 + (k + 1) * step
        mid = (xa + xb) / 2
        ya = y + sag * (1 - ((xa - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
        yb = y + sag * (1 - ((xb - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
        d += f" Q{mid:.1f},{(ya + yb) / 2 + amp:.1f} {xb:.1f},{yb:.1f}"
    return d


# ---------------------------------------------------------------- sword
def sword(i, t):
    tip = 2 if t >= 10 else 12
    i.raw('<g transform="rotate(45 128 128) translate(128 132) scale(1.08) translate(-128 -128)">')
    blade = f"M106,150 L106,{tip+40} Q106,{tip+16} 128,{tip} Q150,{tip+16} 150,{tip+40} L150,150 Z"
    det = shadow(f"M131,{tip+10} Q150,{tip+20} 150,{tip+42} L150,152 L131,152 Z", 0.25)
    det += (seam(f"M123,{tip+30} L123,138", 4, 0.5) + seam(f"M133,{tip+30} L133,138", 4, 0.5)) if t >= 3 \
        else seam(f"M128,{tip+28} L128,138", 5, 0.55)
    if t >= 9:
        det += hi(f"M128,{tip+18} L128,{tip+28}", 3.5, 0.8)
    det += hi(f"M116,{tip+36} Q116,{tip+22} 124,{tip+12}", 6) + hi(f"M115,{tip+52} L115,134", 5, 0.7)
    i.part(blade, "cu", det)
    if t >= 7:
        i.part(rrect(102, 136, 52, 16, 7), "cuDeep", hi("M108,141 L122,141", 3.5, 0.8), sw=5.5)
    grip = rrect(115, 166, 26, 46, 9)
    gd = seam("M115,180 L141,175", 3.5, 0.6) + seam("M115,193 L141,188", 3.5, 0.6) + seam("M115,206 L141,201", 3.5, 0.6)
    if t >= 10:
        gd += seam("M115,173 L141,168", 3, 0.45) + seam("M115,187 L141,182", 3, 0.45) + seam("M115,200 L141,195", 3, 0.45)
    i.part(grip, "slate", gd)
    th = 4 if t >= 4 else 0
    if t >= 5:   # upswept guard
        guard = (f"M64,{138-th} Q74,{150-th} 128,{148-th} Q182,{150-th} 192,{138-th} Q206,{152} 190,{170+th/2} "
                 f"Q128,{164+th} 66,{170+th/2} Q50,152 64,{138-th} Z")
    else:
        guard = (f"M70,{150-th} Q128,{136-th} 186,{150-th} Q200,161 186,{174+th/2} Q128,{162+th} 70,{174+th/2} "
                 f"Q56,161 70,{150-th} Z")
    i.part(guard, "trim", hi(f"M74,{155-th} Q100,{147-th} 118,{145-th}", 5, 0.85))
    if t >= 9:
        for cx in (60, 196):
            i.part(circle(cx, 150, 8), "cuDeep", "", sw=5, sheen=False)
    if t >= 2:
        i.rivet(82, 160, 5)
        i.rivet(174, 160, 5)
    if t >= 6:
        i.gem(128, 156, 11)
    else:
        i.part(circle(128, 156, 11), "slate", hi("M122,151 L125,149", 3, 0.9, i.st.hi_strap), sw=5)
    pd = hi("M120,221 Q124,217 129,217", 4.5)
    if t >= 8:
        pd += seam(ellipse(128, 228, 9, 9), 3.5, 0.55)
    i.part(circle(128, 228, 15), "cu", pd)
    if t >= 6:
        i.gem(128, 228, 6)
    i.raw("</g>")


# ---------------------------------------------------------------- helm
def helm(i, t):
    if t >= 10:   # short plume behind the crest
        i.part("M134,46 C146,18 180,14 196,32 C180,30 166,38 156,60 Z", "ivory",
               hi("M148,32 Q162,22 178,21", 4, 0.9, "#fffaf0"), sw=6)
    if t >= 9:    # rounded crest ridge
        i.part("M112,58 C108,30 118,20 128,20 C138,20 148,30 144,58 Z", "cuDeep",
               hi("M120,36 Q122,27 128,25", 4, 0.8), sw=6)
    i.part(rrect(100, 146, 56, 64, 16), "void", sw=SW, sheen=False)
    shell = ("M54,154 C50,90 84,38 128,38 C172,38 206,90 202,154 L202,190 Q202,214 180,214 "
             "L168,214 Q150,214 150,196 L150,160 Q128,156 106,160 L106,196 Q106,214 88,214 "
             "L76,214 Q54,214 54,190 Z")
    bt = 6 if t >= 4 else 0
    bandd = f"M40,{138-bt} Q128,{118-bt} 216,{138-bt} L216,170 Q128,150 40,170 Z"
    det = (shadow("M150,166 L150,196 Q150,214 168,214 L202,214 L202,160 Z", 0.18)
           + shadow("M168,60 Q200,100 198,140 L182,138 Q182,96 160,62 Z", 0.18))
    if t >= 7:
        det += band("M86,70 Q128,30 170,70 Q128,58 86,70 Z", "cuDeep", 4.5)
    if t >= 3:
        det += seam("M62,104 Q128,84 194,104", 4, 0.6)
    if t >= 5:
        det += seam("M100,58 Q90,90 92,124", 3.5, 0.5) + seam("M156,58 Q166,90 164,124", 3.5, 0.5)
    det += (hi("M82,82 Q96,58 118,50", 8) + hi("M70,112 L72,102", 7, 0.8)
            + band(bandd, "trim") + hi(f"M62,{138-bt} Q90,{130-bt} 114,{128-bt}", 5, 0.7)
            + seam("M128,46 Q126,90 128,124", 4, 0.45) + hi("M120,52 Q118,88 120,118", 4, 0.55))
    if t >= 6:
        det += seam(wave(40, 216, 168, 5, 8, -16), 3.5, 0.6)
    i.part(shell, "cu", det)
    if t >= 5:   # cheek plates
        for x in (58, 154):
            i.part(rrect(x, 176, 44, 34, 13), "cuDeep", hi(f"M{x+8},{183} L{x+22},{182}", 3.5, 0.8), sw=5.5)
    nw = 4 if t >= 4 else 0
    i.part(rrect(118 - nw / 2, 132 - bt, 20 + nw, 66 + bt, 10), "cu", hi(f"M{124-nw/2},{140-bt} L{124-nw/2},170", 4.5))
    i.rivet(80, 150 - bt / 2, 6)
    i.rivet(176, 150 - bt / 2, 6)
    if t >= 2:
        i.rivet(102, 145 - bt / 2, 5)
        i.rivet(154, 145 - bt / 2, 5)
    if t >= 8:
        for x in (66, 176):
            i.rivet(x + 14, 200, 4.5)
    if t >= 6:
        i.gem(128, 136 - bt, 9)


# ---------------------------------------------------------------- chest
def chest(i, t):
    body = ("M68,54 Q98,48 106,60 Q128,80 150,60 Q158,48 188,54 Q216,60 216,90 Q194,104 192,136 "
            "Q192,160 200,178 Q198,204 168,214 Q128,228 88,214 Q58,204 56,178 Q64,160 64,136 "
            "Q62,104 40,90 Q40,60 68,54 Z")
    det = shadow("M130,92 Q150,90 170,100 Q184,120 184,150 Q186,176 196,186 L200,230 L130,230 Z", 0.16)
    if t >= 4:
        det += band("M40,180 Q128,204 216,180 L216,240 L40,240 Z", "trim", 5)
    det += seam("M128,92 Q130,140 128,214", 4.5, 0.5) + hi("M120,96 Q118,140 120,200", 4, 0.5)
    if t >= 3:
        det += seam("M62,154 Q128,174 194,154", 4, 0.6)
    if t >= 10:
        det += seam("M64,132 Q128,150 192,132", 3.5, 0.5)
    if t >= 5:
        det += seam("M100,96 Q92,130 100,150", 3.5, 0.5) + seam("M156,96 Q164,130 156,150", 3.5, 0.5)
    det += (seam(wave(56, 200, 172, 6, 8, 10), 5, 0.85) if t >= 6
            else seam("M58,176 Q128,200 198,176", 5, 0.85))
    det += (hi("M66,188 Q92,198 116,201", 4, 0.6)
            + hi("M56,74 Q70,62 92,60", 7) + hi("M78,110 Q74,128 78,146", 7, 0.75))
    i.part(body, "cu", det)
    collar = ("M98,54 Q128,82 158,54 Q168,70 156,84 Q128,106 100,84 Q88,70 98,54 Z" if t >= 9
              else "M102,58 Q128,84 154,58 Q162,70 154,80 Q128,102 102,80 Q94,70 102,58 Z")
    i.part(collar, "ivory", hi("M106,66 Q114,76 124,82", 4, 0.9, "#fffaf0"), sw=6)
    if t >= 7:   # pauldron lips replace the straps
        for d, h in (("M36,94 Q32,58 70,52 Q94,50 100,64 Q72,68 58,102 Z", "M44,80 Q50,62 70,58"),
                     ("M220,94 Q224,58 186,52 Q162,50 156,64 Q184,68 198,102 Z", "M200,60 Q208,62 212,70")):
            i.part(d, "cuDeep", hi(h, 4.5, 0.85), sw=6)
        if t >= 8:
            for x, y in ((62, 66), (78, 60), (194, 66), (178, 60)):
                i.rivet(x, y, 4)
    else:
        i.part(rrect(52, 64, 30, 18, 8), "slate", sw=5)
        i.part(rrect(174, 64, 30, 18, 8), "slate", sw=5)
        if t >= 2:
            i.rivet(67, 73, 4)
            i.rivet(189, 73, 4)
    i.rivet(92, 203, 5)
    i.rivet(164, 203, 5)
    if t >= 2:
        i.rivet(128, 210, 5)
    if t >= 6:
        i.gem(128, 112, 9)


# ---------------------------------------------------------------- legs
def legs(i, t):
    pants = ("M68,62 L188,62 Q198,120 196,180 L194,206 Q194,220 180,220 L148,220 Q136,220 136,206 "
             "L133,120 Q128,108 123,120 L120,206 Q120,220 108,220 L76,220 Q62,220 62,206 L60,180 "
             "Q58,120 68,62 Z")
    det = shadow("M150,70 L192,70 Q200,130 196,220 L160,220 Z", 0.14)
    if t >= 4:
        det += band("M50,194 Q90,200 128,194 Q164,200 206,194 L206,230 L50,230 Z", "trim", 4.5)
    if t >= 6:
        det += seam(wave(60, 122, 110, 4, 4, 6), 4.5, 0.7) + seam(wave(134, 196, 110, 4, 4, 6), 4.5, 0.7)
    else:
        det += seam("M60,112 Q90,120 122,112", 4.5, 0.7) + seam("M134,112 Q164,120 196,112", 4.5, 0.7)
    det += seam("M60,194 Q90,200 121,194", 4.5, 0.7) + seam("M135,194 Q164,200 196,194", 4.5, 0.7)
    if t >= 3:
        det += seam("M92,174 L92,192", 4, 0.6) + seam("M164,174 L164,192", 4, 0.6)
    if t >= 5:
        det += seam("M84,76 Q80,92 84,106", 3.5, 0.5) + seam("M106,76 Q110,92 106,106", 3.5, 0.5)
        det += seam("M150,76 Q146,92 150,106", 3.5, 0.5) + seam("M172,76 Q176,92 172,106", 3.5, 0.5)
    if t >= 10:
        det += seam("M66,180 Q92,186 120,180", 3, 0.45) + seam("M136,180 Q164,186 194,180", 3, 0.45)
    det += hi("M72,80 L70,104", 7) + hi("M70,124 L70,140", 6, 0.7) + hi("M146,80 L146,100", 6, 0.7)
    i.part(pants, "cu", det)
    if t >= 7:   # hip tassets
        for d, h in (("M62,62 L124,62 L122,98 Q94,110 64,98 Z", "M70,72 L96,72"),
                     ("M132,62 L194,62 L192,98 Q162,110 134,98 Z", "M140,72 L164,72")):
            i.part(d, "cuDeep", hi(h, 4, 0.8), sw=5.5)
        if t >= 8:
            for x in (78, 108, 148, 178):
                i.rivet(x, 88, 4)
    kr = (24, 19) if t >= 9 else (21, 17)
    for cx in (92, 164):
        kd = hi(f"M{cx-12},148 Q{cx-7},141 {cx+1},140", 4.5)
        if t >= 9:
            kd += seam(f"M{cx},{154-kr[1]} L{cx},{154+kr[1]}", 3.5, 0.55)
        i.part(ellipse(cx, 154, *kr), "cuDeep", kd, sw=5.5)
        if t >= 2:
            i.rivet(cx, 154, 4)
    i.part(rrect(58, 38, 140, 30, 13), "slate", hi("M72,46 L106,46", 4.5, 0.8, i.st.hi_strap))
    if t >= 2:
        i.rivet(94, 53, 4.5)
        i.rivet(162, 53, 4.5)
    inner = ('<rect x="122" y="44" width="12" height="18" rx="4" fill="URL(void)"/>' if t < 6 else "")
    i.part(rrect(112, 34, 32, 38, 9), "cu", inner + hi("M118,42 L124,40", 3.5), sw=5.5)
    if t >= 6:
        i.gem(128, 53, 8)


# ---------------------------------------------------------------- gloves
def gloves(i, t):
    i.raw('<g transform="rotate(-8 128 140)">')
    i.part("M88,146 Q56,142 48,116 Q44,94 62,92 Q78,92 90,112 Z", "cu",
           seam("M52,112 Q64,106 74,100", 4, 0.6) + hi("M54,104 Q56,98 62,97", 4.5))
    hand = "M80,176 L80,92 Q80,44 128,42 Q176,44 176,92 L176,176 Z"
    det = shadow("M152,46 Q176,54 176,92 L176,180 L150,180 Z", 0.18)
    det += seam("M106,46 L106,94", 4, 0.6) + seam("M128,42 L128,94", 4, 0.6) + seam("M150,46 L150,94", 4, 0.6)
    if t >= 7:
        det += band("M70,96 Q128,108 186,96 L186,122 Q128,134 70,122 Z", "cuDeep", 4.5)
        if t >= 9:
            det += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="URL(cuDeep)" stroke="{OUTLINE}" stroke-width="3.5"/>'
                           for x, y in ((104, 108), (128, 112), (152, 108)))
    det += seam("M80,94 Q128,106 176,94", 5, 0.85) + seam("M80,128 Q128,140 176,128", 5, 0.85)
    if t >= 3:
        det += seam("M80,70 Q128,80 176,70", 4, 0.6)
    if t >= 10:
        det += seam("M80,58 Q128,66 176,58", 3, 0.45) + seam("M80,82 Q128,92 176,82", 3, 0.45)
    if t >= 5:
        det += seam("M112,134 L112,156", 3.5, 0.5) + seam("M144,134 L144,156", 3.5, 0.5)
    det += hi("M90,70 Q92,56 100,50", 6) + hi("M88,108 L88,120", 6, 0.75)
    i.part(hand, "cu", det)
    cuff = "M74,168 L182,168 Q196,200 190,218 Q128,230 66,218 Q60,200 74,168 Z"
    cd = ""
    if t >= 4:
        cd += band("M50,198 Q128,212 206,198 L206,240 L50,240 Z", "trim", 4.5)
    cd += (seam(wave(66, 192, 190, 5, 6, 8), 4, 0.65) if t >= 6 else seam("M68,194 Q128,206 192,194", 4, 0.6))
    cd += hi("M76,176 Q96,174 120,174", 5, 0.8)
    i.part(cuff, "cuDeep", cd)
    i.part(rrect(70, 158, 116, 18, 9), "slate", hi("M82,163 L112,163", 4, 0.8, i.st.hi_strap), sw=5.5)
    if t >= 2:
        for x in (94, 128, 162):
            i.rivet(x, 167, 4)
    if t >= 8:
        for x in (96, 128, 160):
            i.rivet(x, 210, 4)
    if t >= 6:
        i.gem(128, 144, 8)
    i.raw("</g>")


# ---------------------------------------------------------------- boots
def boots(i, t):
    boot = ("M82,48 L152,48 Q160,48 160,58 L158,136 Q162,148 180,152 Q216,160 216,190 L216,198 "
            "Q216,216 196,216 L74,216 Q60,216 60,202 L64,150 L70,58 Q70,48 82,48 Z")
    sole = 190 if t >= 4 else 196
    det = shadow("M136,60 L160,60 L158,140 Q166,150 184,156 Q214,166 216,200 L216,220 L136,220 Z", 0.12)
    if t >= 4:
        det += band(f"M156,148 Q206,152 220,{sole} L156,{sole} Z", "trim", 4.5)
    if t >= 7:
        det += band("M56,128 Q110,140 162,128 L162,150 Q110,162 56,150 Z", "cuDeep", 4.5)
    det += f'<path d="M50,{sole} L230,{sole} L230,230 L50,230 Z" fill="URL(slate)" stroke="{OUTLINE}" stroke-width="5"/>'
    det += seam("M66,112 Q110,120 158,110", 4.5, 0.7) + seam("M150,150 Q140,172 152,196", 4.5, 0.7)
    if t >= 3:
        det += seam("M66,166 Q110,174 150,166", 4, 0.6)
    if t >= 5:
        det += seam("M96,72 L94,106", 3.5, 0.5) + seam("M132,72 L132,106", 3.5, 0.5)
    if t >= 10:
        det += seam("M68,84 Q112,90 158,82", 3, 0.45) + seam("M66,98 Q112,104 158,96", 3, 0.45)
    det += hi("M78,76 L76,102", 7) + hi("M74,126 L72,150", 6, 0.75) + hi("M166,162 Q186,164 200,174", 5.5, 0.85)
    i.part(boot, "cu", det)
    if t >= 9:
        i.part(rrect(66, 58, 98, 16, 7), "cuDeep", hi("M74,68 L100,68", 3, 0.8), sw=5)
    i.part(rrect(62, 36, 106, 30, 13), "ivory", hi("M76,44 L112,44", 4.5, 0.9, "#fffaf0"), sw=6.5)
    i.rivet(112, 158 if t < 7 else 176, 5.5)
    if t >= 2:
        i.rivet(88, 90, 4.5)
        i.rivet(140, 90, 4.5)
    if t >= 8:
        i.rivet(80, 141, 4)
        i.rivet(140, 141, 4)
    if t >= 6:
        i.gem(112, 51, 8)


# ---------------------------------------------------------------- shield
def shield(i, t):
    top = 24 if t >= 9 else 32
    outer = (f"M128,{top} Q172,46 206,42 Q214,42 214,52 L212,112 Q208,178 128,224 Q48,178 44,112 "
             f"L42,52 Q42,42 50,42 Q84,46 128,{top} Z")
    i.part(outer, "trim", hi("M56,60 Q90,60 120,48", 6, 0.8))
    k = 4 if t >= 4 else 0
    inner = (f"M128,{52+k} Q164,{63+k} {192-k},{60+k} L{190-k},112 Q{186-k},{164-k/2} 128,{200-k} "
             f"Q{70+k},{164-k/2} {66+k},112 L{64+k},{60+k} Q92,{63+k} 128,{52+k} Z")
    det = f'<path d="M128,40 L128,210" fill="none" stroke="URL(cu)" stroke-width="22"/>'
    det += seam("M117,40 L117,210", 4, 0.7) + seam("M139,40 L139,210", 4, 0.7)
    if t >= 3:
        det += f'<path d="M40,118 L216,118" fill="none" stroke="URL(cu)" stroke-width="20"/>'
        det += seam("M40,108 L216,108", 4, 0.7) + seam("M40,128 L216,128", 4, 0.7)
    if t >= 10:
        det += seam("M40,113 L216,113", 2.5, 0.4) + seam("M40,123 L216,123", 2.5, 0.4)
    if t >= 5:
        det += seam("M84,74 Q80,92 86,104", 3.5, 0.5) + seam("M172,74 Q176,92 170,104", 3.5, 0.5)
        det += seam("M88,138 Q96,158 110,172", 3.5, 0.5) + seam("M168,138 Q160,158 146,172", 3.5, 0.5)
    det += hi("M78,76 Q78,110 86,136", 6, 0.6, i.st.hi_strap) + hi("M122,64 L122,96", 4, 0.7)
    i.part(inner, "slate", det, sw=6)
    if t >= 7:
        i.part(circle(128, 118, 33), "cuDeep", hi("M106,104 Q112,94 122,90", 4.5, 0.8), sw=5.5)
    i.part(circle(128, 118, 24), "cu",
           shadow("M136,100 Q154,112 150,128 Q144,144 124,142 Z", 0.2) + hi("M114,110 Q118,101 128,99", 5.5), sw=6)
    if t >= 2:
        studs = [(54, 88), (202, 88), (128, 211)]
        if t >= 8:
            studs += [(54, 62), (202, 62), (84, 186), (172, 186)]
        for x, y in studs:
            i.rivet(x, y, 5)
    if t >= 6:
        i.gem(128, 118, 9)


# ================================================================ weapons and jewellery
HW = "#fff2dc"   # highlight on wood
HS = "#ffffff"   # highlight on stones


def ellipse_rev(cx, cy, rx, ry):
    return f"M{cx-rx},{cy} A{rx},{ry} 0 1 1 {cx+rx},{cy} A{rx},{ry} 0 1 1 {cx-rx},{cy} Z"


def stone_details(t, cx, cy, r):
    d = hi(f"M{cx-r*0.55:.1f},{cy-r*0.2:.1f} Q{cx-r*0.45:.1f},{cy-r*0.55:.1f} {cx-r*0.1:.1f},{cy-r*0.62:.1f}", max(3, r * 0.18), 0.9, HS)
    if t == 2:   # agate banding
        d += seam(f"M{cx-r},{cy+r*0.15:.1f} Q{cx},{cy-r*0.25:.1f} {cx+r},{cy+r*0.15:.1f}", 2.5, 0.35)
        d += seam(f"M{cx-r},{cy+r*0.5:.1f} Q{cx},{cy+r*0.1:.1f} {cx+r},{cy+r*0.5:.1f}", 2.5, 0.3)
    if t >= 10:  # facet star
        d += "".join(seam(f"M{cx},{cy} L{cx+r*dx:.1f},{cy+r*dy:.1f}", 2.2, 0.35)
                     for dx, dy in ((0, -1), (0.87, -0.5), (0.87, 0.5), (0, 1), (-0.87, 0.5), (-0.87, -0.5)))
    return d


def axe(i, t):
    i.raw('<g transform="rotate(38 128 128) translate(130 132) scale(0.95) translate(-128 -128)">')
    if t >= 9:
        i.part("M116,50 Q116,24 128,18 Q140,24 140,50 Z", "cuDeep", hi("M122,34 Q124,26 128,24", 3.5, 0.8), sw=5.5)
    i.part(rrect(118, 36, 20, 194, 10), "wood", hi("M123,130 L123,176", 4, 0.7, HW) + seam("M131,132 L131,170", 3, 0.35))
    if t >= 7:
        i.part(rrect(121, 126, 14, 50, 7), "cuDeep", hi("M125,132 L125,148", 3, 0.8), sw=5)
        if t >= 8:
            i.rivet(128, 142, 3.8)
            i.rivet(128, 162, 3.8)
    gd = seam("M115,194 L141,189", 3.5, 0.6) + seam("M115,207 L141,202", 3.5, 0.6)
    if t >= 10:
        gd += seam("M115,188 L141,183", 3, 0.45) + seam("M115,201 L141,196", 3, 0.45) + seam("M115,214 L141,209", 3, 0.45)
    i.part(rrect(115, 180, 26, 42, 9), "slate", gd)
    i.part(rrect(113, 220, 30, 14, 7), "cuDeep", hi("M119,224 L128,224", 3, 0.8), sw=5)
    if t >= 10:
        blade = "M120,70 L104,72 Q84,60 70,36 Q42,48 36,94 Q38,140 60,156 Q80,126 104,110 L120,108 Z"
    elif t >= 5:
        blade = "M120,72 L106,74 Q86,64 72,42 Q48,52 42,94 Q44,136 64,152 Q82,124 106,108 L120,106 Z"
    else:
        blade = "M120,72 L106,74 Q86,64 72,44 Q50,54 44,92 Q48,128 72,140 Q86,120 106,108 L120,106 Z"
    bd = shadow("M36,96 Q40,140 62,156 Q84,124 120,106 L120,92 Z", 0.18)
    if t >= 3:
        bd += seam("M76,60 Q60,92 74,126", 4, 0.55)
    bd += hi("M62,60 Q52,76 50,98", 6) + hi("M88,76 L102,80", 4.5, 0.7)
    i.part(blade, "cu", bd)
    i.part("M136,62 L154,62 Q166,62 166,74 L166,104 Q166,116 154,116 L136,116 Z", "cuDeep",
           hi("M144,68 L156,68", 3.5, 0.8), sw=6)
    sock = rrect(108, 46, 40, 84, 13) if t >= 4 else rrect(110, 48, 36, 80, 12)
    sd = hi("M116,58 L116,110", 4.5, 0.85)
    if t >= 6:
        sd += seam(wave(108, 148, 118, 4, 4, 0), 3.5, 0.6)
    i.part(sock, "trim", sd)
    if t >= 2:
        i.rivet(128, 64, 5)
        i.rivet(128, 108, 5)
    if t >= 6:
        i.gem(128, 86, 9)
    i.raw("</g>")


def dagger(i, t):
    tip = 14 if t >= 10 else 26
    i.raw('<g transform="rotate(45 128 128) translate(128 130) scale(1.12) translate(-128 -128)">')
    blade = f"M128,{tip} Q160,{tip+50} 148,150 L108,150 Q96,{tip+50} 128,{tip} Z"
    bd = shadow(f"M128,{tip} Q160,{tip+50} 148,150 L128,150 Z", 0.22)
    bd += (seam(f"M124,{tip+30} L124,138", 3.5, 0.5) + seam(f"M132,{tip+30} L132,138", 3.5, 0.5)) if t >= 3 \
        else seam(f"M128,{tip+26} L128,138", 4.5, 0.55)
    if t >= 9:
        bd += hi(f"M128,{tip+10} L128,{tip+20}", 3, 0.8)
    bd += hi(f"M114,{tip+46} Q114,{tip+28} 122,{tip+14}", 5.5) + hi(f"M112,{tip+62} L113,138", 4.5, 0.7)
    i.part(blade, "cu", bd)
    if t >= 7:
        i.part(rrect(104, 138, 48, 14, 6), "cuDeep", hi("M110,143 L122,143", 3.5, 0.8), sw=5.5)
    gd = seam("M116,180 L140,175", 3.5, 0.6) + seam("M116,193 L140,188", 3.5, 0.6)
    if t >= 10:
        gd += seam("M116,173 L140,168", 3, 0.45) + seam("M116,186 L140,181", 3, 0.45) + seam("M116,199 L140,194", 3, 0.45)
    i.part(rrect(116, 166, 24, 40, 9), "slate", gd)
    th = 4 if t >= 4 else 0
    if t >= 5:
        guard = (f"M76,{136-th} Q86,{150-th} 128,{152-th} Q170,{150-th} 180,{136-th} Q194,150 178,{168+th/2} "
                 f"Q128,{176+th/2} 78,{168+th/2} Q62,150 76,{136-th} Z")
    else:
        guard = (f"M82,{148-th} Q128,{160-th} 174,{148-th} Q186,157 174,{168+th/2} Q128,{178+th/2} 82,{168+th/2} "
                 f"Q70,157 82,{148-th} Z")
    i.part(guard, "trim", hi(f"M86,{153-th} Q100,{157-th} 116,{158-th}", 4.5, 0.85))
    if t >= 9:
        for cx in (70, 186):
            i.part(circle(cx, 150, 7), "cuDeep", "", sw=5, sheen=False)
    if t >= 2:
        i.rivet(94, 160, 4.5)
        i.rivet(162, 160, 4.5)
    if t >= 6:
        i.gem(128, 161, 9)
    pd = hi("M121,213 Q125,209 130,209", 4)
    if t >= 8:
        pd += seam(ellipse(128, 220, 8, 8), 3.2, 0.55)
    i.part(circle(128, 220, 14), "cu", pd)
    if t >= 6:
        i.gem(128, 220, 5.5)
    i.raw("</g>")


def bow(i, t):
    th = 30 if t >= 9 else 24
    i.raw('<g transform="rotate(45 128 128) translate(124 128) scale(0.97) translate(-128 -128)">')
    i.raw(f'<path d="M154,30 L154,226" fill="none" stroke="{OUTLINE}" stroke-width="7"/>'
          '<path d="M154,30 L154,226" fill="none" stroke="#f3e6cf" stroke-width="3"/>')
    limb = (f"M150,24 Q66,60 80,128 Q66,196 150,232 Q158,232 157,224 Q{86+th*0.5},194 {80+th},128 "
            f"Q{86+th*0.5},62 157,32 Q158,24 150,24 Z")
    ld = shadow(f"M{80+th*0.4},128 Q{80+th*0.4},200 157,232 L170,232 L170,128 Z", 0.16)
    if t >= 3:
        ld += seam(f"M142,36 Q{78+th/2},66 {84+th/2},104", 3, 0.4) + seam(f"M{84+th/2},152 Q{78+th/2},190 142,220", 3, 0.4)
    if t >= 10:
        ld += seam(f"M148,30 Q{72+th/2},62 {80+th/3},100", 2.5, 0.3) + seam(f"M{80+th/3},156 Q{72+th/2},194 148,226", 2.5, 0.3)
    if t >= 4:
        ld += band("M0,94 L256,94 L256,104 L0,104 Z", "trim", 4) + band("M0,152 L256,152 L256,162 L0,162 Z", "trim", 4)
    if t >= 7:
        ld += band("M0,66 L256,66 L256,80 L0,80 Z", "cuDeep", 4) + band("M0,176 L256,176 L256,190 L0,190 Z", "cuDeep", 4)
    ld += hi("M132,36 Q92,58 86,96", 6, 0.9, HW) + hi("M86,160 Q88,180 98,196", 5, 0.6, HW)
    i.part(limb, "wood", ld)
    if t >= 8:
        for y in (73, 183):
            i.rivet(88 + th / 2, y, 3.8)
    gw = 36 + (th - 20)
    gd = seam(f"M72,118 L{72+gw},116", 3.5, 0.55) + seam(f"M72,138 L{72+gw},136", 3.5, 0.55)
    if t >= 10:
        gd += seam(f"M72,112 L{72+gw},110", 3, 0.4) + seam(f"M72,128 L{72+gw},126", 3, 0.4) + seam(f"M72,144 L{72+gw},142", 3, 0.4)
    i.part(rrect(72, 106, gw, 44, 11), "slate", gd)
    if t >= 6:
        i.gem(72 + gw / 2, 128, 8)
    if t >= 5:
        i.part("M150,16 Q168,14 170,28 Q162,40 148,35 Z", "cuDeep", hi("M154,22 L162,21", 3, 0.8), sw=5)
        i.part("M150,240 Q168,242 170,228 Q162,216 148,221 Z", "cuDeep", "", sw=5)
    elif t >= 2:
        i.part(circle(152, 28, 7), "cu", "", sw=4.5, sheen=False)
        i.part(circle(152, 228, 7), "cu", "", sw=4.5, sheen=False)
    i.raw("</g>")


def staff(i, t):
    i.raw('<g transform="rotate(35 128 128) translate(128 132) scale(1.04) translate(-128 -128)">')
    tipy = 16 if t >= 5 else 26
    gr = 25 if t >= 10 else 22
    if t >= 9:
        i.part("M120,42 Q128,6 136,42 Z", "wood", "", sw=5.5)
    i.part(circle(128, 50, gr), "stone", stone_details(t, 128, 50, gr), sw=6)
    sd = hi("M123,104 L123,132", 4, 0.75, HW) + hi("M123,184 L123,206", 4, 0.6, HW)
    if t >= 3:
        sd += seam("M131,104 L131,134", 3, 0.4) + seam("M131,184 L131,208", 3, 0.4)
    i.part(rrect(119, 76, 18, 150, 9), "wood", sd)
    left = f"M121,88 Q88,80 92,48 Q94,{tipy+8} 110,{tipy} Q100,42 104,58 Q108,72 126,78 Z"
    right = f"M135,88 Q168,80 164,48 Q162,{tipy+8} 146,{tipy} Q156,42 152,58 Q148,72 130,78 Z"
    i.part(left, "wood", hi(f"M98,56 Q98,{tipy+16} 106,{tipy+6}", 4, 0.85, HW), sw=6)
    i.part(right, "wood", "", sw=6)
    i.part(rrect(110, 80, 36, 18, 8) if t >= 4 else rrect(112, 82, 32, 14, 7), "trim",
           hi("M117,86 L127,86", 3, 0.8), sw=5.5)
    if t >= 7:
        i.part(rrect(114, 104, 28, 10, 5), "cuDeep", "", sw=4.5)
    if t >= 2:
        i.rivet(128, 89, 4)
    if t >= 8:
        i.rivet(115, 89, 3.2)
        i.rivet(141, 89, 3.2)
    gd = seam("M116,150 L140,148", 3.5, 0.55) + seam("M116,164 L140,162", 3.5, 0.55)
    if t >= 6:
        gd = seam(wave(116, 140, 172, 3, 3, 0), 3, 0.6) + gd
    if t >= 10:
        gd += seam("M116,143 L140,141", 3, 0.4) + seam("M116,157 L140,155", 3, 0.4)
    i.part(rrect(116, 138, 24, 40, 9), "slate", gd)
    i.part(rrect(116, 212, 24, 18, 7), "cuDeep", hi("M121,216 L128,216", 3, 0.8), sw=5)
    if t >= 6:
        i.gem(128, 221, 5.5)
    i.raw("</g>")


def amulet(i, t):
    cord = "M70,34 Q60,112 116,140 M186,34 Q196,112 140,140"
    i.raw(f'<path d="{cord}" fill="none" stroke="{OUTLINE}" stroke-width="13"/>'
          f'<path d="{cord}" fill="none" stroke="URL(slate)" stroke-width="6"/>')
    if t >= 7:
        for tt in (0.3, 0.58, 0.85):
            x = (1 - tt) ** 2 * 70 + 2 * tt * (1 - tt) * 60 + tt ** 2 * 116
            y = (1 - tt) ** 2 * 34 + 2 * tt * (1 - tt) * 112 + tt ** 2 * 140
            i.rivet(round(x, 1), round(y, 1), 6)
            i.rivet(round(256 - x, 1), round(y, 1), 6)
    cy = 166
    if t >= 5:
        i.part("M128,206 Q144,220 141,229 Q138,238 128,238 Q118,238 115,229 Q112,220 128,206 Z", "stone",
               hi("M121,224 L123,219", 2.5, 0.9, HS), sw=5)
    if t >= 9:
        for x in (80, 176):
            i.part(circle(x, cy, 12), "cuDeep", "", sw=5)
            i.part(circle(x, cy, 7), "stone", hi(f"M{x-3},{cy-2} L{x-1},{cy-4}", 2, 0.9, HS), sw=3.5)
    if t >= 6:
        for k in range(12):
            a = math.pi * 2 * k / 12
            i.part(circle(round(128 + 45 * math.cos(a), 1), round(cy + 45 * math.sin(a), 1), 8), "cuDeep", "", sw=4.5, sheen=False)
    if t >= 4:
        i.part(circle(128, cy, 47), "trim", "", sw=6)
    i.part(rrect(114, 122, 28, 28, 9), "cu", hi("M120,128 L128,127", 3, 0.8), sw=5.5)
    sd = shadow(f"M150,{cy-30} Q174,{cy} 150,{cy+34} L128,{cy+44} L176,{cy+44} L176,{cy-30} Z", 0.15)
    if t >= 3:
        sd += seam(circle(128, cy, 34), 3, 0.5)
    sd += hi(f"M98,{cy-18} Q106,{cy-34} 124,{cy-38}", 5.5)
    i.part(circle(128, cy, 41), "cu", sd)
    i.part(circle(128, cy, 26), "stone", stone_details(t, 128, cy, 26), sw=5.5)
    if t >= 2:
        n = 8 if t >= 8 else 4
        for k in range(n):
            a = math.pi / 4 + math.pi * 2 * k / n
            i.rivet(round(128 + 34 * math.cos(a), 1), round(cy + 34 * math.sin(a), 1), 3.6)


def ring(i, t):
    rin = (44, 36) if t >= 4 else (48, 40)
    if t >= 5:
        for x in (84, 172):
            i.part(ellipse(x, 106, 15, 11), "cuDeep", hi(f"M{x-8},{103} L{x-2},{100}", 3, 0.8), sw=5)
    band_d = ellipse(128, 156, 74, 64) + " " + ellipse_rev(128, 164, *rin)
    bd = shadow("M150,96 Q206,110 202,160 Q198,212 140,222 L140,240 L220,240 L220,96 Z", 0.16)
    if t >= 3:
        bd += seam(ellipse(128, 160, 61, 52), 3.2, 0.5)
    if t >= 10:
        bd += "".join(seam(f"M{x1},{y1} L{x2},{y2}", 2.5, 0.4)
                      for x1, y1, x2, y2 in ((66, 186, 80, 180), (190, 186, 176, 180), (104, 216, 108, 204), (152, 216, 148, 204)))
    bd += hi("M66,140 Q74,112 102,100", 6) + hi("M96,212 Q110,218 124,219", 4, 0.5)
    i.part(band_d, "cu", bd)
    if t >= 7:
        for x in (60, 196):
            i.part(ellipse(x, 162, 9, 17), "cuDeep", "", sw=4.5)
    if t >= 8:
        for x, y in ((100, 210), (128, 214), (156, 210)):
            i.rivet(x, y, 3.8)
    sy = 80 if t >= 9 else 88
    if t >= 9:
        i.part(rrect(106, 96, 44, 18, 8), "cuDeep", "", sw=5)
    if t >= 6:
        for k in range(10):
            a = math.pi * 2 * k / 10
            i.part(circle(round(128 + 38 * math.cos(a), 1), round(sy + 29 * math.sin(a), 1), 6.5), "cuDeep", "", sw=4, sheen=False)
    i.part(ellipse(128, sy, 36, 27), "cuDeep", hi(f"M100,{sy-8} Q108,{sy-20} 122,{sy-24}", 4, 0.8), sw=6)
    i.part(ellipse(128, sy - 2, 25, 19), "stone", stone_details(t, 128, sy - 2, 21), sw=5)
    if t >= 2:
        for x, y in ((104, sy - 12), (152, sy - 12), (104, sy + 10), (152, sy + 10)):
            i.rivet(x, y, 4.2)
    if t >= 6:
        i.gem(84, 106, 5)
        i.gem(172, 106, 5)


def teardrop(cx, top, w, bot):
    h = bot - top
    return (f"M{cx},{top} Q{cx+w},{top+h*0.5:.1f} {cx+w*0.86:.1f},{top+h*0.72:.1f} Q{cx+w*0.7:.1f},{bot} {cx},{bot} "
            f"Q{cx-w*0.7:.1f},{bot} {cx-w*0.86:.1f},{top+h*0.72:.1f} Q{cx-w},{top+h*0.5:.1f} {cx},{top} Z")


def earring(i, t):
    for cx, dy in ((90, -6), (166, 6)):
        link = 12 if t >= 7 else 0
        hook = f"M{cx},{92+dy} L{cx},{58+dy} Q{cx},{36+dy} {cx+16},{38+dy} Q{cx+30},{42+dy} {cx+28},{60+dy}"
        i.raw(f'<path d="{hook}" fill="none" stroke="{OUTLINE}" stroke-width="11"/>'
              f'<path d="{hook}" fill="none" stroke="URL(cu)" stroke-width="5"/>')
        i.part(circle(cx, 96 + dy, 12), "cu", hi(f"M{cx-6},{92+dy} L{cx-3},{89+dy}", 3, 0.9), sw=5.5)
        if t >= 6:
            i.gem(cx, 96 + dy, 5)
        if link:
            i.part(circle(cx, 116 + dy, 8), "cuDeep", "", sw=4.5)
        w = 37 if t >= 4 else 34
        top, bot = 108 + dy + link, 196 + dy + link // 2
        if t >= 9:
            i.part(circle(cx, bot + 12, 7), "stone", hi(f"M{cx-3},{bot+9} L{cx-1},{bot+7}", 2, 0.9, HS), sw=4)
        sd = shadow(teardrop(cx + 10, top + 10, w, bot + 6), 0.15)
        if t >= 3:
            sd += seam(teardrop(cx, top + 8, w - 6, bot - 5), 3, 0.5)
        sd += hi(f"M{cx-w*0.7:.1f},{top+46} Q{cx-w*0.72:.1f},{top+30} {cx-w*0.4:.1f},{top+18}", 5)
        i.part(teardrop(cx, top, w, bot), "trim" if t == 4 else "cu", sd)
        st_top, st_bot, sw_ = top + 16, bot - 12, w - 13
        i.part(teardrop(cx, st_top, sw_, st_bot), "stone",
               stone_details(t, cx, round(st_top + (st_bot - st_top) * 0.6), sw_ * 0.85), sw=5)
        if t >= 5:
            i.part(f"M{cx-15},{top+6} Q{cx},{top-8} {cx+15},{top+6} Q{cx},{top+15} {cx-15},{top+6} Z", "cuDeep", "", sw=4.5)
        if t >= 2:
            my = round(top + (bot - top) * 0.55)
            i.rivet(round(cx - w * 0.8), my, 3.5)
            i.rivet(round(cx + w * 0.8), my, 3.5)
        if t >= 8:
            i.rivet(cx, bot - 5, 3.5)


DRAW = {"sword": sword, "shield": shield, "helm": helm, "chest": chest,
        "legs": legs, "gloves": gloves, "boots": boots, "axe": axe, "dagger": dagger, "bow": bow,
        "staff": staff, "amulet": amulet, "ring": ring, "earring": earring}


def tier_scale(tier):
    return 1 + 0.008 * (min(tier, 10) - 1)   # size stops at tier 10; emblems and fins carry 11-20


def icon_body(slot, tier, prefix):
    st = Style(tier)
    i = Icon(prefix, st)
    if tier > 10:   # fantasy tiers: full tier-10 build, fins from 15, signature emblem
        import equipment_motifs as M
        st.palette["gem"] = GEMS[tier]
        DRAW[slot](i, 10)
        if tier >= 15:
            M.place_fins(i, slot)
        M.place_emblem(i, slot, TIER_MOTIF[tier], 1.15 if tier >= 18 else 1.0)
    else:
        DRAW[slot](i, tier)
    return i.render(tier_scale(tier))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview")
    ap.add_argument("--out", default=SVG_DIR)
    ap.add_argument("--slots", help="comma-separated slots for the preview sheet (default: all)")
    ap.add_argument("--tiers", help="first-last tiers for the preview sheet, e.g. 11-20")
    a = ap.parse_args()
    names = {e["id"]: e["name"] for e in json.load(open(CATALOGUE))}
    for slot in SLOTS:
        for t in TIERS:
            gid = f"gear_{slot}_{t:02d}"
            name = names[gid]
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" '
                   f'role="img" aria-labelledby="title desc"><title id="title">{name}</title>'
                   f'<desc id="desc">Soft storybook equipment illustration, tier {t} of the material ladder; '
                   f'transparent background. Catalogue ID {gid}.</desc>{icon_body(slot, t, "")}</svg>\n')
            with open(os.path.join(a.out, f"{gid}.svg"), "w") as f:
                f.write(svg)
    print(f"wrote {len(SLOTS) * len(TIERS)} SVGs to {a.out}")
    if a.preview:
        cell, pad = 150, 14
        pslots = a.slots.split(",") if a.slots else SLOTS
        lo, hi_ = (int(x) for x in a.tiers.split("-")) if a.tiers else (1, 20)
        ptiers = range(lo, hi_ + 1)
        W = 70 + len(pslots) * (cell + 64 + pad)
        H = pad + len(ptiers) * (cell + pad)
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
                 f'<rect width="{W}" height="{H}" fill="#f7ecd6"/>']
        for r, t in enumerate(ptiers):
            y = pad + r * (cell + pad)
            parts.append(f'<text x="12" y="{y + cell / 2 + 6}" font-family="sans-serif" font-size="20" fill="#6b2a35">T{t}</text>')
            for c, slot in enumerate(pslots):
                x = 60 + c * (cell + 64 + pad)
                parts.append(f'<svg x="{x}" y="{y}" width="{cell}" height="{cell}" viewBox="0 0 256 256">'
                             f'{icon_body(slot, t, f"a{slot}{t}")}</svg>')
                parts.append(f'<rect x="{x + cell + 6}" y="{y + 20}" width="52" height="52" rx="8" fill="#e9dcc2"/>')
                parts.append(f'<svg x="{x + cell + 8}" y="{y + 22}" width="48" height="48" viewBox="0 0 256 256">'
                             f'{icon_body(slot, t, f"b{slot}{t}")}</svg>')
        parts.append("</svg>")
        with open(a.preview, "w") as f:
            f.write("".join(parts))


if __name__ == "__main__":
    main()
