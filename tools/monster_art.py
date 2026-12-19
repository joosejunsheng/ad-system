"""Soft storybook monster portraits for all 220 canonical creatures (decision 129).

Writes docs/art/monsters/svg/<id>.svg for every row of docs/art/monsters/manifest.json, keeping IDs
and filenames, so the frontend sync needs no rewiring. Normals and elites are drawn from shared body
plans (tools/monster_parts.py) dressed in their zone's materials and a zone prop; elites add armour,
horns, scowls and heavier builds; zone and world bosses have their own compositions, darker
materials, glowing eyes and a dark halo.

  python3 tools/monster_art.py [--out DIR] [--preview-dir DIR] [--only SUBSTR]
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import equipment_drop_shapes as S  # noqa: E402
import equipment_metal_ladder as L  # noqa: E402
import equipment_motifs as M  # noqa: E402
import monster_parts as P  # noqa: E402
from equipment_metal_ladder import circle, ellipse, hi, rrect, seam  # noqa: E402
from equipment_zone_drops import darken  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "docs/art/monsters")


# ---------------------------------------------------------------- normals and elites
NAME_MAP = {
    "mossrat": (P.rodent, {"kind": "rat"}), "mole": (P.rodent, {"kind": "mole"}), "gnawer": (P.rodent, {"kind": "gnawer"}),
    "rat": (P.rodent, {"kind": "rat"}), "meadow hare": (P.rodent, {"kind": "hare"}),
    "thornback boar": (P.quad, {"horns": "tusk", "mane": True}), "copperhorn charger": (P.quad, {"horns": "long"}),
    "ram": (P.quad, {"horns": "curl"}), "yak": (P.quad, {"horns": "long", "mane": True}), "ibex": (P.quad, {"horns": "ibex"}),
    "rotfen behemoth": (P.quad, {"horns": "tusk", "mane": True}),
    "lynx": (P.feline, {}), "thorncat": (P.feline, {}), "razorvine panther": (P.feline, {}), "riftclaw prowler": (P.feline, {}),
    "night riftstalker": (P.feline, {}), "riftstalker": (P.feline, {}), "phaseclaw alpha": (P.feline, {}),
    "riptide stalker": (P.fish, {"kind": "shark"}), "skyfang alpha": (P.feline, {"wolf": True}),
    "barrow crow": (P.bird, {}), "gull": (P.bird, {}), "roc": (P.bird, {}), "condor": (P.bird, {}), "kite": (P.bird, {}),
    "harrier": (P.bird, {"construct": True}), "razorwing foreman": (P.bird, {"construct": True}),
    "bat": (P.bat, {}), "moonbat": (P.bat, {}), "shardwing": (P.bat, {}),
    "lizard": (P.reptile, {"kind": "lizard"}), "young drakelet": (P.reptile, {"kind": "drake"}), "drake": (P.reptile, {"kind": "drake"}),
    "crocodile": (P.reptile, {"kind": "croc"}),
    "eel": (P.serpent, {"kind": "eel"}), "serpent": (P.serpent, {"kind": "eel"}), "siltworm": (P.serpent, {"kind": "worm"}),
    "crab": (P.crab, {}), "tortoise": (P.turtle, {}), "toad": (P.toad, {}), "ray": (P.ray, {}), "lurker": (P.fish, {}),
    "gorilla": (P.ape, {}), "briarclaw matriarch": (P.ape, {"kind": "bear"}), "bramble warden": (P.hedgehog, {}),
    "copper beetle": (P.beetle, {}), "beetle": (P.beetle, {}), "scarab": (P.beetle, {}), "carapace": (P.beetle, {"construct": True}),
    "lantern moth": (P.moth, {}), "gnat": (P.wasp, {}), "wasp": (P.wasp, {"construct": True}),
    "needlewing broodmother": (P.wasp, {}), "mantis": (P.mantis, {}), "margin stalker": (P.mantis, {"construct": True}),
    "skitterer": (P.spider, {}),
    "hollow wisp": (P.wisp, {}), "wisp": (P.wisp, {}), "soulflame": (P.wisp, {"kind": "soul"}), "spark": (P.wisp, {"kind": "spark"}),
    "thistle sprite": (P.sprite, {}), "sprite": (P.sprite, {}),
    "nymph": (P.elemental, {}), "quarry siren": (P.elemental, {}), "stormwake siren": (P.elemental, {}),
    "old well warden": (P.elemental, {"kind": "well"}), "crucible seer": (P.elemental, {"kind": "fire"}),
    "choir of shards": (P.crystal_cluster, {"choir": True}), "crystal": (P.crystal_cluster, {}),
    "willow rootlurker": (P.treant, {"kind": "root"}), "thornroot treant": (P.treant, {}), "elder ironbark": (P.treant, {}),
    "oracle": (P.flower, {}), "venom bloom seer": (P.flower, {"maw": True}), "sunspore": (P.mushroom, {}),
    "golem": (P.golem, {}), "forge warden": (P.golem, {}), "obsidian juggernaut": (P.golem, {"kind": "bulwark"}),
    "coral bastion": (P.golem, {"kind": "coral"}), "tempest titan": (P.golem, {"kind": "titan"}),
    "prismatic bulwark": (P.golem, {"kind": "bulwark"}), "citadel bulwark": (P.golem, {"kind": "bulwark"}),
    "starforged executioner": (P.golem, {"kind": "bulwark"}),
    "drone": (P.drone, {}), "familiar": (P.drone, {"kind": "familiar"}), "molten surveyor": (P.drone, {}),
    "sentinel": (P.sentinel, {}), "grand indexer": (P.sentinel, {"kind": "indexer"}), "crystal warden": (P.sentinel, {"kind": "warden"}),
    "mausoleum guardian": (P.sentinel, {"kind": "warden"}), "forgeheart marshal": (P.sentinel, {"kind": "marshal"}),
    "eclipse arbiter": (P.sentinel, {"kind": "arbiter"}),
    "mimic": (P.mimic, {}), "folio": (P.book, {}), "mine": (P.mine, {}), "driller": (P.drill, {}),
    "pantry imp": (P.imp, {}), "imp": (P.imp, {}), "gremlin": (P.imp, {}),
    "hexer": (P.caster, {"kind": "hat"}), "plagueglass witch": (P.caster, {"kind": "hat"}), "adept": (P.caster, {}),
    "cultist": (P.caster, {}), "acolyte": (P.caster, {}), "froststorm oracle": (P.caster, {}), "astral seer": (P.caster, {}),
    "void cantor": (P.caster, {}),
    "curator": (P.caster, {"undead": True}), "scholar": (P.caster, {"undead": True}), "priest": (P.caster, {"undead": True}),
    "abyssal lecturer": (P.caster, {"undead": True}), "flooded archivist": (P.caster, {"undead": True}),
    "moonveil necromancer": (P.caster, {"undead": True, "kind": "hat"}),
    "stormhunter": (P.warrior, {"weapon": "spear", "hat": "hood"}), "rifleman": (P.warrior, {"weapon": "rifle"}),
    "marksman": (P.warrior, {"weapon": "rifle", "hat": "feather"}), "ranger": (P.warrior, {"weapon": "bow", "hat": "hood"}),
    "stalker_humanoid": (P.warrior, {"weapon": "spear", "hat": "hood"}), "primal warchief": (P.warrior, {"weapon": "axe", "hat": "feather"}),
    "thunderclad champion": (P.warrior, {"weapon": "hammer"}), "sootstep executioner": (P.warrior, {"weapon": "axe", "hat": "hood"}),
    "raider": (P.warrior, {"weapon": "sword", "undead": True, "hat": "tricorn"}),
    "saltforged captain": (P.warrior, {"weapon": "sword", "undead": True, "hat": "tricorn"}),
    "archer": (P.warrior, {"weapon": "bow", "undead": True}), "revenant": (P.warrior, {"weapon": "sword", "undead": True}),
    "legionnaire": (P.warrior, {"weapon": "spear", "undead": True}), "tombbreaker": (P.warrior, {"weapon": "hammer", "undead": True}),
    "gravewind assassin": (P.warrior, {"weapon": "daggers", "undead": True, "hat": "hood"}),
    "crypt lord": (P.warrior, {"weapon": "sword", "undead": True, "hat": "crown"}),
    "dread marshal": (P.warrior, {"weapon": "axe", "undead": True}),
    "mirewatch reaper": (P.ghost, {"kind": "reaper"}),
    "specter": (P.ghost, {}), "shade": (P.ghost, {"kind": "shade"}), "constellation": (P.ghost, {"kind": "stars"}),
    "husk": (P.ghoul, {}), "ghoul": (P.ghoul, {}), "skulker": (P.ghoul, {}),
    "slime": (P.slime, {}), "ooze": (P.slime, {}),
}
BY_FAMILY = {  # names shared by different body plans across zones
    ("stalker", "plant"): (P.flower, {"maw": True}), ("stalker", "beast"): (P.feline, {}),
    ("stalker", "humanoid"): NAME_MAP["stalker_humanoid"],
    ("brute", "beast"): (P.ape, {}), ("brute", "construct"): (P.golem, {"kind": "brute"}), ("brute", "aberration"): (P.aberration, {}),
    ("guardian", "plant"): (P.treant, {}), ("guardian", "construct"): (P.sentinel, {"kind": "guardian"}),
    ("hound", "construct"): (P.feline, {"wolf": True}), ("hound", "beast"): (P.feline, {"wolf": True}),
    ("eel", "elemental"): (P.serpent, {"kind": "eel"}),
}


def resolve(row):
    low = row["name"].lower()
    if low == "brute" and row["zone_id"] == "verdant_expanse":
        return (P.quad, {"horns": "rhino", "mane": True})
    key = (low, row["family"])
    if key in BY_FAMILY:
        return BY_FAMILY[key]
    if low in NAME_MAP:
        return NAME_MAP[low]
    raise KeyError(f"no body plan for {row['id']} {row['name']} ({row['family']})")


# ---------------------------------------------------------------- bosses
def b_mossback(i, c):
    P.behind(i, lambda: i.part("M150,96 Q196,70 224,110 Q240,160 206,190 Q170,150 150,96 Z", "cloth",
                               seam("M170,100 L206,170", 3.5, 0.4)))
    P.rodent(i, c, "rat")
    P.crown(i, 92, 98, 44, 22, "plant", gems=False)
    for x, y in ((210, 120), (222, 150)):
        i.part(circle(x, y, 9), "accent", "", sw=4)


def b_bramblehorn(i, c):
    for f in (-1, 1):
        P.stroke(i, f"M{128 + f * 20},96 Q{128 + f * 60},{60} {128 + f * 70},{20}", "wood", 12)
        P.stroke(i, f"M{128 + f * 52},{64} L{128 + f * 86},{52}", "wood", 9, light=0)
        P.leaf(i, 128 + f * 70, 22, f * 20, 30, 12)
        P.leaf(i, 128 + f * 88, 52, f * 60, 26, 10)
    P.quad(i, c, horns=None, mane=True)
    for x, y in ((90, 196), (190, 196)):
        P.leaf(i, x, y, 0, 30, 10)


def b_quarry_king(i, c):
    P.stroke(i, "M30,60 L80,200", "wood", 10)
    i.part("M10,62 Q40,30 78,48 Q46,52 30,76 Z", "metal", "", sw=5)
    P.golem(i, c)
    P.crown(i, 128, 44, 70, 32, "accent")


def b_deep_maw(i, c):
    for x, y, a in ((40, 200, -30), (216, 204, 30), (64, 226, -10)):
        i.part(f"M{x - 18},{y} l10,-22 l22,-4 l10,20 l-14,14 Z", "stone", "", sw=5)
    P.serpent(i, c, "worm")


def b_leviathan(i, c):
    P.serpent(i, c, "sea")
    for x, a in ((90, -50), (176, 50)):
        P.spike(i, x, 70, a, 28, 9, "accent")


def b_glass_reaper(i, c):
    P.stroke(i, "M214,24 L184,226", "metal", 8)
    i.part("M214,28 Q150,0 92,40 Q150,30 210,60 Z", "shell", hi("M200,36 Q160,22 120,36", 3, 0.8), sw=5)
    P.elemental(i, c)
    for x, y, a in ((80, 120, -40), (176, 120, 40)):
        P.spike(i, x, y, a, 26, 9, "shell")


def b_hydra(i, c):
    P.ground(i, 100)
    i.part("M50,220 Q40,150 128,140 Q216,150 206,220 Z", "hide", P.soft(128, 184, 78, 40))
    for x, top, bend in ((60, 70, -30), (196, 70, 30), (128, 40, 0)):
        P.stroke(i, f"M{128 + (x - 128) * 0.4},170 Q{x + bend},{(170 + top) / 2} {x},{top + 30}", "hide", 30)
    for x, top in ((60, 70), (196, 70), (128, 40)):
        P.blob(i, x, top + 20, 30, 24, "hide")
        i.part(f"M{x - 24},{top + 30} Q{x},{top + 54} {x + 24},{top + 30} Q{x},{top + 40} {x - 24},{top + 30} Z", "dark", "", sw=4, sheen=False)
        P.fang(i, x - 10, top + 32, 8, 3.5)
        P.fang(i, x + 10, top + 32, 8, 3.5)
        P.eye(i, x - 12, top + 14, 6, c)
        P.eye(i, x + 12, top + 14, 6, c)
        P.spike(i, x, top - 2, 0, 18, 7, "accent")
    for x in (80, 176):
        P.legs4(i, [(x, 196)], 30, 26, "hide")


def b_thorn_king(i, c):
    P.treant(i, c)
    P.crown(i, 128, 34, 64, 30, "accent")


def b_black_tome(i, c):
    for x0, x1 in ((20, 236), (40, 216)):
        P.stroke(i, f"M{x0},60 Q128,240 {x1},60", "metal", 6, light=0)
    P.book(i, c)
    i.part(circle(128, 200, 18), "metal", "", sw=5)
    P.eye(i, 128, 200, 10, c)


def b_drowned_librarian(i, c):
    for x, y, a in ((40, 70, -20), (214, 96, 25), (34, 150, -10)):
        i.raw(f'<g transform="rotate({a} {x} {y})">')
        i.part(rrect(x - 16, y - 20, 32, 40, 4), "accent", seam(f"M{x - 10},{y - 20} L{x - 10},{y + 20}", 3, 0.4), sw=4.5)
        i.raw("</g>")
    P.caster(i, c, undead=True)
    P.crown(i, 128, 56, 46, 20, "accent", gems=False)
    for x in (60, 196):
        i.part(ellipse(x, 224, 26, 6), "ecto", "", sw=4, sheen=False)


def b_storm_crown(i, c):
    P.reptile(i, c, "drake")
    for x, y, a in ((56, 116, -30), (76, 108, -5), (96, 112, 20)):
        M.emblem(i, "bolt", x, y - 16, 0.38, "glow")


def b_white_death(i, c):
    for k in range(9):
        a = -160 + k * 20
        import math
        P.spike(i, 128 + 96 * math.cos(math.radians(a)), 132 + 96 * math.sin(math.radians(a)), a + 90, 30, 9, "ecto")
    P.ghost(i, c)
    M.emblem(i, "snowflake", 128, 176, 0.6, "glow")


def b_world_anvil(i, c):
    P.golem(i, c)
    i.part("M60,52 L196,52 Q196,70 170,74 L160,96 L96,96 L86,74 Q40,70 30,56 Z", "metal", hi("M70,58 L150,58", 4, 0.7))
    M.emblem(i, "flame", 128, 140, 0.55, "accent")


def b_cinder_emperor(i, c):
    P.wisp(i, c)
    P.crown(i, 128, 54, 58, 28, "accent")
    for f in (-1, 1):
        P.stroke(i, f"M{128 + f * 50},150 Q{128 + f * 90},{120} {128 + f * 96},{80}", "glow", 16)


def b_pale_regent(i, c):
    P.behind(i, lambda: i.part("M60,110 Q40,200 50,226 L206,226 Q216,200 196,110 Z", "cloth", seam("M80,140 L70,220 M176,140 L186,220", 3, 0.4)))
    P.warrior(i, c, weapon="sword", undead=True, hat="crown")


def b_moon_eater(i, c):
    M.emblem(i, "crescent", 128, 40, 1.1, "glow")
    P.aberration(i, c)
    i.part("M92,170 Q128,212 164,170 Q128,186 92,170 Z", "dark", "", sw=4, sheen=False)
    for x in (104, 118, 138, 152):
        P.fang(i, x, 174, 9, 4)


def b_root_king(i, c):
    for x, f in ((40, -1), (216, 1)):
        P.stroke(i, f"M{128 + f * 40},200 Q{x},210 {x + f * -10},150", "wood", 14)
    P.treant(i, c)
    P.crown(i, 128, 28, 70, 30, "plant")


def b_verdant_maw(i, c):
    for f in (-1, 1):
        P.stroke(i, f"M128,180 Q{128 + f * 80},{200} {128 + f * 100},{150}", "plant", 16)
        P.leaf(i, 128 + f * 100, 150, f * 40, 40, 16)
    P.flower(i, c, maw=True)


def b_crystal_king(i, c):
    P.golem(i, c, "crystal")
    P.crown(i, 128, 40, 64, 30, "glow")


def b_rift_sovereign(i, c):
    import math
    for k in range(8):
        a = k * 45
        P.spike(i, 128 + 100 * math.cos(math.radians(a)), 128 + 100 * math.sin(math.radians(a)), a + 90, 22, 10, "shell")
    P.aberration(i, c)
    P.crown(i, 128, 64, 50, 22, "shell", gems=False)


def b_null_commander(i, c):
    P.behind(i, lambda: i.part("M64,110 Q40,200 56,226 L200,226 Q216,200 192,110 Z", "cloth", ""))
    P.warrior(i, c, weapon="sword", undead=True)
    for f in (-1, 1):
        P.horn(i, 128 + f * 30, 52, f * 40, 34, 9, f * 0.3, "accent")


def b_void_herald(i, c):
    for f in (True, False):
        P.wing(i, 104 if f else 152, 120, f, 1.45, "cloth", ang=-14)
    P.aberration(i, c)
    M.emblem(i, "voideye", 128, 34, 0.6, "glow")


def b_astral_devourer(i, c):
    P.aberration(i, c)
    for x, y, s in ((40, 50, 0.3), (216, 46, 0.35), (30, 180, 0.25), (226, 190, 0.28)):
        M.emblem(i, "star", x, y, s, "glow")
    i.part("M86,176 Q128,230 170,176 Q128,198 86,176 Z", "dark", "", sw=4, sheen=False)
    for x in (98, 114, 142, 158):
        P.fang(i, x, 180, 10, 4)


def b_last_star(i, c):
    P.wisp(i, c, "spark")
    for x, y, s in ((50, 60, 0.25), (210, 70, 0.3), (40, 200, 0.22), (214, 196, 0.26)):
        M.emblem(i, "star", x, y, s, "glow")


def w_ashen_tyrant(i, c):
    for f in (True, False):
        P.wing(i, 100 if f else 156, 118, f, 1.3, "cloth", ang=0)
    for f in (-1, 1):
        P.stroke(i, f"M{128 + f * 40},120 Q{128 + f * 84},{110} {128 + f * 90},{64}", "glow", 18)
        M.emblem(i, "flame", 128 + f * 90, 52, 0.45, "glow")
    P.elemental(i, c, "fire")
    P.crown(i, 128, 44, 60, 30, "accent")


def w_grave_sovereign(i, c):
    P.behind(i, lambda: (P.stroke(i, "M40,20 L40,226", "wood", 8),
                         i.part("M44,24 L120,30 L106,58 L120,86 L44,90 Z", "dark", "", sw=5)))
    P.warrior(i, c, weapon="sword", undead=True, hat="crown")
    M.emblem(i, "skull", 80, 56, 0.4, "bone")


def w_abyssal_maw(i, c):
    P.ground(i, 110)
    for x1, y1, b in ((20, 200, -30), (60, 230, -10), (196, 230, 10), (236, 200, 30), (20, 90, -20), (236, 90, 20)):
        P.tentacle(i, 128 + (x1 - 128) * 0.3, 140, x1, y1, b, "hide", 18)
    P.blob(i, 128, 132, 100, 84, "hide")
    i.part(ellipse(128, 140, 72, 52), "dark", "", sw=5, sheen=False)
    import math
    for k in range(14):
        a = math.pi * 2 * k / 14
        x, y = 128 + 64 * math.cos(a), 140 + 46 * math.sin(a)
        P.spike(i, x, y, math.degrees(a) - 90, 18, 6, "ivory", 3.5)
    P.eye(i, 128, 140, 16, c)
    for x, y in ((60, 70), (196, 70), (128, 54)):
        P.eye(i, x, y, 9, c)


def w_worldbreaker(i, c):
    for x0, x1 in ((10, 70), (246, 186)):
        P.stroke(i, f"M{x0},40 Q{(x0 + x1) / 2},120 {x1},150", "metal", 7, light=0)
    for x in (70, 186):
        i.part(circle(x, 210, 24), "dark", f'<circle cx="{x}" cy="210" r="8" fill="URL(metal)"/>', sw=5)
    P.golem(i, c, "bulwark")
    P.crown(i, 128, 44, 70, 30, "accent")


BOSS = {
    "hearthmeadow_boss_01": b_mossback, "hearthmeadow_boss_02": b_bramblehorn,
    "ironroot_quarry_boss_01": b_quarry_king, "ironroot_quarry_boss_02": b_deep_maw,
    "tideglass_coast_boss_01": b_leviathan, "tideglass_coast_boss_02": b_glass_reaper,
    "thornwatch_marsh_boss_01": b_hydra, "thornwatch_marsh_boss_02": b_thorn_king,
    "sunken_archive_boss_01": b_black_tome, "sunken_archive_boss_02": b_drowned_librarian,
    "stormpeak_range_boss_01": b_storm_crown, "stormpeak_range_boss_02": b_white_death,
    "obsidian_foundry_boss_01": b_world_anvil, "obsidian_foundry_boss_02": b_cinder_emperor,
    "moonveil_necropolis_boss_01": b_pale_regent, "moonveil_necropolis_boss_02": b_moon_eater,
    "verdant_expanse_boss_01": b_root_king, "verdant_expanse_boss_02": b_verdant_maw,
    "crystal_rift_boss_01": b_crystal_king, "crystal_rift_boss_02": b_rift_sovereign,
    "voidborne_citadel_boss_01": b_null_commander, "voidborne_citadel_boss_02": b_void_herald,
    "astral_wastes_boss_01": b_astral_devourer, "astral_wastes_boss_02": b_last_star,
    "world_ashen_tyrant": w_ashen_tyrant, "world_grave_sovereign": w_grave_sovereign,
    "world_abyssal_maw": w_abyssal_maw, "world_worldbreaker": w_worldbreaker,
}
WORLD_PALETTE = {"world_ashen_tyrant": "obsidian_foundry", "world_grave_sovereign": "moonveil_necropolis",
                 "world_abyssal_maw": "tideglass_coast", "world_worldbreaker": "ironroot_quarry"}
RANK_SCALE = {"normal": 0.84, "elite": 0.94, "boss": 1.02, "world_boss": 1.04}
# Bosses whose crowns, antlers or halos reach further are drawn a little smaller to keep an 8 px margin.
FIT = {"crystal_rift_boss_01": 0.86, "crystal_rift_boss_02": 0.9, "hearthmeadow_boss_02": 0.84, "ironroot_quarry_boss_01": 0.86,
       "stormpeak_range_boss_01": 0.95, "stormpeak_range_boss_02": 0.88, "thornwatch_marsh_boss_02": 0.86,
       "tideglass_coast_boss_02": 0.94, "verdant_expanse_boss_01": 0.8, "verdant_expanse_boss_02": 0.86,
       "voidborne_citadel_boss_02": 0.86, "world_ashen_tyrant": 0.86, "world_worldbreaker": 0.86, "world_abyssal_maw": 0.95,
       "world_grave_sovereign": 0.97}


def boss_key(mid):
    for k in BOSS:
        if mid.startswith(k):
            return k
    return None


def draw(row, prefix):
    zone = WORLD_PALETTE.get(row["id"], row["zone_id"])
    pal = {**P.BASE, **P.ZP[zone]}
    rank = row["rank"]
    if rank in ("boss", "world_boss"):
        f = 0.8 if rank == "boss" else 0.7
        for role in ("fur", "hide", "shell", "metal", "plant", "stone", "cloth", "wood", "dark"):
            pal[role] = darken(pal[role], f)
    st = L.Style(1, pal, "#fff6ea")
    i = L.Icon(prefix, st)
    c = P.Ctx(zone, rank, row["name"], row["family"])
    bk = boss_key(row["id"])
    if bk:
        BOSS[bk](i, c)
        P.halo(i, 112 if rank == "world_boss" else 106, "#2a1030", 0.26 if rank == "world_boss" else 0.2, pal["glow"][1])
    else:
        fn, kw = resolve(row)
        fn(i, c, **kw)
    return i.render(RANK_SCALE[rank] * (FIT.get(bk, 1.0) if bk else 1.0))


def svg_doc(row, body):
    zone = row["zone_id"].replace("_", " ")
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" role="img" '
            'aria-labelledby="title desc">'
            f'<title id="title">{row["name"]}</title>'
            f'<desc id="desc">Soft storybook {row["rank"].replace("_", " ")} creature portrait ({zone}); '
            f'transparent background. Catalogue ID {row["id"]}.</desc>{body}</svg>\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ART, "svg"))
    ap.add_argument("--preview-dir")
    ap.add_argument("--only")
    a = ap.parse_args()
    rows = json.load(open(os.path.join(ART, "manifest.json")))["items"]
    if a.only:
        rows = [r for r in rows if any(k in r["id"] for k in a.only.split(","))]
    os.makedirs(a.out, exist_ok=True)
    for r in rows:
        with open(os.path.join(a.out, f"{r['id']}.svg"), "w") as f:
            f.write(svg_doc(r, draw(r, "m")))
    print(f"wrote {len(rows)} SVGs to {a.out}")
    if a.preview_dir:
        groups = {}
        for r in rows:
            groups.setdefault(r["zone_id"], []).append(r)
        for g, its in groups.items():
            cell, cols = 170, 6
            nrows = -(-len(its) // cols)
            W, H = cols * (cell + 16) + 16, nrows * (cell + 40) + 16
            parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
                     f'<rect width="{W}" height="{H}" fill="#f7ecd6"/>']
            for k, r in enumerate(its):
                x, y = 16 + (k % cols) * (cell + 16), 16 + (k // cols) * (cell + 40)
                parts.append(f'<svg x="{x}" y="{y}" width="{cell}" height="{cell}" viewBox="0 0 256 256">{draw(r, f"a{k}")}</svg>')
                parts.append(f'<rect x="{x + cell - 50}" y="{y + cell - 30}" width="52" height="52" rx="8" fill="#2c2430"/>'
                             f'<svg x="{x + cell - 48}" y="{y + cell - 28}" width="48" height="48" viewBox="0 0 256 256">{draw(r, f"b{k}")}</svg>')
                parts.append(f'<text x="{x}" y="{y + cell + 20}" font-family="sans-serif" font-size="12" fill="#6b2a35">'
                             f'{r["rank"][0].upper()} · {r["name"]} ({r["family"]})</text>')
            parts.append("</svg>")
            with open(os.path.join(a.preview_dir, f"monsters_{g}.svg"), "w") as f:
                f.write("".join(parts))


if __name__ == "__main__":
    main()
