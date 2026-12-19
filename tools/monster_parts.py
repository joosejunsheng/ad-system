"""Creature toolkit for the soft storybook monster portraits (decision 129).

Same visual language as the equipment icons (decision 128): thick burgundy outlines, soft gradient
fills, a sheen from the upper left and a shade to the lower right, rounded joins. Every archetype
function draws one body plan into a 256x256 frame; a context object `c` carries the zone palette
roles, rank and zone dressing so one body plan reads differently in each zone and rank.
"""
import math

import equipment_motifs as M
from equipment_metal_ladder import IVORY, OUTLINE, VOID, circle, ellipse, hi, rrect, seam, shadow

PUPIL = "#3b2230"
SW = 6


def g3(a, b, c):
    return (a, b, c)


# Zone material palettes. Each role is a 3-stop gradient (light, mid, dark).
BASE = {
    "ivory": IVORY, "void": VOID, "bone": g3("#fbf3e6", "#e6d8c4", "#b8a48e"),
    "pink": g3("#f8c4c0", "#e8948e", "#b8646a"), "dark": g3("#7a6474", "#54404e", "#36283a"),
    "leaf": g3("#c4dc90", "#8fb860", "#5e8a3e"), "wood": g3("#c89a6c", "#9a6c48", "#6a4630"),
}
ZP = {
    "hearthmeadow": dict(fur=g3("#e2c09a", "#c0946a", "#8e6446"), hide=g3("#d8b48c", "#b08660", "#7e5a40"),
                         shell=g3("#f4bc8a", "#d88858", "#a05a3a"), metal=g3("#f4bc8a", "#d88858", "#a05a3a"),
                         plant=g3("#bcd88a", "#8eb45c", "#5e8a3c"), glow=g3("#fff0a8", "#f8cc62", "#d0963c"),
                         cloth=g3("#ecd0aa", "#c8a07a", "#987050"), ecto=g3("#fff6d4", "#f4dc98", "#d4b46a"),
                         stone=g3("#d8ccb8", "#ac9c84", "#7a6a58"), accent=g3("#f2a68e", "#d8735e", "#a24c44")),
    "ironroot_quarry": dict(fur=g3("#cfbca8", "#a48c78", "#736050"), hide=g3("#c4b098", "#98826c", "#6a5848"),
                            shell=g3("#d8c4aa", "#a8927a", "#786652"), metal=g3("#c4cad8", "#9098b0", "#62688a"),
                            plant=g3("#b4c48a", "#88985e", "#5c6a40"), glow=g3("#ffd890", "#f4a446", "#c26a2a"),
                            cloth=g3("#d8b48a", "#a8845e", "#785a40"), ecto=g3("#ffe8b8", "#f6c070", "#cc8a42"),
                            stone=g3("#d4c6b2", "#a49480", "#74665a"), accent=g3("#f4b070", "#d87c3e", "#a2522a")),
    "tideglass_coast": dict(fur=g3("#b8e2d8", "#7cbab2", "#4e8886"), hide=g3("#a8d8d4", "#6eaeb0", "#467e86"),
                            shell=g3("#fac0ac", "#e48676", "#aa5660"), metal=g3("#f2d49a", "#caa264", "#8e6c42"),
                            plant=g3("#acd098", "#72a46e", "#4a7454"), glow=g3("#d4f8f4", "#82dcdc", "#3e9eac"),
                            cloth=g3("#f6ecd8", "#dcc8a8", "#aa9270"), ecto=g3("#e0fcf8", "#a0e8e8", "#58b4c0"),
                            stone=g3("#e4f2f0", "#b0d4d4", "#7aa4ac"), accent=g3("#fac0ac", "#e48676", "#aa5660")),
    "thornwatch_marsh": dict(fur=g3("#bcc088", "#8e945c", "#62683e"), hide=g3("#b4a07c", "#867058", "#5c4a3c"),
                             shell=g3("#a8b47a", "#788650", "#505c36"), metal=g3("#a8aa8c", "#7c7e66", "#565846"),
                             plant=g3("#aabc78", "#768a4c", "#4e5e32"), glow=g3("#eaf690", "#bcd848", "#80a42a"),
                             cloth=g3("#c0a0b8", "#8e708c", "#624c64"), ecto=g3("#f0fac0", "#cce07c", "#94ac48"),
                             stone=g3("#b8b4a0", "#8a8674", "#605c50"), accent=g3("#c8a2c8", "#9a6e9c", "#6a4870")),
    "sunken_archive": dict(fur=g3("#b8c8c0", "#869c94", "#5a706c"), hide=g3("#a8c8bc", "#709c90", "#4a706a"),
                           shell=g3("#b4d0c4", "#78a496", "#4e7670"), metal=g3("#b0d0c0", "#729e90", "#4a706a"),
                           plant=g3("#a8c4a0", "#709070", "#4c684e"), glow=g3("#d4f4ff", "#84d0f4", "#4a92c4"),
                           cloth=g3("#98a8d0", "#6676a4", "#465078"), ecto=g3("#e0f6ff", "#a4dcf8", "#64a4d4"),
                           stone=g3("#f6ecd4", "#e0cca4", "#b49c74"), accent=g3("#f0d28c", "#c8a058", "#8e6c3a")),
    "stormpeak_range": dict(fur=g3("#f8f4f0", "#d6d2da", "#a4a2b6"), hide=g3("#c8c4cc", "#9a96a8", "#6c6a80"),
                            shell=g3("#bcc0d0", "#8a8ea8", "#5e6280"), metal=g3("#c0cce4", "#8a9cc4", "#5c6c98"),
                            plant=g3("#b8ccb4", "#88a088", "#5c7462"), glow=g3("#fffab8", "#f8e264", "#caa834"),
                            cloth=g3("#a8bee4", "#7090c4", "#4c6298"), ecto=g3("#f4fbff", "#c8e4fa", "#8eb4e0"),
                            stone=g3("#c4c8d6", "#9296ac", "#646880"), accent=g3("#a8c4ec", "#7092cc", "#4a649c")),
    "obsidian_foundry": dict(fur=g3("#b4a49c", "#86766e", "#5a4c4a"), hide=g3("#8e7e84", "#64565e", "#40363e"),
                             shell=g3("#7e7288", "#544a5c", "#342c3a"), metal=g3("#7e7488", "#524a5a", "#322c38"),
                             plant=g3("#a09080", "#746456", "#4e423a"), glow=g3("#ffd07c", "#f48c3c", "#c24e22"),
                             cloth=g3("#d0706a", "#9a4442", "#682a30"), ecto=g3("#ffe0a8", "#f8a85a", "#d06a32"),
                             stone=g3("#8a8090", "#605868", "#3e3844"), accent=g3("#ffc070", "#f08038", "#c04a20")),
    "moonveil_necropolis": dict(fur=g3("#b8b0c8", "#8a809e", "#5e5674"), hide=g3("#c8c0d4", "#9890aa", "#6a6280"),
                                shell=g3("#c4bcd8", "#958cb0", "#666084"), metal=g3("#cac8e0", "#9c98bc", "#6c6890"),
                                plant=g3("#a8b0a8", "#7a847c", "#545c58"), glow=g3("#e4f4ff", "#a8d4f8", "#6c98d4"),
                                cloth=g3("#a494c4", "#706094", "#4a3e68"), ecto=g3("#eef8ff", "#bcdcf8", "#84a8dc"),
                                stone=g3("#d4d0dc", "#a6a2b4", "#78748a"), accent=g3("#d8ccf4", "#a896d8", "#7462a8")),
    "verdant_expanse": dict(fur=g3("#d4ac7c", "#a67a50", "#745234"), hide=g3("#b4a47c", "#867652", "#5c5038"),
                            shell=g3("#a8cc80", "#74a050", "#4c7434"), metal=g3("#c8b48a", "#9a865c", "#6c5c3c"),
                            plant=g3("#bce088", "#80b44e", "#508430"), glow=g3("#fff4a4", "#f4cc54", "#c49432"),
                            cloth=g3("#d8bc8c", "#aa8a5c", "#7a603e"), ecto=g3("#f6fcc4", "#d8ec84", "#a0c04c"),
                            stone=g3("#c4bca0", "#969074", "#6a6650"), accent=g3("#f4a0a4", "#dc6878", "#a4404e")),
    "crystal_rift": dict(fur=g3("#c4bcd4", "#958ca8", "#686080"), hide=g3("#bcb4d0", "#8c84a6", "#60587c"),
                         shell=g3("#f4ecff", "#ccbcf4", "#9282cc"), metal=g3("#d8d4ec", "#a8a2cc", "#7670a0"),
                         plant=g3("#b8d4c8", "#84a8a0", "#5a7a78"), glow=g3("#ffe0f6", "#f4a4dc", "#bc6aac"),
                         cloth=g3("#c8b4e4", "#9a84c4", "#6c5a98"), ecto=g3("#fff0fc", "#f8c8ec", "#d48ec4"),
                         stone=g3("#f4ecff", "#ccbcf4", "#9282cc"), accent=g3("#c8f4f8", "#84d4e4", "#4ea0b8")),
    "voidborne_citadel": dict(fur=g3("#8c7ca0", "#625474", "#40364e"), hide=g3("#9484aa", "#685a80", "#463c58"),
                              shell=g3("#887aa4", "#5e5078", "#3e3452"), metal=g3("#8a7c9e", "#5e5274", "#3c344e"),
                              plant=g3("#8c8ca4", "#62627c", "#424256"), glow=g3("#f0d4ff", "#c08cf4", "#7e4cbc"),
                              cloth=g3("#7a5e98", "#54406e", "#36284a"), ecto=g3("#f4e4ff", "#d4acf8", "#9c6cd4"),
                              stone=g3("#a498b8", "#786c8c", "#524862"), accent=g3("#f0d4ff", "#c08cf4", "#7e4cbc")),
    "astral_wastes": dict(fur=g3("#a8acdc", "#767cb8", "#4e5288"), hide=g3("#9ca2d4", "#6c72ac", "#464a80"),
                          shell=g3("#9aa2dc", "#6670b4", "#424884"), metal=g3("#98a0d8", "#6068a8", "#3c4078"),
                          plant=g3("#a4b4d4", "#7484ac", "#4c5a80"), glow=g3("#fff4c0", "#f6d064", "#c09434"),
                          cloth=g3("#5c5a9c", "#3e3c74", "#28264e"), ecto=g3("#f8f4ff", "#dcd4fc", "#a8a0e0"),
                          stone=g3("#c4c8e8", "#9298c8", "#626898"), accent=g3("#fff0b0", "#f2c860", "#b88a34")),
}
ZP["world_boss"] = ZP["obsidian_foundry"]

# A small prop or mark from each zone, worn by normals and elites so shared body plans read local.
ZONE_DECO = {"hearthmeadow": "leaves", "ironroot_quarry": "crystal", "tideglass_coast": "shell",
             "thornwatch_marsh": "leaves", "sunken_archive": "book", "stormpeak_range": "bolt",
             "obsidian_foundry": "flame", "moonveil_necropolis": "crescent", "verdant_expanse": "leaves",
             "crystal_rift": "crystal", "voidborne_citadel": "voideye", "astral_wastes": "star"}


