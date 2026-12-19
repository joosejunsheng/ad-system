"""Trial: glossy painted item icons (rich gradients, specular highlights, hue-tinted outlines).

Not wired into the game. Renders a handful of items to SVG/PNG plus an inventory-style mock sheet.
Uses radial gradients and blur filters, so these are for raster (PNG) output, not the frontend SVG validator.

  python3 tools/item_glossy_trial.py --out DIR
"""
import argparse
import math
import os
import subprocess


def rgb(h):
    return [int(h[k:k + 2], 16) for k in (1, 3, 5)]


def hx(c):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in c)


def shade(h, f):
    """f>0 mixes toward white, f<0 toward black."""
    c = rgb(h)
    return hx([v + (255 - v) * f for v in c]) if f >= 0 else hx([v * (1 + f) for v in c])


def mix(a, b, t):
    a, b = rgb(a), rgb(b)
    return hx([x + (y - x) * t for x, y in zip(a, b)])


def P(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


LIGHT = (-0.62, -0.78)


class Ic:
    def __init__(self, p):
        self.p, self.defs, self.body, self.n = p, [], [], 0

    def _id(self):
        self.n += 1
        return f"{self.p}{self.n}"

    def lin(self, stops, x1=0, y1=0, x2=0, y2=1):
        i = self._id()
        st = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a != 1 else "") + "/>" for o, c, a in self._st(stops))
        self.defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>')
        return f"url(#{i})"

    def rad(self, stops, cx=0.38, cy=0.32, r=0.75, fx=None, fy=None):
        i = self._id()
        st = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a != 1 else "") + "/>" for o, c, a in self._st(stops))
        f = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
        self.defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{f}>{st}</radialGradient>')
        return f"url(#{i})"

    @staticmethod
    def _st(stops):
        for s in stops:
            yield (s[0], s[1], s[2] if len(s) > 2 else 1)

    def blur(self, sd):
        i = self._id()
        self.defs.append(f'<filter id="{i}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>')
        return f"url(#{i})"

    def clip(self, d):
        i = self._id()
        self.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
        return f"url(#{i})"

    def add(self, s):
        self.body.append(s)

    def path(self, d, fill, stroke=None, sw=4, extra=""):
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
        self.add(f'<path d="{d}" fill="{fill}"{st} {extra}/>')

    def glint(self, d, op=0.9, sd=2.5, col="#ffffff"):
        self.add(f'<path d="{d}" fill="{col}" fill-opacity="{op}" filter="{self.blur(sd)}"/>')

    def spark(self, x, y, r, op=1.0):
        d = (f"M{x},{y - r} Q{x + r * .14},{y - r * .14} {x + r},{y} Q{x + r * .14},{y + r * .14} {x},{y + r} "
             f"Q{x - r * .14},{y + r * .14} {x - r},{y} Q{x - r * .14},{y - r * .14} {x},{y - r} Z")
        self.add(f'<path d="{d}" fill="#ffffff" fill-opacity="{op}"/>')
        self.add(f'<circle cx="{x}" cy="{y}" r="{r * .35}" fill="#ffffff" fill-opacity="{op * .6}" filter="{self.blur(r * .4)}"/>')

    def ground(self, cx=128, cy=222, rx=76, ry=12, op=0.45):
        self.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000000" fill-opacity="{op}" filter="{self.blur(6)}"/>')

    def facet(self, pts, base, center, k=0.55, bias=0.0, stroke=None):
        cx = sum(p[0] for p in pts) / len(pts) - center[0]
        cy = sum(p[1] for p in pts) / len(pts) - center[1]
        n = math.hypot(cx, cy) or 1
        d = (cx / n) * LIGHT[0] + (cy / n) * LIGHT[1]
        f = max(-0.85, min(0.85, d * k + bias))
        c = shade(base, f)
        self.add(f'<path d="{P(pts)}" fill="{c}" stroke="{stroke or shade(c, -0.25)}" stroke-width="1.2" stroke-linejoin="round"/>')

    def svg(self, size=256):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 256 256">'
                f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>')

    def inner(self):
        return f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}'


