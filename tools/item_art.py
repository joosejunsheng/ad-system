"""Soft storybook item icons for all 241 canonical items (decision 130).

Same look as the equipment icons (decision 128): burgundy outlines, soft gradient fills with an
upper-left sheen, rounded joins. Writes docs/art/items/svg/<id>.svg for every row of
docs/art/items/manifest.json with unchanged IDs, so the frontend sync needs no rewiring.

Materials reuse the equipment ladders where they exist (ores and bars use the metal of the same
tier, logs the bow/staff wood, gems the jewellery stones), so a material matches the gear it makes.
Tiers 1-10 stay plain; tiers 11-20 add sparkles and, on bars and logs, the material's emblem.

  python3 tools/item_art.py [--out DIR] [--preview-dir DIR] [--only SUBSTR]
"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import equipment_metal_ladder as L  # noqa: E402
import equipment_motifs as M  # noqa: E402
from equipment_metal_ladder import OUTLINE, circle, ellipse, ellipse_rev, hi, rrect, seam, shadow  # noqa: E402
from equipment_zone_drops import ZONES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "docs/art/items")


def g(a, b, c):
    return (a, b, c)


def lighten(c, f):
    def one(h):
        r, gg, b = (int(h[k:k + 2], 16) for k in (1, 3, 5))
        return "#%02x%02x%02x" % tuple(int(v + (255 - v) * f) for v in (r, gg, b))
    return tuple(one(h) for h in c)


def darken(c, f):
    def one(h):
        r, gg, b = (int(h[k:k + 2], 16) for k in (1, 3, 5))
        return "#%02x%02x%02x" % tuple(int(v * f) for v in (r, gg, b))
    return tuple(one(h) for h in c)


ROCK = g("#d6cabb", "#a8998a", "#73665c")
DARKROCK = g("#9a92a4", "#625a6e", "#3c3648")
GLASS = g("#f4fbff", "#d6e8f2", "#a8c2d4")
CORK = g("#e6c28e", "#bf9160", "#8a6240")
CERAMIC = {1: g("#f2dcc0", "#d4b08a", "#a07c5a"), 6: g("#e8eef4", "#bccad8", "#8a9cb2"),
           11: g("#fbf4e4", "#e4d2a8", "#b49a6a"), 16: g("#e4e2f8", "#a8a4d8", "#6e68a4")}

# herb (light, mid, dark), shape
HERBS = {
    1: (g("#d4f4d4", "#86cc96", "#4a8a62"), "sprig"), 2: (g("#d0eca0", "#8cbc52", "#557c30"), "broad"),
    3: (g("#e8c8a4", "#b88a60", "#7a5638"), "root"), 4: (g("#fff0a4", "#f2c84a", "#b88a2a"), "bell"),
    5: (g("#f6c49a", "#d8864e", "#9a5630"), "sprig"), 6: (g("#c4ece4", "#6cb8b0", "#3c7c7c"), "broad"),
    7: (g("#b8d08a", "#6e8c48", "#44592c"), "moss"), 8: (g("#ffbc8c", "#e06a3c", "#9a3c26"), "fern"),
    9: (g("#c4daf8", "#6a92d4", "#3e5a98"), "mushroom"), 10: (g("#f2f4f4", "#bcc6c8", "#808e94"), "broad"),
    11: (g("#ffe0a0", "#f0a43a", "#a86420"), "lotus"), 12: (g("#e8c4f0", "#ac74c4", "#6c4084"), "bell"),
    13: (g("#f0f4ff", "#bccaf0", "#7c8cc4"), "flower"), 14: (g("#ffe4a8", "#f4a448", "#b4602c"), "flower"),
    15: (g("#c4a8e8", "#7656ac", "#42306c"), "moss"), 16: (g("#e4ecff", "#8aa4e8", "#4a5aa8"), "flower"),
    17: (g("#ffb0a0", "#d44a40", "#8a2428"), "sprig"), 18: (g("#ffffff", "#f4e8c8", "#c8b080"), "flower"),
    19: (g("#d4fff8", "#6cd4cc", "#2c8890"), "lotus"), 20: (g("#e8f8b0", "#9cc850", "#5a8a2c"), "seed"),
}
# fish body, fin colour, shape (length, depth, kind)
FISH = {
    1: (g("#e4ecd8", "#a8b8a0", "#6e8270"), "#d4c49a", (0.7, 0.8, "fish")), 2: (g("#f0e4a0", "#c8b04c", "#86742c"), "#e88a50", (0.85, 1.0, "fish")),
    3: (g("#e4d8c4", "#a89a84", "#6c6252"), "#e49aa0", (1.0, 0.85, "trout")), 4: (g("#f4f6f8", "#c4ccd8", "#8a94a8"), "#c4ccd8", (0.95, 1.05, "fish")),
    5: (g("#d4dcb0", "#8a9a5c", "#58643a"), "#e45a50", (1.0, 1.0, "fish")), 6: (g("#b8c0a0", "#6e7a5c", "#46503a"), "#9aa480", (1.0, 0.5, "eel")),
    7: (g("#f8c8b4", "#e0846a", "#a0503c"), "#b8b0a8", (1.05, 0.9, "trout")), 8: (g("#c8beb0", "#8a8072", "#5a5248"), "#a8a090", (1.0, 0.9, "catfish")),
    9: (g("#c8dcf0", "#7c9cc8", "#4a6290"), "#e0b860", (0.8, 1.25, "fish")), 10: (g("#c4ccc8", "#7c8a84", "#4c5852"), "#8a9890", (1.15, 0.75, "pike")),
    11: (g("#fff4e8", "#f4b070", "#c86a30"), "#ffffff", (1.0, 1.0, "koi")), 12: (g("#d4c0e0", "#8a6aa4", "#56406c"), "#c49ad8", (1.0, 0.55, "eel")),
    13: (g("#f4f4ff", "#c4c8ec", "#8a8cc0"), "#e8e8ff", (0.95, 1.05, "fish")), 14: (g("#fff0b0", "#f4b84c", "#b8742a"), "#f4884a", (1.1, 1.0, "tuna")),
    15: (g("#a898c4", "#5c4c80", "#30264c"), "#c08cf0", (1.05, 0.5, "eel")), 16: (g("#c8d4ff", "#6a7ed0", "#38448c"), "#fff0a0", (0.95, 1.0, "fish")),
    17: (g("#ffb8a0", "#d0543c", "#86281e"), "#f4a03c", (1.2, 0.65, "gar")), 18: (g("#fffcf2", "#e8e0c4", "#b4a47c"), "#f0c860", (1.15, 0.9, "marlin")),
    19: (g("#d8fff8", "#78d8d0", "#2e8a90"), "#ffffff", (1.0, 1.0, "skate")), 20: (g("#d8f0c0", "#7ab48a", "#3e7060"), "#f0d070", (1.0, 1.0, "fry")),
}
# hide fur colour, accent, pattern
HIDES = {
    1: (g("#d8b48c", "#a8825e", "#745438"), g("#bcd88a", "#86ac58", "#56783a"), "moss"), 2: (g("#ecd4aa", "#c8a476", "#8e6e4c"), None, "fur"),
    3: (g("#b8946e", "#86644a", "#58402e"), g("#5e4434", "#46322a", "#2e221c"), "bristle"), 4: (g("#d8d4d0", "#a4a0a4", "#6e6a74"), None, "fur"),
    5: (g("#ecc490", "#c4925a", "#8a6038"), g("#fff4e0", "#f0dcbc", "#c8ac84"), "spots"), 6: (g("#bccca0", "#7c9060", "#4e5e3c"), None, "scales"),
    7: (g("#a07c62", "#6e503e", "#463226"), None, "fur"), 8: (g("#d8ccc0", "#a49688", "#6e6258"), g("#8a7e74", "#5e544c", "#3e3832"), "stripes"),
    9: (g("#b4dcd8", "#6aaab0", "#3e7480"), None, "scales"), 10: (g("#8c7c70", "#5e5048", "#3a302c"), g("#c4ccd8", "#8a94a8", "#5e6880"), "plates"),
    11: (g("#ffd898", "#e8a448", "#a86a28"), g("#8a4a2a", "#6a3420", "#462014"), "stripes"), 12: (g("#8c7898", "#5a4668", "#382a44"), g("#c8a0e0", "#9c6cc0", "#6a4490"), "spots"),
    13: (g("#f4f2fa", "#ccc8dc", "#9894b0"), g("#a8a4c4", "#7c78a0", "#54507a"), "spots"), 14: (g("#ffe4a0", "#f0b856", "#b47a30"), g("#c8783a", "#9a5428", "#6a3818"), "mane"),
    15: (g("#9a88b8", "#5c4a80", "#32264c"), g("#e8c8ff", "#b48af0", "#7a50b8"), "stripes"), 16: (g("#9eacd8", "#5a68a8", "#323c70"), g("#fff4b8", "#f4d064", "#b8942c"), "scales"),
    17: (g("#f4a088", "#c45040", "#7c2624"), g("#ffd890", "#f0a840", "#b06a20"), "scales"), 18: (g("#fffaf0", "#ece2c8", "#bcaa84"), g("#f4d478", "#d8a840", "#9a7024"), "fur"),
    19: (g("#d0f8f2", "#70ccc6", "#2e8288"), g("#ffffff", "#d0fff8", "#8ad8d0"), "scales"), 20: (g("#c8b88c", "#8a7a54", "#5a4c34"), g("#c4e490", "#86b454", "#56823a"), "moss"),
}
# fibre colour and form
FIBRES = {
    1: (g("#f0e2b4", "#cfb47c", "#97804e"), "stalks"), 2: (g("#c8e0a0", "#86ac58", "#56783a"), "stalks"), 3: (g("#e0d4a0", "#b4a466", "#7c7044"), "stalks"),
    4: (g("#ffffff", "#ece6dc", "#bcb2a4"), "boll"), 5: (g("#d8e4b8", "#9cb47a", "#667c4c"), "stalks"), 6: (g("#f4f0dc", "#cfc8a4", "#94906c"), "skein"),
    7: (g("#e8e4f0", "#b4aec8", "#7c7694"), "spool"), 8: (g("#d8d0c8", "#a49a90", "#6c645c"), "stalks"), 9: (g("#c8d8f4", "#7c9ad4", "#4a6098"), "cloth"),
    10: (g("#b8c4bc", "#7a8a80", "#4c5a52"), "coil"), 11: (g("#ffe0a0", "#f0aa48", "#b06a24"), "skein"), 12: (g("#dcc0ec", "#a074c4", "#644088"), "spool"),
    13: (g("#f4f6ff", "#c8d0f0", "#8c98c8"), "cloth"), 14: (g("#fff6d4", "#f8dc8c", "#c8a048"), "boll"), 15: (g("#a898c8", "#5e4c8c", "#322656"), "skein"),
    16: (g("#d8e2ff", "#8ca4ec", "#4c5cac"), "spool"), 17: (g("#ffb8a4", "#de5a46", "#922e26"), "skein"), 18: (g("#fffcf4", "#f0e6cc", "#c4b088"), "cloth"),
    19: (g("#d8fff8", "#7cdcd4", "#329096"), "spool"), 20: (g("#e0f4b8", "#94c45c", "#56843a"), "cloth"),
}
GEM_CUT = {1: "points", 2: "slice", 3: "tumble", 4: "cabochon", 5: "round", 6: "round", 7: "points", 8: "emerald", 9: "oval",
           10: "cushion", 11: "drop", 12: "cabochon", 13: "cabochon", 14: "round", 15: "shard", 16: "prism6", 17: "heart",
           18: "prism3", 19: "points", 20: "brilliant"}


# ---------------------------------------------------------------- helpers
def sparkle(i, x, y, r=9):
    d = f"M{x},{y - r} Q{x + r * 0.18},{y - r * 0.18} {x + r},{y} Q{x + r * 0.18},{y + r * 0.18} {x},{y + r} Q{x - r * 0.18},{y + r * 0.18} {x - r},{y} Q{x - r * 0.18},{y - r * 0.18} {x},{y - r} Z"
    i.raw(f'<path d="{d}" fill="#fffbe8" stroke="{OUTLINE}" stroke-width="3"/>')


def sparkles(i, t, pts):
    n = 0 if t <= 10 else 1 + (t - 11) // 3
    for x, y, r in pts[:n]:
        sparkle(i, x, y, r)


def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def rot(pts, cx, cy, a):
    r = math.radians(a)
    return [(cx + (x - cx) * math.cos(r) - (y - cy) * math.sin(r), cy + (x - cx) * math.sin(r) + (y - cy) * math.cos(r)) for x, y in pts]


def leaf_d(x, y, ang, ln, w):
    p = rot([(x, y), (x + w, y - ln * 0.35), (x, y - ln), (x - w, y - ln * 0.35)], x, y, ang)
    return f"M{p[0][0]:.1f},{p[0][1]:.1f} Q{p[1][0]:.1f},{p[1][1]:.1f} {p[2][0]:.1f},{p[2][1]:.1f} Q{p[3][0]:.1f},{p[3][1]:.1f} {p[0][0]:.1f},{p[0][1]:.1f} Z"


def leaf(i, x, y, ang, ln, w, kind="a"):
    tip = rot([(x, y - ln * 0.85)], x, y, ang)[0]
    i.part(leaf_d(x, y, ang, ln, w), kind, seam(f"M{x},{y} L{tip[0]:.1f},{tip[1]:.1f}", 2.6, 0.45) + hi(leaf_d(x - w * 0.25, y, ang, ln * 0.7, w * 0.25), 2.5, 0.5), sw=5)


def stalk(i, d, kind, w):
    i.raw(f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="{w + 6}"/><path d="{d}" fill="none" stroke="URL({kind})" stroke-width="{w}"/>')


def style(t, pal):
    st = L.Style(max(1, min(20, t)), pal, "#fff6ea")
    st.hi_strap = "#f0e8dc"
    return st


# ---------------------------------------------------------------- ores and bars
ORE_ROCKS = [
    "M52,170 Q40,120 78,92 Q110,62 152,74 Q196,84 208,124 Q220,170 186,196 Q140,214 92,204 Q58,196 52,170 Z",
    "M44,160 Q48,110 92,96 L130,72 Q176,70 200,104 Q224,140 206,180 Q180,212 120,208 Q60,204 44,160 Z",
    "M60,186 Q34,150 60,112 Q82,80 124,84 Q150,62 184,88 Q218,116 206,164 Q194,206 140,210 Q86,214 60,186 Z",
]
NUGGETS = [(96, 120, 15), (150, 104, 12), (164, 160, 17), (112, 172, 11), (186, 130, 9), (130, 140, 10)]


def ore(i, t):
    rock = ORE_ROCKS[(t - 1) % 3]
    i.part(rock, "rock", shadow("M128,60 L230,60 L230,230 L128,230 Z", 0.12)
           + seam("M76,128 L104,150 L96,190 M104,150 L150,138 L176,186 M150,138 L150,86", 3.5, 0.35) + hi("M66,150 Q66,112 98,92", 6, 0.55))
    n = 3 + min(3, (t - 1) // 3)
    for x, y, r in NUGGETS[:n]:
        pts = [(x + r * math.cos(math.radians(a)) * (1 if k % 2 else 0.8), y + r * math.sin(math.radians(a)) * (1 if k % 2 else 0.8))
               for k, a in enumerate(range(0, 360, 60))]
        i.part(poly(pts), "cu", hi(f"M{x - r * 0.5:.0f},{y - r * 0.1:.0f} L{x - r * 0.1:.0f},{y - r * 0.55:.0f}", 3, 0.9), sw=4.5)
    if t >= 11:
        for x, y, a, h in ((150, 76, 10, 40), (176, 88, 30, 30), (128, 80, -15, 28)):
            p = rot([(x - 9, y), (x - 9, y - h + 9), (x, y - h), (x + 9, y - h + 9), (x + 9, y)], x, y, a)
            i.part(poly(p), "cu", hi(f"M{p[1][0]:.0f},{p[1][1] + 4:.0f} L{p[0][0]:.0f},{p[0][1] - 4:.0f}", 3, 0.8), sw=5)
    sparkles(i, t, [(64, 92, 10), (212, 176, 9), (200, 70, 8), (52, 200, 7)])


def bar(i, t):
    def ingot(dx, dy, s=1.0, back=False):
        A, B, C, D = (70, 102), (168, 86), (202, 110), (104, 128)
        A2, D2, C2 = (52, 150), (96, 182), (214, 158)
        tr = lambda p: (dx + 128 + (p[0] - 128) * s, dy + 128 + (p[1] - 128) * s)  # noqa: E731
        A, B, C, D, A2, D2, C2 = map(tr, (A, B, C, D, A2, D2, C2))
        i.part(poly([D, C, C2, D2]), "cu", shadow(poly([(D[0] + 60, D[1]), C, C2, (D2[0] + 60, D2[1])]), 0.14))
        i.part(poly([A, D, D2, A2]), "cuDeep", "")
        i.part(poly([A, B, C, D]), "top", hi(f"M{A[0] + 14:.0f},{A[1] + 3:.0f} L{B[0] - 20:.0f},{B[1] + 5:.0f}", 5, 0.85))
        if not back and t >= 6:
            cx, cy = (A[0] + C[0]) / 2, (A[1] + C[1]) / 2
            i.raw(f'<path d="{ellipse(cx, cy, 20, 8)}" fill="none" stroke="{OUTLINE}" stroke-width="3" stroke-opacity="0.45"/>')
        return D, C, C2, D2
    if t >= 4:
        ingot(14, -34, 0.86, True)
    D, C, C2, D2 = ingot(0, 8)
    if t >= 11:
        M.emblem(i, L.TIER_MOTIF[t], (D[0] + C2[0]) / 2, (D[1] + C2[1]) / 2 + 2, 0.5, "stone")
    sparkles(i, t, [(56, 82, 10), (216, 92, 9), (222, 196, 8), (40, 194, 7)])


# ---------------------------------------------------------------- logs
def wood(i, t):
    i.raw('<g transform="rotate(-24 128 140)">')
    body = "M50,104 L194,104 Q220,104 220,140 Q220,176 194,176 L50,176 Z"
    det = shadow("M50,150 L220,150 L220,180 L50,180 Z", 0.18) + hi("M66,114 L186,114", 6, 0.55)
    if t == 2:
        det += "".join(f'<path d="M{x},{y} l14,0" stroke="#3c2e2a" stroke-width="5" stroke-opacity="0.7"/>' for x, y in ((80, 124), (120, 160), (150, 120), (180, 150), (100, 142)))
    else:
        det += seam("M78,112 Q96,124 88,140 Q80,156 100,168 M130,110 Q140,130 128,146 M160,140 Q176,152 170,172 M188,112 Q198,124 192,134", 3.5, 0.45)
    i.part(body, "bark", det)
    if t != 2 and t >= 3:
        i.part("M148,104 Q150,84 166,74 L174,82 Q162,92 162,104 Z", "bark", "", sw=5)
        leaf(i, 168, 78, 50, 28, 9, "leafk")
    i.part(ellipse(50, 140, 24, 36), "grain", "")
    rings = "".join(f'<path d="{ellipse(50, 140, 24 * f, 36 * f)}" fill="none" stroke="{"URL(stone)" if t >= 11 else OUTLINE}" '
                    f'stroke-width="{3.5 if t >= 11 else 2.5}" stroke-opacity="{0.9 if t >= 11 else 0.4}"/>' for f in (0.72, 0.46, 0.22))
    i.raw(rings + seam("M50,140 L62,120", 2.5, 0.4))
    i.raw("</g>")
    if t >= 11:
        M.emblem(i, L.TIER_MOTIF[t], 72, 160, 0.42, "stone")
    sparkles(i, t, [(196, 66, 10), (40, 96, 8), (214, 184, 8), (120, 226, 7)])


# ---------------------------------------------------------------- herbs
def herb(i, t):
    kind = HERBS[t][1]
    tie = lambda y: i.part(rrect(110, y, 36, 14, 6), "twine", seam(f"M118,{y} L118,{y + 14} M128,{y} L128,{y + 14}", 2.5, 0.4), sw=5)  # noqa: E731
    if kind in ("sprig", "broad"):
        for x, a in ((116, -28), (140, 26), (128, 0)):
            stalk(i, f"M128,220 Q{128 + a * 0.6},170 {x + a},{100 - abs(a) * 0.3}", "stem", 6)
        w = 24 if kind == "broad" else 18
        for x, y, a, ln in ((92, 118, -40, 46), (170, 108, 40, 46), (124, 86, -6, 54), (104, 160, -60, 40), (156, 154, 60, 40)):
            leaf(i, x + (128 - x) * 0.4, y + 18, a, ln, w)
        tie(188)
    elif kind == "root":
        i.part("M128,96 Q168,100 164,150 Q160,200 128,232 Q100,190 94,150 Q92,104 128,96 Z", "a",
               seam("M110,130 l14,4 M108,160 l18,2 M118,190 l12,-2", 3, 0.45) + hi("M106,124 Q104,160 116,196", 4, 0.5))
        for x, a in ((112, -24), (144, 20), (128, 0)):
            leaf(i, 128, 100, a, 60, 14, "leafk")
        stalk(i, "M104,196 Q84,210 78,230 M150,190 Q170,206 182,222", "a", 4)
    elif kind == "bell":
        stalk(i, "M84,224 Q90,150 128,92 Q160,60 196,76", "stem", 6)
        leaf(i, 96, 196, -50, 46, 15, "leafk")
        leaf(i, 104, 170, 60, 40, 13, "leafk")
        for x, y in ((122, 112), (164, 86), (196, 100)):
            i.part(f"M{x - 18},{y + 30} Q{x - 16},{y} {x},{y - 4} Q{x + 16},{y} {x + 18},{y + 30} Q{x + 9},{y + 24} {x},{y + 32} Q{x - 9},{y + 24} {x - 18},{y + 30} Z",
                   "a", hi(f"M{x - 9},{y + 18} Q{x - 9},{y + 4} {x - 2},{y + 2}", 3.5, 0.8), sw=5)
            stalk(i, f"M{x},{y - 4} L{x},{y - 14}", "stem", 3)
    elif kind == "moss":
        i.part("M40,200 Q36,160 70,150 Q80,112 120,118 Q148,94 178,118 Q218,122 216,166 Q226,206 190,212 L66,214 Q42,214 40,200 Z",
               "a", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="URL(b)" fill-opacity="0.8"/>' for x, y, r in
                            ((80, 170, 10), (124, 150, 12), (170, 160, 11), (106, 190, 8), (150, 192, 9), (190, 186, 7))) + hi("M60,170 Q70,140 100,134", 5, 0.5))
        i.part(rrect(52, 204, 152, 22, 10), "rock", "", sw=5)
        for x, y in ((92, 112), (148, 104), (182, 116)):
            stalk(i, f"M{x},{y + 20} L{x},{y}", "b", 3)
            i.part(circle(x, y - 4, 6), "b", "", sw=3.5, sheen=False)
        if t == 7:
            for x, y, a in ((70, 146, -40), (200, 144, 40)):
                i.part(poly(rot([(x - 5, y), (x, y - 16), (x + 5, y)], x, y, a)), "twine", "", sw=3.5)
    elif kind == "fern":
        stalk(i, "M120,228 Q120,150 160,60", "stem", 6)
        for k in range(7):
            y = 196 - k * 20
            x = 120 + (196 - y) * 0.28
            ln = 50 - k * 4
            leaf(i, x, y, -70, ln, 9)
            leaf(i, x, y, 60, ln - 4, 9)
    elif kind == "mushroom":
        for x, y, s in ((90, 150, 0.75), (150, 120, 1.0)):
            i.part(f"M{x - 12 * s},{y + 70 * s} Q{x - 14 * s},{y + 20 * s} {x - 8 * s},{y} L{x + 8 * s},{y} Q{x + 14 * s},{y + 20 * s} {x + 12 * s},{y + 70 * s} Z",
                   "stemw", "", sw=5)
            i.part(f"M{x - 48 * s},{y + 4 * s} Q{x - 44 * s},{y - 52 * s} {x},{y - 54 * s} Q{x + 44 * s},{y - 52 * s} {x + 48 * s},{y + 4 * s} Q{x},{y + 16 * s} {x - 48 * s},{y + 4 * s} Z",
                   "a", "".join(f'<circle cx="{x + dx * s}" cy="{y + dy * s}" r="{r * s}" fill="#ffffff" fill-opacity="0.75"/>'
                                for dx, dy, r in ((-22, -24, 7), (10, -36, 6), (24, -14, 8), (-4, -10, 4))))
        i.part(ellipse(128, 222, 84, 10), "leafk", "", sw=5)
    elif kind in ("lotus", "flower"):
        if kind == "lotus":
            i.part(ellipse(128, 196, 92, 22), "leafk", seam("M128,196 L196,190", 3, 0.4), sw=6)
            for a in (-60, -30, 30, 60, 0):
                i.raw(f'<g transform="rotate({a} 128 170)">')
                i.part("M128,172 Q100,130 128,76 Q156,130 128,172 Z", "a", hi("M122,140 Q118,112 126,92", 3.5, 0.7))
                i.raw("</g>")
            i.part(ellipse(128, 160, 20, 12), "b", "", sw=4.5)
        else:
            stalk(i, "M128,228 Q120,180 128,132", "stem", 7)
            leaf(i, 124, 206, -60, 50, 16, "leafk")
            leaf(i, 128, 188, 60, 44, 14, "leafk")
            n = 6 if t != 14 else 5
            for k in range(n):
                i.raw(f'<g transform="rotate({360 / n * k} 128 104)">')
                if t == 18:
                    i.part("M128,104 Q104,80 116,52 Q128,40 140,52 Q152,80 128,104 Z", "a", hi("M120,70 L124,60", 3, 0.8))
                else:
                    i.part("M128,104 Q100,76 128,40 Q156,76 128,104 Z", "a", hi("M120,74 L124,58", 3, 0.8))
                i.raw("</g>")
            i.part(circle(128, 104, 16), "b", hi("M120,98 L124,94", 3, 0.9), sw=5)
    elif kind == "seed":
        leaf(i, 128, 86, -30, 54, 16, "leafk")
        leaf(i, 128, 86, 32, 48, 14, "leafk")
        i.part("M128,82 Q186,92 186,152 Q184,214 128,222 Q72,214 70,152 Q70,92 128,82 Z", "a",
               seam("M128,92 Q150,150 128,214", 3, 0.4) + hi("M90,130 Q92,104 112,94", 6, 0.6))
        M.emblem(i, "tree", 128, 158, 0.6, "b")
    sparkles(i, t, [(214, 60, 10), (46, 70, 9), (214, 196, 8), (40, 186, 7)])


# ---------------------------------------------------------------- fish
def fish(i, t):
    body, fin, (ln, dp, kind) = FISH[t]
    fit = 1.1 if ln < 0.9 or kind in ("skate", "fry") else 1.0 if kind == "eel" else (0.92 if ln < 1.1 else 0.82)
    i.raw(f'<g transform="rotate(-18 128 128) translate(128 128) scale({fit}) translate(-128 -128)">')
    if kind == "skate":
        i.part("M128,60 Q170,92 226,120 Q186,150 150,180 Q138,176 128,190 Q118,176 106,180 Q70,150 30,120 Q86,92 128,60 Z", "a",
               seam("M64,124 Q100,138 116,170 M192,124 Q156,138 140,170", 3, 0.35) + hi("M70,112 Q100,94 124,74", 5, 0.6))
        stalk(i, "M128,186 Q132,214 158,232", "a", 6)
        for x in (110, 146):
            i.raw(f'<circle cx="{x}" cy="112" r="6" fill="#3b2230"/><circle cx="{x - 2}" cy="110" r="2" fill="#fff"/>')
        i.raw("</g>")
        sparkles(i, t, [(210, 70, 10), (48, 184, 8)])
        return
    if kind == "fry":
        stalk(i, "M150,150 Q210,170 220,120 Q226,90 200,96", "a", 22)
        i.part(ellipse(106, 136, 54, 40), "a", hi("M68,124 Q76,100 104,96", 6, 0.6))
        i.part(ellipse(106, 156, 36, 14), "b", "", sw=4)
        for x, a in ((92, -20), (116, 0), (140, 20)):
            i.part(poly(rot([(x - 7, 100), (x, 80), (x + 7, 100)], x, 100, a)), "fin", "", sw=4)
        i.raw('<circle cx="82" cy="128" r="9" fill="#3b2230"/><circle cx="79" cy="124" r="3.5" fill="#fff"/>')
        i.raw(seam("M60,148 Q70,154 80,150", 3, 0.8))
        i.raw("</g>")
        sparkles(i, t, [(204, 64, 10), (40, 80, 9), (210, 200, 8), (60, 210, 7)])
        return
    L0, R0 = 128 - 86 * ln, 128 + 70 * ln
    h = 40 * dp
    if kind in ("eel",):
        stalk(i, f"M{L0 + 20},128 Q100,100 140,128 Q180,156 {R0 + 30},120", "a", 26)
        i.part(ellipse(L0 + 22, 126, 24, 18), "a", "")
        i.raw(f'<circle cx="{L0 + 14}" cy="120" r="5" fill="#3b2230"/><circle cx="{L0 + 12}" cy="118" r="2" fill="#fff"/>')
        stalk(i, f"M{L0 + 50},112 Q100,96 140,114 Q180,136 {R0 + 20},108", "fin", 5)
        i.raw("</g>")
        sparkles(i, t, [(210, 64, 10), (44, 186, 8), (204, 196, 8), (60, 70, 7)])
        return
    i.part(f"M{R0 - 6},128 L{R0 + 40},{128 - h * 0.9:.0f} Q{R0 + 28},128 {R0 + 40},{128 + h * 0.9:.0f} Z", "fin",
           seam(f"M{R0},128 L{R0 + 30},{128 - h * 0.5:.0f} M{R0},128 L{R0 + 30},{128 + h * 0.5:.0f}", 2.5, 0.4), sw=5)
    i.part(f"M{L0 + 70 * ln:.0f},{128 - h + 4:.0f} Q{128:.0f},{128 - h - 30:.0f} {R0 - 20:.0f},{128 - h * 0.6:.0f} Z", "fin", "", sw=5)
    if kind == "marlin":
        i.part(f"M{L0 + 4},124 L{L0 - 40},118 L{L0 + 4},132 Z", "fin", "", sw=4.5)
    if kind == "gar":
        i.part(f"M{L0 + 6},122 L{L0 - 30},126 L{L0 + 6},136 Z", "a", "", sw=4.5)
    i.part(f"M{L0 + 40},{128 + h * 0.6:.0f} Q{L0 + 50},{128 + h + 6:.0f} {L0 + 76},{128 + h + 10:.0f} Q{L0 + 70},{128 + h * 0.9:.0f} {L0 + 72},{128 + h * 0.7:.0f} Z", "fin", "", sw=4)
    i.part(f"M{R0 - 44},{128 + h * 0.5:.0f} Q{R0 - 30},{128 + h + 2:.0f} {R0 - 10},{128 + h + 2:.0f} Q{R0 - 14},{128 + h * 0.7:.0f} {R0 - 14},{128 + h * 0.4:.0f} Z", "fin", "", sw=4)
    d = (f"M{L0},128 Q{L0 + 20},{128 - h} {128},{128 - h} Q{R0},{128 - h * 0.8:.0f} {R0},128 Q{R0},{128 + h * 0.8:.0f} {128},{128 + h} "
         f"Q{L0 + 20},{128 + h} {L0},128 Z")
    det = shadow(f"M{L0},{128 + h * 0.2:.0f} L{R0 + 10},{128 + h * 0.2:.0f} L{R0 + 10},{128 + h + 4:.0f} L{L0},{128 + h + 4:.0f} Z", 0.16)
    det += f'<path d="M{L0},{128 + h * 0.35:.0f} Q128,{128 + h * 1.1:.0f} {R0},{128 + h * 0.3:.0f}" fill="none" stroke="URL(b)" stroke-width="{h * 0.5:.0f}" stroke-opacity="0.7"/>'
    det += seam(f"M{L0 + 34 * ln:.0f},{128 - h * 0.7:.0f} Q{L0 + 44 * ln:.0f},128 {L0 + 34 * ln:.0f},{128 + h * 0.7:.0f}", 3.5, 0.5)
    if kind in ("trout", "koi", "tuna"):
        for x, y, r in ((128, 112, 4), (148, 122, 3.5), (110, 124, 3.5), (166, 110, 3), (140, 104, 3)):
            col = "#c84a3a" if kind == "koi" else ("URL(fin)" if kind == "tuna" else "#5a4a40")
            if kind == "koi":
                r *= 3
            det += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" fill-opacity="0.8"/>'
    if kind == "pike":
        det += seam(f"M{L0},{128 + 4} L{L0 + 30},{128 + 6}", 3, 0.7)
    det += hi(f"M{L0 + 22},{128 - h * 0.5:.0f} Q{L0 + 50},{128 - h * 0.95:.0f} {128},{128 - h * 0.9:.0f}", 5, 0.6)
    i.part(d, "a", det)
    ex = L0 + 20 * ln
    i.raw(f'<circle cx="{ex:.0f}" cy="{128 - h * 0.25:.0f}" r="7.5" fill="{OUTLINE}"/><circle cx="{ex:.0f}" cy="{128 - h * 0.25:.0f}" r="5.5" fill="#3b2230"/>'
          f'<circle cx="{ex - 2:.0f}" cy="{128 - h * 0.25 - 2:.0f}" r="2" fill="#fff"/>')
    if kind == "catfish":
        stalk(i, f"M{L0 + 4},134 Q{L0 - 20},150 {L0 - 14},170 M{L0 + 8},138 Q{L0 - 6},160 {L0 + 6},176", "a", 3)
    i.raw("</g>")
    sparkles(i, t, [(210, 70, 10), (46, 186, 8), (214, 190, 8), (54, 64, 7)])


# ---------------------------------------------------------------- gems
def gem(i, t):
    cut = GEM_CUT[t]
    W = "#ffffff"
    if cut == "points":
        for x, y, h, w, a in ((96, 206, 96, 22, -22), (164, 206, 104, 22, 20), (128, 210, 150, 28, 0)):
            p = rot([(x - w, y), (x - w, y - h + w), (x, y - h), (x + w, y - h + w), (x + w, y)], x, y, a)
            i.part(poly(p), "a", shadow(poly([p[2], p[3], p[4], (x, y)]), 0.16) + hi(poly([p[1], p[2], (p[1][0] + 4, p[1][1] + 30)]), 2.5, 0.8, W), sw=6)
        i.part(ellipse(128, 212, 74, 14), "rock", "", sw=5)
    elif cut in ("round", "brilliant", "cushion"):
        r = 74
        pts = [(128 + r * math.cos(math.radians(a)), 128 + r * math.sin(math.radians(a))) for a in range(-90, 270, 45 if cut == "round" else 30)]
        d = poly(pts) if cut != "cushion" else rrect(58, 58, 140, 140, 40)
        inner = [(128 + 40 * math.cos(math.radians(a)), 128 + 40 * math.sin(math.radians(a))) for a in range(-90, 270, 45)]
        det = shadow("M128,128 L230,40 L230,230 L40,230 Z", 0.12)
        for k in range(8):
            det += seam(f"M{inner[k][0]:.0f},{inner[k][1]:.0f} L{128 + 72 * math.cos(math.radians(-90 + 45 * k)):.0f},{128 + 72 * math.sin(math.radians(-90 + 45 * k)):.0f}", 2.5, 0.35)
        det += seam(poly(inner), 2.5, 0.45)
        det += f'<path d="{poly([inner[6], inner[7], inner[0], (128, 128)])}" fill="#ffffff" fill-opacity="0.45"/>'
        i.part(d, "a", det)
        if cut == "brilliant":
            leaf(i, 186, 76, 40, 34, 11, "leafk")
    elif cut in ("oval", "cabochon", "tumble"):
        rx, ry = (70, 56) if cut != "tumble" else (66, 50)
        det = shadow(ellipse(150, 150, rx, ry), 0.18) + f'<path d="{ellipse(104, 104, rx * 0.4, ry * 0.3)}" fill="#ffffff" fill-opacity="0.55"/>'
        if cut == "oval":
            det += seam(ellipse(128, 128, rx * 0.55, ry * 0.5), 2.5, 0.45) + seam("M58,128 L198,128 M128,72 L128,184", 2.5, 0.3)
        if t == 12:
            det += "".join(f'<path d="{ellipse(x, y, 16, 9)}" fill="{c}" fill-opacity="0.5"/>' for x, y, c in ((150, 120, "#f4a0c8"), (110, 150, "#a0e8d8"), (160, 160, "#f8e090")))
        if t == 13:
            det += f'<path d="{ellipse(118, 118, 40, 24)}" fill="#c8e0ff" fill-opacity="0.45"/>'
        if t == 3:
            det += seam("M84,110 Q120,130 170,104 M92,150 Q130,160 176,144", 3, 0.3)
        i.part(ellipse(128, 128, rx, ry), "a", det)
    elif cut == "slice":
        det = "".join(f'<path d="{ellipse(128, 128, 70 * f, 56 * f)}" fill="URL({"b" if k % 2 else "a"})" stroke="{OUTLINE}" stroke-width="2" stroke-opacity="0.3"/>'
                      for k, f in enumerate((0.85, 0.68, 0.5, 0.32)))
        i.part(ellipse(128, 128, 72, 58), "rock", det + f'<path d="{ellipse(128, 128, 12, 9)}" fill="#ffffff" fill-opacity="0.7"/>')
    elif cut == "emerald":
        d = poly([(80, 60), (176, 60), (200, 84), (200, 172), (176, 196), (80, 196), (56, 172), (56, 84)])
        inner = poly([(98, 84), (158, 84), (176, 102), (176, 154), (158, 172), (98, 172), (80, 154), (80, 102)])
        i.part(d, "a", shadow("M128,128 L230,40 L230,230 L40,230 Z", 0.12) + seam(inner, 2.5, 0.45)
               + seam("M80,60 L98,84 M176,60 L158,84 M200,172 L176,154 M56,172 L80,154", 2.5, 0.35)
               + f'<path d="{poly([(80, 60), (176, 60), (158, 84), (98, 84)])}" fill="#ffffff" fill-opacity="0.45"/>')
    elif cut == "drop":
        i.part("M128,44 Q196,120 192,160 Q188,212 128,214 Q68,212 64,160 Q60,120 128,44 Z", "a",
               shadow(ellipse(150, 170, 60, 50), 0.18) + f'<path d="{ellipse(104, 140, 14, 26)}" fill="#ffffff" fill-opacity="0.5"/>'
               + f'<path d="M140,168 l10,-14 l6,10 l10,-6 l-8,16 Z" fill="#6a3a18" fill-opacity="0.6"/>')
    elif cut == "shard":
        d = poly([(96, 40), (170, 70), (200, 168), (140, 222), (64, 180), (70, 100)])
        i.part(d, "a", seam("M96,40 L128,140 L200,168 M128,140 L64,180 M128,140 L140,222", 2.5, 0.4)
               + f'<path d="{poly([(96, 40), (128, 140), (70, 100)])}" fill="#ffffff" fill-opacity="0.35"/>')
    elif cut == "prism6":
        i.raw('<g transform="rotate(-20 128 128)">')
        i.part(poly([(92, 70), (164, 70), (176, 96), (176, 186), (164, 212), (92, 212), (80, 186), (80, 96)]), "a",
               seam("M108,70 L108,212 M148,70 L148,212", 2.5, 0.4) + f'<path d="M80,96 L108,70 L108,212 L80,186 Z" fill="#ffffff" fill-opacity="0.4"/>')
        i.part(poly([(92, 70), (128, 36), (164, 70)]), "b", "", sw=5)
        i.raw("</g>")
    elif cut == "heart":
        i.part("M128,212 Q50,150 56,98 Q62,56 100,58 Q120,60 128,86 Q136,60 156,58 Q194,56 200,98 Q206,150 128,212 Z", "a",
               seam("M128,86 L128,212 M80,90 L128,140 L176,90", 2.5, 0.4) + f'<path d="M70,96 Q80,66 104,70 L100,104 Z" fill="#ffffff" fill-opacity="0.5"/>')
    elif cut == "prism3":
        i.part(poly([(128, 34), (214, 192), (42, 192)]), "a",
               seam("M128,34 L128,192 M128,192 L170,120", 2.5, 0.35) + f'<path d="M128,34 L42,192 L128,192 Z" fill="#ffffff" fill-opacity="0.45"/>')
        for k, c in enumerate(("#f49a9a", "#f8d478", "#a4e0a0", "#94bcf0", "#c4a0e8")):
            i.raw(f'<path d="M212,{150 + k * 10} L234,{146 + k * 16}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>')
    sparkles(i, t, [(206, 56, 11), (48, 64, 9), (214, 206, 8), (40, 200, 7)])


# ---------------------------------------------------------------- hides
def hide(i, t):
    fur_, acc, pat = HIDES[t]
    d = ("M78,52 Q100,66 128,62 Q156,66 178,52 Q188,74 176,92 Q206,100 214,128 Q196,134 188,152 Q206,182 186,206 "
         "Q164,196 150,206 Q136,218 128,226 Q120,218 106,206 Q92,196 70,206 Q50,182 68,152 Q60,134 42,128 Q50,100 80,92 Q68,74 78,52 Z")
    det = shadow("M128,40 L240,40 L240,240 L128,240 Z", 0.1) + hi("M70,110 Q90,92 120,84", 6, 0.5)
    if pat == "spots":
        det += "".join(f'<path d="{ellipse(x, y, r, r * 0.8)}" fill="URL(b)" fill-opacity="0.85"/>' for x, y, r in ((100, 120, 10), (150, 112, 8), (128, 156, 12), (90, 170, 8), (166, 166, 9), (120, 96, 6)))
    elif pat == "stripes":
        det += "".join(f'<path d="M{x},{y} Q{x + 10},{y + 20} {x - 4},{y + 40}" fill="none" stroke="URL(b)" stroke-width="7"/>'
                       for x, y in ((96, 96), (124, 104), (152, 96), (110, 150), (146, 148)))
    elif pat == "scales":
        for row in range(5):
            for col in range(5):
                x, y = 80 + col * 24 + (12 if row % 2 else 0), 96 + row * 22
                det += f'<path d="M{x - 12},{y} Q{x},{y + 18} {x + 12},{y}" fill="none" stroke="{OUTLINE}" stroke-width="2.5" stroke-opacity="0.35"/>'
    elif pat in ("fur", "bristle", "mane", "moss", "plates"):
        det += "".join(seam(f"M{x},{y} l6,10", 2.5, 0.4) for x, y in ((94, 110), (130, 98), (160, 118), (110, 150), (148, 160), (126, 186), (86, 170)))
    if pat == "plates":
        det += "".join(f'<path d="{rrect(x, y, 34, 22, 8)}" fill="URL(b)" stroke="{OUTLINE}" stroke-width="3"/>' for x, y in ((92, 104), (132, 104), (112, 140)))
    if pat == "mane":
        det += f'<path d="M84,58 Q128,96 172,58 Q178,92 128,104 Q78,92 84,58 Z" fill="URL(b)"/>'
    if pat == "moss":
        det += f'<path d="M86,64 Q128,90 170,64 Q182,100 150,104 Q128,116 106,104 Q74,100 86,64 Z" fill="URL(b)"/>'
    if pat == "bristle":
        det += f'<path d="M104,64 L112,52 L120,62 L128,48 L136,62 L144,52 L152,64 Q146,130 128,196 Q110,130 104,64 Z" fill="URL(b)" fill-opacity="0.75"/>'
    i.raw('<g transform="rotate(-8 128 140)">')
    det += "".join(f'<path d="M{x:.0f},{y:.0f} l5,-5" stroke="#fff6ea" stroke-width="3" stroke-linecap="round" stroke-opacity="0.75"/>'
                   for x, y in ((88, 80), (100, 76), (60, 122), (66, 140), (188, 124), (180, 140), (90, 196), (106, 200), (150, 200), (166, 196), (164, 76), (176, 80)))
    i.part(d, "a", det)
    i.raw("</g>")
    sparkles(i, t, [(214, 64, 10), (40, 64, 9), (216, 150, 8), (36, 200, 7)])


# ---------------------------------------------------------------- fibres
def fibre(i, t):
    form = FIBRES[t][1]
    if form == "stalks":
        for k in range(7):
            x = 84 + k * 15
            top = 50 + abs(k - 3) * 10
            stalk(i, f"M{x + (k - 3) * 3},226 Q{x},140 {x - (3 - k) * 6},{top}", "a", 7)
            if t in (1, 3):
                i.part(circle(x - (3 - k) * 6, top - 4, 7), "b", "", sw=3.5, sheen=False)
            else:
                leaf(i, x - (3 - k) * 6, top + 6, (k - 3) * 10, 22, 6, "a")
        i.part(rrect(84, 166, 98, 20, 9), "twine", seam("M104,166 L104,186 M124,166 L124,186 M144,166 L144,186 M164,166 L164,186", 2.5, 0.4), sw=5)
    elif form == "boll":
        stalk(i, "M128,228 L128,180", "stem", 7)
        for x, y in ((104, 168), (152, 168), (128, 182)):
            leaf(i, x, y + 8, (x - 128) * 2, 30, 12, "leafk")
        for x, y, r in ((100, 124, 34), (156, 124, 34), (128, 90, 36), (128, 146, 34)):
            i.part(circle(x, y, r), "a", shadow(circle(x + 12, y + 12, r), 0.14) + hi(f"M{x - r * 0.6},{y} Q{x - r * 0.5},{y - r * 0.6} {x},{y - r * 0.7}", 4, 0.7))
    elif form == "skein":
        for k in range(3):
            i.part(f"M{64 + k * 4},{86 + k * 30} Q128,{64 + k * 30} {192 - k * 4},{86 + k * 30} Q206,{106 + k * 30} 192,{126 + k * 30} "
                   f"Q128,{150 + k * 30} {64 + k * 4},{126 + k * 30} Q50,{106 + k * 30} {64 + k * 4},{86 + k * 30} Z", "a",
                   "".join(seam(f"M{x},{80 + k * 30} Q{x + 8},{106 + k * 30} {x},{140 + k * 30}", 2.5, 0.35) for x in range(80, 190, 16)))
        i.part(rrect(110, 70, 36, 120, 12), "b", seam("M110,100 L146,96 M110,130 L146,126 M110,160 L146,156", 2.5, 0.4), sw=5)
    elif form == "spool":
        i.part(rrect(66, 50, 124, 24, 10), "wood", hi("M76,56 L130,56", 4, 0.7))
        i.part(rrect(66, 182, 124, 24, 10), "wood", "")
        i.part(rrect(80, 72, 96, 112, 14), "a", "".join(seam(f"M80,{y} Q128,{y + 8} 176,{y}", 3, 0.4) for y in range(84, 184, 12)) + hi("M90,80 L90,176", 5, 0.6))
        stalk(i, "M176,150 Q214,170 206,222", "a", 6)
        i.part(ellipse(128, 62, 14, 6), "b", "", sw=4)
    elif form == "cloth":
        for k in range(3):
            y = 172 - k * 36
            i.part(f"M{52 + k * 6},{y} L{196 - k * 6},{y - 6} Q{212 - k * 6},{y + 14} {198 - k * 6},{y + 32} L{54 + k * 6},{y + 36} Q{40 + k * 6},{y + 18} {52 + k * 6},{y} Z",
                   "a", seam(f"M{60 + k * 6},{y + 18} L{190 - k * 6},{y + 12}", 2.5, 0.3) + hi(f"M{62 + k * 6},{y + 6} L{150},{y + 2}", 4, 0.6))
        i.part(rrect(116, 56, 26, 156, 10), "b", "", sw=5)
        if t == 20:
            leaf(i, 128, 70, -30, 40, 13, "leafk")
            leaf(i, 128, 70, 30, 36, 12, "leafk")
    elif form == "coil":
        for k in range(4):
            stalk(i, f"M{70 + k * 10},{190 - k * 30} Q128,{214 - k * 30} {186 - k * 10},{190 - k * 30} Q206,{170 - k * 30} 128,{166 - k * 30} Q60,{170 - k * 30} {70 + k * 10},{190 - k * 30}", "a", 12)
        leaf(i, 176, 74, 30, 34, 11, "leafk")
        for x, y, a in ((80, 150, -60), (184, 120, 60)):
            i.part(poly(rot([(x - 4, y), (x, y - 14), (x + 4, y)], x, y, a)), "b", "", sw=3.5)
    sparkles(i, t, [(212, 58, 10), (46, 60, 9), (216, 196, 8), (40, 200, 7)])


# ---------------------------------------------------------------- food and potions
def food(i, t, name):
    word = name.split()[-1].lower()
    fish_col = FISH[t][0]
    if word == "broth":
        i.part("M40,124 L216,124 Q212,200 128,212 Q44,200 40,124 Z", "dish", shadow("M128,124 L220,124 L220,220 L128,220 Z", 0.14)
               + hi("M58,140 Q66,180 100,196", 5, 0.55))
        i.part(ellipse(128, 124, 88, 22), "soup", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="URL(veg)"/>' for x, y, r in ((96, 122, 7), (160, 128, 6), (132, 116, 5))), sw=6)
        i.part(ellipse(110, 124, 22, 8), "a", "", sw=4)
        for x in (100, 128, 156):
            i.raw(f'<path d="M{x},96 Q{x - 10},80 {x},66 Q{x + 10},52 {x},38" fill="none" stroke="#ffffff" stroke-width="6" stroke-opacity="0.6"/>')
    elif word == "skewers":
        for k, dy in enumerate((-22, 22)):
            i.raw(f'<g transform="rotate(-30 128 {128 + dy})">')
            stalk(i, f"M28,{128 + dy} L232,{128 + dy}", "wood", 6)
            for x in (78, 128, 178):
                i.part(rrect(x - 20, 112 + dy, 40, 32, 12), "a" if x != 128 else "veg",
                       "".join(seam(f"M{x - 10 + k2 * 10},{114 + dy} l-4,28", 3, 0.5) for k2 in range(3)), sw=5)
            i.raw("</g>")
    elif word == "stew":
        i.part(rrect(46, 112, 164, 96, 36), "pot", shadow("M128,112 L220,112 L220,220 L128,220 Z", 0.16) + hi("M64,140 Q64,180 90,196", 5, 0.5))
        for x in (36, 220):
            i.part(rrect(x - 10, 124, 20, 26, 8), "pot", "", sw=5)
        i.part(ellipse(128, 114, 84, 18), "soup", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="URL({k})"/>'
                                                          for x, y, r, k in ((96, 112, 9, "a"), (150, 116, 8, "veg"), (126, 108, 6, "a"), (170, 110, 5, "veg"))), sw=6)
        stalk(i, "M150,108 L196,40", "wood", 8)
        i.part(ellipse(146, 112, 14, 7), "wood", "", sw=4)
    else:  # pie
        i.part("M34,150 L222,150 L206,196 Q128,212 50,196 Z", "dish", shadow("M128,150 L230,150 L230,214 L128,214 Z", 0.14))
        i.part("M40,152 Q44,90 128,84 Q212,90 216,152 Q128,166 40,152 Z", "crust",
               seam("M80,120 Q90,110 100,120 M120,110 Q128,100 136,110 M156,120 Q166,110 176,120", 3, 0.5) + hi("M60,138 Q70,104 110,94", 6, 0.6))
        i.part(rrect(36, 146, 184, 16, 8), "crust", "".join(seam(f"M{x},146 l0,16", 2.5, 0.4) for x in range(52, 220, 16)), sw=5)
        i.part(f"M116,96 Q128,70 140,96 Q128,104 116,96 Z", "a", "", sw=4)
    if t >= 6:
        leaf(i, 196, 98 if word != "skewers" else 60, 40, 30, 10, "veg")
    sparkles(i, t, [(212, 52, 10), (44, 60, 9), (220, 200, 8), (34, 206, 7)])


POTION_SHAPES = {
    "tonic": "M108,58 L148,58 L148,96 Q200,112 200,160 Q200,214 128,216 Q56,214 56,160 Q56,112 108,96 Z",
    "elixir": "M112,40 L144,40 L144,88 Q172,104 172,150 L172,196 Q172,218 128,220 Q84,218 84,196 L84,150 Q84,104 112,88 Z",
    "draught": "M104,64 L152,64 L152,98 L192,120 Q206,128 206,148 L206,196 Q206,216 186,216 L70,216 Q50,216 50,196 L50,148 Q50,128 64,120 L104,98 Z",
    "essence": "M114,48 L142,48 L142,86 Q188,140 178,184 Q168,220 128,222 Q88,220 78,184 Q68,140 114,86 Z",
}


def potion(i, t, name):
    word = name.split()[-1].lower()
    d = POTION_SHAPES[word]
    top = {"tonic": 58, "elixir": 40, "draught": 64, "essence": 48}[word]
    neck_w = {"tonic": 40, "elixir": 32, "draught": 48, "essence": 28}[word]
    liquid = {"tonic": "M58,142 Q128,128 198,142 Q206,214 128,216 Q50,214 58,142 Z",
              "elixir": "M84,136 Q128,124 172,136 L172,196 Q172,218 128,220 Q84,218 84,196 Z",
              "draught": "M50,142 Q128,130 206,142 L206,196 Q206,216 186,216 L70,216 Q50,216 50,196 Z",
              "essence": "M76,150 Q128,136 180,150 Q178,220 128,222 Q78,220 76,150 Z"}[word]
    det = (f'<path d="{liquid}" fill="URL(a)"/>' + shadow("M140,40 L230,40 L230,230 L140,230 Z", 0.12)
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity="0.55"/>' for x, y, r in ((110, 170, 5), (140, 186, 4), (124, 196, 3)))
           + hi(f"M{84 if word != 'elixir' else 96},150 Q{82 if word != 'elixir' else 94},120 {104 if word != 'elixir' else 112},104", 6, 0.75, "#ffffff"))
    i.part(d, "glass", det)
    x0 = 128 - neck_w / 2
    i.part(rrect(x0 - 6, top - 4, neck_w + 12, 14, 6), "collar" if t >= 6 else "glass", "", sw=5)
    i.part(rrect(x0 + 2, top - 30, neck_w - 4, 30, 8), "cork", seam(f"M{x0 + 6},{top - 20} L{x0 + neck_w - 6},{top - 22}", 2.5, 0.4), sw=5)
    if t >= 11:
        M.emblem(i, L.TIER_MOTIF[t], 128, 176 if word != "elixir" else 172, 0.42, "stone")
    if t >= 4:
        i.part(f"M{x0 + neck_w},{top + 6} Q{x0 + neck_w + 30},{top + 10} {x0 + neck_w + 24},{top + 40} L{x0 + neck_w + 8},{top + 30} Z", "label", "", sw=4)
    sparkles(i, t, [(206, 60, 10), (50, 70, 9), (222, 196, 8), (34, 196, 7)])


# ---------------------------------------------------------------- sigils, trophies, specials
ZONE_ORDER = ["hearthmeadow", "ironroot_quarry", "tideglass_coast", "thornwatch_marsh", "sunken_archive", "stormpeak_range",
              "obsidian_foundry", "moonveil_necropolis", "verdant_expanse", "crystal_rift", "voidborne_citadel", "astral_wastes"]


def zone_pal(zone):
    cu, deep, stone, strap, wood_, hic, default = ZONES[zone]
    return {"cu": cu, "cuDeep": deep, "trim": deep, "stone": stone, "gem": stone, "slate": strap, "wood": wood_,
            "a": cu, "b": stone, "bone": g("#fbf3e6", "#e6d8c4", "#b8a48e")}, hic, default


def sigil(i, zone):
    default = ZONES[zone][-1]
    n = ZONE_ORDER.index(zone) + 1
    for f in (-1, 1):
        i.part(f"M{128 + f * 30},54 Q{128 + f * 56},{26} {128 + f * 74},{36} Q{128 + f * 60},{50} {128 + f * 56},{70} Z", "cuDeep", "", sw=5)
    pts = [(128 + 92 * math.cos(math.radians(a)) * (1 if k % 2 == 0 else 0.9), 136 + 92 * math.sin(math.radians(a)) * (1 if k % 2 == 0 else 0.9))
           for k, a in enumerate(range(-90, 270, 15))]
    i.part(poly(pts), "cuDeep", hi("M64,100 Q86,64 128,54", 6, 0.6))
    i.part(circle(128, 136, 70), "cu", shadow(circle(146, 154, 70), 0.14) + seam(ellipse_rev(128, 136, 56, 56), 3.5, 0.4))
    for k in range(n):
        a = math.radians(-90 + 360 / 12 * k)
        i.rivet(128 + 63 * math.cos(a), 136 + 63 * math.sin(a), 4, "stone")
    i.part(circle(128, 136, 40), "trim", "", sw=5)
    M.emblem(i, default if default != "gem" else "crown", 128, 136, 1.0, "stone")


TROPHY_KIND = [("hoard", "sack"), ("antler", "antler"), ("core", "core"), ("ember", "core"), ("eye", "eye"), ("fang", "fang"),
               ("tusk", "fang"), ("scale", "scale"), ("shard", "shard"), ("prism", "shard"), ("crown", "crown"), ("horn", "horn"),
               ("page", "page"), ("key", "key"), ("fragment", "anvil"), ("sceptre", "sceptre"), ("heartwood", "heartwood"),
               ("banner", "banner"), ("maw", "maw")]


def trophy(i, name):
    low = name.lower()
    kind = next(k for w, k in TROPHY_KIND if w in low)
    i.part(ellipse(128, 214, 80, 16), "cuDeep", "", sw=5)
    if kind == "sack":
        i.part("M70,204 Q50,150 84,112 Q72,96 96,90 L160,90 Q184,96 172,112 Q206,150 186,204 Z", "cloth",
               seam("M90,112 Q128,124 166,112", 4, 0.5) + hi("M80,170 Q76,140 96,120", 6, 0.5))
        for x, y in ((106, 82), (132, 74), (152, 86)):
            i.part(circle(x, y, 13), "gem", hi(f"M{x - 6},{y - 3} L{x - 3},{y - 7}", 3, 0.9, "#fff"), sw=4.5)
    elif kind == "antler":
        stroke = "M98,206 Q110,140 96,90 Q90,60 70,40 M100,120 Q130,110 150,76 M104,160 Q140,160 172,132 M150,76 L166,50 M150,76 L178,74"
        stalk(i, stroke, "bone", 24)
        i.raw(f'<path d="{stroke}" fill="none" stroke="#ffffff" stroke-width="5" stroke-opacity="0.45" transform="translate(-4 -2)"/>')
        i.part(poly([(150, 206), (146, 182), (158, 168), (168, 184), (164, 206)]), "stone", "", sw=4.5)
    elif kind in ("core", "eye"):
        i.part("M88,204 L100,164 L156,164 L168,204 Z", "cuDeep", "", sw=5)
        for a in (-60, -20, 20, 60):
            x = 128 + 64 * math.sin(math.radians(a))
            stalk(i, f"M{128 + 24 * math.sin(math.radians(a)):.0f},166 Q{x:.0f},120 128,52", "cu", 7)
        i.part(circle(128, 112, 44), "stone", shadow(circle(144, 128, 44), 0.15) + hi("M100,104 Q104,84 122,78", 6, 0.8, "#ffffff"))
        if kind == "eye":
            i.raw(f'<path d="{ellipse(128, 112, 10, 26)}" fill="#3b2230"/><circle cx="120" cy="100" r="6" fill="#fff"/>')
        elif "frost" in low:
            M.emblem(i, "snowflake", 128, 112, 0.6, "ivory")
        elif "ember" in low:
            M.emblem(i, "flame", 128, 114, 0.7, "gem")
    elif kind in ("fang", "horn"):
        d = "M88,210 Q70,140 106,82 Q130,46 176,36 Q138,80 140,130 Q142,176 160,210 Z" if kind == "fang" else \
            "M70,206 Q70,150 110,118 Q150,86 150,40 Q190,90 170,140 Q150,186 130,206 Z"
        i.part(d, "bone", seam("M100,170 l40,-6 M104,140 l34,-8 M114,110 l28,-10", 3, 0.4) + hi("M98,180 Q90,130 116,90", 6, 0.7))
        if "verdant" in low or "tusk" in low:
            for x, y in ((106, 190), (150, 196)):
                leaf(i, x, y, -30, 26, 9, "stone")
    elif kind == "scale":
        i.part("M128,38 Q206,70 204,140 Q196,200 128,224 Q60,200 52,140 Q50,70 128,38 Z", "cu",
               seam("M128,52 L128,214 M80,100 Q128,130 176,100 M74,150 Q128,182 182,150", 3.5, 0.4) + hi("M70,120 Q74,78 116,56", 7, 0.7))
    elif kind == "shard":
        for x, y, h, w, a in ((96, 204, 110, 22, -20), (160, 204, 120, 22, 18), (128, 206, 170, 30, 0)):
            p = rot([(x - w, y), (x - w, y - h + w), (x, y - h), (x + w, y - h + w), (x + w, y)], x, y, a)
            i.part(poly(p), "stone", shadow(poly([p[2], p[3], p[4], (x, y)]), 0.16) + hi(poly([p[1], p[2], (p[1][0] + 4, p[1][1] + 30)]), 2.5, 0.8, "#fff"), sw=6)
        if "storm" in low:
            M.emblem(i, "bolt", 128, 130, 0.6, "gem")
    elif kind == "crown":
        i.part("M50,196 L40,90 L86,130 L128,64 L170,130 L216,90 L206,196 Z", "cu",
               hi("M58,184 L52,116", 6, 0.6) + seam("M50,170 L206,170", 4, 0.5))
        for x, y in ((40, 90), (128, 64), (216, 90)):
            i.part(circle(x, y, 10), "stone", "", sw=4.5)
        for x in (96, 128, 160):
            i.gem(x, 184, 8)
        if "thorn" in low:
            for x, y, a in ((70, 150, -30), (186, 150, 30), (128, 120, 0)):
                leaf(i, x, y, a, 26, 8, "stone")
    elif kind == "page":
        i.raw('<g transform="rotate(-10 128 128)">')
        i.part("M60,48 L186,48 Q200,48 200,62 L200,206 Q170,196 150,210 Q120,196 96,212 Q76,198 60,206 Z", "page",
               "".join(seam(f"M78,{y} L{180 - (y % 3) * 8},{y}", 3, 0.35) for y in range(76, 190, 16)) + hi("M70,60 L70,190", 4, 0.5))
        M.emblem(i, "eye", 160, 168, 0.5, "stone")
        i.raw("</g>")
    elif kind == "key":
        i.raw('<g transform="rotate(-35 128 128)">')
        i.part(circle(128, 66, 36), "cu", seam(ellipse_rev(128, 66, 16, 16), 3, 0.4))
        i.part(ellipse_rev(128, 66, 16, 16) + " " + circle(128, 66, 36), "cu", "")
        i.part(rrect(118, 98, 20, 120, 8), "cu", hi("M123,106 L123,206", 4, 0.7))
        i.part("M138,180 L170,180 L170,196 L156,196 L156,210 L138,210 Z", "cu", "", sw=5)
        i.gem(128, 66, 9)
        i.raw("</g>")
        i.part(ellipse(72, 190, 26, 9), "stone", "", sw=4)
    elif kind == "anvil":
        i.part("M54,92 L196,92 Q218,94 222,110 Q200,112 184,120 L172,150 L84,150 L74,122 Q50,118 40,104 Q44,92 54,92 Z", "cu",
               hi("M64,100 L180,100", 5, 0.7) + seam("M150,92 L172,150", 4, 0.6))
        i.part("M84,150 L172,150 L184,200 L72,200 Z", "cuDeep", "")
        M.emblem(i, "flame", 128, 176, 0.5, "stone")
    elif kind == "sceptre":
        i.raw('<g transform="rotate(30 128 128)">')
        i.part(rrect(116, 92, 24, 124, 9), "cu", hi("M122,100 L122,206", 4, 0.7) + seam("M116,130 L140,130 M116,176 L140,176", 3.5, 0.5))
        i.part("M92,96 Q84,60 104,40 Q100,64 128,74 Q156,64 152,40 Q172,60 164,96 Z", "cuDeep", "")
        i.part(circle(128, 62, 26), "stone", hi("M114,56 Q116,46 126,42", 4, 0.9, "#ffffff"))
        M.emblem(i, "crescent", 128, 64, 0.55, "cuDeep")
        i.gem(128, 104, 9)
        i.raw("</g>")
    elif kind == "heartwood":
        i.part("M60,190 Q40,120 80,70 Q128,30 176,70 Q216,120 196,190 Q128,212 60,190 Z", "wood",
               "".join(f'<path d="{ellipse(128, 130, 50 * f, 54 * f)}" fill="none" stroke="{OUTLINE}" stroke-width="2.5" stroke-opacity="0.35"/>' for f in (0.85, 0.6)))
        i.part("M128,110 Q148,90 158,110 Q160,130 128,154 Q96,130 98,110 Q108,90 128,110 Z", "stone", "", sw=5)
        leaf(i, 176, 70, 40, 32, 11, "b")
    elif kind == "banner":
        stalk(i, "M64,30 L64,214", "wood", 9)
        i.part("M68,40 L196,40 L180,84 L196,128 L68,128 Z", "cloth", hi("M76,50 L170,50", 4, 0.5))
        M.emblem(i, "voideye", 124, 84, 0.7, "stone")
        i.part(circle(64, 30, 9), "cu", "", sw=4.5)
    elif kind == "maw":
        i.part("M40,150 Q40,80 128,70 Q216,80 216,150 Q190,210 128,214 Q66,210 40,150 Z", "cuDeep", "")
        i.part("M62,140 Q128,110 194,140 Q170,190 128,192 Q86,190 62,140 Z", "dark", "", sw=4, sheen=False)
        for k in range(8):
            x = 74 + k * 16
            i.part(f"M{x - 7},{140 - abs(x - 128) * 0.25:.0f} L{x},{166 - abs(x - 128) * 0.2:.0f} L{x + 7},{140 - abs(x - 128) * 0.25:.0f} Z", "bone", "", sw=3.5)
        for x, y in ((80, 96), (176, 96), (128, 86)):
            M.emblem(i, "star", x, y, 0.3, "stone")


def emblem_item(i, mid):
    if mid == "emblem_bulwark":
        i.part("M128,30 Q196,40 206,60 Q204,160 128,228 Q52,160 50,60 Q60,40 128,30 Z", "cu",
               hi("M66,70 Q70,130 100,180", 7, 0.6) + seam("M128,44 L128,214", 4, 0.4))
        i.part("M128,60 Q178,66 184,80 Q182,148 128,198 Q74,148 72,80 Q78,66 128,60 Z", "slate", "", sw=5)
        M.emblem(i, "chevron", 128, 126, 0.9, "stone")
    elif mid == "emblem_ward":
        i.part(circle(128, 128, 96), "cuDeep", "")
        i.part(circle(128, 128, 78), "slate", "".join(seam(f"M{128 + 64 * math.cos(math.radians(a)):.0f},{128 + 64 * math.sin(math.radians(a)):.0f} l6,6", 3, 0.5) for a in range(0, 360, 30)), sw=5)
        for a in range(0, 360, 60):
            x, y = 128 + 66 * math.cos(math.radians(a)), 128 + 66 * math.sin(math.radians(a))
            i.part(circle(x, y, 7), "stone", "", sw=3.5)
        M.emblem(i, "eye", 128, 128, 1.0, "stone")
    else:
        i.part(circle(128, 128, 92), "cu", shadow(circle(148, 148, 92), 0.14) + seam(ellipse_rev(128, 128, 74, 74), 3.5, 0.4) + hi("M60,110 Q70,62 118,44", 7, 0.6))
        for a in (0, 90, 180, 270):
            i.raw(f'<g transform="rotate({a + 45} 128 128)">')
            i.part("M128,128 Q100,108 110,84 Q128,72 128,96 Q128,72 146,84 Q156,108 128,128 Z", "leafk", "", sw=4.5)
            i.raw("</g>")
        i.part(circle(128, 128, 9), "stone", "", sw=4)


def writ(i):
    i.raw('<g transform="rotate(-12 128 128)">')
    i.part(rrect(56, 60, 144, 138, 8), "page", "".join(seam(f"M76,{y} L{180 - (y % 3) * 10},{y}", 3, 0.35) for y in range(90, 170, 16)) + hi("M64,72 L64,186", 4, 0.5))
    for y in (52, 196):
        i.part(rrect(44, y - 10, 168, 22, 11), "wood", hi(f"M54,{y - 4} L150,{y - 4}", 4, 0.6))
    i.raw("</g>")
    stalk(i, "M156,190 L148,226 M170,188 L176,226", "gem", 7)
    i.part(circle(160, 176, 22), "gem", "", sw=5)
    M.emblem(i, "crown", 160, 176, 0.4, "stone")


def dust(i):
    i.part("M70,214 Q50,160 84,126 Q72,106 96,100 L160,100 Q184,106 172,126 Q206,160 186,214 Z", "cloth",
           seam("M90,126 Q128,138 166,126", 4, 0.5) + hi("M80,180 Q76,150 96,132", 6, 0.5))
    stalk(i, "M96,112 Q128,120 160,112", "twine", 6)
    i.part("M96,100 Q100,60 128,56 Q156,60 160,100 Q128,110 96,100 Z", "stone", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity="0.8"/>' for x, y, r in ((112, 84, 4), (140, 72, 3), (128, 94, 3), (146, 90, 2.5))), sw=5)
    for x, y, r in ((70, 60, 10), (190, 48, 12), (210, 110, 8), (40, 120, 7), (172, 76, 6)):
        sparkle(i, x, y, r)


# ---------------------------------------------------------------- dispatch
def palette_for(row):
    fam, t = row["family"], row.get("tier") or 1
    base = {"twine": g("#e8cc96", "#c09a62", "#8a6a40"), "stem": g("#a8cc78", "#6e9848", "#46682c"),
            "leafk": g("#bcdc88", "#7cac50", "#4e7c34"), "rock": ROCK, "stemw": g("#fbf6ea", "#e8dcc4", "#b8a688"),
            "dark": g("#6a4a5a", "#4a3040", "#2e1e2a"), "cloth": g("#e8c89c", "#c49a6c", "#8e6c4a"),
            "page": g("#fbf4e2", "#e8d8b4", "#b8a07a"), "bone": g("#fbf3e6", "#e6d8c4", "#b8a48e")}
    hic = "#fff6ea"
    if fam in ("ore", "bar"):
        cu, deep, hic, _ = L.METALS[t]
        base.update(cu=cu, cuDeep=deep, top=lighten(cu, 0.35), rock=DARKROCK if t >= 15 else ROCK, stone=L.GEMS[t])
    elif fam == "wood":
        w = L.WOODS[t]
        base.update(bark=darken(w, 0.82), grain=lighten(w, 0.3), stone=L.GEMS[t])
        if t == 2:
            base["bark"] = g("#fbf8f0", "#e8e2d4", "#b4aa98")
    elif fam == "herb":
        c = HERBS[t][0]
        base.update(a=c, b=lighten(c, 0.5) if HERBS[t][1] != "moss" else darken(c, 0.7), stone=c)
        if HERBS[t][1] in ("flower", "lotus"):
            base["b"] = g("#fff4b0", "#f4cc50", "#b88a28")
    elif fam == "fish":
        body, fin, _ = FISH[t]
        base.update(a=body, b=lighten(body, 0.55), fin=g(fin, darken((fin,) * 3, 0.85)[1], darken((fin,) * 3, 0.62)[2]))
    elif fam == "gem":
        c = L.GEMS[t]
        base.update(a=c, b=lighten(c, 0.4))
    elif fam == "hide":
        fur_, acc, _ = HIDES[t]
        base.update(a=fur_, b=acc or darken(fur_, 0.8))
    elif fam == "fibre":
        c = FIBRES[t][0]
        base.update(a=c, b=darken(c, 0.82), wood=L.WOODS[min(20, t)])
    elif fam == "food":
        tier_c = max(k for k in CERAMIC if k <= t)
        fc = FISH[t][0]
        base.update(dish=CERAMIC[tier_c], pot=darken(CERAMIC[tier_c], 0.8) if t < 11 else L.METALS[t][0], a=fc,
                    soup=g("#f6d8a0", "#e0aa62", "#a87038"), veg=g("#c4e08c", "#86b454", "#56823a"),
                    crust=g("#f8d8a0", "#e0a85c", "#a8703a"), wood=L.WOODS[4])
    elif fam == "potion":
        c = HERBS[t][0]
        base.update(a=c, glass=GLASS, cork=CORK, collar=L.METALS[t][0], label=g("#fbf4e2", "#e8d8b4", "#b8a07a"), stone=lighten(c, 0.3))
    elif fam in ("sigil", "trophy"):
        zone = row.get("zone") or row["id"].replace("sigil_", "")
        p, hic, _ = zone_pal(zone)
        base.update(p)
        base["cloth"] = darken(p["cuDeep"], 0.9)
    elif fam == "emblem":
        base.update(cu=L.METALS[6][0], cuDeep=L.METALS[6][1], slate=L.SLATE, stone=L.GEMS[{"emblem_bulwark": 9, "emblem_ward": 7}.get(row["id"], 20)])
    elif fam == "writ":
        base.update(gem=g("#e88a84", "#c44a48", "#86282c"), stone=L.METALS[6][0], wood=L.WOODS[8])
    elif fam == "currency":
        base.update(stone=g("#f4ecff", "#c8b8f4", "#8c7ccc"), cloth=g("#b8a4d8", "#7c68ac", "#4e4078"))
    return base, hic


def trophy_zones(rows):
    """Trophies are listed two per zone (first boss, final boss) in zone order."""
    trophies = [r["id"] for r in rows if r["family"] == "trophy"]
    assert len(trophies) == 2 * len(ZONE_ORDER)
    return {mid: ZONE_ORDER[k // 2] for k, mid in enumerate(trophies)}


def draw(row, prefix, tz):
    fam, t = row["family"], row.get("tier") or 1
    if fam == "trophy":
        row = {**row, "zone": tz[row["id"]]}
    pal, hic = palette_for(row)
    i = L.Icon(prefix, style(t, pal))
    if fam == "ore":
        ore(i, t)
    elif fam == "bar":
        bar(i, t)
    elif fam == "wood":
        wood(i, t)
    elif fam == "herb":
        herb(i, t)
    elif fam == "fish":
        fish(i, t)
    elif fam == "gem":
        gem(i, t)
    elif fam == "hide":
        hide(i, t)
    elif fam == "fibre":
        fibre(i, t)
    elif fam == "food":
        food(i, t, row["name"])
    elif fam == "potion":
        potion(i, t, row["name"])
    elif fam == "sigil":
        sigil(i, row["id"].replace("sigil_", ""))
    elif fam == "trophy":
        trophy(i, row["name"])
    elif fam == "emblem":
        emblem_item(i, row["id"])
    elif fam == "writ":
        writ(i)
    elif fam == "currency":
        dust(i)
    return i.render(1.0)


def svg_doc(row, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" role="img" '
            'aria-labelledby="title desc">'
            f'<title id="title">{row["name"].replace("&", "and")}</title>'
            f'<desc id="desc">Soft storybook {row["family"]} icon; transparent background. Catalogue ID {row["id"]}.</desc>{body}</svg>\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ART, "svg"))
    ap.add_argument("--preview-dir")
    ap.add_argument("--only")
    a = ap.parse_args()
    rows = json.load(open(os.path.join(ART, "manifest.json")))["items"]
    if a.only:
        rows = [r for r in rows if any(k in r["id"] for k in a.only.split(","))]
    tz = trophy_zones(json.load(open(os.path.join(ART, "manifest.json")))["items"])
    os.makedirs(a.out, exist_ok=True)
    for r in rows:
        with open(os.path.join(a.out, f"{r['id']}.svg"), "w") as f:
            f.write(svg_doc(r, draw(r, "t", tz)))
    print(f"wrote {len(rows)} SVGs to {a.out}")
    if a.preview_dir:
        groups = {}
        for r in rows:
            groups.setdefault(r["family"] if r["family"] not in ("emblem", "writ", "currency") else "special", []).append(r)
        for gname, its in groups.items():
            cell, cols = 120, 10
            nrows = -(-len(its) // cols)
            W, H = cols * (cell + 14) + 14, nrows * (cell + 64) + 14
            parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
                     f'<rect width="{W}" height="{H}" fill="#f7ecd6"/>']
            for k, r in enumerate(its):
                x, y = 14 + (k % cols) * (cell + 14), 14 + (k // cols) * (cell + 64)
                parts.append(f'<svg x="{x}" y="{y}" width="{cell}" height="{cell}" viewBox="0 0 256 256">{draw(r, f"a{k}", tz)}</svg>')
                parts.append(f'<rect x="{x}" y="{y + cell + 4}" width="44" height="44" rx="7" fill="#2c2430"/>'
                             f'<svg x="{x + 2}" y="{y + cell + 6}" width="40" height="40" viewBox="0 0 256 256">{draw(r, f"b{k}", tz)}</svg>')
                nm = r["name"].replace("&", "and").replace("’", "'")
                parts.append(f'<text x="{x + 48}" y="{y + cell + 20}" font-family="sans-serif" font-size="10" fill="#6b2a35">{nm[:13]}</text>'
                             f'<text x="{x + 48}" y="{y + cell + 33}" font-family="sans-serif" font-size="10" fill="#6b2a35">{nm[13:26]}</text>')
            parts.append("</svg>")
            with open(os.path.join(a.preview_dir, f"items_{gname}.svg"), "w") as f:
                f.write("".join(parts))


if __name__ == "__main__":
    main()