class Ctx:
    def __init__(self, zone, rank, name, family):
        self.zone, self.rank, self.name, self.family = zone, rank, name, family
        self.elite = rank == "elite"
        self.boss = rank in ("boss", "world_boss")
        self.big = rank != "normal"
        self.mood = {"normal": "cute", "elite": "angry"}.get(rank, "glow")
        self.deco = ZONE_DECO.get(zone, "star")
        self.low = name.lower()


# ---------------------------------------------------------------- primitives
def soft(cx, cy, rx, ry, op=0.85, w=6):
    """Shade to the lower right and a highlight arc on the upper left of an oval mass."""
    return (shadow(ellipse(cx + rx * 0.45, cy + ry * 0.45, rx, ry), 0.16)
            + hi(f"M{cx - rx * 0.62:.1f},{cy - ry * 0.05:.1f} Q{cx - rx * 0.58:.1f},{cy - ry * 0.62:.1f} "
                 f"{cx - rx * 0.1:.1f},{cy - ry * 0.78:.1f}", w, op))


def blob(i, cx, cy, rx, ry, kind, extra="", sw=SW, op=0.85):
    i.part(ellipse(cx, cy, rx, ry), kind, soft(cx, cy, rx, ry, op, max(3, min(7, rx / 7))) + extra, sw=sw)


def stroke(i, d, kind, w, sw=SW, light=0.5):
    i.raw(f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="{w + sw}"/>'
          f'<path d="{d}" fill="none" stroke="URL({kind})" stroke-width="{w}"/>')
    if light:
        i.raw(f'<path d="{d}" fill="none" stroke="HI" stroke-width="{max(2, w * 0.2):.1f}" stroke-opacity="{light}" '
              f'transform="translate(-{w * 0.16:.1f} -{w * 0.16:.1f})"/>')


def ground(i, w=80, y=226, op=0.16):
    i.body.insert(0, f'<ellipse cx="128" cy="{y}" rx="{w}" ry="{max(5, w * 0.1):.0f}" fill="#4a1a28" fill-opacity="{op}"/>')


def eye(i, x, y, r, c, look=(0, 0), brow=None, kind=None):
    """Big storybook eyes. Normals: round dark eyes with highlights. Elites: same with a scowl.
    Bosses: glowing eyes with slit pupils."""
    lx, ly = look
    if c.mood == "glow" or kind:
        i.part(ellipse(x, y, r, r * 0.86), kind or "glow", "", sw=4.5, sheen=False)
        i.raw(f'<ellipse cx="{x + lx:.1f}" cy="{y + ly:.1f}" rx="{r * 0.26:.1f}" ry="{r * 0.66:.1f}" fill="{PUPIL}"/>'
              f'<circle cx="{x - r * 0.38:.1f}" cy="{y - r * 0.36:.1f}" r="{r * 0.22:.1f}" fill="#ffffff" fill-opacity="0.9"/>')
    else:
        i.raw(f'<circle cx="{x}" cy="{y}" r="{r + 1.5:.1f}" fill="{OUTLINE}"/>'
              f'<circle cx="{x + lx:.1f}" cy="{y + ly:.1f}" r="{r:.1f}" fill="{PUPIL}"/>'
              f'<circle cx="{x + lx - r * 0.34:.1f}" cy="{y + ly - r * 0.36:.1f}" r="{r * 0.36:.1f}" fill="#ffffff"/>'
              f'<circle cx="{x + lx + r * 0.36:.1f}" cy="{y + ly + r * 0.34:.1f}" r="{r * 0.15:.1f}" fill="#ffffff" fill-opacity="0.8"/>')
    b = brow if brow is not None else (0 if c.mood == "cute" else 1)
    if b:
        d = -1 if b < 0 else 1
        i.raw(f'<path d="M{x - r * 1.1 * d:.1f},{y - r * 1.55:.1f} L{x + r * 0.9 * d:.1f},{y - r * 0.95:.1f}" '
              f'fill="none" stroke="{OUTLINE}" stroke-width="{max(4, r * 0.55):.1f}"/>')


def eyes(i, c, pts, r, look=(0, 0), kind=None):
    for k, (x, y) in enumerate(pts):
        brow = None
        if c.mood != "cute" and len(pts) == 2:
            brow = 1 if k == 0 else -1
        eye(i, x, y, r, c, look, brow, kind)


def cheeks(i, pts, r=7):
    for x, y in pts:
        i.raw(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.6:.1f}" fill="#f08a8a" fill-opacity="0.35"/>')


def mouth(i, d, w=4):
    i.raw(seam(d, w, 0.9))


def fang(i, x, y, ln=10, w=5, down=True, kind="ivory"):
    s = 1 if down else -1
    i.part(f"M{x - w},{y} L{x + w},{y} L{x},{y + ln * s} Z", kind, "", sw=3.5, sheen=False)


def spike(i, x, y, ang, ln=16, w=8, kind="accent", sw=4.5):
    i.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">')
    i.part(f"M{-w},0 Q{-w * 0.3:.1f},{-ln * 0.5:.1f} 0,{-ln} Q{w * 0.3:.1f},{-ln * 0.5:.1f} {w},0 Z", kind,
           hi(f"M{-w * 0.45:.1f},{-ln * 0.2:.1f} L{-w * 0.15:.1f},{-ln * 0.6:.1f}", 2.2, 0.7), sw=sw)
    i.raw("</g>")


def leaf(i, x, y, ang, ln=26, w=11, kind="leaf"):
    i.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">')
    i.part(f"M0,0 Q{w},{-ln * 0.45:.1f} 0,{-ln} Q{-w},{-ln * 0.45:.1f} 0,0 Z", kind,
           seam(f"M0,-3 L0,{-ln + 5}", 2.5, 0.45), sw=4.5)
    i.raw("</g>")


def horn(i, x, y, ang, ln=30, w=10, curl=0.4, kind="ivory"):
    i.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">')
    i.part(f"M{-w},0 Q{-w * 0.8:.1f},{-ln * 0.6:.1f} {ln * curl:.1f},{-ln} Q{w * 0.2:.1f},{-ln * 0.5:.1f} {w},0 Z", kind,
           seam(f"M{-w * 0.5:.1f},{-ln * 0.3:.1f} L{w * 0.5:.1f},{-ln * 0.3:.1f}", 2.5, 0.4), sw=5)
    i.raw("</g>")


def deco(i, c, x, y, s=0.55, kind="glow"):
    """Zone dressing worn by normals and elites."""
    M.emblem(i, c.deco, x, y, s, kind)


def behind(i, fn):
    body, i.body = i.body, []
    fn()
    i.body = i.body + body


def halo(i, r, col, op, rim, n=12):
    """Jagged dark halo behind bosses: an oppressive silhouette without a muddy disc."""
    def star(rr, inner, rot):
        pts = []
        for k in range(2 * n):
            a = math.pi * k / n + rot
            rad = rr if k % 2 == 0 else rr * inner
            pts.append(f"{128 + rad * math.cos(a):.1f},{124 + rad * math.sin(a):.1f}")
        return "M" + " L".join(pts) + " Z"
    i.body.insert(0, f'<path d="{star(r, 0.72, -math.pi / 2)}" fill="{col}" fill-opacity="{op}" stroke="{rim}" '
                     f'stroke-opacity="0.55" stroke-width="4" stroke-linejoin="round"/>'
                     f'<path d="{star(r * 0.8, 0.76, -math.pi / 2 + math.pi / n)}" fill="{col}" fill-opacity="{op * 0.7:.2f}"/>')


def cape(i, c, top=110, w=60):
    behind(i, lambda: i.part(f"M{128 - w * 0.6},{top} Q{128 - w * 1.2},{top + 70} {128 - w * 1.05},{222} L{128 + w * 1.05},{222} "
                             f"Q{128 + w * 1.2},{top + 70} {128 + w * 0.6},{top} Z", "accent" if c.zone != "obsidian_foundry" else "cloth",
                             seam(f"M{128 - w * 0.7},{top + 40} L{128 - w * 0.9},{216} M{128 + w * 0.7},{top + 40} L{128 + w * 0.9},{216}", 3, 0.35)))


def crown(i, cx, y, w=60, h=34, kind="accent", gems=True):
    d = (f"M{cx - w / 2},{y} L{cx - w / 2 - 4},{y - h} L{cx - w / 4},{y - h * 0.45} L{cx},{y - h - 8} "
         f"L{cx + w / 4},{y - h * 0.45} L{cx + w / 2 + 4},{y - h} L{cx + w / 2},{y} Z")
    i.part(d, kind, hi(f"M{cx - w / 2 + 4},{y - 6} L{cx + w / 4},{y - 6}", 3.5, 0.7))
    if gems:
        i.part(circle(cx, y - h * 0.35, 6), "glow", "", sw=3.5, sheen=False)


def tentacle(i, x0, y0, x1, y1, bend, kind, w=14):
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2
    stroke(i, f"M{x0},{y0} Q{mx},{my} {x1},{y1}", kind, w, light=0.35)


def wing(i, x, y, flip, s=1.0, kind="hide", membrane=True, ang=0):
    f = -1 if flip else 1
    i.raw(f'<g transform="translate({x} {y}) rotate({ang * f}) scale({f * s} {s})">')
    d = "M0,0 Q20,-50 70,-62 Q64,-40 76,-28 Q56,-26 62,-8 Q42,-12 44,8 Q24,0 0,14 Z"
    det = seam("M4,4 L64,-54 M8,8 L60,-20 M10,10 L40,4", 3, 0.4) if membrane else ""
    i.part(d, kind, det, sw=5.5)
    i.raw("</g>")


def feather_wing(i, x, y, flip, s=1.0, kind="fur", ang=0):
    f = -1 if flip else 1
    i.raw(f'<g transform="translate({x} {y}) rotate({ang * f}) scale({f * s} {s})">')
    d = ("M0,0 Q10,-46 60,-60 Q74,-60 80,-50 Q70,-44 78,-36 Q66,-32 72,-22 Q58,-20 62,-10 Q46,-8 48,4 Q26,4 0,16 Z")
    i.part(d, kind, seam("M8,0 Q30,-30 70,-46 M10,8 Q34,-10 64,-18", 3, 0.4) + hi("M10,-6 Q20,-36 52,-50", 4, 0.6))
    i.raw("</g>")


def legs4(i, pts, w=20, h=34, kind="fur"):
    for x, y in pts:
        i.part(rrect(x - w / 2, y, w, h, w / 2.2), kind, shadow(rrect(x, y, w, h, 6), 0.15), sw=SW)


def armour_plate(i, d, kind="metal", rivets=()):
    i.part(d, kind, "")
    for x, y in rivets:
        i.rivet(x, y, 4.5, "accent")