def crystal(i, bx, by, ang, ln, w, base, ol):
    a = math.radians(ang)
    ax, ay = math.sin(a), -math.cos(a)
    px, py = math.cos(a), math.sin(a)
    tx, ty = bx + ax * ln, by + ay * ln
    apex = (tx + ax * w * 1.1, ty + ay * w * 1.1)
    L1, L2 = (bx - px * w, by - py * w), (tx - px * w, ty - py * w)
    R1, R2 = (bx + px * w, by + py * w), (tx + px * w, ty + py * w)
    lit_left = (-px * LIGHT[0] - py * LIGHT[1]) > 0
    fl, fr = (0.12, -0.38) if lit_left else (-0.38, 0.12)
    i.path(P([L1, L2, apex, R2, R1]), "none", ol, 7)
    i.path(P([L1, L2, (tx, ty), (bx, by)]), i.lin([(0, shade(base, fl + 0.15)), (1, shade(base, fl - 0.1))], 0, 0, 1, 1))
    i.path(P([(bx, by), (tx, ty), R2, R1]), i.lin([(0, shade(base, fr + 0.1)), (1, shade(base, fr - 0.15))], 0, 0, 1, 1))
    i.path(P([L2, apex, (tx, ty)]), shade(base, 0.4 if lit_left else -0.05))
    i.path(P([(tx, ty), apex, R2]), shade(base, -0.05 if lit_left else 0.35))
    i.add(f'<path d="M{(L1[0] + bx) / 2 + px * 2:.1f},{(L1[1] + by) / 2 + py * 2:.1f} L{(L2[0] + tx) / 2:.1f},{(L2[1] + ty) / 2:.1f}" '
          f'stroke="#ffffff" stroke-opacity="0.7" stroke-width="3" stroke-linecap="round"/>')


# ------------------------------------------------------------------ items
def copper_ore(p):
    i = Ic(p)
    i.ground(rx=84)
    rock = "M40,176 Q28,138 56,112 Q70,78 110,80 Q140,62 172,82 Q210,96 214,138 Q226,176 196,200 Q160,218 112,214 Q60,212 40,176 Z"
    i.path(rock, "#211c1b", "#211c1b", 8)
    i.path(rock, i.rad([(0, "#a8a29c"), (0.55, "#6a6460"), (1, "#3a3432")], 0.35, 0.3, 0.8))
    cl = i.clip(rock)
    i.add(f'<g clip-path="{cl}">')
    for pts, f in (([(40, 150), (80, 104), (120, 130), (96, 190), (44, 186)], 0.18), ([(120, 130), (170, 96), (214, 140), (170, 170)], -0.05),
                   ([(96, 190), (120, 130), (170, 170), (190, 214), (100, 220)], -0.3), ([(170, 170), (214, 140), (226, 200), (190, 214)], -0.45)):
        i.path(P(pts), shade("#6a6460", f), extra='fill-opacity="0.55"')
    i.add(f'<ellipse cx="160" cy="214" rx="90" ry="30" fill="#000" fill-opacity="0.3" filter="{i.blur(10)}"/></g>')
    i.glint("M64,138 Q76,100 112,92 Q90,108 80,140 Z", 0.35, 3)
    cu, ol = "#d4582a", "#3b1406"
    for bx, by, a, ln, w in ((150, 118, 18, 52, 15), (122, 112, -12, 44, 13), (178, 132, 48, 34, 12), (96, 128, -40, 28, 10)):
        crystal(i, bx, by, a, ln, w, cu, ol)
    for d in ("M62,170 Q84,156 100,170 Q120,186 140,174", "M150,190 Q168,176 192,184"):
        i.add(f'<path d="{d}" fill="none" stroke="{ol}" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="{d}" fill="none" stroke="{cu}" stroke-width="5" stroke-linecap="round"/>'
              f'<path d="{d}" transform="translate(0 -1.5)" fill="none" stroke="#ffc49a" stroke-width="1.8" stroke-linecap="round"/>')
    for x, y, r in ((100, 170, 8), (170, 182, 7)):
        i.path(P([(x - r, y), (x, y - r * 1.1), (x + r, y), (x, y + r * 0.8)]), i.lin([(0, shade(cu, 0.35)), (1, shade(cu, -0.4))], 0, 0, 1, 1), ol, 3)
    i.spark(116, 70, 11)
    i.spark(200, 104, 7, 0.9)
    return i


