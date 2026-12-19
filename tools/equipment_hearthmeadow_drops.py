#!/usr/bin/env python3
"""Hearthmeadow drop gear in the soft storybook style (decision 128 family).

Redraws the 19 Hearthmeadow monster drops and the two Hearthmeadow hidden boss drops
(hidden_01 Pantry Keyblade, hidden_02 Briar Oath) as canonical SVG masters with the same
IDs and filenames. Each keeps the motif of its monster; strength stays in line with its
tier 1-3 crafted counterparts (no glow, no large gems).

Usage (from ad-system root):
  python3 tools/equipment_hearthmeadow_drops.py [--out DIR] [--preview SHEET.svg]
Then `npm run art:sync` in ad-frontend.
"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import equipment_metal_ladder as L  # noqa: E402
from equipment_metal_ladder import (OUTLINE, SW, Icon, Style, band, circle, ellipse, ellipse_rev, hi,  # noqa: E402
                                    rrect, seam, shadow, teardrop, wave)

HIDE = ("#e2b088", "#b07a52", "#784b32")
HIDE_DK = ("#b98660", "#8a5a3c", "#5e3a28")
FUR = ("#f0dcbc", "#c9a57c", "#8e6c50")
MOSS = ("#c2d596", "#8aa862", "#5a7444")
MOSS_DK = ("#9cb878", "#6c8a4c", "#465e36")
BARK = ("#c09a78", "#8e664c", "#5c4030")
CLOTH = ("#f6ead0", "#dcc69c", "#a68e68")
ROCK = ("#d2cfc4", "#a19e94", "#706e68")
TEAL = ("#b8e0d4", "#72ac9e", "#447468")
DRAKE = ("#b6d896", "#76a45e", "#4a7040")
GREEN_GEM = ("#d6f0b0", "#86bc62", "#4e7c3a")
WELL = ("#c8d0d4", "#8e9aa2", "#5e6a74")
BRASS = L.METALS[6][0]
BRASS_DK = L.METALS[6][1]
HW = "#fff2dc"


# ---------------------------------------------------------------- small motifs
def thorn(i, x, y, ang, size=9, kind="bark"):
    i.raw(f'<g transform="translate({x} {y}) rotate({ang})">')
    i.part(f"M{-size*0.55:.1f},0 Q0,{-size*1.5:.1f} {size*0.55:.1f},0 Z", kind, "", sw=4, sheen=False)
    i.raw("</g>")


def leaf(i, x, y, ang, ln=26, kind="moss"):
    i.raw(f'<g transform="translate({x} {y}) rotate({ang})">')
    i.part(f"M0,0 Q{ln*0.5:.1f},{-ln*0.42:.1f} {ln},0 Q{ln*0.5:.1f},{ln*0.42:.1f} 0,0 Z", kind,
           seam(f"M2,0 L{ln*0.8:.1f},0", 2.5, 0.45) + hi(f"M{ln*0.25:.1f},{-ln*0.12:.1f} L{ln*0.5:.1f},{-ln*0.18:.1f}", 2.5, 0.8, "#f4ffe0"),
           sw=4.5)
    i.raw("</g>")


def vine(i, d, w=5):
    i.raw(f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="{w+5}"/>'
          f'<path d="{d}" fill="none" stroke="URL(moss)" stroke-width="{w}"/>')


def antler(i, x, y, flip=1, s=1.0, kind="ivory"):
    f = flip
    d = (f"M{x},{y} Q{x+f*4*s:.1f},{y-22*s:.1f} {x+f*16*s:.1f},{y-34*s:.1f} Q{x+f*18*s:.1f},{y-30*s:.1f} {x+f*14*s:.1f},{y-26*s:.1f} "
         f"Q{x+f*20*s:.1f},{y-24*s:.1f} {x+f*26*s:.1f},{y-28*s:.1f} Q{x+f*26*s:.1f},{y-22*s:.1f} {x+f*16*s:.1f},{y-18*s:.1f} "
         f"Q{x+f*10*s:.1f},{y-12*s:.1f} {x+f*8*s:.1f},{y} Z")
    i.part(d, kind, seam(f"M{x+f*3*s:.1f},{y-6*s:.1f} Q{x+f*6*s:.1f},{y-18*s:.1f} {x+f*14*s:.1f},{y-28*s:.1f}", 2, 0.3), sw=4.5)


def stitches(pts, w=3, op=0.6):
    return "".join(seam(f"M{x1},{y1} L{x2},{y2}", w, op) for x1, y1, x2, y2 in pts)


def quad(p0, p1, p2, t):
    return ((1-t)**2*p0[0] + 2*t*(1-t)*p1[0] + t*t*p2[0], (1-t)**2*p0[1] + 2*t*(1-t)*p1[1] + t*t*p2[1])


# ---------------------------------------------------------------- hidden drops
def pantry_keyblade(i):
    i.raw('<g transform="rotate(45 128 128) translate(128 128) scale(1.02) translate(-128 -128)">')
    i.part(rrect(116, 30, 24, 166, 12), "cu",
           shadow("M130,36 L140,40 L140,196 L130,196 Z", 0.2) + hi("M122,44 L122,150", 5, 0.8)
           + seam("M128,60 L128,150", 3.5, 0.4))
    bit = ("M138,36 L170,36 Q178,36 178,44 L178,58 Q178,62 172,62 L160,62 L160,72 L172,72 Q178,72 178,78 "
           "L178,94 Q178,100 170,100 L138,100 Z")
    i.part(bit, "cu", hi("M146,42 L166,42", 4, 0.8) + seam("M150,62 L150,72", 3, 0.4))
    i.part(rrect(106, 164, 44, 14, 7), "cuDeep", hi("M112,168 L126,168", 3.5, 0.8), sw=5.5)
    i.part(rrect(110, 150, 36, 10, 5), "cuDeep", "", sw=4.5)
    ring = circle(128, 212, 30) + " " + ellipse_rev(128, 212, 13, 13)
    i.part(ring, "cu", hi("M106,200 Q110,188 122,184", 5) + shadow("M140,194 Q160,206 154,226 Q144,242 128,242 L160,242 L160,194 Z", 0.2))
    i.gem(128, 171, 6)
    i.raw("</g>")


def briar_oath(i):
    L.axe(i, 2)
    i.raw('<g transform="rotate(38 128 128) translate(130 132) scale(0.95) translate(-128 -128)">')
    v = "M118,138 Q146,146 118,156 Q100,162 132,172 Q150,178 120,188"
    vine(i, v, 4.5)
    for x, y, a in ((140, 142, -60), (106, 160, 200), (144, 174, -40)):
        thorn(i, x, y, a, 8, "moss_dk")
    leaf(i, 118, 138, 205, 22)
    leaf(i, 138, 186, -30, 20)
    i.raw("</g>")


# ---------------------------------------------------------------- normals
def boarhide_leggings(i):
    pants = ("M68,62 L188,62 Q198,120 196,180 L194,200 L136,200 L133,120 Q128,108 123,120 L120,200 L62,200 L60,180 "
             "Q58,120 68,62 Z")
    det = shadow("M150,70 L192,70 Q200,130 196,206 L160,206 Z", 0.14)
    det += seam("M128,70 L128,108", 3.5, 0.45)
    det += stitches([(70, 98, 76, 94), (80, 100, 86, 96), (176, 96, 182, 100), (186, 94, 190, 98)], 2.8, 0.5)
    det += hi("M72,80 L70,104", 7, 0.85) + hi("M146,80 L146,100", 6, 0.6)
    i.part(pants, "cu", det)
    for x, y, w, h in ((74, 132, 34, 30), (148, 140, 32, 28)):
        i.part(rrect(x, y, w, h, 8), "cuDeep",
               stitches([(x + 4, y + 5, x + 9, y + 2), (x + w - 9, y + 2, x + w - 4, y + 5),
                         (x + 4, y + h - 5, x + 9, y + h - 2), (x + w - 9, y + h - 2, x + w - 4, y + h - 5)], 2.5, 0.6), sw=5)
    for cx in (91, 165):
        fur = (f"M{cx-36},196 Q{cx-38},210 {cx-28},216 Q{cx-22},226 {cx-12},218 Q{cx-4},228 {cx+4},218 "
               f"Q{cx+12},228 {cx+20},218 Q{cx+30},224 {cx+32},212 Q{cx+40},204 {cx+32},196 Z")
        i.part(fur, "fur", hi(f"M{cx-26},202 L{cx-10},201", 4, 0.8, "#fff6e6"), sw=6)
    i.part(rrect(58, 38, 140, 30, 13), "slate", hi("M72,46 L106,46", 4.5, 0.8, i.st.hi_strap))
    i.part(rrect(112, 34, 32, 38, 9), "brass", '<rect x="122" y="44" width="12" height="18" rx="4" fill="URL(void)"/>'
           + hi("M118,42 L124,40", 3.5, 0.9, "#fff5d6"), sw=5.5)


def carapace_buckler(i):
    shell = "M128,34 Q198,38 208,118 Q210,196 128,224 Q46,196 48,118 Q58,38 128,34 Z"
    det = shadow("M128,40 Q196,44 204,118 Q206,190 128,220 Z", 0.18)
    det += band("M30,30 L226,30 L226,62 Q128,80 30,62 Z", "cuDeep", 5)
    det += seam("M128,84 L128,222", 5, 0.8)
    det += f'<path d="M60,100 Q52,160 96,204" fill="none" stroke="URL(teal)" stroke-width="9" stroke-opacity="0.85"/>'
    det += f'<path d="M196,100 Q204,160 160,204" fill="none" stroke="URL(teal)" stroke-width="7" stroke-opacity="0.6"/>'
    det += hi("M78,98 Q86,86 104,84", 6) + hi("M66,60 Q84,48 104,44", 5, 0.8)
    for x, y in ((98, 124), (158, 124), (104, 168), (152, 168)):
        det += f'<circle cx="{x}" cy="{y}" r="7" fill="URL(cuDeep)" stroke="{OUTLINE}" stroke-width="3.5"/>'
    i.part(shell, "cu", det)
    hexa = "M128,104 L146,114 L146,136 L128,146 L110,136 L110,114 Z"
    i.part(hexa, "teal", hi("M116,118 L124,112", 3.5, 0.9, "#f0fffa"), sw=5)


def rootlurker_grips(i):
    L.gloves(i, 1)
    i.raw('<g transform="rotate(-8 128 140)">')
    for d in ("M92,60 Q102,80 96,104 Q92,120 104,136", "M150,52 Q140,76 150,98 Q158,116 146,134",
              "M120,48 Q126,66 118,84"):
        i.raw(f'<path d="{d}" fill="none" stroke="{OUTLINE}" stroke-width="8"/>'
              f'<path d="{d}" fill="none" stroke="URL(cuDeep)" stroke-width="3.5"/>')
    leaf(i, 176, 164, -20, 24)
    leaf(i, 82, 166, 200, 20)
    i.raw("</g>")


def drakelet_scale_cap(i):
    for x, h in ((106, 14), (128, 22), (150, 14)):
        i.part(f"M{x-9},52 Q{x-5},{44-h} {x},{40-h} Q{x+5},{44-h} {x+9},52 Z", "moss_dk",
               hi(f"M{x-3},{46-h/2:.0f} L{x-1},{42-h/2:.0f}", 2.5, 0.8, "#f4ffe0"), sw=5)
    cap = "M52,172 C46,96 84,44 128,44 C172,44 210,96 204,172 Q128,190 52,172 Z"
    det = shadow("M160,56 Q206,92 204,172 L150,186 Z", 0.18)
    for y, n in ((84, 5), (112, 7), (140, 8)):
        det += seam(wave(40, 216, y, 9, n, 0), 3.5, 0.55)
    det += hi("M80,84 Q94,62 116,54", 7, 0.9, "#f0ffe0") + hi("M66,118 L68,108", 6, 0.8, "#f0ffe0")
    i.part(cap, "drake", det)
    brim = "M44,160 Q128,182 212,160 L214,186 Q128,212 42,186 Z"
    i.part(brim, "cu", hi("M56,170 Q86,180 112,184", 5, 0.85) + seam("M46,174 Q128,198 212,174", 3, 0.4))
    for x in (78, 128, 178):
        i.rivet(x, 186 if x == 128 else 180, 5)


# ---------------------------------------------------------------- elites
def thornroot_staff(i):
    L.staff(i, 2)
    i.raw('<g transform="rotate(35 128 128) translate(128 132) scale(1.04) translate(-128 -128)">')
    for x, y, a in ((118, 116, -90), (138, 128, 90), (118, 190, -90), (138, 202, 90), (138, 106, 90)):
        thorn(i, x, y, a, 9)
    vine(i, "M120,120 Q140,128 122,138 Q110,144 134,184 Q144,196 122,206", 4)
    leaf(i, 136, 186, -20, 22)
    leaf(i, 112, 100, 200, 22)
    i.raw("</g>")


def treantbark_coat(i):
    body = ("M68,54 Q98,48 106,60 Q128,80 150,60 Q158,48 188,54 Q216,60 216,90 Q194,104 192,136 "
            "Q192,160 200,178 Q198,204 168,214 Q128,228 88,214 Q58,204 56,178 Q64,160 64,136 "
            "Q62,104 40,90 Q40,60 68,54 Z")
    det = shadow("M130,92 Q150,90 170,100 Q184,120 184,150 Q186,176 196,186 L200,230 L130,230 Z", 0.18)
    for d in ("M84,96 Q78,140 86,206", "M104,104 Q100,150 106,214", "M152,104 Q156,150 150,214", "M172,96 Q178,140 170,206"):
        det += seam(d, 3.5, 0.5)
    det += seam("M128,84 L128,220", 5, 0.85) + hi("M120,96 Q118,140 120,200", 4, 0.4, HW)
    det += band("M30,148 Q128,170 226,148 L226,168 Q128,190 30,168 Z", "slate", 5)
    det += hi("M56,74 Q70,62 92,60", 7, 0.85, HW) + hi("M78,110 Q74,128 76,140", 6, 0.7, HW)
    i.part(body, "cu", det)
    for d in ("M36,94 Q32,58 70,52 Q94,50 100,64 Q86,64 76,74 Q64,72 60,86 Q50,84 36,94 Z",
              "M220,94 Q224,58 186,52 Q162,50 156,64 Q170,64 180,74 Q192,72 196,86 Q206,84 220,94 Z"):
        i.part(d, "moss", hi("M48,70 Q58,60 72,58", 4, 0.8, "#f4ffe0"), sw=6)
    i.part("M102,58 Q128,84 154,58 Q162,70 154,80 Q128,102 102,80 Q94,70 102,58 Z", "moss_dk", "", sw=6)
    i.part(rrect(116, 150, 24, 26, 7), "cu", seam("M128,156 L128,170", 3, 0.5), sw=5)
    leaf(i, 150, 70, -40, 24)


def matriarchs_bow(i):
    L.bow(i, 2)
    i.raw('<g transform="rotate(45 128 128) translate(124 128) scale(0.97) translate(-128 -128)">')
    for t in (0.18, 0.4, 0.62):
        x, y = quad((150, 24), (66, 60), (80, 128), t)
        thorn(i, round(x - 3, 1), round(y, 1), -110 + t * 40, 9, "moss_dk")
        x, y = quad((80, 128), (66, 196), (150, 232), 1 - t)
        thorn(i, round(x - 3, 1), round(y, 1), -70 - t * 40, 9, "moss_dk")
    leaf(i, 78, 104, 200, 24)
    leaf(i, 76, 150, 150, 22)
    i.raw("</g>")


def briarstep_shoes(i):
    L.boots(i, 1)
    vine(i, "M66,82 Q112,100 158,80 M64,120 Q110,140 158,118 M152,152 Q184,150 206,172", 4.5)
    for x, y, a in ((96, 90, -100), (132, 92, -80), (90, 132, -100), (128, 132, -80), (188, 156, -60)):
        thorn(i, x, y, a, 8, "moss_dk")
    leaf(i, 160, 80, -30, 26)
    leaf(i, 62, 120, 190, 22)


def copperhorn_blade(i):
    i.raw('<g transform="rotate(32 128 128) translate(128 128) scale(1.02) translate(-128 -128)">')
    blade = "M112,158 C104,104 118,56 168,14 C160,64 152,112 146,158 Z"
    det = shadow("M150,30 C146,80 142,120 146,158 L134,158 C136,110 144,70 160,26 Z", 0.22)
    for y in (60, 92, 124):
        det += seam(f"M100,{y+10} Q130,{y} 170,{y-14}", 3.5, 0.5)
    det += hi("M118,140 C114,104 124,72 152,40", 5, 0.85)
    i.part(blade, "cu", det)
    i.part(ellipse(128, 164, 34, 11), "cuDeep", hi("M102,161 Q112,156 124,155", 4, 0.8), sw=6)
    i.part(rrect(116, 172, 24, 40, 9), "hide", seam("M116,184 L140,179", 3.5, 0.6) + seam("M116,197 L140,192", 3.5, 0.6))
    i.part("M114,214 Q128,206 142,214 Q148,228 128,236 Q108,228 114,214 Z", "cu", hi("M120,218 L127,215", 3.5))
    i.raw("</g>")


def chargerhide_gauntlets(i):
    L.gloves(i, 2)
    i.raw('<g transform="rotate(-8 128 140)">')
    for x in (100, 128, 156):
        i.part(f"M{x-9},112 Q{x-6},92 {x+4},84 Q{x+6},96 {x+9},112 Z", "horn", hi(f"M{x-3},104 L{x},94", 2.8, 0.85), sw=4.5)
    i.raw("</g>")


def wellwarden_bulwark(i):
    outer = circle(128, 128, 94)
    det = shadow("M188,56 Q236,128 188,200 Q150,230 100,222 L230,230 L230,56 Z", 0.18)
    for k in range(10):
        a = math.pi * 2 * k / 10 + 0.2
        det += seam(f"M{128+66*math.cos(a):.1f},{128+66*math.sin(a):.1f} L{128+94*math.cos(a):.1f},{128+94*math.sin(a):.1f}", 4, 0.6)
    det += hi("M52,96 Q66,62 98,46", 7, 0.85)
    i.part(outer, "rock", det)
    for x, y, r in ((62, 162, 10), (176, 52, 8), (198, 150, 7)):
        i.part(circle(x, y, r), "moss", "", sw=4, sheen=False)
    inner = circle(128, 128, 64)
    idet = shadow("M150,70 Q196,128 150,188 L196,196 L196,70 Z", 0.16)
    for x in (100, 128, 156):
        idet += seam(f"M{x},60 L{x},196", 4, 0.6)
    idet += hi("M84,92 L84,150", 5, 0.6, HW)
    i.part(inner, "wood", idet, sw=6.5)
    i.part("M64,118 L192,118 L192,138 L64,138 Z", "cu", hi("M72,123 L110,123", 3.5, 0.8), sw=5)
    i.part(rrect(106, 106, 44, 44, 12), "cuDeep", hi("M112,112 L124,112", 3.5, 0.8), sw=5.5)
    i.raw(f'<path d="M116,110 Q128,90 140,110" fill="none" stroke="{OUTLINE}" stroke-width="9"/>'
          f'<path d="M116,110 Q128,90 140,110" fill="none" stroke="URL(cu)" stroke-width="4"/>')
    i.rivet(128, 128, 6)


def deepwell_boots(i):
    L.boots(i, 2)
    i.raw(f'<path d="M66,150 Q86,140 106,150 Q126,160 146,150" fill="none" stroke="{OUTLINE}" stroke-width="9"/>'
          f'<path d="M66,150 Q86,140 106,150 Q126,160 146,150" fill="none" stroke="URL(teal)" stroke-width="4.5"/>')
    rope = "M70,72 Q114,84 158,70"
    i.raw(f'<path d="{rope}" fill="none" stroke="{OUTLINE}" stroke-width="12"/>'
          f'<path d="{rope}" fill="none" stroke="URL(cloth)" stroke-width="6"/>')
    i.raw(stitches([(88, 72, 92, 80), (104, 75, 108, 83), (120, 76, 124, 84), (136, 74, 140, 82)], 2.5, 0.5))


# ---------------------------------------------------------------- bosses
def mossback_hood(i):
    hood = ("M112,34 Q146,16 176,30 Q190,38 200,56 Q186,54 178,62 Q196,90 198,112 Q206,152 222,194 "
            "Q226,214 206,216 L50,216 Q30,214 34,194 Q50,150 60,110 Q76,46 112,34 Z")
    det = shadow("M160,62 Q196,90 198,140 Q214,186 224,216 L160,216 Z", 0.18)
    det += seam("M58,190 Q90,202 110,204 M146,204 Q170,202 198,190", 3.5, 0.45)
    det += stitches([(54, 168, 62, 164), (56, 182, 64, 178)], 2.8, 0.5)
    det += hi("M80,92 Q92,58 116,44", 7, 0.85, "#f4ffe0") + hi("M150,30 Q166,30 178,40", 4, 0.7, "#f4ffe0")
    i.part(hood, "moss", det)
    i.part("M82,194 Q76,108 128,94 Q180,108 174,194 Q128,214 82,194 Z", "moss_dk",
           hi("M90,150 Q92,118 116,106", 4, 0.7, "#f4ffe0"), sw=6)
    i.part("M96,188 Q92,124 128,114 Q164,124 160,188 Q128,202 96,188 Z", "void", "", sw=5, sheen=False)
    tuft = "M84,66 Q88,46 106,50 Q116,34 134,42 Q150,36 156,54 Q170,58 164,72 Q146,66 126,68 Q104,66 84,66 Z"
    i.part(tuft, "moss_dk", hi("M98,54 Q106,48 114,48", 3.5, 0.8, "#f4ffe0"), sw=5.5)
    i.part(rrect(176, 150, 24, 22, 7), "cloth",
           stitches([(180, 155, 184, 152), (192, 152, 196, 156), (180, 167, 184, 170), (192, 170, 196, 166)], 2.5, 0.6), sw=5)
    i.part(rrect(112, 200, 32, 14, 7), "cu", hi("M118,204 L128,204", 3, 0.8), sw=5)
    leaf(i, 152, 60, -30, 22)


def stolen_apron(i):
    strap = "M98,56 Q128,20 158,56"
    i.raw(f'<path d="{strap}" fill="none" stroke="{OUTLINE}" stroke-width="12"/>'
          f'<path d="{strap}" fill="none" stroke="URL(cloth)" stroke-width="6"/>')
    for x, f in ((70, -1), (186, 1)):
        i.part(f"M{x},104 Q{x+f*22},92 {x+f*30},104 Q{x+f*22},116 {x},104 Z", "cloth", "", sw=4.5)
        i.part(f"M{x},104 Q{x+f*16},120 {x+f*12},140 Q{x+f*4},132 {x},104 Z", "cloth", "", sw=4.5)
    body = ("M94,52 L162,52 Q168,52 168,60 L170,100 Q178,150 196,202 Q200,220 182,222 L74,222 Q56,220 60,202 "
            "Q78,150 86,100 L88,60 Q88,52 94,52 Z")
    det = shadow("M150,60 L168,60 L172,104 Q182,156 198,206 L198,224 L150,224 Z", 0.16)
    det += seam("M86,100 Q128,108 170,100", 4, 0.6)
    det += hi("M98,62 L96,94", 6, 0.8, "#fffaf0") + hi("M88,118 Q80,150 74,176", 5, 0.6, "#fffaf0")
    i.part(body, "cloth", det)
    i.part(rrect(74, 182, 18, 22, 6), "hide", "", sw=4.5)
    i.part(rrect(96, 134, 64, 52, 12), "hide",
           seam("M100,146 L156,146", 3, 0.45) + stitches([(100, 172, 105, 168), (150, 168, 155, 172)], 2.5, 0.6), sw=5.5)
    i.raw('<g transform="rotate(14 140 120)">')
    i.part(rrect(134, 92, 12, 54, 6), "wood", "", sw=4.5)
    i.part(ellipse(140, 92, 14, 18), "wood", hi("M132,86 L136,80", 3, 0.85, HW), sw=5)
    i.raw("</g>")
    i.part(rrect(96, 134, 64, 20, 10), "hide", hi("M104,140 L126,140", 3.5, 0.7, "#ffe6cc"), sw=5.5)


def pantry_thief_locket(i):
    cord = "M74,34 Q64,108 116,132 M182,34 Q192,108 140,132"
    i.raw(f'<path d="{cord}" fill="none" stroke="{OUTLINE}" stroke-width="13"/>'
          f'<path d="{cord}" fill="none" stroke="URL(hide)" stroke-width="6"/>')
    i.part(rrect(114, 118, 28, 26, 9), "cu", hi("M120,124 L128,123", 3, 0.8), sw=5.5)
    lk = ellipse(128, 176, 46, 52)
    det = shadow("M150,128 Q184,170 158,222 L128,232 L180,232 L180,128 Z", 0.18)
    det += seam(ellipse(128, 176, 37, 43), 3, 0.5) + seam("M84,176 L172,176", 3, 0.35)
    det += hi("M96,152 Q104,134 122,128", 5.5)
    i.part(lk, "cu", det)
    i.part(circle(128, 168, 10), "void", "", sw=4, sheen=False)
    i.part("M122,172 L134,172 L138,198 L118,198 Z", "void", "", sw=4, sheen=False)
    i.rivet(90, 176, 4)
    i.rivet(166, 176, 4)


def mossback_gilded_earrings(i):
    L.earring(i, 5)


def bramblehorn_greaves(i):
    antler(i, 66, 68, -1, 1.6)
    antler(i, 190, 68, 1, 1.6)
    L.legs(i, 3)
    vine(i, "M86,70 Q76,110 96,140 M170,70 Q180,110 160,140", 4)
    vine(i, "M80,172 Q96,182 110,174 M146,174 Q160,182 176,172", 3.5)
    for x, y, a in ((80, 100, 180), (176, 100, 0), (96, 138, 20), (160, 138, 160)):
        leaf(i, x, y, a, 18)


def antlered_ring(i):
    antler(i, 104, 96, -1, 1.7)
    antler(i, 152, 96, 1, 1.7)
    L.ring(i, 3)


def heartbriar_charm(i):
    cord = "M72,34 Q62,108 116,130 M184,34 Q194,108 140,130"
    i.raw(f'<path d="{cord}" fill="none" stroke="{OUTLINE}" stroke-width="13"/>'
          f'<path d="{cord}" fill="none" stroke="URL(slate)" stroke-width="6"/>')
    leaf(i, 98, 138, 200, 30)
    leaf(i, 158, 138, -20, 30)
    i.part(rrect(114, 118, 28, 24, 9), "cu", hi("M120,123 L128,122", 3, 0.8), sw=5.5)
    heart = ("M128,226 C88,200 64,172 66,146 C68,122 92,112 110,122 Q122,128 128,140 Q134,128 146,122 "
             "C164,112 188,122 190,146 C192,172 168,200 128,226 Z")
    det = shadow("M150,128 C176,124 190,150 182,172 C172,196 150,212 128,226 L190,226 L190,128 Z", 0.2)
    det += seam("M90,150 Q104,170 96,186 M166,150 Q152,170 160,186", 3, 0.45)
    det += hi("M80,146 Q84,128 102,126", 6, 0.9, "#fff0f2")
    i.part(heart, "gem", det)
    vine(i, "M84,168 Q128,196 172,168", 4)
    for x, y, a in ((104, 182, 70), (128, 186, 90), (152, 182, 110)):
        thorn(i, x, y, a, 7, "moss_dk")


# id -> (draw function, metal tier, overrides, highlight colour)
DROPS = {
    "hidden_01": (pantry_keyblade, 1, {"cu": BRASS, "cuDeep": BRASS_DK}, "#fff5d6"),
    "hidden_02": (briar_oath, 2, {"cu": ("#dfe8cc", "#a9b892", "#6f8064"), "cuDeep": BARK, "trim": BARK,
                                  "wood": BARK}, "#f8fff0"),
    "gear_hearthmeadow_thornback_boar_01": (boarhide_leggings, 1, {"cu": HIDE, "cuDeep": HIDE_DK}, "#ffe6cc"),
    "gear_hearthmeadow_copper_beetle_01": (carapace_buckler, 1, {}, None),
    "gear_hearthmeadow_willow_rootlurker_01": (rootlurker_grips, 1, {"cu": BARK, "cuDeep": ("#a8805e", "#7a5640", "#4e3628"),
                                                                    "trim": MOSS, "slate": MOSS_DK}, HW),
    "gear_hearthmeadow_young_drakelet_01": (drakelet_scale_cap, 1, {}, None),
    "gear_hearthmeadow_thornroot_treant_01": (thornroot_staff, 2, {"wood": BARK, "stone": GREEN_GEM, "slate": MOSS_DK,
                                                                   "trim": BARK}, None),
    "gear_hearthmeadow_thornroot_treant_02": (treantbark_coat, 2, {"cu": BARK}, HW),
    "gear_hearthmeadow_briarclaw_matriarch_01": (matriarchs_bow, 2, {"wood": BARK, "slate": MOSS_DK, "cu": MOSS,
                                                                     "cuDeep": MOSS_DK}, None),
    "gear_hearthmeadow_briarclaw_matriarch_02": (briarstep_shoes, 2, {"cu": HIDE, "ivory": MOSS, "slate": BARK}, "#ffe6cc"),
    "gear_hearthmeadow_copperhorn_charger_01": (copperhorn_blade, 1, {}, None),
    "gear_hearthmeadow_copperhorn_charger_02": (chargerhide_gauntlets, 2, {"cu": HIDE, "cuDeep": HIDE_DK, "trim": HIDE_DK,
                                                                          "horn": L.METALS[1][0]}, "#ffe6cc"),
    "gear_hearthmeadow_old_well_warden_01": (wellwarden_bulwark, 2, {"cu": L.METALS[1][0], "cuDeep": L.METALS[1][1]}, "#ffe2c8"),
    "gear_hearthmeadow_old_well_warden_02": (deepwell_boots, 2, {"cu": WELL, "ivory": ("#b8c4dc", "#8a98b8", "#5e6a8c")}, "#f2f8fc"),
    "gear_hearthmeadow_mossback_the_pantry_thief_01": (mossback_hood, 3, {}, None),
    "gear_hearthmeadow_mossback_the_pantry_thief_02": (stolen_apron, 3, {}, None),
    "gear_hearthmeadow_mossback_the_pantry_thief_03": (pantry_thief_locket, 3, {"cu": BRASS, "cuDeep": BRASS_DK}, "#fff5d6"),
    "gear_hearthmeadow_mossback_the_pantry_thief_04": (mossback_gilded_earrings, 3, {"cu": BRASS, "cuDeep": BRASS_DK,
                                                                                    "stone": GREEN_GEM}, "#fff5d6"),
    "gear_hearthmeadow_bramblehorn_01": (bramblehorn_greaves, 3, {"cu": BARK, "cuDeep": MOSS_DK, "trim": MOSS_DK,
                                                                  "slate": HIDE_DK}, HW),
    "gear_hearthmeadow_bramblehorn_02": (antlered_ring, 3, {"stone": GREEN_GEM, "cu": L.METALS[1][0],
                                                            "cuDeep": L.METALS[1][1]}, "#ffe2c8"),
    "gear_hearthmeadow_bramblehorn_03": (heartbriar_charm, 3, {"cu": L.METALS[1][0], "cuDeep": L.METALS[1][1]}, "#ffe2c8"),
}

BASE = {"hide": HIDE, "fur": FUR, "moss": MOSS, "moss_dk": MOSS_DK, "bark": BARK, "cloth": CLOTH, "rock": ROCK,
        "teal": TEAL, "drake": DRAKE, "brass": BRASS}


def drop_body(gid, prefix):
    fn, tier, over, hic = DROPS[gid]
    st = Style(tier, {**BASE, **over}, hic)
    i = Icon(prefix, st)
    fn(i)
    return i.render(1 + 0.008 * (tier - 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=L.SVG_DIR)
    ap.add_argument("--preview")
    a = ap.parse_args()
    names = {e["id"]: e["name"] for e in json.load(open(L.CATALOGUE))}
    for gid in DROPS:
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" '
               f'role="img" aria-labelledby="title desc"><title id="title">{names[gid]}</title>'
               f'<desc id="desc">Soft storybook Hearthmeadow drop illustration; transparent background. '
               f'Catalogue ID {gid}.</desc>{drop_body(gid, "")}</svg>\n')
        with open(os.path.join(a.out, f"{gid}.svg"), "w") as f:
            f.write(svg)
    print(f"wrote {len(DROPS)} SVGs to {a.out}")
    if a.preview:
        cell, cols = 200, 7
        rows = math.ceil(len(DROPS) / cols)
        W, H = cols * (cell + 20) + 20, rows * (cell + 90) + 20
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
                 f'<rect width="{W}" height="{H}" fill="#f7ecd6"/>']
        for k, gid in enumerate(DROPS):
            x, y = 20 + (k % cols) * (cell + 20), 20 + (k // cols) * (cell + 90)
            parts.append(f'<svg x="{x}" y="{y}" width="{cell}" height="{cell}" viewBox="0 0 256 256">{drop_body(gid, f"a{k}")}</svg>')
            parts.append(f'<rect x="{x+20}" y="{y+cell+4}" width="52" height="52" rx="8" fill="#e9dcc2"/>')
            parts.append(f'<svg x="{x+22}" y="{y+cell+6}" width="48" height="48" viewBox="0 0 256 256">{drop_body(gid, f"b{k}")}</svg>')
            parts.append(f'<text x="{x+84}" y="{y+cell+36}" font-family="sans-serif" font-size="13" fill="#6b2a35">{names[gid][:22].replace("&", "and")}</text>')
        parts.append("</svg>")
        with open(a.preview, "w") as f:
            f.write("".join(parts))


if __name__ == "__main__":
    main()