# ---------------------------------------------------------------- beasts
def rodent(i, c, kind="rat"):
    fur = "fur"
    ground(i, 82)
    tail_d = "M184,190 Q226,192 224,160 Q222,134 200,140" if kind != "hare" else "M190,176 Q204,170 204,180"
    if kind == "hare":
        blob(i, 198, 172, 14, 13, "ivory")
    else:
        stroke(i, tail_d, "pink", 8, light=0.4)
    blob(i, 150, 170, 60, 48, fur)
    if kind == "rat" and "moss" in c.low or c.elite:
        i.part("M106,140 Q118,112 152,114 Q190,116 204,150 Q176,138 152,142 Q126,140 106,140 Z", "plant",
               seam("M124,128 L132,136 M152,120 L154,132 M178,126 L174,138", 3, 0.4))
    legs4(i, [(116, 198), (178, 198)], 26, 22, "fur")
    if kind == "hare":
        for x, a in ((88, -14), (116, 8)):
            i.raw(f'<g transform="rotate({a} {x} 108)">')
            i.part(ellipse(x, 70, 15, 42), fur, f'<path d="{ellipse(x, 74, 7, 30)}" fill="URL(pink)"/>')
            i.raw("</g>")
    elif kind != "mole":
        for x, y in ((74, 102), (118, 100)):
            i.part(circle(x, y, 19), fur, f'<path d="{circle(x + 2, y + 2, 11)}" fill="URL(pink)"/>')
    head = (92, 140)
    blob(i, *head, 42, 38, fur)
    i.part(ellipse(64, 156, 22, 16), "ivory" if kind != "mole" else fur, "", sw=5)
    i.part(circle(46, 152, 7), "pink", "", sw=4, sheen=False)
    if kind == "mole":
        for x in (70, 96):
            for k in range(3):
                i.part(f"M{x + k * 7},{204} l3,14 l4,-14 Z", "ivory", "", sw=3, sheen=False)
        eye(i, 84, 134, 4, c)
        eye(i, 108, 132, 4, c)
    else:
        eyes(i, c, [(82, 132), (112, 130)], 7.5)
    if kind in ("gnawer", "rat") or c.elite:
        i.part(rrect(58, 166, 9, 14, 3), "ivory", "", sw=3.5, sheen=False)
        i.part(rrect(67, 166, 9, 14, 3), "ivory", "", sw=3.5, sheen=False)
    mouth(i, "M52,166 Q60,170 66,166")
    cheeks(i, [(106, 152)])
    if c.elite:
        armour_plate(i, "M132,126 Q160,112 194,130 L198,150 Q164,138 130,146 Z", "metal", [(150, 132), (178, 136)])
    deco(i, c, 160, 178, 0.55)


def quad(i, c, horns="tusk", mane=False):
    """Hoofed or heavy quadruped in side view: boar, ram, yak, ibex, charger, behemoth."""
    ground(i, 92)
    stroke(i, "M206,140 Q222,150 216,170", "fur", 7, light=0)
    legs4(i, [(186, 178), (164, 182), (98, 182), (76, 178)], 22, 36, "hide")
    blob(i, 142, 150, 76, 50, "fur")
    if mane or c.elite:
        i.part("M78,112 Q100,82 140,92 Q178,88 200,110 Q176,104 150,112 Q120,104 100,118 Z", "hide",
               seam("M112,104 L118,114 M140,98 L142,110 M166,100 L164,112", 3, 0.4))
    if "thorn" in c.low or c.zone == "thornwatch_marsh" or c.elite:
        for k, x in enumerate(range(104, 196, 18)):
            spike(i, x, 104 + abs(x - 150) * 0.25, -10 + k * 6, 22, 8, "plant" if c.zone in ("hearthmeadow", "verdant_expanse") else "accent")
    head_x, head_y = 66, 136
    blob(i, head_x, head_y, 38, 34, "fur")
    i.part(ellipse(40, 156, 22, 17), "hide", f'<circle cx="34" cy="154" r="3.5" fill="{PUPIL}"/><circle cx="46" cy="154" r="3.5" fill="{PUPIL}"/>', sw=5)
    i.part(ellipse(84, 108, 9, 14), "fur", "", sw=5)
    eyes(i, c, [(62, 128)], 7)
    if horns == "tusk":
        i.part("M46,168 Q30,170 26,150 Q38,160 52,160 Z", "ivory", "", sw=4.5)
    elif horns == "curl":
        i.part(circle(86, 118, 22), "ivory", seam("M86,118 m-12,0 a12,12 0 1 1 12,12 a6,6 0 1 1 -6,-6", 3.5, 0.5))
    elif horns == "long":
        horn(i, 70, 108, -60, 46, 10, -0.5)
        horn(i, 92, 108, 50, 46, 10, 0.5)
    elif horns == "ibex":
        stroke(i, "M78,108 Q90,50 140,52", "ivory", 12, light=0.5)
        i.raw(seam("M86,84 L96,88 M98,68 L108,74 M114,58 L120,66", 3, 0.4))
    elif horns == "rhino":
        horn(i, 30, 148, -40, 36, 10, 0.2)
    if c.elite:
        armour_plate(i, "M110,118 Q150,100 192,120 L196,150 Q152,134 108,150 Z", "metal", [(130, 126), (166, 124)])
    deco(i, c, 150, 160, 0.55)


def feline(i, c, wolf=False):
    ground(i, 76)
    tail = "M168,206 Q214,200 210,160 Q208,132 186,130" if not wolf else "M164,200 Q218,196 212,150"
    stroke(i, tail, "fur", 16 if wolf else 13)
    i.part("M88,214 Q80,156 104,128 L152,128 Q176,156 168,214 Z", "fur", soft(128, 170, 40, 44))
    i.part("M112,214 Q110,170 128,150 Q146,170 144,214 Z", "ivory", "", sw=4.5)
    legs4(i, [(104, 186), (152, 186)], 22, 32, "fur")
    for x, f in ((86, -1), (170, 1)):
        h = 48 if wolf else 40
        i.part(f"M{x - 16 * f},{112} L{x + 6 * f},{112 - h} L{x + 22 * f},{108} Z", "fur",
               f'<path d="M{x - 6 * f},{106} L{x + 5 * f},{112 - h + 14} L{x + 14 * f},{106} Z" fill="URL(pink)"/>')
        if "lynx" in c.low:
            i.raw(seam(f"M{x + 6 * f},{112 - h} l{2 * f},-12", 4, 0.9))
    if wolf or c.elite:
        i.part("M76,128 Q72,160 100,160 Q128,176 156,160 Q184,160 180,128 Q128,150 76,128 Z", "hide" if wolf else "fur",
               seam("M92,140 l6,10 M116,146 l4,12 M140,146 l-4,12 M164,140 l-6,10", 3, 0.4))
    blob(i, 128, 110, 54, 44, "fur")
    muz = 22 if wolf else 18
    i.part(ellipse(128, 130 if wolf else 126, muz, 14 if wolf else 12), "ivory", "", sw=4.5)
    i.part("M121,120 L135,120 L128,128 Z", "pink", "", sw=3.5, sheen=False)
    mouth(i, "M118,134 Q128,140 138,134")
    if c.big or wolf:
        fang(i, 120, 135, 8, 3.5)
        fang(i, 136, 135, 8, 3.5)
    eyes(i, c, [(106, 104), (150, 104)], 8)
    if "thorn" in c.low or "razorvine" in c.low or "rift" in c.low or "phase" in c.low:
        for x, y, a in ((92, 160, -60), (164, 160, 60), (128, 150, 0)):
            spike(i, x, y, a, 20, 7, "accent" if "rift" in c.low or "phase" in c.low else "plant")
    else:
        i.raw(seam("M108,160 Q114,168 110,178 M148,160 Q142,168 146,178", 3.5, 0.45))
    deco(i, c, 128, 74, 0.5)


def bird(i, c, construct=False):
    ground(i, 52, 228)
    k = "metal" if construct else "fur"
    big = c.big or "roc" in c.low or "condor" in c.low
    s = 1.15 if big else 1.0
    feather_wing(i, 96, 140, True, s, k, -20 if big else 10)
    feather_wing(i, 160, 140, False, s, k, -20 if big else 10)
    for x in (112, 144):
        stroke(i, f"M{x},196 L{x},220 M{x - 8},222 L{x + 8},222", "accent", 5, light=0)
    blob(i, 128, 148, 46, 54, k)
    i.part(ellipse(128, 166, 28, 32), "ivory", seam("M116,160 q6,6 12,0 q6,6 12,0 M114,176 q7,6 14,0 q7,6 14,0", 3, 0.35), sw=4.5)
    if construct:
        for x, y in ((100, 132), (156, 132), (128, 196)):
            i.rivet(x, y, 4.5, "accent")
    i.part("M118,118 L138,118 L128,136 Z", "accent", "", sw=4.5)
    eyes(i, c, [(110, 108), (146, 108)], 7.5)
    if "condor" in c.low:
        i.part("M92,104 Q128,124 164,104 Q160,124 128,130 Q96,124 92,104 Z", "ivory", "", sw=4.5)
    if "crow" in c.low or c.elite or "kite" in c.low or "roc" in c.low:
        for k2, a in enumerate((-20, 0, 20)):
            leaf(i, 128 + a * 0.6, 98, a, 22, 7, k)
    deco(i, c, 128, 166, 0.45)


def bat(i, c):
    ground(i, 40, 230)
    k = "shell" if "shard" in c.low else "hide"
    wing(i, 104, 128, True, 1.25, k, ang=-8)
    wing(i, 152, 128, False, 1.25, k, ang=-8)
    for x, f in ((106, -1), (150, 1)):
        i.part(f"M{x},{98} L{x + 6 * f},{58} L{x + 22 * f},{94} Z", "fur", f'<path d="M{x + 4 * f},{94} L{x + 7 * f},{70} L{x + 15 * f},{92} Z" fill="URL(pink)"/>')
    blob(i, 128, 128, 34, 38, "fur")
    eyes(i, c, [(116, 120), (140, 120)], 6.5)
    fang(i, 122, 140, 7, 3.5)
    fang(i, 134, 140, 7, 3.5)
    mouth(i, "M118,140 Q128,146 138,140")
    for x in (118, 138):
        stroke(i, f"M{x},162 l0,14", "dark", 5, light=0)
    if "moon" in c.low:
        M.emblem(i, "crescent", 128, 76, 0.5, "glow")
    if "shard" in c.low:
        for x, y, a in ((60, 90, -30), (196, 90, 30), (128, 166, 180)):
            spike(i, x, y, a, 22, 8, "glow")


def reptile(i, c, kind="lizard"):
    ground(i, 96)
    wings = kind == "drake"
    if wings:
        wing(i, 140, 120, True, 1.2, "accent", ang=20)
        wing(i, 156, 124, False, 1.25, "accent", ang=-10)
    stroke(i, "M178,186 Q232,196 228,150 Q226,126 206,124", "hide", 20)
    legs4(i, [(186, 186), (100, 186)], 22, 30, "hide")
    blob(i, 146, 168, 64, 38, "hide")
    i.part("M96,186 Q146,206 204,184 Q160,196 96,186 Z", "ivory", "", sw=4)
    n = 5 if c.elite or kind != "lizard" else 4
    for k in range(n):
        x = 110 + k * 20
        spike(i, x, 134 + abs(x - 150) * 0.15, 0, 18, 8, "accent")
    legs4(i, [(164, 190), (122, 190)], 22, 28, "hide")
    if kind == "croc":
        i.part("M18,166 Q20,148 50,144 L100,140 Q110,170 92,180 L30,180 Q16,178 18,166 Z", "hide", soft(60, 160, 40, 18))
        for x in range(30, 92, 12):
            fang(i, x, 166, 7, 3.5)
        eyes(i, c, [(72, 140), (94, 136)], 7)
    else:
        blob(i, 70, 150, 40, 30, "hide")
        mouth(i, "M36,162 Q56,170 84,162")
        eyes(i, c, [(62, 138), (86, 134)], 8)
        if kind == "drake":
            horn(i, 78, 124, -40, 26, 8, -0.3)
            horn(i, 96, 124, 20, 26, 8, 0.3)
            fang(i, 50, 165, 7, 3.5)
        if c.elite:
            fang(i, 46, 164, 8, 4)
            fang(i, 62, 166, 8, 4)
    deco(i, c, 160, 168, 0.5)