def gold_bars(p):
    i = Ic(p)
    i.ground(cy=214, rx=92, ry=14)
    G = "#f2b630"
    ol = "#4a2a06"

    def ingot(dx, dy):
        top = [(78 + dx, 118 + dy), (176 + dx, 118 + dy), (196 + dx, 138 + dy), (98 + dx, 138 + dy)]
        front = [(98 + dx, 138 + dy), (196 + dx, 138 + dy), (214 + dx, 182 + dy), (80 + dx, 182 + dy)]
        side = [(176 + dx, 118 + dy), (196 + dx, 138 + dy), (214 + dx, 182 + dy), (190 + dx, 160 + dy)]
        left = [(78 + dx, 118 + dy), (98 + dx, 138 + dy), (80 + dx, 182 + dy), (60 + dx, 160 + dy)]
        i.path(P([top[0], top[1], side[3], front[2], front[3], left[3]]), ol, ol, 8)
        i.path(P(left), i.lin([(0, shade(G, -0.15)), (1, shade(G, -0.5))], 0, 0, 1, 1))
        i.path(P(side), i.lin([(0, shade(G, -0.35)), (1, shade(G, -0.65))], 0, 0, 1, 1))
        i.path(P(front), i.lin([(0, shade(G, 0.1)), (0.5, G), (1, shade(G, -0.35))]))
        i.path(P(top), i.lin([(0, shade(G, 0.65)), (1, shade(G, 0.2))], 0, 0, 1, 1))
        inset = [(94 + dx, 122 + dy), (168 + dx, 122 + dy), (180 + dx, 134 + dy), (106 + dx, 134 + dy)]
        i.path(P(inset), shade(G, 0.4), shade(G, -0.1), 1.5)
        i.add(f'<path d="M{104 + dx},{144 + dy} L{190 + dx},{144 + dy}" stroke="#ffffff" stroke-opacity="0.75" stroke-width="4" stroke-linecap="round" filter="{i.blur(1.5)}"/>')
        i.add(f'<ellipse cx="{146 + dx}" cy="{160 + dy}" rx="20" ry="10" fill="none" stroke="{shade(G, -0.45)}" stroke-width="3"/>'
              f'<ellipse cx="{146 + dx}" cy="{158 + dy}" rx="20" ry="10" fill="none" stroke="{shade(G, 0.45)}" stroke-width="2"/>')
    for gx, gy in ((-52, 34), (52, 34), (0, -12)):
        i.add(f'<g transform="translate({128 + gx} {150 + gy}) scale(0.74) translate(-137 -150)">')
        ingot(0, 0)
        i.add("</g>")
    i.spark(92, 92, 12)
    i.spark(214, 128, 8, 0.9)
    return i


def red_tonic(p):
    i = Ic(p)
    i.ground(cy=224, rx=62, ry=11)
    ol = "#3a070c"
    body = "M108,96 L108,78 L148,78 L148,96 Q206,114 206,160 Q206,220 128,222 Q50,220 50,160 Q50,114 108,96 Z"
    i.path(body, ol, ol, 9)
    i.path(body, i.rad([(0, "#ff8a72"), (0.35, "#e8222c"), (0.8, "#a00a16"), (1, "#5c0410")], 0.36, 0.42, 0.7))
    cl = i.clip(body)
    i.add(f'<g clip-path="{cl}">')
    i.add(f'<rect x="40" y="70" width="180" height="56" fill="#ffd8d4" fill-opacity="0.35"/>')
    i.add(f'<path d="M50,126 Q128,112 206,126" fill="none" stroke="#ffb0a4" stroke-width="5" stroke-opacity="0.9"/>')
    i.add(f'<path d="M70,206 Q128,228 190,200" fill="none" stroke="#ff6a5a" stroke-width="10" stroke-opacity="0.6" filter="{i.blur(4)}"/>')
    for x, y, r in ((150, 170, 6), (170, 150, 4), (136, 192, 4), (102, 182, 3)):
        i.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd0c8" fill-opacity="0.55"/>')
    i.add("</g>")
    i.glint("M70,150 Q74,118 106,108 Q86,128 82,158 Q76,166 70,150 Z", 0.9, 2)
    i.add(f'<circle cx="92" cy="176" r="6" fill="#fff" fill-opacity="0.7" filter="{i.blur(1.5)}"/>')
    i.path("M102,72 Q102,64 110,64 L146,64 Q154,64 154,72 L154,82 Q154,88 146,88 L110,88 Q102,88 102,82 Z",
           i.lin([(0, "#ffe2dc"), (1, "#d89a92")], 0, 0, 1, 0), ol, 4)
    i.path("M110,64 L112,40 Q114,30 128,30 Q142,30 144,40 L146,64 Z", i.lin([(0, "#c88a52"), (0.5, "#a0642e"), (1, "#6a3e1a")], 0, 0, 1, 0), "#2e1608", 4)
    i.add('<path d="M118,38 L120,60" stroke="#e8b880" stroke-width="3" stroke-linecap="round" stroke-opacity="0.8"/>')
    i.spark(184, 92, 10)
    return i


