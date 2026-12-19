"""Shared emblem and fin motifs for the soft storybook equipment art (decision 128).

Emblems are drawn in unit coordinates (radius about 20) and placed at a per-slot anchor,
so a crafted tier-11+ item or a zone drop carries one readable symbol. Fins are swept,
wing-like plates added behind armour and shields.
"""
import math

from equipment_metal_ladder import OUTLINE, circle, ellipse, hi, rrect, seam

MOSS = ("#c2d596", "#8aa862", "#5a7444")
BONE = ("#fbf6ea", "#e6dcc6", "#b6a88c")
EXTRA = {"moss": MOSS, "bone": BONE}

# Anchor for the emblem per slot: local point, and the slot's own transform chain
# (applied innermost first) so the emblem lands on the drawn item in icon coordinates.
def _rot(p, deg, c=(128, 128)):
    a = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def _ts(p, tx, ty, s):
    return (tx + s * (p[0] - 128), ty + s * (p[1] - 128))


ANCHORS = {
    "sword": (lambda: _rot(_ts((128, 104), 128, 132, 1.08), 45), 0.78, "stone"),
    "axe": (lambda: _rot(_ts((76, 98), 130, 132, 0.95), 38), 0.85, "stone"),
    "dagger": (lambda: _rot(_ts((128, 108), 128, 130, 1.12), 45), 0.72, "stone"),
    "bow": (lambda: _rot(_ts((95, 128), 124, 128, 0.97), 45), 0.8, "stone"),
    "staff": (lambda: _rot(_ts((128, 50), 128, 132, 1.04), 35), 0.72, "cu"),
    "shield": (lambda: (128, 118), 1.05, "stone"),
    "helm": (lambda: (128, 90), 1.0, "stone"),
    "chest": (lambda: (128, 146), 1.15, "stone"),
    "legs": (lambda: (128, 53), 0.72, "stone"),
    "gloves": (lambda: _rot((128, 146), -8, (128, 140)), 0.72, "stone"),
    "boots": (lambda: (108, 94), 1.0, "stone"),
    "amulet": (lambda: (128, 166), 0.9, "cu"),
    "ring": (lambda: (128, 86), 0.66, "cu"),
    "earring": (lambda: None, 0.5, "cu"),   # two anchors, see place_emblem
}

FIN_ANCHORS = {   # (x, y, direction, scale) behind the main shape
    "helm": [(64, 136, -1, 0.72), (192, 136, 1, 0.72)],
    "shield": [(62, 80, -1, 0.66), (194, 80, 1, 0.66)],
    "chest": [(52, 112, -1, 0.56), (204, 112, 1, 0.56)],
    "legs": [(66, 86, -1, 0.6), (190, 86, 1, 0.6)],
    "boots": [(72, 72, -1, 0.7)],
    "gloves": [(74, 196, -1, 0.6), (182, 192, 1, 0.6)],
}