def serpent(i, c, kind="eel"):
    ground(i, 70)
    body = "M196,214 Q240,180 196,152 Q150,128 168,98 Q178,76 150,62"
    worm = kind == "worm"
    w = 40 if worm else 34
    stroke(i, "M58,216 Q100,222 140,214 Q196,214 196,214", "hide", w, light=0.3)
    stroke(i, body, "hide", w, light=0.45)
    if not worm:
        stroke(i, "M70,216 Q120,222 186,212", "ivory", 10, sw=0, light=0)
        for d in ("M210,150 Q236,140 230,176 Z", "M172,96 Q196,84 196,112 Z"):
            i.part(d, "accent", seam("M214,152 L226,166", 2.5, 0.4), sw=4.5)
    else:
        for x in range(76, 196, 18):
            i.raw(seam(f"M{x},198 Q{x + 4},214 {x},232", 3, 0.35))
    if worm:
        i.part(circle(140, 66, 36), "hide", soft(140, 66, 36, 36))
        i.part(circle(140, 66, 22), "dark", "", sw=5, sheen=False)
        for a in range(0, 360, 45):
            x, y = 140 + 18 * math.cos(math.radians(a)), 66 + 18 * math.sin(math.radians(a))
            spike(i, x, y, a - 90, 10, 4, "ivory", 3)
        if c.mood != "cute":
            eyes(i, c, [(108, 40), (172, 40)], 6)
    else:
        blob(i, 132, 64, 40, 30, "hide")
        i.part("M96,72 Q120,88 160,76 L160,82 Q120,98 96,80 Z", "ivory", "", sw=4)
        eyes(i, c, [(122, 56), (152, 54)], 7.5)
        if c.big or "glow" in c.mood:
            fang(i, 112, 78, 8, 3.5)
        if kind == "sea":
            for x, a in ((112, -30), (136, 0), (160, 30)):
                spike(i, x, 38, a, 22, 8, "accent")
    deco(i, c, 196, 190, 0.45)


def crab(i, c):
    ground(i, 92)
    for f in (-1, 1):
        for k in range(3):
            stroke(i, f"M{128 + f * 40},{176 + k * 8} q{f * 30},{-4} {f * 44},{26}", "shell", 8, light=0)
    for f in (-1, 1):
        x = 128 + f * 70
        stroke(i, f"M{128 + f * 44},150 Q{x},150 {x},110", "shell", 12, light=0)
        i.part(f"M{x - 26},{96} Q{x - 30},{60} {x},{56} Q{x + 30},{60} {x + 26},{96} Q{x + 12},{112} {x},{108} Q{x - 12},{112} {x - 26},{96} Z",
               "shell", f'<path d="M{x},{56} L{x},{86}" stroke="{OUTLINE}" stroke-width="5"/>' + soft(x, 84, 26, 28))
    blob(i, 128, 162, 66, 44, "shell")
    if c.elite or "coral" in c.low:
        for x, a in ((96, -20), (128, 0), (160, 20)):
            spike(i, x, 124, a, 22, 8, "accent")
    for x in (110, 146):
        stroke(i, f"M{x},128 L{x},104", "shell", 7, light=0)
    eyes(i, c, [(110, 100), (146, 100)], 8)
    mouth(i, "M114,170 Q128,180 142,170")
    deco(i, c, 128, 196, 0.45)


def turtle(i, c):
    ground(i, 96)
    legs4(i, [(80, 188), (180, 188)], 28, 28, "hide")
    i.part("M40,182 Q38,98 128,90 Q218,98 216,182 Z", "shell",
           soft(128, 140, 88, 50) + seam("M128,98 L128,182 M78,112 L96,182 M178,112 L160,182 M48,148 L208,148", 4, 0.45))
    for x, y in ((92, 122), (164, 122), (128, 116), (84, 164), (172, 164)):
        i.part(circle(x, y, 13), "plant" if c.zone == "thornwatch_marsh" else "accent", "", sw=4)
    i.part(rrect(32, 176, 192, 18, 9), "hide", "", sw=5)
    blob(i, 52, 150, 30, 28, "hide")
    eyes(i, c, [(44, 142)], 7)
    mouth(i, "M28,158 Q40,164 52,160")
    deco(i, c, 128, 96, 0.55)


def toad(i, c):
    ground(i, 92)
    for x, f in ((56, -1), (200, 1)):
        i.part(ellipse(x, 202, 32, 18), "hide", "", sw=SW)
    blob(i, 128, 160, 84, 60, "hide")
    i.part(ellipse(128, 184, 54, 34), "ivory", "", sw=4.5)
    for x, y, r in ((92, 130, 8), (170, 140, 10), (150, 112, 6), (190, 168, 6)):
        i.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="URL(accent)" fill-opacity="0.7"/>')
    for x in (88, 168):
        blob(i, x, 100, 26, 24, "hide")
    eyes(i, c, [(88, 98), (168, 98)], 10)
    mouth(i, "M72,148 Q128,176 184,148", 5)
    cheeks(i, [(72, 156), (184, 156)], 9)
    deco(i, c, 128, 74, 0.5)


def ray(i, c):
    ground(i, 70, 230)
    stroke(i, "M128,180 Q132,214 160,228", "hide", 8, light=0)
    d = "M128,72 Q170,96 230,120 Q196,140 168,176 Q148,170 128,186 Q108,170 88,176 Q60,140 26,120 Q86,96 128,72 Z"
    i.part(d, "hide", soft(128, 124, 80, 50) + seam("M60,128 Q96,140 112,170 M196,128 Q160,140 144,170", 3, 0.35))
    i.part("M96,148 Q128,170 160,148 Q150,176 128,180 Q106,176 96,148 Z", "ivory", "", sw=4)
    eyes(i, c, [(106, 116), (150, 116)], 7.5)
    mouth(i, "M116,138 Q128,144 140,138")
    deco(i, c, 128, 92, 0.45)


def fish(i, c, kind="angler"):
    ground(i, 70, 230)
    if kind == "shark":
        i.part("M210,120 Q238,90 236,70 Q220,110 196,120 Z", "hide", "", sw=5)
        i.part("M210,150 Q240,176 232,196 Q216,166 196,150 Z", "hide", "", sw=5)
        i.part("M118,92 Q130,52 154,48 Q148,74 156,96 Z", "hide", "", sw=5)
        d = "M24,138 Q60,92 140,96 Q200,100 214,136 Q200,174 140,178 Q60,182 24,138 Z"
        i.part(d, "hide", soft(120, 136, 90, 40))
        i.part("M34,146 Q80,176 160,168 Q90,164 34,146 Z", "ivory", "", sw=4)
        for x in range(42, 96, 10):
            fang(i, x, 146 + (x - 42) * 0.2, 7, 3.5)
        eyes(i, c, [(80, 122)], 8)
        for x in (150, 160, 170):
            i.raw(seam(f"M{x},118 Q{x - 4},134 {x},150", 3, 0.5))
    else:
        stroke(i, "M110,80 Q110,40 76,40", "accent", 6, light=0)
        i.part(circle(70, 44, 12), "glow", "", sw=4.5)
        i.part("M200,138 Q236,108 232,170 Z", "hide", "", sw=5)
        blob(i, 128, 140, 78, 64, "hide")
        i.part("M58,150 Q128,212 196,150 Q190,186 128,194 Q66,186 58,150 Z", "dark", "", sw=5)
        for x in range(72, 190, 14):
            fang(i, x, 154 + abs(x - 128) * -0.1 + 6, 12, 5)
            fang(i, x + 7, 186, 10, 5, down=False)
        eyes(i, c, [(102, 110), (150, 106)], 9)
    deco(i, c, 170, 132, 0.45)


def ape(i, c, kind="ape"):
    ground(i, 100)
    k = "fur"
    for x, f in ((48, -1), (208, 1)):
        stroke(i, f"M{128 + f * 50},112 Q{x},140 {x},196", k, 30, light=0.3)
        blob(i, x, 204, 20, 16, "hide")
    i.part("M68,210 Q56,120 128,92 Q200,120 188,210 Z", k, soft(128, 150, 64, 60))
    i.part("M96,208 Q96,150 128,140 Q160,150 160,208 Z", "hide", "", sw=4.5)
    if kind == "bear":
        for x in (96, 160):
            i.part(circle(x, 62, 18), k, f'<path d="{circle(x, 64, 9)}" fill="URL(pink)"/>')
    blob(i, 128, 92, 44, 38, k)
    i.part(ellipse(128, 106, 26, 18), "hide", "", sw=4.5)
    if kind != "bear":
        i.part("M88,78 Q128,62 168,78 L166,90 Q128,80 90,90 Z", "hide", "", sw=4.5)
    eyes(i, c, [(112, 88), (144, 88)], 6.5)
    mouth(i, "M116,112 Q128,118 140,112")
    if kind == "bear" or c.big:
        fang(i, 120, 113, 7, 3.5)
        fang(i, 136, 113, 7, 3.5)
    if kind == "bear":
        for x in (40, 216):
            for k2 in range(3):
                i.part(f"M{x - 10 + k2 * 10},212 l3,12 l4,-12 Z", "ivory", "", sw=3, sheen=False)
    if c.elite or c.zone in ("tideglass_coast", "verdant_expanse"):
        armour_plate(i, "M82,136 Q128,118 174,136 L168,156 Q128,140 88,156 Z",
                     "shell" if c.zone == "tideglass_coast" else ("plant" if c.zone == "verdant_expanse" else "metal"),
                     [(104, 136), (152, 136)])
    deco(i, c, 128, 182, 0.5)


def hedgehog(i, c):
    ground(i, 86)
    for k in range(13):
        a = -170 + k * 13
        x, y = 138 + 70 * math.cos(math.radians(a)), 160 + 62 * math.sin(math.radians(a))
        spike(i, x, y, a + 90, 30, 10, "plant")
    blob(i, 138, 164, 72, 52, "fur")
    legs4(i, [(106, 200), (170, 200)], 22, 18, "hide")
    blob(i, 74, 170, 34, 30, "ivory")
    i.part(circle(46, 172, 6), "pink", "", sw=4, sheen=False)
    eyes(i, c, [(70, 160)], 7)
    cheeks(i, [(84, 180)])
    for x, y in ((120, 122), (168, 130)):
        i.part(circle(x, y, 7), "accent", "", sw=4)
    deco(i, c, 150, 168, 0.45)