def sapphire(p):
    i = Ic(p)
    i.ground(cy=220, rx=70, ry=11)
    B, ol, C = "#2f6de0", "#0a1640", (128, 128)
    R, T, Mr = 86, 42, 64

    def pt(r, deg):
        return (C[0] + r * math.cos(math.radians(deg)), C[1] + r * math.sin(math.radians(deg)))
    outer = [pt(R, -90 + 22.5 * k) for k in range(16)]
    i.path(P(outer), ol, ol, 9)
    for k in range(8):
        a = -90 + 45 * k
        t0, t1 = pt(T, a), pt(T, a + 45)
        m = pt(Mr, a + 22.5)
        o0, om, o1 = pt(R, a), pt(R, a + 22.5), pt(R, a + 45)
        i.facet([t0, t1, m], B, C, 0.5, 0.15)
        i.facet([t0, pt(Mr, a - 22.5), o0], B, C, 0.75, -0.05)
        i.facet([t0, o0, m], B, C, 0.75, -0.1)
        i.facet([m, o0, om], B, C, 0.85, -0.2)
        i.facet([m, om, o1], B, C, 0.85, -0.25)
    table = [pt(T, -90 + 45 * k) for k in range(8)]
    i.path(P(table), i.lin([(0, "#bfe0ff"), (0.45, "#5c9cf4"), (1, "#1c48b0")], 0, 0, 1, 1), "#9ccaff", 1.5)
    i.path(P([table[5], table[6], table[7], C]), "#ffffff", extra='fill-opacity="0.35"')
    i.add(f'<path d="{P(outer)}" fill="none" stroke="#9cc8ff" stroke-width="2" stroke-opacity="0.5"/>')
    i.glint("M76,96 Q86,70 116,58 Q100,78 92,104 Z", 0.7, 2.5)
    i.spark(104, 96, 16)
    i.spark(170, 168, 8, 0.8)
    return i


def oak_log(p):
    i = Ic(p)
    i.ground(cy=210, rx=96, ry=14)
    bark, ol = "#8a5a36", "#26140a"
    i.add('<g transform="rotate(-18 128 140)">')
    body = "M58,96 L196,96 Q226,96 226,140 Q226,184 196,184 L58,184 Z"
    i.path(body, ol, ol, 9)
    i.path(body, i.lin([(0, shade(bark, 0.25)), (0.35, bark), (1, shade(bark, -0.6))]))
    cl = i.clip(body)
    i.add(f'<g clip-path="{cl}">')
    for k, y in enumerate((108, 124, 142, 158, 172)):
        d = f"M60,{y} Q100,{y - 6 + k % 2 * 10} 140,{y + 2} Q180,{y + 8 - k % 2 * 10} 228,{y - 2}"
        i.add(f'<path d="{d}" fill="none" stroke="{shade(bark, -0.55)}" stroke-width="5" stroke-linecap="round"/>'
              f'<path d="{d}" transform="translate(0 -3)" fill="none" stroke="{shade(bark, 0.35)}" stroke-width="2" stroke-opacity="0.6"/>')
    i.add(f'<path d="M150,150 Q170,140 190,156 Q176,170 150,150 Z" fill="#6f9a3a"/><path d="M156,152 Q170,148 182,156" stroke="#a8d060" stroke-width="2" fill="none"/>')
    i.add("</g>")
    i.glint("M70,104 L188,104 L188,112 L70,112 Z", 0.35, 3)
    i.add(f'<ellipse cx="58" cy="140" rx="30" ry="44" fill="{ol}"/>')
    i.add(f'<ellipse cx="58" cy="140" rx="26" ry="40" fill="{i.rad([(0, "#c08850"), (0.25, "#f0c888"), (0.9, "#e0aa6a"), (1, "#b47a44")], 0.5, 0.5, 0.5)}"/>')
    for f in (0.78, 0.56, 0.36, 0.18):
        i.add(f'<ellipse cx="58" cy="140" rx="{26 * f}" ry="{40 * f}" fill="none" stroke="#a06a36" stroke-width="2" stroke-opacity="0.7"/>')
    i.add('<path d="M58,140 L72,112 M58,140 L44,168" stroke="#7a4a22" stroke-width="2.5" stroke-linecap="round"/>')
    i.add(f'<ellipse cx="52" cy="122" rx="8" ry="14" fill="#fff" fill-opacity="0.35" filter="{i.blur(3)}"/>')
    i.add("</g>")
    i.path("M152,98 Q150,74 168,58 L178,66 Q164,80 166,100 Z", i.lin([(0, shade(bark, 0.2)), (1, shade(bark, -0.4))], 0, 0, 1, 0), ol, 4)
    i.path("M170,62 Q186,30 220,34 Q208,66 170,62 Z", i.lin([(0, "#b6e070"), (1, "#4a8a2a")], 0, 0, 1, 1), "#1e3a10", 4)
    i.add('<path d="M172,60 Q196,46 214,38" stroke="#d8f4a0" stroke-width="2.5" fill="none"/>')
    i.path("M168,62 Q144,40 150,20 Q172,34 168,62 Z", i.lin([(0, "#a8d864"), (1, "#3e7a24")], 0, 0, 1, 1), "#1e3a10", 4)
    return i