class _Emb:
    def __init__(self, i, x, y, s):
        self.i, self.s = i, s
        i.raw(f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">')

    def part(self, d, kind, det="", sw=6, sheen=True):
        self.i.part(d, kind, det, sw=sw / self.s, sheen=sheen)

    def stroke(self, d, kind, w=4.5):
        o = (w + 5) / self.s
        self.i.raw(f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="{o:.2f}"/>'
                   f'<path d="{d}" fill="none" stroke="URL({kind})" stroke-width="{w / self.s:.2f}"/>')

    def seam(self, d, w=3, op=0.5):
        return seam(d, w / self.s, op)

    def hi(self, d, w=3, op=0.85, col="#ffffff"):
        return hi(d, w / self.s, op, col)

    def close(self):
        self.i.raw("</g>")


def emblem(i, name, x, y, s, kind="stone", kind2="cuDeep"):
    for k, v in EXTRA.items():
        i.st.palette.setdefault(k, v)
    e = _Emb(i, x, y, s)
    H = e.hi("M-8,-10 L-4,-14", 3)
    if name == "leafswoosh":
        e.part("M-20,10 Q-8,-22 20,-16 Q0,-8 -20,10 Z", kind, e.hi("M-8,-6 Q0,-14 10,-15", 2.5))
        e.part("M-14,18 Q4,2 22,4 Q4,12 -14,18 Z", kind2)
    elif name == "chevron":
        e.part("M-20,-14 L0,0 L20,-14 L20,0 L0,16 L-20,0 Z", kind, e.hi("M-16,-6 L-4,2", 2.5))
    elif name == "crescent":
        e.part("M4,-20 A20,20 0 1 0 4,20 A15,15 0 1 1 4,-20 Z", kind, e.hi("M-8,-10 Q-12,0 -8,8", 3))
    elif name == "sun":
        for k in range(8):
            a = k * 45
            e.i.raw(f'<g transform="rotate({a})">')
            e.part("M-5,-12 Q0,-28 5,-12 Z", kind2, sw=4.5, sheen=False)
            e.i.raw("</g>")
        e.part(circle(0, 0, 12), kind, e.hi("M-6,-4 Q-4,-8 0,-9", 2.5))
    elif name == "voideye":
        e.part("M-22,0 Q0,-18 22,0 Q0,18 -22,0 Z", kind, e.hi("M-12,-4 Q-4,-10 4,-10", 2.5))
        e.part(circle(0, 0, 7), "void", e.hi("M-3,-3 L-1,-4", 2), sw=4, sheen=False)
    elif name == "star":
        e.i.raw('<g transform="rotate(45) scale(0.6)">')
        e.part("M0,-22 Q4,-4 22,0 Q4,4 0,22 Q-4,4 -22,0 Q-4,-4 0,-22 Z", kind2, sw=6 / 0.6 * 0.75, sheen=False)
        e.i.raw("</g>")
        e.part("M0,-24 Q4,-4 24,0 Q4,4 0,24 Q-4,4 -24,0 Q-4,-4 0,-24 Z", kind, e.hi("M-3,-14 L-2,-8", 2.5))
    elif name == "fangs":
        for x in (-12, 0, 12):
            e.part(f"M{x-6},-10 Q{x},-12 {x+6},-10 Q{x+3},8 {x},{20 if x == 0 else 14} Q{x-3},8 {x-6},-10 Z", "bone", sw=4.5)
        e.part(rrect(-22, -20, 44, 12, 6), kind2, sw=5)
    elif name == "claws":
        for x, a in ((-12, -12), (0, 0), (12, 12)):
            e.i.raw(f'<g transform="rotate({a} {x} 10)">')
            e.part(f"M{x-6},16 Q{x-4},-8 {x+4},-20 Q{x+2},-4 {x+6},16 Z", "bone", sw=4.5)
            e.i.raw("</g>")
    elif name == "arch":
        e.part("M-15,20 L-15,-2 Q-15,-20 0,-25 Q15,-20 15,-2 L15,20 Z", kind,
               e.seam("M0,-20 L0,20") + e.seam("M-15,4 L15,4") + e.hi("M-9,-4 Q-9,-14 -2,-18", 2.5))
    elif name == "swirl":
        e.stroke("M2,4 Q-6,4 -6,-4 Q-6,-14 6,-14 Q18,-14 18,0 Q18,18 0,18 Q-20,18 -20,-2", kind, 5)
    elif name == "tree":
        e.stroke("M0,22 L0,0 M0,6 Q-12,0 -16,-12 M0,0 Q10,-8 12,-20 M0,10 Q12,6 18,-2", kind2, 4.5)
        for x, y in ((-16, -14), (12, -22), (18, -4), (0, -6)):
            e.part(circle(x, y, 6), kind, sw=4, sheen=False)
    elif name == "crown":
        e.part("M-20,12 L-20,-8 L-10,2 L0,-14 L10,2 L20,-8 L20,12 Z", kind2, e.hi("M-16,6 L-16,-2", 2.5))
        for x, y in ((-20, -8), (0, -14), (20, -8)):
            e.part(circle(x, y - 2, 4), kind, sw=3.5, sheen=False)
    elif name == "flame":
        e.part("M0,-24 Q16,-6 13,8 Q10,20 0,20 Q-10,20 -13,8 Q-15,-4 -4,-12 Q-4,-2 2,0 Q6,-12 0,-24 Z", kind,
               e.hi("M-8,6 Q-8,-2 -4,-6", 2.5))
        e.part("M0,0 Q7,8 5,13 Q3,18 0,18 Q-3,18 -5,13 Q-6,8 0,0 Z", "bone", sw=3.5, sheen=False)
    elif name == "shell":
        e.part("M0,18 L-21,-4 Q-12,-21 0,-21 Q12,-21 21,-4 Z", kind,
               "".join(e.seam(f"M0,16 L{x},{y}", 2.5, 0.45) for x, y in ((-14, -14), (-5, -20), (5, -20), (14, -14)))
               + e.hi("M-14,-8 Q-8,-16 -2,-18", 2.5))
        e.part(rrect(-7, 12, 14, 9, 4), kind2, sw=4)
    elif name == "pearl":
        e.part("M0,18 L-21,-2 Q-12,-19 0,-19 Q12,-19 21,-2 Z", kind2,
               "".join(e.seam(f"M0,16 L{x},{y}", 2.5, 0.45) for x, y in ((-14, -12), (-5, -18), (5, -18), (14, -12))))
        e.part(circle(0, 6, 9), "bone", e.hi("M-4,3 L-2,1", 2.5), sw=4.5)
    elif name == "scales":
        for x, y in ((-10, -8), (10, -8), (0, 6)):
            e.part(f"M{x-11},{y} A11,11 0 0 1 {x+11},{y} Q{x+9},{y+12} {x},{y+14} Q{x-9},{y+12} {x-11},{y} Z", kind,
                   e.hi(f"M{x-6},{y-2} Q{x-4},{y-6} {x},{y-7}", 2.2), sw=4.5)
    elif name == "eye":
        e.part("M-22,0 Q0,-18 22,0 Q0,18 -22,0 Z", "bone", sw=5)
        e.part(circle(0, 0, 9), kind, sw=4)
        e.part(circle(0, 0, 4), "void", e.hi("M-2,-2 L-1,-3", 1.5), sw=3, sheen=False)
    elif name == "leaves":
        for a, ln in ((-150, 24), (-30, 24), (-90, 18)):
            e.i.raw(f'<g transform="rotate({a})">')
            e.part(f"M0,0 Q{ln*0.5},{-ln*0.42:.1f} {ln},0 Q{ln*0.5},{ln*0.42:.1f} 0,0 Z", "moss",
                   e.seam(f"M2,0 L{ln*0.8:.1f},0", 2, 0.45), sw=4.5)
            e.i.raw("</g>")
        e.part(circle(0, 0, 6), kind, sw=4, sheen=False)
    elif name == "crystal":
        e.i.raw('<g transform="rotate(-24 0 16)">')
        e.part("M0,-16 L6,-4 L3,16 L-3,16 L-6,-4 Z", kind, sw=4.5)
        e.i.raw('</g><g transform="rotate(24 0 16)">')
        e.part("M0,-16 L6,-4 L3,16 L-3,16 L-6,-4 Z", kind, sw=4.5)
        e.i.raw("</g>")
        e.part("M0,-26 L9,-8 L5,18 L-5,18 L-9,-8 Z", kind, e.seam("M0,-22 L0,16", 2, 0.35) + e.hi("M-5,-8 L-2,-16", 2.5))
    elif name == "bolt":
        e.part("M5,-24 L-12,4 L-1,4 L-6,24 L13,-6 L2,-6 Z", kind, e.hi("M2,-16 L-6,0", 2.5))
    elif name == "snowflake":
        e.stroke("M0,-20 L0,20 M-17,-10 L17,10 M-17,10 L17,-10 M-5,-15 L0,-10 L5,-15 M-5,15 L0,10 L5,15", "bone", 4)
        e.part(circle(0, 0, 5), kind, sw=3.5, sheen=False)
    elif name == "quill":
        e.part("M-14,20 Q-14,-6 16,-22 Q12,4 -14,20 Z", "bone",
               e.seam("M-12,18 Q0,-2 14,-20", 2.5, 0.5) + e.seam("M-6,4 L2,6 M-2,-4 L6,-2", 2, 0.35))
        e.part("M-18,24 L-12,14 L-8,18 Z", "void", sw=3.5, sheen=False)
    elif name == "book":
        e.part("M-20,-14 Q-10,-18 0,-12 Q10,-18 20,-14 L20,16 Q10,12 0,18 Q-10,12 -20,16 Z", "bone",
               e.seam("M0,-12 L0,18", 2.5, 0.6) + e.seam("M-14,-4 L-5,-2 M-14,4 L-5,6 M5,-2 L14,-4 M5,6 L14,4", 2, 0.35))
        e.part(rrect(-3, -16, 6, 12, 3), kind, sw=3, sheen=False)
    elif name == "skull":
        e.part("M-16,2 Q-16,-20 0,-20 Q16,-20 16,2 Q16,10 10,12 L10,18 L-10,18 L-10,12 Q-16,10 -16,2 Z", "bone",
               e.seam("M-4,18 L-4,13 M4,18 L4,13", 2, 0.5) + e.hi("M-10,-8 Q-8,-14 -2,-16", 2.5))
        e.part(circle(-7, -1, 5), "void", sw=3, sheen=False)
        e.part(circle(7, -1, 5), "void", sw=3, sheen=False)
    elif name == "horns":
        e.part("M-4,12 Q-24,8 -22,-14 Q-14,-4 -4,-2 Z", "bone", e.seam("M-16,-4 L-12,0 M-20,2 L-14,4", 2, 0.4), sw=4.5)
        e.part("M4,12 Q24,8 22,-14 Q14,-4 4,-2 Z", "bone", sw=4.5)
        e.part(circle(0, 6, 7), kind, sw=4, sheen=False)
    elif name == "wave":
        e.stroke("M-22,-6 Q-11,-16 0,-6 Q11,4 22,-6", kind, 5)
        e.stroke("M-22,8 Q-11,-2 0,8 Q11,18 22,8", kind2, 5)
    elif name == "paw":
        e.part("M-12,10 Q-12,-2 0,-2 Q12,-2 12,10 Q12,18 0,18 Q-12,18 -12,10 Z", kind, sw=4.5)
        for x, y in ((-16, -6), (-6, -16), (6, -16), (16, -6)):
            e.part(circle(x, y, 5), kind, sw=3.5, sheen=False)
    elif name == "bubbles":
        for x, y, r in ((-8, 6, 11), (10, -6, 8), (6, 14, 5)):
            e.part(circle(x, y, r), kind, e.hi(f"M{x-r*0.5:.1f},{y-r*0.3:.1f} L{x-r*0.2:.1f},{y-r*0.55:.1f}", 2.2), sw=4)
    elif name == "bell":
        e.part("M-16,12 Q-16,-18 0,-18 Q16,-18 16,12 Z", kind2, e.hi("M-10,6 Q-10,-8 -4,-12", 2.5))
        e.part(rrect(-20, 10, 40, 8, 4), kind2, sw=4.5)
        e.part(circle(0, 20, 5), kind, sw=3.5, sheen=False)
    elif name == "heart":
        e.part("M0,20 C-14,10 -22,2 -21,-7 C-20,-16 -10,-19 -4,-14 Q-1,-11 0,-8 Q1,-11 4,-14 C10,-19 20,-16 21,-7 "
               "C22,2 14,10 0,20 Z", kind, e.hi("M-14,-6 Q-12,-12 -7,-13", 2.5))
    elif name == "antlers":
        for f in (-1, 1):
            e.part(f"M{f*2},14 Q{f*4},-4 {f*14},-18 Q{f*16},-14 {f*12},-10 Q{f*18},-10 {f*22},-14 "
                   f"Q{f*22},-8 {f*12},-4 Q{f*8},4 {f*8},14 Z", "bone", sw=4.5)
    elif name == "feather":
        e.part("M-12,20 Q-16,-6 14,-22 Q14,6 -12,20 Z", kind,
               e.seam("M-10,18 Q0,-2 12,-20", 2.5, 0.5) + e.seam("M-6,2 L2,6 M-2,-8 L6,-4", 2, 0.35))
    else:   # gem
        e.part(circle(0, 0, 18), kind2, sw=5)
        e.part(circle(0, 0, 12), kind,
               "".join(e.seam(f"M0,0 L{12*math.cos(math.radians(a)):.1f},{12*math.sin(math.radians(a)):.1f}", 1.8, 0.35)
                       for a in range(-90, 270, 60)) + H, sw=4)
    e.close()


def place_emblem(i, slot, name, scale=1.0, kind=None):
    fn, s, k = ANCHORS[slot]
    kind = kind or k
    if slot == "earring":
        for x, y in ((90, 158), (166, 170)):
            emblem(i, name, x, y, s * scale, kind)
        return
    x, y = fn()
    emblem(i, name, x, y, s * scale, kind)


def fin(i, x, y, f, s, kind="cuDeep"):
    i.raw(f'<g transform="translate({x} {y}) scale({-f * s:.3f} {s:.3f})">')
    d = "M0,0 Q-20,-30 -50,-34 Q-40,-24 -44,-14 Q-30,-14 -32,-4 Q-20,-4 -16,8 Q-6,6 0,0 Z"
    i.part(d, kind, seam("M-6,-2 Q-24,-14 -40,-26", 3 / s, 0.45) + seam("M-8,2 Q-20,-4 -28,-8", 2.5 / s, 0.35)
           + hi("M-14,-14 Q-26,-24 -38,-28", 3 / s, 0.8), sw=6 / s)
    i.raw("</g>")


def place_fins(i, slot, kind="cuDeep"):
    anchors = FIN_ANCHORS.get(slot)
    if not anchors:
        return False
    body, i.body = i.body, []
    for x, y, f, s in anchors:
        fin(i, x, y, f, s, kind)
    i.body = i.body + body
    return True