# ---------------------------------------------------------------- insects
def beetle(i, c, construct=False):
    ground(i, 90)
    k = "metal" if construct else "shell"
    for f in (-1, 1):
        for k2 in range(3):
            y = 150 + k2 * 22
            stroke(i, f"M{128 + f * 50},{y} l{f * 28},{-6 + k2 * 6} l{f * 6},{20}", "dark", 6, light=0)
    i.part(ellipse(128, 156, 62, 64), k, soft(128, 156, 62, 64) + seam("M128,98 L128,218", 4.5, 0.6))
    if "scarab" in c.low:
        i.raw(f'<path d="M96,180 Q128,150 160,180" fill="none" stroke="URL(glow)" stroke-width="5"/>')
        i.part(circle(128, 172, 9), "glow", "", sw=4)
    for x, y in ((100, 140), (156, 140)):
        i.raw(f'<circle cx="{x}" cy="{y}" r="9" fill="URL(accent)" fill-opacity="0.8"/>')
    if construct:
        for x, y in ((92, 176), (164, 176), (128, 206)):
            i.rivet(x, y, 4.5, "accent")
    i.part(ellipse(128, 92, 36, 24), "dark", "", sw=SW)
    if not ("scarab" in c.low and not c.big):
        horn(i, 128, 76, 0, 34 if c.big else 24, 9, 0.15, "accent")
    eyes(i, c, [(112, 92), (144, 92)], 6.5)
    deco(i, c, 128, 186, 0.4)


def moth(i, c):
    ground(i, 50, 230)
    for f in (-1, 1):
        i.part(f"M128,{120} Q{128 + f * 100},{40} {128 + f * 96},{120} Q{128 + f * 70},{140} 128,{130} Z", "cloth",
               f'<circle cx="{128 + f * 70}" cy="96" r="12" fill="URL(glow)"/>' + seam(f"M128,124 Q{128 + f * 60},{90} {128 + f * 90},{80}", 3, 0.3))
        i.part(f"M128,{138} Q{128 + f * 80},{150} {128 + f * 66},{196} Q{128 + f * 30},{190} 128,{150} Z", "cloth", "", sw=5)
    i.part(ellipse(128, 160, 18, 44), "fur", seam("M114,150 L142,150 M112,166 L144,166 M114,182 L142,182", 3, 0.4))
    i.part(circle(128, 196, 14), "glow", "", sw=4.5)
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 8},104 Q{128 + f * 22},70 {128 + f * 40},64", "fur", 5, light=0)
    blob(i, 128, 112, 26, 22, "fur")
    eyes(i, c, [(118, 110), (138, 110)], 6)


def wasp(i, c, construct=False):
    ground(i, 44, 230)
    k = "metal" if construct else "accent"
    for f in (-1, 1):
        i.raw(f'<g opacity="0.85">')
        i.part(f"M{128 + f * 10},{116} Q{128 + f * 90},{50} {128 + f * 96},{92} Q{128 + f * 80},{130} {128 + f * 10},{128} Z", "ecto",
               seam(f"M{128 + f * 14},120 L{128 + f * 80},80", 2.5, 0.3), sw=4.5)
        i.raw("</g>")
    i.part("M128,226 L112,190 Q96,150 128,140 Q160,150 144,190 Z", k,
           f'<path d="M104,168 L152,168 M106,186 L150,186" stroke="URL(dark)" stroke-width="8"/>')
    for f in (-1, 1):
        for k2 in range(3):
            stroke(i, f"M{128 + f * 16},{130 + k2 * 8} l{f * 22},{12} l{f * 4},{14}", "dark", 4.5, light=0)
    blob(i, 128, 126, 24, 20, k)
    blob(i, 128, 92, 26, 22, k)
    if construct:
        i.rivet(128, 126, 5, "glow")
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 8},74 Q{128 + f * 18},52 {128 + f * 30},48", "dark", 4, light=0)
    eyes(i, c, [(118, 90), (138, 90)], 6.5)
    if c.elite:
        for f in (-1, 1):
            stroke(i, f"M{128 + f * 20},120 Q{128 + f * 70},104 {128 + f * 70},140", "dark", 6, light=0)
            spike(i, 128 + f * 70, 140, 180 + f * 20, 24, 6, "ivory")


def mantis(i, c, construct=False):
    ground(i, 70)
    k = "metal" if construct else "plant"
    for x in (100, 156):
        stroke(i, f"M{x},178 L{x + (x - 128) * 0.6:.0f},222", k, 7, light=0)
    i.part(ellipse(128, 168, 30, 46), k, soft(128, 168, 30, 46) + seam("M110,160 L146,160 M110,178 L146,178", 3, 0.35))
    i.part(rrect(116, 100, 24, 52, 12), k, "", sw=SW)
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 12},116 L{128 + f * 54},96", k, 11, light=0.3)
        i.part(f"M{128 + f * 54},{96} Q{128 + f * 80},{110} {128 + f * 66},{164} Q{128 + f * 62},{120} {128 + f * 44},{108} Z",
               "accent" if construct else k, seam(f"M{128 + f * 62},120 l{f * 6},4 M{128 + f * 64},134 l{f * 6},4", 2.5, 0.5), sw=5)
    i.part("M90,74 Q128,50 166,74 Q148,108 128,110 Q108,108 90,74 Z", k, soft(128, 80, 36, 26))
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 10},58 Q{128 + f * 30},24 {128 + f * 60},26", "dark", 4, light=0)
    eyes(i, c, [(106, 76), (150, 76)], 9)
    if construct:
        i.part(rrect(118, 120, 20, 24, 6), "stone", seam("M122,128 L134,128 M122,136 L134,136", 2.5, 0.5), sw=4)
    deco(i, c, 128, 186, 0.45)


def spider(i, c):
    ground(i, 90)
    for f in (-1, 1):
        for k in range(4):
            stroke(i, f"M{128 + f * 30},{140 + k * 10} Q{128 + f * (70 + k * 6)},{90 + k * 22} {128 + f * (96 + k * 6)},{186 + k * 10}",
                   "dark", 8, light=0)
    blob(i, 128, 180, 52, 40, "hide", f'<path d="M108,174 L148,174 L128,204 Z" fill="URL(glow)"/>')
    blob(i, 128, 128, 40, 34, "hide")
    eyes(i, c, [(112, 120), (144, 120)], 8)
    for x, y in ((100, 106), (156, 106), (120, 102), (136, 102)):
        i.raw(f'<circle cx="{x}" cy="{y}" r="3.5" fill="URL(glow)" stroke="{OUTLINE}" stroke-width="2.5"/>')
    fang(i, 120, 146, 10, 4)
    fang(i, 136, 146, 10, 4)


# ---------------------------------------------------------------- elementals and spirits
def wisp(i, c, kind="wisp"):
    ground(i, 40, 230, 0.12)
    if kind == "spark":
        pts = []
        for k in range(16):
            r = 76 if k % 2 == 0 else 46
            a = math.pi * k / 8 - math.pi / 2
            pts.append(f"{128 + r * math.cos(a):.1f},{132 + r * math.sin(a):.1f}")
        i.part("M" + " L".join(pts) + " Z", "glow", soft(128, 132, 60, 60))
        blob(i, 128, 132, 40, 40, "ecto")
    else:
        d = ("M128,30 Q146,70 172,92 Q200,124 186,166 Q170,206 128,208 Q86,206 70,166 Q56,124 86,96 "
             "Q98,112 104,96 Q110,62 128,30 Z")
        i.part(d, "glow", soft(128, 150, 56, 58))
        i.part("M128,84 Q150,112 160,140 Q164,180 128,186 Q92,180 96,140 Q104,114 128,84 Z", "ecto", "", sw=4.5)
        for x, y, r in ((70, 76, 8), (194, 96, 6), (186, 200, 7), (60, 190, 5)):
            i.part(circle(x, y, r), "ecto", "", sw=3.5, sheen=False)
    eyes(i, c, [(112, 146), (144, 146)], 8)
    mouth(i, "M120,166 Q128,172 136,166")
    if c.mood == "cute":
        cheeks(i, [(100, 162), (156, 162)])
    if kind == "soul" or "hollow" in c.low:
        i.part(ellipse(128, 166, 10, 12), "dark", "", sw=4, sheen=False)
    if c.zone not in ("hearthmeadow",):
        deco(i, c, 128, 112, 0.42, "accent")


def sprite(i, c):
    ground(i, 40, 230, 0.12)
    for f in (-1, 1):
        i.raw('<g opacity="0.9">')
        i.part(f"M128,120 Q{128 + f * 90},{50} {128 + f * 84},{120} Q{128 + f * 60},{150} 128,{132} Z", "ecto",
               seam(f"M132,124 Q{128 + f * 50},{96} {128 + f * 78},{90}", 2.5, 0.3), sw=4.5)
        i.raw("</g>")
    i.part("M104,206 Q108,150 128,138 Q148,150 152,206 Q128,214 104,206 Z", "plant" if c.zone in ("hearthmeadow", "verdant_expanse") else "cloth",
           seam("M116,180 L140,180", 3, 0.35))
    blob(i, 128, 108, 36, 34, "ivory" if c.zone not in ("voidborne_citadel", "astral_wastes") else "ecto")
    if "thistle" in c.low:
        for k in range(7):
            spike(i, 100 + k * 9.5, 80 - math.sin(k / 6 * math.pi) * 10, -45 + k * 15, 20, 5, "accent")
    else:
        leaf(i, 116, 78, -30, 28, 10, "leaf" if c.zone in ("hearthmeadow", "verdant_expanse") else "accent")
        leaf(i, 140, 78, 30, 28, 10, "leaf" if c.zone in ("hearthmeadow", "verdant_expanse") else "accent")
    eyes(i, c, [(116, 110), (140, 110)], 6.5)
    cheeks(i, [(108, 122), (148, 122)])
    mouth(i, "M122,124 Q128,128 134,124")
    deco(i, c, 128, 186, 0.4, "glow")


def elemental(i, c, kind="water"):
    """Humanoid of an element rising from a swirl: siren, nymph, well warden, seer, choir."""
    ground(i, 60, 230, 0.12)
    stroke(i, "M128,150 Q160,180 150,206 Q130,232 96,216", "ecto", 30, light=0.4)
    i.part("M96,170 Q90,120 128,108 Q166,120 160,170 Q128,184 96,170 Z", "ecto", soft(128, 144, 34, 36))
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 28},128 Q{128 + f * 56},{150} {128 + f * 52},{176}", "ecto", 12, light=0.3)
    if c.big:
        stroke(i, "M206,30 L190,222", "metal", 7)
        i.part("M192,10 L198,40 L206,14 L212,42 L222,16 L220,50 Q206,60 192,48 Z", "metal", "", sw=4.5)
        for x, a in ((84, -40), (100, -18), (156, 18), (172, 40)):
            spike(i, x, 54 + abs(x - 128) * 0.3, a, 30, 9, "accent")
    hair = "M80,96 Q72,40 128,34 Q184,40 176,96 Q186,140 166,160 Q160,110 128,104 Q96,110 90,160 Q70,140 80,96 Z"
    i.part(hair, "accent", seam("M100,60 Q92,100 98,140 M156,60 Q164,100 158,140", 3, 0.35))
    face = "glow" if kind == "fire" else ("ecto" if c.boss else "ivory")
    blob(i, 128, 82, 34, 34, face)
    eyes(i, c, [(116, 84), (140, 84)], 6.5)
    if c.boss:
        i.part("M114,98 Q128,112 142,98 Q128,104 114,98 Z", "dark", "", sw=3.5, sheen=False)
        fang(i, 121, 100, 6, 3)
        fang(i, 135, 100, 6, 3)
    else:
        mouth(i, "M122,100 Q128,104 134,100")
    if c.mood == "cute":
        cheeks(i, [(106, 96), (150, 96)])
    if kind == "well" or "well" in c.low:
        i.part(rrect(84, 196, 88, 30, 8), "stone", seam("M84,210 L172,210 M106,196 L106,226 M150,196 L150,226", 3.5, 0.5))
    deco(i, c, 128, 46, 0.5, "glow")