def trout(p):
    i = Ic(p)
    i.ground(cy=214, rx=90, ry=12)
    ol = "#1e2a1e"
    i.add('<g transform="rotate(-14 128 128)">')
    fin = i.lin([(0, "#f0b0a0"), (1, "#9a5a50")], 0, 0, 1, 1)
    i.path("M196,128 L236,92 Q226,128 236,164 Z", fin, ol, 4)
    i.path("M100,96 Q130,62 166,92 Z", fin, ol, 4)
    i.path("M120,160 Q130,186 150,182 L142,158 Z", fin, ol, 3.5)
    i.path("M78,154 Q76,180 96,182 L98,156 Z", fin, ol, 3.5)
    body = "M30,128 Q46,92 110,90 Q170,90 204,128 Q170,166 110,166 Q46,164 30,128 Z"
    i.path(body, ol, ol, 8)
    i.path(body, i.lin([(0, "#6a7e3e"), (0.45, "#b8b890"), (0.62, "#f0d8cc"), (1, "#fff4ec")]))
    cl = i.clip(body)
    i.add(f'<g clip-path="{cl}">')
    i.add(f'<path d="M40,128 Q110,118 204,126" fill="none" stroke="#f07a8a" stroke-width="14" stroke-opacity="0.75" filter="{i.blur(3)}"/>')
    for x, y, r in ((80, 106, 3), (100, 100, 3.5), (122, 104, 3), (144, 98, 3.5), (162, 110, 3), (110, 116, 2.5), (176, 120, 2.5), (90, 118, 2.5), (134, 114, 3), (154, 140, 2.5), (186, 130, 2.5)):
        i.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2a2a1a"/>')
    i.add(f'<path d="M64,98 Q66,128 62,160" fill="none" stroke="{shade("#6a7e3e", -0.4)}" stroke-width="3"/>')
    i.add("</g>")
    i.glint("M60,104 Q100,92 150,96 Q110,100 70,112 Z", 0.75, 2)
    i.add(f'<circle cx="48" cy="120" r="8" fill="#f8f0d8" stroke="{ol}" stroke-width="2.5"/><circle cx="49" cy="120" r="5" fill="#141414"/><circle cx="47" cy="118" r="2" fill="#fff"/>')
    i.add(f'<path d="M30,132 Q38,136 46,134" fill="none" stroke="{ol}" stroke-width="2.5" stroke-linecap="round"/>')
    i.add("</g>")
    i.spark(210, 70, 9)
    return i


