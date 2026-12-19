"""Trial of the hand-drawn monster style (monster art v2) on five Hearthmeadow creatures.

  python3 tools/monster_hearthmeadow_ink.py --out DIR [--sheet FILE]

Writes <id>.svg for Mossrat, Meadow Hare, Thornback Boar, Lantern Moth and Young Drakelet. Nothing
is written into docs/art/monsters/svg unless --out points there.
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monster_ink import INK, Ink, fur, ground, oval, taper, tq  # noqa: E402


def rot(pts, x, y, ang):
    a = math.radians(ang)
    return [(x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)) for px, py in pts]


def leaf(x, y, ang, ln, w):
    """Pointed leaf from its stem at (x, y), pointing at ang degrees (0 = up)."""
    p = rot([(0, 0), (w, -ln * 0.3), (w * 0.55, -ln * 0.8), (0, -ln), (-w * 0.55, -ln * 0.8), (-w, -ln * 0.3)], x, y, ang)
    f = lambda q: f"{q[0]:.1f},{q[1]:.1f}"  # noqa: E731
    return f"M{f(p[0])} C{f(p[1])} {f(p[2])} {f(p[3])} C{f(p[4])} {f(p[5])} {f(p[0])} Z"


def leaf_vein(x, y, ang, ln):
    p = rot([(0, -2), (0, -ln * 0.4), (0, -ln * 0.7), (0, -ln * 0.92)], x, y, ang)
    return taper(*p, 2.2, "start")


# ---------------------------------------------------------------- Mossrat
def mossrat(k):
    F, FS, FL, FD = "#b48a66", "#87614e", "#dcb990", "#6e4a3c"
    BEL, BELS = "#f0dcc0", "#cfae90"
    MO, MOS, MOL = "#93b75a", "#5e8a3c", "#c6df88"
    PK, PKS = "#e8a091", "#c27470"
    ground(k, 138, 224, 90)
    k.shape(taper((196, 206), (236, 204), (246, 160), (222, 136), 13, "start"), "#d4998a", "#a8706a", cut=(3, 3))
    k.shape(oval(142, 64, 17, 20, 20), FS, "#6e4c40", cut=(4, 4),
            details=[(oval(144, 67, 10, 12, 20), PKS)])
    body = "M120,110 C150,96 196,108 212,146 C224,176 214,208 188,218 C160,226 122,224 104,214 C88,206 84,186 92,168 C98,148 100,122 120,110 Z"
    k.shape(body, F, FS, FL, cut=(14, 12),
            details=[(fur(200, 178, 110, 14), FD, 0.6), (fur(190, 196, 120, 12), FD, 0.6), (fur(104, 196, 70, 12), FD, 0.5)],
            lights=[(tq(122, 120, 140, 108, 170, 112, 6), FL, 0.8)])
    cape = ("M110,122 C134,96 192,98 210,136 C213,143 214,150 212,158 C205,151 199,161 192,152 C186,161 176,154 172,147 "
            "C164,156 156,147 151,141 C143,150 133,144 129,135 C121,141 112,135 110,128 Z")
    k.shape(cape, MO, MOS, MOL, cut=(8, 9),
            details=[(tq(136, 112, 150, 122, 160, 134, 3), MOS, 0.7), (tq(176, 110, 184, 124, 186, 140, 3), MOS, 0.7),
                     (tq(158, 106, 166, 118, 168, 130, 2.6), MOS, 0.6)],
            lights=[(tq(122, 116, 146, 100, 178, 104, 5), MOL, 0.9)])
    for x, y, a, ln in ((158, 104, -20, 26), (170, 102, 18, 22), (190, 112, 40, 18)):
        k.shape(leaf(x, y, a, ln, 7), MOL if ln > 20 else MO, MOS, cut=(3, 3), w=0.7, details=[(leaf_vein(x, y, a, ln), MOS, 0.6)])
    k.shape("M160,166 C184,156 208,170 207,193 C206,212 190,221 170,219 C151,217 146,200 150,186 C152,176 154,171 160,166 Z",
            F, FS, FL, cut=(9, 9), details=[(fur(168, 178, 200, 10), FD, 0.5), (fur(178, 172, 210, 9), FD, 0.4)])
    k.shape("M150,213 C162,207 188,209 194,217 C197,224 162,226 148,224 C141,222 143,215 150,213 Z", "#d8a493", PKS, cut=(4, 4),
            details=[(tq(164, 220, 166, 215, 168, 212, 2.2), PKS), (tq(176, 220, 178, 215, 180, 212, 2.2), PKS)])
    k.shape("M96,170 C102,149 122,140 136,150 C147,163 142,196 128,210 C114,215 100,208 96,196 C92,186 94,178 96,170 Z",
            BEL, BELS, cut=(8, 6), details=[(fur(118, 160, 80, 9, 2.6), BELS, 0.8), (fur(110, 180, 90, 9, 2.6), BELS, 0.8)])
    k.shape(oval(84, 64, 21, 24, -18), F, FS, cut=(5, 5), details=[(oval(86, 68, 12, 15, -18), PK)],
            lights=[(oval(80, 56, 6, 4, -40), "#f6c8bc", 0.8)])
    head = ("M60,112 C62,86 84,66 110,64 C134,62 152,78 154,100 C156,120 144,136 124,142 C108,146 92,146 78,144 "
            "C62,142 46,140 40,132 C36,126 42,120 50,118 C54,117 58,116 60,112 Z")
    k.shape(head, F, FS, FL, cut=(12, 10),
            details=[(fur(150, 112, 80, 12), FD, 0.55), (fur(144, 126, 100, 10), FD, 0.5), (fur(128, 136, 120, 10), FD, 0.45),
                     (oval(70, 132, 22, 10, -6), BEL)],
            lights=[(tq(80, 78, 104, 66, 130, 70, 6), FL, 0.9)])
    k.shape(oval(43, 127, 8, 6.5, -10), PK, PKS, cut=(2, 2), w=0.8, lights=[(oval(41, 124, 3, 2), "#ffffff", 0.8)])
    k.shape("M48,138 C52,137 56,137 58,138 L57,147 C55,149 51,149 49,147 Z", "#fbf4e8", "#d8ccbc", cut=(1, 1), w=0.6)
    k.fill(tq(46, 136, 54, 142, 66, 139, 2.6), INK)
    for y0, x1, y1 in ((128, 14, 120), (132, 12, 134), (136, 18, 148)):
        k.fill(tq(52, y0, (52 + x1) / 2, (y0 + y1) / 2 - 3, x1, y1, 2.2, "start"), INK, 0.75)
    k.eye(100, 100, 9, 11, -6)
    k.eye(68, 102, 5, 8.5, -10, lid=False)
    k.fill(oval(110, 122, 10, 6, -10), "#f08a8a", 0.4)
    k.shape(oval(82, 168, 11, 10), "#d4555a", "#9e3640", cut=(4, 4), lights=[(oval(78, 164, 3.5, 2.5, -30), "#ffffff", 0.8)])
    k.shape(leaf(84, 158, 30, 10, 4), MO, MOS, cut=(2, 2), w=0.6)
    k.shape(oval(93, 172, 8, 6.5, 20), FL, FS, cut=(3, 3), w=0.8)
    k.shape(oval(72, 174, 7, 6, -20), FL, FS, cut=(3, 3), w=0.8)


# ---------------------------------------------------------------- Meadow Hare
def meadow_hare(k):
    F, FS, FL, FD = "#c9a27a", "#977156", "#ecd4b0", "#7a5642"
    CR, CRS = "#f6e8d0", "#d6bf9e"
    PK, PKS = "#eeaaa0", "#c88078"
    ground(k, 146, 224, 80)
    k.shape("M120,76 C116,42 134,16 150,16 C162,18 158,48 140,78 Z", FS, "#6e4c40", cut=(4, 4),
            details=[("M126,72 C124,46 136,26 146,26 C152,30 148,52 136,74 Z", PKS)])
    k.shape(oval(204, 186, 15, 14), CR, CRS, cut=(4, 4), details=[(fur(210, 180, 20, 8, 2.4), CRS)])
    k.shape("M118,170 C130,140 180,140 197,172 C210,200 196,222 168,222 C140,222 112,206 118,170 Z", F, FS, FL, cut=(11, 10),
            details=[(fur(186, 164, 60, 12), FD, 0.5), (fur(176, 152, 50, 10), FD, 0.4), (fur(194, 186, 90, 11), FD, 0.45)],
            lights=[(tq(128, 160, 146, 146, 170, 148, 6), FL, 0.85)])
    k.shape("M96,128 C106,104 140,98 160,116 C178,134 182,176 168,200 C156,218 120,222 104,206 C88,190 84,150 96,128 Z",
            F, FS, FL, cut=(12, 10), lights=[(tq(102, 128, 112, 110, 136, 106, 5), FL, 0.85)])
    chest = ("M92,142 C98,126 120,122 130,136 C134,142 132,150 136,156 C132,160 136,168 132,174 C134,182 128,190 126,198 "
             "C116,206 100,200 95,186 C89,172 88,155 92,142 Z")
    k.shape(chest, CR, CRS, cut=(8, 6), details=[(fur(104, 150, 80, 9, 2.4), CRS, 0.8), (fur(114, 172, 95, 9, 2.4), CRS, 0.8),
                                                 (fur(100, 186, 70, 8, 2.4), CRS, 0.7)])
    k.shape("M128,212 C150,205 196,209 207,219 C209,226 150,228 128,226 C119,224 119,214 128,212 Z", FL, FS, cut=(4, 4),
            details=[(tq(186, 222, 190, 216, 194, 213, 2.2), FS)])
    k.shape(oval(108, 206, 11, 8, -10), FL, FS, cut=(3, 3), w=0.8)
    k.shape(oval(126, 210, 10, 7.5, 10), FL, FS, cut=(3, 3), w=0.8)
    head = ("M70,96 C66,72 86,54 112,56 C138,58 152,78 148,100 C144,120 126,130 106,130 C88,130 72,124 64,116 "
            "C58,110 62,102 70,96 Z")
    k.shape("M96,66 C86,40 90,14 103,12 C116,12 120,40 115,68 Z", F, FS, FL, cut=(5, 4),
            details=[("M100,62 C94,42 96,24 104,22 C110,24 112,44 109,64 Z", PK)],
            lights=[(tq(96, 50, 94, 30, 100, 18, 3.5), FL, 0.9)])
    k.shape(head, F, FS, FL, cut=(11, 9),
            details=[(oval(78, 114, 18, 11, -8), CR), (fur(146, 104, 70, 11), FD, 0.5), (fur(138, 118, 95, 10), FD, 0.45)],
            lights=[(tq(84, 70, 104, 58, 128, 62, 6), FL, 0.9)])
    k.shape(oval(63, 106, 6.5, 5, -15), PK, PKS, cut=(2, 2), w=0.7, lights=[(oval(61, 104, 2.4, 1.6), "#ffffff", 0.8)])
    k.fill(tq(64, 112, 66, 118, 74, 120, 2.4), INK)
    k.fill(tq(64, 112, 62, 119, 56, 121, 2.2), INK)
    for y0, x1, y1 in ((108, 30, 98), (112, 28, 112), (116, 34, 124)):
        k.fill(tq(70, y0, (70 + x1) / 2, (y0 + y1) / 2 - 3, x1, y1, 2.0, "start"), INK, 0.7)
    k.eye(110, 88, 9, 11, -4)
    k.eye(80, 90, 4.6, 8, -8, lid=False)
    k.fill(oval(118, 110, 9, 5.5, -10), "#f08a8a", 0.4)


# ---------------------------------------------------------------- Thornback Boar
def thornback_boar(k):
    H, HS, HL, HD = "#a77e60", "#765442", "#cfa482", "#5e3e32"
    SN, SNS = "#dca292", "#b37268"
    V, VS, VL = "#728c46", "#4c6430", "#a2bc6a"
    TH = "#d4a46c"
    ground(k, 134, 224, 98)
    for x, y in ((112, 184), (184, 188)):
        leg(k, x, y, 11, HS, "#5a3e34", None)
    body = ("M70,122 C86,94 150,86 192,102 C222,114 232,150 220,180 C210,204 170,212 130,208 C96,206 70,194 62,170 "
            "C56,150 58,136 70,122 Z")
    k.shape(body, H, HS, HL, cut=(15, 13),
            details=[(fur(200, 176, 100, 14), HD, 0.55), (fur(176, 190, 95, 13), HD, 0.5), (fur(150, 194, 90, 12), HD, 0.45),
                     (fur(214, 150, 80, 12), HD, 0.5)],
            lights=[(tq(84, 118, 110, 100, 150, 98, 7), HL, 0.8)])
    mane = ("M74,124 C78,112 84,104 92,100 C94,92 102,88 108,90 C112,82 122,80 128,84 C134,78 146,78 150,84 "
            "C158,80 170,84 172,92 C180,92 190,98 192,108 C170,104 120,108 74,124 Z")
    k.shape(mane, HD, "#4a2e26", cut=(3, 4), w=0.8,
            details=[(fur(96, 110, -120, 14, 3), "#3e2620"), (fur(116, 100, -110, 16, 3), "#3e2620"), (fur(138, 96, -95, 16, 3), "#3e2620"),
                     (fur(160, 98, -75, 15, 3), "#3e2620"), (fur(180, 104, -60, 12, 3), "#3e2620")])
    for x, y, a, ln in ((90, 104, -125, 14), (108, 92, -110, 16), (128, 86, -95, 17), (150, 86, -80, 16), (170, 92, -65, 14), (186, 100, -50, 11)):
        k.shape(fur(x, y, a, ln, 7), HD, "#4a2e26", cut=(1, 1), w=0.6)
    for p0, p1, p2, p3 in (((70, 126), (110, 104), (160, 128), (210, 110)), ((96, 112), (130, 140), (170, 96), (204, 128))):
        k.shape(taper(p0, p1, p2, p3, 9), V, VS, cut=(2, 2), w=0.7)
    for x, y, a in ((88, 116, -30), (120, 112, 20), (146, 118, -10), (178, 112, 30), (110, 124, 160), (164, 120, 200), (196, 116, -40)):
        p = rot([(-4, 0), (0, -12), (4, 0)], x, y, a)
        k.shape("M" + " L".join(f"{q[0]:.1f},{q[1]:.1f}" for q in p) + " Z", TH, "#a8723e", cut=(1, 1), w=0.5)
    for x, y, a, ln in ((132, 108, -30, 20), (192, 106, 30, 18), (104, 108, -60, 16)):
        k.shape(leaf(x, y, a, ln, 7), VL, VS, cut=(3, 3), w=0.7, details=[(leaf_vein(x, y, a, ln), VS, 0.6)])
    for x, y in ((158, 104), (166, 110)):
        k.shape(oval(x, y, 6, 6), "#d4555a", "#9e3640", cut=(2, 2), w=0.6, lights=[(oval(x - 2, y - 2, 2, 1.5), "#ffffff", 0.8)])
    k.shape(tq(222, 150, 242, 142, 236, 124, 7, "start"), H, HS, cut=(2, 2), w=0.7)
    for x, y in ((90, 186), (198, 190)):
        leg(k, x, y, 14, H, HS, HL)
    k.shape("M100,110 C106,94 116,84 124,82 C126,96 118,108 108,118 Z", HS, "#5a3e34", cut=(3, 3))
    head = ("M38,150 C34,128 52,108 78,104 C104,100 122,116 124,138 C126,160 112,176 92,180 C76,182 62,178 52,172 "
            "C42,166 40,158 38,150 Z")
    k.shape(head, H, HS, HL, cut=(12, 11), details=[(fur(120, 150, 70, 10), HD, 0.5), (fur(110, 166, 100, 10), HD, 0.45)],
            lights=[(tq(52, 122, 66, 108, 92, 104, 6), HL, 0.85)])
    k.shape("M76,108 C78,88 96,76 110,80 C106,96 96,108 88,116 Z", H, HS, cut=(4, 4), details=[("M82,106 C84,92 96,84 104,86 C100,98 94,106 88,112 Z", SNS)])
    k.shape(oval(40, 160, 13, 16, 12), SN, SNS, cut=(4, 4), w=0.9,
            details=[(oval(36, 156, 2.6, 4.5, 12), "#5a2e30"), (oval(45, 160, 2.6, 4.5, 12), "#5a2e30")],
            lights=[(oval(36, 150, 4, 2.5, -20), "#ffffff", 0.6)])
    k.shape("M56,172 C46,176 34,168 30,152 C40,162 50,163 60,162 Z", "#f6ecd8", "#d6c4a8", cut=(2, 2), w=0.8)
    k.fill(tq(56,170, 66, 178, 80, 174, 2.6), INK)
    k.eye(80, 130, 6, 7.5, -6)
    k.fill(tq(70, 118, 80, 116, 92, 122, 4), INK)
    k.fill(oval(96, 152, 9, 5, -10), "#f08a8a", 0.35)


def leg(k, x, y, w, base, shade, light):
    """Stocky organic leg tapering into a cloven hoof."""
    d = (f"M{x - w},{y} C{x - w - 3},{y + 14} {x - w + 2},{y + 22} {x - w + 3},{y + 28} "
         f"C{x - w + 2},{y + 34} {x + w - 2},{y + 35} {x + w - 1},{y + 28} C{x + w},{y + 18} {x + w + 2},{y + 8} {x + w},{y - 4} Z")
    k.shape(d, base, shade, light, cut=(5, 3), details=[(f"M{x - w},{y + 25} C{x - 4},{y + 23} {x + 4},{y + 23} {x + w + 2},{y + 25} L{x + w + 2},{y + 40} L{x - w},{y + 40} Z", "#4a3430"),
                                                     (tq(x + 1, y + 26, x, y + 30, x + 1, y + 35, 2.4), "#22161a")])


# ---------------------------------------------------------------- Lantern Moth
def lantern_moth(k):
    W, WS, WL = "#f1e3c8", "#cdb08e", "#fff6e6"
    SP, SPS = "#e6a24c", "#b87634"
    RO = "#d99a94"
    B, BS, BL = "#b88f6c", "#86634e", "#dcbc98"
    G, GS, GL = "#ffd56a", "#e8963a", "#fff4c4"
    ground(k, 146, 226, 46, op=0.1)
    for r, op in ((60, 0.08), (44, 0.12), (30, 0.18)):
        k.fill(oval(156, 182, r, r * 0.92), "#ffd56a", op)
    k.shape("M140,104 C170,70 214,60 228,82 C236,100 214,120 176,124 Z", WS, "#a88a6c", cut=(5, 5),
            details=[(oval(196, 90, 9, 7, -20), SPS), (tq(146, 108, 180, 92, 218, 80, 2.4), "#a88a6c", 0.7)])
    k.shape("M146,124 C178,126 208,142 202,166 C194,184 170,174 150,146 Z", WS, "#a88a6c", cut=(4, 4),
            details=[(oval(184, 152, 6, 5), RO)])
    k.shape(oval(152, 176, 18, 29, -28), G, GS, GL, cut=(7, 7),
            details=[(tq(136, 164, 150, 160, 166, 162, 2.6), GS, 0.8), (tq(140, 178, 154, 174, 170, 176, 2.6), GS, 0.8),
                     (tq(146, 192, 158, 188, 172, 190, 2.4), GS, 0.7)],
            lights=[(oval(144, 166, 6, 10, -28), "#ffffff", 0.7)])
    k.shape("M122,110 C92,64 34,46 20,74 C8,98 40,128 98,134 C108,134 116,126 122,110 Z", W, WS, WL, cut=(9, 9),
            details=[(oval(60, 88, 14, 11, -20), SP), (oval(60, 88, 7, 5.5, -20), "#7a4a3a"),
                     (oval(57, 85, 2.5, 2, 0), "#ffffff"),
                     (tq(118, 114, 84, 86, 30, 74, 2.6), WS, 0.9), (tq(116, 122, 80, 112, 30, 98, 2.4), WS, 0.8),
                     (tq(110, 128, 76, 128, 44, 120, 2.2), WS, 0.7)],
            lights=[(tq(32, 68, 50, 56, 80, 62, 6), WL, 0.9)])
    k.shape("M116,132 C84,138 44,158 50,188 C56,210 90,198 112,160 C118,150 120,140 116,132 Z", W, WS, WL, cut=(7, 7),
            details=[(oval(74, 172, 9, 7, 30), RO), (tq(112, 140, 90, 160, 62, 186, 2.4), WS, 0.8)])
    k.shape(oval(128, 120, 20, 24, -15), B, BS, BL, cut=(6, 6),
            details=[(fur(118, 128, 100, 9, 2.6), BS, 0.8), (fur(132, 132, 80, 9, 2.6), BS, 0.8), (fur(140, 116, 60, 8, 2.4), BS, 0.7)])
    ruff = "M96,106 L102,98 L106,106 L112,96 L118,104 L124,94 L130,102 L136,94 L140,104 L146,100 L144,112 C128,120 108,118 96,112 Z"
    k.shape(ruff, W, WS, cut=(3, 3), w=0.8)
    for x0, x1, y1 in ((110, 84, 30), (124, 132, 26)):
        k.fill(tq(x0, 84, (x0 + x1) / 2 - 8, 50, x1, y1, 3.2, "start"), INK)
        for t in range(1, 6):
            px = x0 + (x1 - x0) * t / 6 - 6 * math.sin(math.pi * t / 6)
            py = 84 + (y1 - 84) * t / 6
            k.fill(tq(px, py, px - 6, py - 2, px - 9, py + 4, 1.8, "start"), INK, 0.8)
    k.shape(oval(118, 92, 21, 18, -10), B, BS, BL, cut=(6, 5), lights=[(oval(110, 82, 7, 4, -20), BL, 0.9)])
    k.eye(110, 92, 8, 9.5, -8)
    k.eye(132, 90, 5, 8, -8, lid=False)
    k.fill(tq(112, 104, 118, 108, 124, 104, 2.2), INK)
    k.fill(oval(102, 102, 6, 4), "#f08a8a", 0.4)
    for x0, y0, x1, y1 in ((124, 140, 112, 166), (134, 142, 132, 170)):
        k.fill(tq(x0, y0, x0 - 6, (y0 + y1) / 2, x1, y1, 3, "start"), INK)


# ---------------------------------------------------------------- Young Drakelet
def young_drakelet(k):
    S, SS, SL, SD = "#e48c62", "#b45f48", "#f8b88a", "#9a4a3c"
    BE, BES = "#f6dcae", "#d8b486"
    WM, WMS = "#f2b088", "#c87458"
    HN, HNS = "#f6ead2", "#d4c2a0"
    ground(k, 140, 224, 86)
    k.shape(taper((156, 206), (196, 222), (234, 204), (230, 168), 26, "start"), S, SS, SL, cut=(5, 5),
            details=[(fur(196, 214, -20, 8, 2.4), SD, 0.6), (fur(214, 206, -50, 8, 2.4), SD, 0.6)])
    k.shape("M226,170 L240,154 L236,176 Z", SS, SD, cut=(2, 2), w=0.7)
    k.shape("M168,118 C184,84 214,66 236,72 C228,82 232,92 224,96 C226,106 216,110 212,116 C206,126 190,130 176,134 Z",
            WMS, "#9a5442", cut=(4, 4))
    body = "M98,140 C104,112 150,104 172,128 C192,150 194,192 174,210 C156,224 112,224 98,206 C86,190 90,162 98,140 Z"
    k.shape(body, S, SS, SL, cut=(13, 11),
            details=[(fur(178, 160, 100, 10, 2.6), SD, 0.5), (fur(184, 180, 100, 10, 2.6), SD, 0.5)],
            lights=[(tq(104, 136, 118, 118, 146, 114, 6), SL, 0.85)])
    for x, y, a in ((150, 112, 20), (166, 122, 40), (178, 138, 60)):
        p = rot([(-6, 2), (0, -11), (6, 2)], x, y, a)
        k.shape("M" + " L".join(f"{q[0]:.1f},{q[1]:.1f}" for q in p) + " Z", BE, BES, cut=(1, 1), w=0.6)
    belly = "M100,150 C108,134 128,134 134,150 C140,168 136,196 124,210 C112,214 100,206 97,192 C94,178 96,162 100,150 Z"
    k.shape(belly, BE, BES, cut=(7, 5), details=[(tq(100, 160, 116, 166, 134, 160, 2.4), BES), (tq(98, 176, 116, 182, 136, 176, 2.4), BES),
                                                (tq(100, 192, 116, 198, 132, 192, 2.4), BES)])
    k.shape("M140,92 C162,60 196,42 220,46 C212,56 216,66 206,70 C210,80 198,86 194,92 C188,102 170,108 156,112 Z", WM, WMS, cut=(6, 6),
            details=[(tq(150, 104, 176, 80, 214, 50, 2.6), WMS), (tq(156, 108, 180, 92, 204, 72, 2.4), WMS),
                     (tq(160, 110, 180, 102, 194, 92, 2.2), WMS)])
    k.shape("M150,170 C172,160 198,176 196,198 C194,214 178,222 160,220 C144,218 138,202 142,188 C144,178 146,174 150,170 Z",
            S, SS, SL, cut=(8, 8))
    k.shape("M140,214 C150,208 182,210 188,218 C190,224 152,226 138,224 C132,222 134,216 140,214 Z", SL, SS, cut=(3, 3),
            details=[(tq(152, 222, 154, 216, 156, 212, 2.2), SS), (tq(166, 222, 168, 216, 170, 212, 2.2), SS)])
    for x in (178, 186):
        k.shape(f"M{x},220 L{x + 4},228 L{x + 6},219 Z", HN, HNS, cut=(1, 1), w=0.5)
    k.shape(oval(102, 168, 10, 8, 30), S, SS, cut=(3, 3), w=0.8)
    k.shape(tq(138, 68, 156, 62, 162, 46, 10, "start"), HN, HNS, cut=(2, 2), w=0.8,
            details=[(tq(146, 66, 150, 62, 152, 60, 2, "mid"), HNS)])
    k.shape(tq(116, 60, 126, 50, 126, 36, 10, "start"), HN, HNS, cut=(2, 2), w=0.8,
            details=[(tq(120, 56, 122, 52, 124, 50, 2, "mid"), HNS)])
    head = ("M58,96 C58,70 82,54 108,56 C134,58 150,76 148,100 C146,122 128,136 104,138 C88,140 70,138 58,130 "
            "C48,124 46,114 50,108 C52,104 56,100 58,96 Z")
    k.shape(head, S, SS, SL, cut=(11, 9),
            details=[(oval(70, 124, 22, 10, -6), BE), (oval(128, 74, 5, 4), SD, 0.4), (oval(138, 88, 4, 3), SD, 0.4)],
            lights=[(tq(70, 72, 92, 58, 120, 60, 6), SL, 0.9)])
    k.shape("M142,96 C156,90 166,96 170,104 C160,104 152,108 144,112 Z", WM, WMS, cut=(2, 2), w=0.8)
    k.fill(oval(56, 108, 2.4, 2), INK)
    k.fill(tq(52, 122, 64, 132, 82, 128, 2.6), INK)
    k.shape("M66,129 L70,138 L74,130 Z", HN, HNS, cut=(1, 1), w=0.5)
    k.eye(98, 92, 9.5, 11.5, -6, iris="#3b2a1c")
    k.eye(66, 94, 5, 8.5, -10, iris="#3b2a1c", lid=False)
    k.fill(oval(108, 116, 9, 5.5, -10), "#f07a7a", 0.4)


CREATURES = {
    "hearthmeadow_normal_01_mossrat": ("Mossrat", mossrat),
    "hearthmeadow_normal_09_meadow_hare": ("Meadow Hare", meadow_hare),
    "hearthmeadow_normal_04_thornback_boar": ("Thornback Boar", thornback_boar),
    "hearthmeadow_normal_06_lantern_moth": ("Lantern Moth", lantern_moth),
    "hearthmeadow_normal_11_young_drakelet": ("Young Drakelet", young_drakelet),
}


def body(fn, pid):
    k = Ink(pid)
    fn(k)
    return f'<g stroke-linecap="round" stroke-linejoin="round">{k.svg()}</g>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--sheet")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for mid, (name, fn) in CREATURES.items():
        with open(os.path.join(a.out, f"{mid}.svg"), "w") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" role="img" '
                    f'aria-labelledby="title desc"><title id="title">{name}</title><desc id="desc">Hand-drawn storybook '
                    f'creature portrait (hearthmeadow); transparent background. Catalogue ID {mid}.</desc>{body(fn, "h")}</svg>\n')
    if a.sheet:
        n = len(CREATURES)
        cell = 300
        W, H = n * (cell + 20) + 20, cell + 150
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
                 f'<rect width="{W}" height="{H}" fill="#f6ecda"/>']
        for k2, (mid, (name, fn)) in enumerate(CREATURES.items()):
            x = 20 + k2 * (cell + 20)
            parts.append(f'<svg x="{x}" y="10" width="{cell}" height="{cell}" viewBox="0 0 256 256">{body(fn, f"a{k2}")}</svg>')
            parts.append(f'<text x="{x + 8}" y="{cell + 26}" font-family="Georgia, serif" font-size="17" fill="{INK}">{name}</text>')
            parts.append(f'<rect x="{x + 8}" y="{cell + 40}" width="100" height="100" rx="12" fill="#2c2430"/>'
                         f'<svg x="{x + 14}" y="{cell + 46}" width="88" height="88" viewBox="0 0 256 256">{body(fn, f"b{k2}")}</svg>'
                         f'<svg x="{x + 124}" y="{cell + 66}" width="48" height="48" viewBox="0 0 256 256">{body(fn, f"c{k2}")}</svg>')
        parts.append("</svg>")
        with open(a.sheet, "w") as f:
            f.write("".join(parts))


if __name__ == "__main__":
    main()