# ---------------------------------------------------------------- plants
def treant(i, c, kind="treant"):
    ground(i, 92)
    k = "wood"
    for x, f in ((86, -1), (170, 1)):
        stroke(i, f"M{x},200 Q{x + f * 20},{220} {x + f * 40},{222}", k, 14, light=0)
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 38},130 Q{128 + f * 80},{110} {128 + f * 92},{70}", k, 16, light=0.3)
        stroke(i, f"M{128 + f * 80},{100} L{128 + f * 104},{96}", k, 9, light=0)
        leaf(i, 128 + f * 92, 70, f * 20, 28, 11)
    i.part("M80,214 Q76,130 98,96 L158,96 Q180,130 176,214 Z", k,
           soft(128, 156, 50, 60) + seam("M100,120 Q96,160 104,200 M156,120 Q162,160 152,200 M128,180 L128,210", 3.5, 0.4))
    crown = "M60,104 Q40,60 80,40 Q100,10 140,20 Q180,10 196,44 Q226,70 196,106 Q160,118 128,110 Q96,118 60,104 Z"
    if kind == "root":
        crown = "M80,100 Q76,70 104,64 Q128,50 152,64 Q180,70 176,100 Q128,112 80,100 Z"
    i.part(crown, "plant", soft(128, 70, 66, 44) + seam("M96,70 Q106,84 120,78 M140,56 Q150,70 164,64", 3, 0.35))
    i.part(ellipse(128, 150, 30, 26), "dark", "", sw=5, sheen=False)
    eyes(i, c, [(112, 144), (144, 144)], 7)
    mouth(i, "M114,166 Q128,172 142,166")
    if c.elite or "thorn" in c.low:
        for x, y, a in ((86, 150, -70), (170, 150, 70), (96, 190, -80), (160, 190, 80)):
            spike(i, x, y, a, 18, 7, "accent")
    if c.big:
        for x, y in ((76, 84), (110, 40), (176, 70), (150, 30), (200, 96)):
            i.part(circle(x, y, 8), "glow", hi(f"M{x - 4},{y - 2} L{x - 2},{y - 5}", 2.2, 0.9, "#ffffff"), sw=4)
        for f in (-1, 1):
            i.part(f"M{128 + f * 30},{100} Q{128 + f * 62},{92} {128 + f * 60},{122} Q{128 + f * 44},{116} {128 + f * 32},{124} Z", "plant", "", sw=5)
    deco(i, c, 160, 74, 0.5, "glow")


def flower(i, c, maw=False):
    ground(i, 60)
    stroke(i, "M128,226 Q118,190 128,150", "plant", 14, light=0.3)
    leaf(i, 124, 206, -70, 50, 18, "plant")
    leaf(i, 130, 196, 70, 46, 16, "plant")
    n = 8
    for k in range(n):
        a = 360 / n * k
        i.raw(f'<g transform="rotate({a} 128 104)">')
        i.part("M128,104 Q104,72 128,28 Q152,72 128,104 Z", "accent", hi("M122,60 L126,44", 3, 0.6))
        i.raw("</g>")
    blob(i, 128, 104, 44, 42, "glow")
    if maw or c.big:
        i.part("M98,108 Q128,146 158,108 Q150,132 128,134 Q106,132 98,108 Z", "dark", "", sw=4.5, sheen=False)
        for x in (108, 120, 136, 148):
            fang(i, x, 110, 9, 4)
        eyes(i, c, [(112, 88), (144, 88)], 7)
    else:
        eyes(i, c, [(114, 100), (142, 100)], 7.5)
        mouth(i, "M120,118 Q128,124 136,118")
        cheeks(i, [(104, 114), (152, 114)])
    if "venom" in c.low or "plague" in c.low:
        for x, y in ((70, 160), (186, 150), (196, 186)):
            i.part(ellipse(x, y, 7, 9), "glow", "", sw=3.5, sheen=False)


def mushroom(i, c):
    ground(i, 70)
    i.part("M100,220 Q96,160 108,140 L148,140 Q160,160 156,220 Z", "ivory", soft(128, 180, 28, 40))
    i.part("M40,146 Q40,64 128,54 Q216,64 216,146 Q128,166 40,146 Z", "accent",
           soft(128, 100, 88, 46) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="URL(glow)"/>'
                                            for x, y, r in ((84, 96, 12), (128, 78, 10), (172, 100, 13), (110, 124, 7), (154, 128, 7))))
    eyes(i, c, [(116, 182), (140, 182)], 6.5)
    mouth(i, "M122,200 Q128,204 134,200")
    for x, y in ((50, 60), (206, 52), (190, 190)):
        i.raw(f'<circle cx="{x}" cy="{y}" r="5" fill="URL(glow)" stroke="{OUTLINE}" stroke-width="2.5"/>')


# ---------------------------------------------------------------- constructs
def golem(i, c, kind="golem"):
    ground(i, 98)
    k = {"coral": "shell", "crystal": "shell", "tree": "wood"}.get(kind, "stone" if c.zone in ("ironroot_quarry", "stormpeak_range", "moonveil_necropolis") else "metal")
    for x in (98, 158):
        i.part(rrect(x - 20, 178, 40, 44, 12), k, "", sw=SW)
    for f in (-1, 1):
        x = 128 + f * 82
        i.part(rrect(x - 24, 104, 48, 96, 20), k, soft(x, 150, 24, 48), sw=SW)
        i.part(rrect(x - 26, 176, 52, 34, 14), "metal" if k != "metal" else "stone", "", sw=SW)
    i.part("M66,112 Q64,86 92,82 L164,82 Q192,86 190,112 L182,186 Q128,200 74,186 Z", k,
           soft(128, 136, 60, 54) + seam("M84,140 L172,140", 3.5, 0.35))
    i.part(circle(128, 140, 20), "glow", "", sw=5)
    i.raw(f'<circle cx="122" cy="134" r="5" fill="#ffffff" fill-opacity="0.85"/>')
    hy = 58 if kind == "brute" else 40
    i.part(rrect(98, hy, 60, 46 if kind != "brute" else 36, 16), k, soft(128, hy + 22, 30, 22))
    i.raw(f'<rect x="106" y="{hy + 16}" width="44" height="14" rx="7" fill="{PUPIL}"/>')
    for x in (116, 140):
        i.raw(f'<circle cx="{x}" cy="{hy + 23}" r="5.5" fill="URL(glow)"/>')
    if kind == "brute":
        for f in (-1, 1):
            horn(i, 128 + f * 26, hy + 6, f * 30, 26, 9, f * 0.3, "accent")
            i.part(circle(128 + f * 82, 196, 30), k, soft(128 + f * 82, 196, 30, 30))
            for a in (-40, 0, 40):
                spike(i, 128 + f * 82 + 24 * math.sin(math.radians(a + f * 60)), 196 + 24 * math.cos(math.radians(a + f * 60)),
                      180 - (a + f * 60), 12, 6, "accent")
    if c.elite or kind in ("titan", "bulwark"):
        for f in (-1, 1):
            armour_plate(i, f"M{128 + f * 60},{98} Q{128 + f * 104},{86} {128 + f * 112},{118} L{128 + f * 62},{124} Z", "metal",
                         [(128 + f * 86, 106)])
    if kind == "coral":
        for x, y, a in ((80, 86, -40), (176, 86, 40), (150, 40, 20)):
            leaf(i, x, y, a, 30, 9, "accent")
    if kind == "crystal" or c.zone == "crystal_rift":
        for x, y, a in ((92, 82, -30), (164, 82, 30), (128, 40, 0)):
            spike(i, x, y, a, 30, 10, "shell")
    if kind == "titan":
        M.emblem(i, "bolt", 128, 140, 0.55, "accent")
    if c.zone in ("ironroot_quarry",):
        for x, y in ((90, 120), (168, 168), (198, 126)):
            i.part(f"M{x},{y - 10} l8,6 l-2,10 l-10,2 l-6,-8 Z", "glow", "", sw=3.5)
    deco(i, c, 196, 112, 0.42, "glow")


def drone(i, c, kind="drone"):
    ground(i, 46, 230, 0.12)
    k = "metal"
    if kind == "familiar":
        for f in (-1, 1):
            i.part(f"M{128 + f * 20},120 L{128 + f * 92},{90} L{128 + f * 86},{160} L{128 + f * 20},{150} Z", "stone",
                   seam(f"M{128 + f * 30},{126} L{128 + f * 80},{106} M{128 + f * 30},{138} L{128 + f * 80},{124}", 2.5, 0.35), sw=5)
    else:
        for f in (-1, 1):
            i.part(f"M{128 + f * 40},{120} Q{128 + f * 90},{90} {128 + f * 96},{128} Q{128 + f * 80},{150} {128 + f * 40},{146} Z",
                   "accent", seam(f"M{128 + f * 52},{126} L{128 + f * 86},{116}", 3, 0.4), sw=5)
        stroke(i, "M128,80 L128,52", "metal", 6, light=0)
        i.part(ellipse(128, 48, 30, 8), "metal", "", sw=4.5)
    blob(i, 128, 132, 50, 48, k)
    i.part(rrect(84, 120, 88, 14, 7), "dark", "", sw=4, sheen=False)
    i.part(circle(128, 134, 26), "ivory", "", sw=5)
    eye(i, 128, 134, 14, c, kind="glow")
    for x, y in ((96, 104), (160, 104), (128, 176)):
        i.rivet(x, y, 4.5, "accent")
    if c.zone == "obsidian_foundry" or "molten" in c.low:
        for x in (104, 128, 152):
            i.part(ellipse(x, 192, 6, 10), "glow", "", sw=3.5, sheen=False)
    if "harrier" in c.low:
        pass


def sentinel(i, c, kind="sentinel"):
    ground(i, 80)
    k = "stone" if c.zone in ("moonveil_necropolis", "sunken_archive") else "metal"
    i.part("M84,222 L94,160 L162,160 L172,222 Z", k, seam("M128,166 L128,220", 3.5, 0.4))
    for f in (-1, 1):
        x = 128 + f * 74
        i.part(rrect(x - 18, 96, 36, 80, 16), k, soft(x, 136, 18, 40))
        i.part(circle(x, 188, 16), k, "", sw=SW)
    i.part("M84,170 L80,84 Q80,58 128,52 Q176,58 176,84 L172,170 Z", k,
           soft(128, 110, 48, 60) + seam("M84,120 L172,120", 3.5, 0.35))
    i.part(rrect(96, 74, 64, 26, 13), "dark", "", sw=5, sheen=False)
    eye(i, 128, 87, 10, c, kind="glow")
    i.part(circle(128, 146, 16), "glow", "", sw=4.5)
    if kind == "guardian":
        stroke(i, "M210,20 L206,214", "wood", 7)
        i.part("M200,4 L214,4 L222,30 L208,44 L196,30 Z", "metal", "", sw=4.5)
        i.part("M28,112 Q28,96 64,94 Q100,96 100,112 L96,184 Q64,212 32,184 Z", "accent",
               soft(64, 148, 34, 46) + seam("M64,98 L64,204", 3.5, 0.4))
        M.emblem(i, c.deco, 64, 146, 0.55, "glow")
    if kind == "indexer" or c.zone == "sunken_archive":
        for x, y in ((52, 80), (204, 80)):
            i.part(rrect(x - 14, y - 18, 28, 36, 4), "cloth", seam(f"M{x - 8},{y - 18} L{x - 8},{y + 18}", 3, 0.4), sw=4.5)
    if c.elite or kind in ("arbiter", "warden", "marshal"):
        for f in (-1, 1):
            spike(i, 128 + f * 48, 60, f * 30, 26, 9, "accent")
        if kind == "marshal":
            stroke(i, "M206,60 L206,200", "wood", 6, light=0)
            i.part("M210,60 L246,70 L236,88 L246,104 L210,108 Z", "cloth", "", sw=4.5)
        if kind == "arbiter":
            M.emblem(i, "crescent", 128, 32, 0.6, "accent")
    deco(i, c, 128, 196, 0.45, "glow")