def thorn_crown(p):
    i = Ic(p)
    i.ground(cy=208, rx=90, ry=13)
    G, ol = "#e8b034", "#3e2204"
    crown = "M44,184 L36,94 Q36,86 44,90 L86,124 L120,62 Q128,50 136,62 L170,124 L212,90 Q220,86 220,94 L212,184 Q128,200 44,184 Z"
    i.path(crown, ol, ol, 9)
    i.path(crown, i.lin([(0, shade(G, 0.55)), (0.5, G), (1, shade(G, -0.5))], 0, 0, 0.4, 1))
    cl = i.clip(crown)
    i.add(f'<g clip-path="{cl}">')
    i.add(f'<path d="M30,160 Q128,176 226,160 L226,210 L30,210 Z" fill="{shade(G, -0.35)}"/>')
    i.add(f'<path d="M30,156 Q128,172 226,156" fill="none" stroke="{shade(G, 0.6)}" stroke-width="3"/>')
    i.add(f'<path d="M36,100 L80,134" stroke="#fff" stroke-opacity="0.5" stroke-width="5" filter="{i.blur(2)}"/>')
    i.add("</g>")
    for x, y, r, c in ((128, 70, 11, "#5ad06a"), (40, 94, 8, "#5ad06a"), (216, 94, 8, "#5ad06a"), (128, 150, 15, "#2ea84a"), (84, 160, 9, "#c02a3a"), (172, 160, 9, "#c02a3a")):
        i.add(f'<circle cx="{x}" cy="{y}" r="{r + 3}" fill="{ol}"/>')
        i.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{i.rad([(0, shade(c, 0.7)), (0.5, c), (1, shade(c, -0.6))], 0.35, 0.3, 0.8)}"/>')
        i.add(f'<circle cx="{x - r * 0.35}" cy="{y - r * 0.4}" r="{r * 0.28}" fill="#fff" fill-opacity="0.9"/>')
    vine = "M30,184 Q70,166 100,190 Q128,206 156,190 Q186,166 226,184"
    i.add(f'<path d="{vine}" fill="none" stroke="#14280e" stroke-width="13" stroke-linecap="round"/>'
          f'<path d="{vine}" fill="none" stroke="#3e6a24" stroke-width="8" stroke-linecap="round"/>'
          f'<path d="{vine}" transform="translate(0 -2)" fill="none" stroke="#86b850" stroke-width="2.5" stroke-linecap="round"/>')
    for x, y, a in ((52, 174, -40), (86, 182, 40), (118, 198, -20), (150, 194, 30), (176, 174, -30), (208, 176, 30)):
        i.add(f'<path d="M{x - 4},{y} L{x},{y - 14} L{x + 4},{y} Z" transform="rotate({a} {x} {y})" fill="#d8e0b0" stroke="#14280e" stroke-width="2.5" stroke-linejoin="round"/>')
    for x, y, a in ((70, 172, -30), (186, 174, 200)):
        i.path(f"M{x},{y} Q{x + 22},{y - 22} {x + 40},{y - 4} Q{x + 18},{y + 12} {x},{y} Z", i.lin([(0, "#b6e070"), (1, "#3e7a24")], 0, 0, 1, 1), "#14280e", 3.5,
               f'transform="rotate({a} {x} {y})"' if a != 200 else f'transform="translate({2 * x + 40} 0) scale(-1 1)"')
    i.spark(186, 54, 11)
    return i


def bluecap(p):
    i = Ic(p)
    i.ground(cy=214, rx=92, ry=13)
    ol = "#0e1a3a"
    i.path("M36,208 Q60,186 90,196 Q128,184 168,196 Q200,186 222,208 Z", i.lin([(0, "#8ad060"), (1, "#3a7a2a")]), "#142a0e", 4)
    for x, y, s in ((92, 140, 0.78), (156, 108, 1.0)):
        stem = f"M{x - 14 * s},{y + 82 * s} Q{x - 18 * s},{y + 30 * s} {x - 10 * s},{y + 4 * s} L{x + 10 * s},{y + 4 * s} Q{x + 18 * s},{y + 30 * s} {x + 14 * s},{y + 82 * s} Z"
        i.path(stem, i.lin([(0, "#fffaf0"), (0.6, "#e6dcc4"), (1, "#a89a80")], 0, 0, 1, 0), ol, 4)
        i.add(f'<path d="M{x - 18 * s},{y + 34 * s} Q{x},{y + 46 * s} {x + 18 * s},{y + 34 * s} L{x + 16 * s},{y + 42 * s} Q{x},{y + 54 * s} {x - 16 * s},{y + 42 * s} Z" fill="#d8ccb0" stroke="{ol}" stroke-width="3"/>')
        cap = f"M{x - 62 * s},{y + 8 * s} Q{x - 60 * s},{y - 62 * s} {x},{y - 64 * s} Q{x + 60 * s},{y - 62 * s} {x + 62 * s},{y + 8 * s} Q{x},{y + 24 * s} {x - 62 * s},{y + 8 * s} Z"
        i.path(cap, ol, ol, 8)
        i.path(cap, i.rad([(0, "#9cd0ff"), (0.4, "#3a7ee8"), (0.85, "#1a3aa0"), (1, "#0e2468")], 0.38, 0.25, 0.85))
        i.add(f'<path d="M{x - 58 * s},{y + 8 * s} Q{x},{y + 22 * s} {x + 58 * s},{y + 8 * s}" fill="none" stroke="#6aa8ff" stroke-width="3" stroke-opacity="0.7"/>')
        for dx, dy, r in ((-28, -30, 9), (8, -44, 7), (30, -18, 10), (-6, -12, 6), (-44, -4, 5), (44, 0, 5)):
            cx, cy, rr = x + dx * s, y + dy * s, r * s
            i.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rr}" ry="{rr * 0.8}" fill="#e8f0ff" stroke="{ol}" stroke-width="1.5" stroke-opacity="0.5"/>'
                  f'<ellipse cx="{cx - rr * 0.25}" cy="{cy - rr * 0.25}" rx="{rr * 0.45}" ry="{rr * 0.35}" fill="#fff"/>')
        i.glint(f"M{x - 46 * s},{y - 16 * s} Q{x - 40 * s},{y - 48 * s} {x - 8 * s},{y - 56 * s} Q{x - 30 * s},{y - 40 * s} {x - 38 * s},{y - 12 * s} Z", 0.55, 2.5)
    i.spark(60, 70, 9)
    i.spark(216, 160, 7, 0.9)
    return i


ITEMS = [("ore_01", "Copper Ore", copper_ore, "orange", 168), ("bar_06", "Gold Bar", gold_bars, "orange", 12),
         ("potion_tonic", "Dewmint-red Tonic", red_tonic, "red", 15), ("gem_09", "Sapphire", sapphire, "blue", 3),
         ("wood_04", "Oak Log", oak_log, "none", 330), ("fish_03", "River Trout", trout, "green", 46),
         ("trophy_thorn_king_crown", "Thorn King Crown", thorn_crown, "purple", 1), ("herb_09", "Bluecap", bluecap, "blue", 22)]
TINT = {"orange": ("#6e3a1e", "#a8582a"), "red": ("#5a1c24", "#8e2e36"), "blue": ("#1c3470", "#2e56b0"),
        "green": ("#1c4a30", "#2e7a48"), "purple": ("#4a2a72", "#7448b0"), "none": ("#1a1f2b", "#2b3242")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cell, gap = 150, 18
    W, H = 4 * (cell + gap) + gap + 20, 2 * (cell + gap) + gap + 20
    sheet = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', f'<rect width="{W}" height="{H}" fill="#0f131b"/>']
    for k, (iid, name, fn, tint, qty) in enumerate(ITEMS):
        ic = fn(f"g{k}_")
        svg = ic.svg()
        path = os.path.join(a.out, f"{iid}.svg")
        open(path, "w").write(svg)
        subprocess.run(["rsvg-convert", "-w", "512", "-h", "512", path, "-o", path[:-4] + ".png"], check=True)
        x, y = 10 + gap + (k % 4) * (cell + gap), 10 + gap + (k // 4) * (cell + gap)
        bg, edge = TINT[tint]
        sheet.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="14" fill="{bg}" stroke="{edge}" stroke-width="2"/>')
        sheet.append(f'<svg x="{x + 8}" y="{y + 8}" width="{cell - 16}" height="{cell - 16}" viewBox="0 0 256 256">{fn(f"s{k}_").inner()}</svg>')
        q = str(qty)
        bw = 14 + 10 * len(q)
        sheet.append(f'<rect x="{x - 8}" y="{y - 10}" width="{bw}" height="28" rx="8" fill="#1a1f2b" stroke="#3a4256" stroke-width="2"/>'
                     f'<text x="{x - 8 + bw / 2}" y="{y + 10}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="17" fill="#e8ecf4">{q}</text>')
    sheet.append("</svg>")
    sp = os.path.join(a.out, "glossy_sheet.svg")
    open(sp, "w").write("".join(sheet))
    subprocess.run(["rsvg-convert", "-z", "2", sp, "-o", sp[:-4] + ".png"], check=True)
    print("wrote", len(ITEMS), "icons and", sp[:-4] + ".png")


if __name__ == "__main__":
    main()