def mimic(i, c, kind="chest"):
    ground(i, 86)
    k = "wood" if c.zone not in ("moonveil_necropolis",) else "stone"
    if kind == "clam":
        i.part("M40,150 Q40,90 128,80 Q216,90 216,150 Z", "shell", seam("M80,150 L96,92 M128,150 L128,82 M176,150 L160,92", 3.5, 0.4))
        i.part("M40,170 Q128,240 216,170 Z", "shell", "")
        i.part("M48,154 Q128,200 208,154 L208,170 Q128,212 48,170 Z", "dark", "", sw=4, sheen=False)
        i.part(circle(128, 182, 14), "ecto", "", sw=4.5)
        for x in range(60, 200, 16):
            fang(i, x, 154, 11, 5)
        eyes(i, c, [(104, 120), (152, 120)], 8)
        return
    i.part("M48,120 L208,120 L200,214 L56,214 Z", k, soft(128, 168, 80, 46) + seam("M48,150 L208,150", 4, 0.4))
    i.part("M56,128 L200,128 L196,150 Q128,176 60,150 Z", "dark", "", sw=4, sheen=False)
    stroke(i, "M110,150 Q118,186 98,200", "pink", 18, light=0.35)
    i.part("M52,120 Q44,64 128,52 Q212,64 204,120 Z", k, soft(128, 86, 76, 34) + seam("M52,96 L204,96", 4, 0.4))
    for x in range(64, 200, 16):
        fang(i, x, 120, 13, 5)
        fang(i, x + 8, 150, 11, 5, down=False)
    for x in (52, 204):
        i.part(rrect(x - 8, 92, 16, 122, 5), "metal", "", sw=4.5)
    i.part(rrect(116, 140, 24, 22, 5), "accent", "", sw=4.5)
    eyes(i, c, [(104, 78), (152, 78)], 8)
    deco(i, c, 128, 188, 0.45, "glow")


def book(i, c):
    ground(i, 60, 230, 0.12)
    for f in (-1, 1):
        i.part(f"M128,96 Q{128 + f * 40},{80} {128 + f * 92},{92} L{128 + f * 92},{184} Q{128 + f * 40},{172} 128,188 Z", "cloth",
               "", sw=SW)
        i.part(f"M128,100 Q{128 + f * 40},{86} {128 + f * 84},{98} L{128 + f * 84},{176} Q{128 + f * 40},{166} 128,180 Z", "stone",
               seam(f"M{128 + f * 16},120 L{128 + f * 70},116 M{128 + f * 16},136 L{128 + f * 70},132 M{128 + f * 16},152 L{128 + f * 60},150", 3, 0.3),
               sw=4.5)
    eyes(i, c, [(100, 126), (156, 126)], 8)
    if c.big:
        for x in range(104, 156, 10):
            fang(i, x, 176, 9, 4)
        for x, y in ((40, 80), (216, 80)):
            stroke(i, f"M{x},{y} L{x},{y - 40}", "metal", 6, light=0)
    for x, y, a in ((66, 66, -20), (194, 60, 20)):
        i.raw(f'<g transform="rotate({a} {x} {y})">')
        i.part(rrect(x - 12, y - 14, 24, 28, 3), "stone", seam(f"M{x - 6},{y - 4} L{x + 6},{y - 4} M{x - 6},{y + 4} L{x + 6},{y + 4}", 2, 0.3), sw=4)
        i.raw("</g>")
    deco(i, c, 128, 208, 0.42, "glow")


def crystal_cluster(i, c, choir=False):
    ground(i, 70)
    for x, y, h, w, a in ((84, 214, 90, 22, -20), (172, 214, 96, 22, 18), (106, 214, 130, 26, -6), (150, 214, 124, 26, 8), (128, 214, 160, 30, 0)):
        i.raw(f'<g transform="rotate({a} {x} {y})">')
        i.part(f"M{x - w},{y} L{x - w},{y - h + w} L{x},{y - h} L{x + w},{y - h + w} L{x + w},{y} Z", "shell",
               shadow(f"M{x},{y - h} L{x + w},{y - h + w} L{x + w},{y} L{x},{y} Z", 0.18) + hi(f"M{x - w + 6},{y - 20} L{x - w + 6},{y - h + w + 4}", 4, 0.7))
        i.raw("</g>")
    eyes(i, c, [(116, 150), (142, 150)], 7.5)
    mouth(i, "M120,170 Q128,176 136,170")
    if choir:
        for x, y in ((80, 130), (178, 126)):
            eye(i, x, y, 6, c, kind="glow")
            i.part(ellipse(x, y + 16, 6, 4), "dark", "", sw=3, sheen=False)


# ---------------------------------------------------------------- humanoids
def caster(i, c, kind="hood", undead=False):
    ground(i, 66)
    robe = "cloth"
    if c.big:
        cape(i, c, 108, 58)
        for x, y in ((48, 70), (60, 120), (212, 120)):
            i.part(circle(x, y, 8), "glow", "", sw=3.5)
    stroke(i, "M190,40 L182,220", "wood", 8, light=0.3)
    i.part(circle(190, 36, 15), "glow", "", sw=5)
    i.part("M70,224 Q78,140 104,110 L152,110 Q178,140 186,224 Q128,212 70,224 Z", robe,
           soft(128, 170, 58, 56) + seam("M128,120 L128,218", 3.5, 0.35))
    i.part("M96,224 Q104,170 128,150 Q152,170 160,224 Z", "accent", "", sw=4.5)
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 26},124 Q{128 + f * 54},{150} {128 + f * 58},{180}", robe, 20, light=0.25)
    blob(i, 186, 180, 11, 10, "bone" if undead else "ivory")
    face = "bone" if undead else "ivory"
    if kind == "hat":
        i.part("M58,80 Q128,92 198,80 Q170,70 158,60 Q150,20 112,6 Q122,40 104,62 Q88,74 58,80 Z", robe,
               seam("M98,64 Q128,72 158,64", 4, 0.5))
        blob(i, 128, 98, 30, 28, face)
    else:
        i.part("M84,126 Q76,62 128,48 Q180,62 172,126 Q128,138 84,126 Z", robe, soft(128, 90, 44, 40))
        i.part(ellipse(128, 100, 28, 28), "dark", "", sw=4, sheen=False)
        if not undead:
            blob(i, 128, 104, 22, 22, face)
    if undead:
        blob(i, 128, 102, 22, 22, "bone")
        i.raw(f'<path d="M118,116 L138,116" stroke="{OUTLINE}" stroke-width="3"/>'
              f'<path d="M122,112 L122,120 M128,112 L128,120 M134,112 L134,120" stroke="{OUTLINE}" stroke-width="2.5"/>')
        eye(i, 118, 100, 6, c, kind="glow")
        eye(i, 138, 100, 6, c, kind="glow")
    else:
        eyes(i, c, [(118, 102), (138, 102)], 6)
    if c.big:
        for f in (-1, 1):
            i.part(f"M{128 + f * 24},116 Q{128 + f * 58},{110} {128 + f * 64},{130} Q{128 + f * 44},{136} {128 + f * 26},{134} Z",
                   "accent", "", sw=4.5)
    if "book" in c.low or "lecturer" in c.low or "archiv" in c.low or "scholar" in c.low or "curator" in c.low:
        i.part(rrect(46, 160, 36, 28, 4), "accent", seam("M64,160 L64,188", 3, 0.5), sw=4.5)
    deco(i, c, 128, 182, 0.42, "glow")


def warrior(i, c, weapon="sword", undead=False, hat=None):
    ground(i, 72)
    k = "metal"
    if c.big:
        cape(i, c, 112, 56)
    for x in (110, 146):
        i.part(rrect(x - 12, 186, 24, 36, 10), "cloth" if not undead else "bone", "", sw=SW)
        i.part(ellipse(x, 220, 16, 8), k, "", sw=5)
    if weapon == "bow":
        stroke(i, "M190,50 Q226,130 190,210", "wood", 9, light=0.3)
        i.raw(f'<path d="M190,50 L190,210" stroke="{OUTLINE}" stroke-width="3"/>')
    elif weapon == "rifle":
        i.part("M150,150 L236,118 L240,128 L160,166 Z", "wood", "", sw=5)
        i.part("M196,128 L238,112 L240,120 L200,138 Z", "metal", "", sw=4.5)
    elif weapon == "axe":
        stroke(i, "M200,40 L184,206", "wood", 9, light=0.3)
        i.part("M200,46 Q236,40 240,76 Q222,90 196,82 Z", "metal", "", sw=5)
    elif weapon == "hammer":
        stroke(i, "M196,60 L184,206", "wood", 10, light=0.3)
        i.part(rrect(170, 28, 56, 40, 10), "metal", seam("M184,28 L184,68 M212,28 L212,68", 3, 0.4), sw=SW)
    elif weapon == "daggers":
        for x, a in ((52, -30), (204, 30)):
            i.raw(f'<g transform="rotate({a} {x} 160)">')
            i.part(f"M{x - 6},160 L{x},{110} L{x + 6},160 Z", "metal", "", sw=4.5)
            i.raw("</g>")
    elif weapon == "scythe":
        stroke(i, "M204,30 L180,214", "wood", 8, light=0.3)
        i.part("M204,34 Q160,10 112,40 Q158,34 200,58 Z", "metal", "", sw=5)
    elif weapon == "spear":
        stroke(i, "M200,24 L186,220", "wood", 8, light=0.3)
        i.part("M200,6 L212,34 L196,40 Z", "metal", "", sw=4.5)
    else:
        i.raw('<g transform="rotate(20 196 130)">')
        i.part("M190,40 L202,40 L204,150 L188,150 Z", "metal", hi("M194,50 L194,140", 3, 0.7), sw=5)
        i.part(rrect(178, 148, 36, 10, 5), "accent", "", sw=4.5)
        i.raw("</g>")
    i.part("M84,194 Q80,124 128,112 Q176,124 172,194 Z", k, soft(128, 152, 44, 42) + seam("M90,160 L166,160", 3.5, 0.4))
    i.part("M104,194 L152,194 L146,214 L110,214 Z", "cloth", "", sw=4.5)
    for f in (-1, 1):
        blob(i, 128 + f * 46, 124, 24, 18, k)
        if c.elite or c.boss:
            spike(i, 128 + f * 52, 110, f * 40, 20, 8, "accent")
    if weapon in ("sword", "axe", "hammer") or c.elite:
        i.part("M40,124 Q40,110 70,108 Q100,110 100,124 L96,170 Q70,196 44,170 Z", "accent",
               soft(70, 146, 28, 34) + seam("M70,112 L70,186", 3.5, 0.4))
        deco(i, c, 70, 146, 0.5, "glow")
    if "captain" in c.low:
        stroke(i, "M40,170 L40,196 Q40,214 58,212", "metal", 7, light=0)
    face = "bone" if undead else "ivory"
    blob(i, 128, 86, 34, 32, face)
    if undead:
        eye(i, 116, 86, 7, c, kind="glow")
        eye(i, 140, 86, 7, c, kind="glow")
        i.raw(f'<path d="M116,104 L140,104 M122,100 L122,108 M128,100 L128,108 M134,100 L134,108" stroke="{OUTLINE}" stroke-width="3"/>')
    else:
        eyes(i, c, [(116, 88), (140, 88)], 6.5)
        mouth(i, "M122,104 Q128,108 134,104")
    if hat == "tricorn":
        i.part("M78,70 Q128,80 178,70 Q170,40 128,34 Q86,40 78,70 Z", "cloth", seam("M92,62 Q128,70 164,62", 3.5, 0.5))
        i.part(circle(128, 52, 7), "bone", "", sw=3.5)
    elif hat == "hood":
        i.part("M88,96 Q80,40 128,34 Q176,40 168,96 Q160,66 128,62 Q96,66 88,96 Z", "cloth", "")
    elif hat == "crown":
        i.part("M92,72 Q90,46 128,42 Q166,46 164,72 Z", k, "")
        crown(i, 128, 50, 52, 26, "accent")
    elif hat == "feather":
        i.part("M90,78 Q88,46 128,42 Q168,46 166,78 Z", k, "")
        leaf(i, 140, 46, 30, 40, 12, "accent")
    else:
        i.part("M90,80 Q88,44 128,40 Q168,44 166,80 L156,80 Q154,58 128,56 Q102,58 100,80 Z", k, seam("M128,42 L128,58", 3, 0.4))
        if c.elite:
            horn(i, 96, 52, -40, 26, 8, -0.3)
            horn(i, 160, 52, 40, 26, 8, 0.3)


def imp(i, c):
    ground(i, 58)
    k = "accent" if c.zone != "voidborne_citadel" else "fur"
    stroke(i, "M156,190 Q212,200 208,150", k, 8, light=0)
    i.part("M200,150 L216,128 L222,156 Z", k, "", sw=4.5)
    wing(i, 102, 140, True, 0.65, "hide")
    wing(i, 154, 140, False, 0.65, "hide")
    for x in (110, 146):
        i.part(rrect(x - 10, 190, 20, 30, 9), k, "", sw=SW)
    blob(i, 128, 170, 38, 34, k)
    blob(i, 128, 108, 48, 42, k)
    horn(i, 96, 78, -30, 30, 9, -0.3)
    horn(i, 160, 78, 30, 30, 9, 0.3)
    for f in (-1, 1):
        i.part(f"M{128 + f * 44},104 L{128 + f * 70},{94} L{128 + f * 46},{122} Z", k, "", sw=5)
    eyes(i, c, [(110, 104), (146, 104)], 8)
    i.part("M106,124 Q128,148 150,124 Q128,134 106,124 Z", "dark", "", sw=4, sheen=False)
    fang(i, 116, 126, 6, 3)
    fang(i, 140, 126, 6, 3)
    if "pantry" in c.low:
        i.part("M60,150 Q56,120 80,118 Q104,120 100,150 Q96,176 80,178 Q62,176 60,150 Z", "cloth",
               seam("M66,132 L96,132", 3.5, 0.5))
    if "gremlin" in c.low:
        i.part(rrect(74, 52, 108, 22, 10), "metal", "", sw=5)
        i.part(circle(128, 62, 12), "glow", "", sw=4)


def ghost(i, c, kind="ghost"):
    ground(i, 50, 230, 0.12)
    k = "ecto"
    d = ("M64,128 Q60,40 128,36 Q196,40 192,128 L196,206 Q180,192 168,212 Q152,192 140,214 Q128,196 116,214 "
         "Q104,192 88,212 Q76,192 60,206 Z")
    i.part(d, k, soft(128, 120, 64, 80))
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 56},120 Q{128 + f * 86},{140} {128 + f * 80},{170}", k, 18, light=0.3)
    if kind == "stars":
        for x, y, s in ((92, 160, 0.3), (160, 168, 0.25), (128, 190, 0.2), (176, 64, 0.22)):
            M.emblem(i, "star", x, y, s, "glow")
        i.raw(seam("M92,160 L128,190 L160,168", 2.5, 0.4))
    i.part(ellipse(108, 104, 14, 18), "dark", "", sw=4, sheen=False)
    i.part(ellipse(148, 104, 14, 18), "dark", "", sw=4, sheen=False)
    for x in (108, 148):
        i.raw(f'<circle cx="{x}" cy="104" r="5" fill="URL(glow)"/>')
    i.part(ellipse(128, 140, 10, 12), "dark", "", sw=4, sheen=False)
    if kind == "shade":
        i.raw(f'<path d="{d}" fill="{VOID[2]}" fill-opacity="0.35"/>')
    if c.elite or kind == "reaper":
        stroke(i, "M214,40 L190,224", "wood", 7, light=0)
        i.part("M214,44 Q170,18 120,46 Q166,44 210,68 Z", "metal", "", sw=5)
        i.part("M74,96 Q70,40 128,32 Q186,40 182,96 Q160,70 128,68 Q96,70 74,96 Z", "cloth", "")
    deco(i, c, 128, 60, 0.4, "glow")


def ghoul(i, c, frozen=False):
    frozen = frozen or c.zone == "stormpeak_range"
    ground(i, 70)
    k = "hide"
    for f in (-1, 1):
        stroke(i, f"M{128 + f * 36},120 Q{128 + f * 76},{160} {128 + f * 70},{208}", k, 15, light=0.25)
        for k2 in range(3):
            i.part(f"M{128 + f * 70 - 8 + k2 * 8},208 l2,12 l4,-12 Z", "bone", "", sw=3, sheen=False)
    for x in (110, 146):
        i.part(rrect(x - 11, 182, 22, 40, 9), k, "", sw=SW)
    i.part("M84,196 Q78,128 128,108 Q178,128 172,196 Z", k, soft(128, 152, 46, 44))
    i.part("M84,190 L96,170 L104,196 L116,172 L128,198 L140,172 L152,196 L160,170 L172,190 L172,206 L84,206 Z",
           "cloth", "", sw=4.5)
    i.raw(seam("M112,132 Q128,140 144,132 M110,146 Q128,154 146,146", 3, 0.35))
    blob(i, 124, 92, 36, 32, k)
    eye(i, 110, 88, 7, c, kind="glow")
    eye(i, 138, 86, 7, c, kind="glow")
    i.part("M108,106 Q124,120 142,106 Q124,112 108,106 Z", "dark", "", sw=3.5, sheen=False)
    fang(i, 118, 108, 6, 3)
    fang(i, 132, 108, 6, 3)
    if frozen:
        for x, y in ((96, 66), (150, 64), (124, 58)):
            spike(i, x, y, (x - 124) * 0.8, 18, 6, "ecto")
    deco(i, c, 128, 170, 0.4, "glow")


def slime(i, c):
    ground(i, 84)
    d = "M42,206 Q36,150 72,112 Q100,80 128,82 Q156,80 184,112 Q220,150 214,206 Q128,224 42,206 Z"
    i.part(d, "ecto", soft(128, 150, 80, 60, 0.9, 8)
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity="0.35"/>' for x, y, r in ((160, 176, 8), (176, 150, 5), (96, 190, 6))))
    i.part(circle(150, 182, 14), "glow", "", sw=4)
    for x, h in ((70, 14), (188, 18)):
        i.part(f"M{x - 7},206 Q{x},{206 + h + 8} {x + 7},206 Z", "ecto", "", sw=4, sheen=False)
    eyes(i, c, [(108, 140), (148, 140)], 10)
    mouth(i, "M116,164 Q128,172 140,164")
    if c.mood == "cute":
        cheeks(i, [(92, 158), (164, 158)], 8)
    deco(i, c, 128, 92, 0.5, "glow")


def aberration(i, c, kind="eye"):
    ground(i, 84)
    k = "hide"
    for k2, (x1, y1, b) in enumerate(((40, 210, -30), (80, 224, -10), (176, 224, 10), (216, 210, 30), (30, 130, -20), (226, 130, 20))):
        tentacle(i, 128 + (x1 - 128) * 0.3, 150, x1, y1, b, k, 16 - k2 % 2 * 2)
    blob(i, 128, 132, 74, 70, k)
    i.part(circle(128, 128, 40), "ivory", "", sw=5)
    eye(i, 128, 128, 26, c, kind="glow")
    for x, y, r in ((74, 92, 9), (182, 92, 9), (96, 186, 7), (162, 186, 7), (128, 66, 8)):
        i.part(circle(x, y, r), "glow", f'<ellipse cx="{x}" cy="{y}" rx="{r * 0.3:.1f}" ry="{r * 0.7:.1f}" fill="{PUPIL}"/>', sw=4)
    if c.elite or c.zone in ("voidborne_citadel", "astral_wastes"):
        for x, y, a in ((80, 70, -40), (176, 70, 40)):
            spike(i, x, y, a, 26, 9, "accent")


def mine(i, c):
    ground(i, 60)
    for k in range(8):
        a = k * 45
        x, y = 128 + 56 * math.cos(math.radians(a)), 140 + 56 * math.sin(math.radians(a))
        spike(i, x, y, a + 90, 22, 9, "metal")
    blob(i, 128, 140, 58, 58, "metal")
    i.part(rrect(110, 72, 36, 16, 6), "metal", "", sw=5)
    stroke(i, "M128,74 Q140,50 162,52", "cloth", 5, light=0)
    M.emblem(i, "flame", 166, 44, 0.4, "glow")
    eyes(i, c, [(110, 138), (146, 138)], 8)
    mouth(i, "M116,160 Q128,168 140,160")
    for x, y in ((92, 110), (166, 112), (128, 192)):
        i.rivet(x, y, 4.5, "accent")


def drill(i, c):
    ground(i, 90)
    for x in (100, 176):
        i.part(rrect(x - 26, 190, 52, 30, 14), "dark", "".join(f'<circle cx="{x + d}" cy="205" r="5" fill="URL(metal)"/>' for d in (-14, 0, 14)), sw=SW)
    i.part(rrect(76, 110, 124, 86, 26), "metal", soft(138, 152, 62, 44))
    i.part("M78,124 L22,152 L78,182 Z", "accent", seam("M60,134 L64,170 M42,144 L46,162", 3.5, 0.5))
    i.part(rrect(116, 68, 64, 48, 16), "metal", "")
    i.part(rrect(124, 78, 48, 22, 11), "dark", "", sw=4, sheen=False)
    eyes(i, c, [(138, 89), (160, 89)], 6)
    stroke(i, "M190,70 L200,40", "metal", 5, light=0)
    i.part(circle(200, 36, 7), "glow", "", sw=3.5)
    for x, y in ((100, 130), (180, 130), (100, 176), (180, 176)):
        i.rivet(x, y, 4.5, "accent")
    deco(i, c, 140, 152, 0.45, "glow")
