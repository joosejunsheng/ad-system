"""Seed proposed game content and matching Markdown tables. Standard library only."""
import json
from collections import Counter
from pathlib import Path

import zone_content

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/content'
CATALOGUE = ROOT / 'docs/catalogue'
DOC = CATALOGUE / 'tables'
DATA.mkdir(parents=True, exist_ok=True)
DOC.mkdir(parents=True, exist_ok=True)
# The simplified material model replaces these generated intermediate tables.
# Remove them on every regeneration so obsolete tanning, weaving and assembly
# documentation cannot survive beside the canonical catalogue.
for obsolete in ('cloth.md', 'leather.md', 'craft_practice.md', 'enhance_practice.md'):
    (DOC / obsolete).unlink(missing_ok=True)

ORE = 'Copper|Tin|Iron|Coalstone|Silver|Gold|Cobalt|Nickel|Chromite|Titanium|Mithril|Adamant|Orichalcum|Froststeel|Embersteel|Stormsilver|Mooniron|Sunsteel|Duskmetal|Dawnmetal|Voidiron|Astralite|Dragonite|Godglass|Aetherium|Worldheart'.split('|')
WOOD = 'Willow|Birch|Pine|Oak|Maple|Ash|Cedar|Walnut|Yew|Ironwood|Amberwood|Witchhazel|Silverbark|Frostpine|Emberash|Stormcedar|Moonwillow|Sunwood|Duskelm|Dawnbeech|Voidroot|Starbough|Dragonwood|Godroot|Aetherbloom|Worldtree'.split('|')
HERB = 'Dewmint|Meadowleaf|Bitterroot|Honeybell|Foxsage|Riverbalm|Thornmoss|Cinderfern|Bluecap|Silvernettle|Amberlotus|Witchbloom|Spiritreed|Frostlily|Emberthorn|Stormsage|Moonpetal|Sunorchid|Duskshade|Dawnclover|Voidmoss|Starflower|Dragonbasil|Godtear|Aetherlotus|Worldseed'.split('|')
FISH = 'Pond Minnow|Brook Perch|River Trout|Silver Carp|Redfin Bass|Marsh Eel|Lake Salmon|Stone Catfish|Bluegill Bream|Ironjaw Pike|Amber Koi|Witchwater Loach|Ghostfin|Frost Char|Ember Snapper|Stormray|Moon Carp|Sunscale Tuna|Dusk Angler|Dawn Sturgeon|Void Eel|Starfin|Dragon Gar|Sacred Marlin|Aether Skate|Worldsea Leviathan Fry'.split('|')
GEM = 'Quartz|Agate|Jasper|Carnelian|Citrine|Garnet|Amethyst|Aquamarine|Sapphire|Ruby|Amber|Opal|Spirit Pearl|Frost Diamond|Ember Topaz|Storm Tourmaline|Moonstone|Sunstone|Dusk Onyx|Dawn Zircon|Void Obsidian|Astral Beryl|Dragon Garnet|Divine Prism|Aether Crystal|Worldheart Diamond'.split('|')
HIDE = 'Mossrat|Bramble Hare|Grove Boar|Hill Wolf|Reed Stag|Marsh Crocodile|Cave Bear|Ash Jackal|Lake Drake|Ironhide Bison|Amber Manticore|Hex Panther|Spirit Elk|Frost Wyvern|Ember Salamander|Storm Roc|Moon Lynx|Sun Lion|Dusk Basilisk|Dawn Griffin|Void Stalker|Star Wyrm|Ancient Dragon|Temple Chimera|Aether Serpent|Worldroot Behemoth'.split('|')
FIBRE = 'Flax|Nettle|Hemp|Cotton|River Reed|Marsh Silk|Cave Floss|Ashgrass|Blue Linen|Ironvine|Amber Silk|Witch Thread|Spirit Cotton|Frost Flax|Ember Silk|Storm Floss|Moon Linen|Sun Cotton|Dusk Thread|Dawn Silk|Void Fibre|Star Silk|Dragon Floss|Sacred Linen|Aether Thread|Worldweave'.split('|')
# Resource regions are intentionally overlapping combat-world areas.  A region
# is a band of available material tiers, not a one-tier corridor: players keep
# using lower-tier supplies while gaining a small preview of the next tier.
RESOURCE_REGION_BANDS = [
    ('Hearthmeadow', 1, 3),
    ('Ironroot Quarry', 2, 5),
    ('Tideglass Coast', 4, 7),
    ('Thornwatch Marsh', 6, 9),
    ('Sunken Archive', 8, 11),
    ('Stormpeak Range', 10, 13),
    ('Obsidian Foundry', 12, 15),
    ('Moonveil Necropolis', 14, 17),
    ('Verdant Expanse', 16, 19),
    ('Crystal Rift', 18, 20),
]
REGIONS = [name for name, _, _ in RESOURCE_REGION_BANDS]
BOSS_NAMES = 'Mossback the Pantry Thief|Bramblehorn|The Orchard Howler|Warden of the Old Well|Reedcrown Stag|Mother of the Mire|The Bellless Bear|Cinderjaw|Keeper of the Drowned Gate|Ironhide Regent|The Amber Widow|The Laughing Hex|The Nameless Shepherd|Winterwing|The Furnace Pilgrim|Tempest Beak|The Moonbound Hunter|Lion of the Empty Sun|The Dusk Librarian|Herald of First Light|The Mouth Between|The Fallen Constellation|Varkhoss the Ancient|The Unanswered Prayer|The Aether Coil|Guardian of the First Root'.split('|')
HIDDEN = 'Pantry Keyblade|Briar Oath|Howl Between Leaves|Wellkeeper’s Promise|Antler of Returning|Miremother’s Mercy|Silent Bell|Ashen Testament|Drowned Horizon|Regent’s Last Word|Amber Farewell|The Unkind Joke|Shepherd of Names|Winter’s Apology|Pilgrim’s Ember|Thunder Without Rain|Hunter’s Lost Moon|Sunless Crownblade|Index of the Forgotten|Firstlight Vow|Hunger Beyond|Constellation’s Fall|Varkhoss’s Regret|Prayer Without a God|Coil of Becoming|Root of All Roads'.split('|')
CONSTELLATIONS = 'The Lantern-Bearer|The Willow Crown|The Patient Heron|The Dewdrop Hare|The Iron Kettle|The Twin Vials|The Anvil Star|The Whetstone|The Shield-Maiden|The Deep Pick|The Felling Axe|The Silver Net|The Thorn Rose|The Hearth Ember|The Alembic|The Weaver’s Loom|The Burning Rune|The Wolf Rider|The Ore Serpent|The Elder Oak|The Leviathan|The Moon Garden|The Feast Table|The Philosopher’s Eye|The Forge Giant|The Crowned Gem|The Dragon Herald|The Worldroot'.split('|')
assert all(len(v) == 26 for v in [ORE, WOOD, HERB, FISH, GEM, HIDE, FIBRE, BOSS_NAMES, HIDDEN]) and len(CONSTELLATIONS) == 28

# 2026-12-15: 20 tiers under a level-99 cap. The old 26-tier list lost the
# three regions Whispering Vale, Frostfire March and Twilight Highlands (old
# tiers 13-16 and 19-20). Unlock gaps widen from 2-3 levels to 9; tier 20 opens
# at 95 so 95-99 is the mastery stretch.
MAX_LEVEL = 99
LEVELS = [1, 3, 6, 9, 12, 16, 20, 24, 28, 32, 37, 42, 47, 52, 58, 64, 71, 78, 86, 95]
REMOVED = {12, 13, 14, 15, 18, 19}
KEEP = [i for i in range(26) if i not in REMOVED]
ORE, WOOD, HERB, FISH, GEM, HIDE, FIBRE, BOSS_NAMES, HIDDEN = ([names[i] for i in KEEP] for names in (ORE, WOOD, HERB, FISH, GEM, HIDE, FIBRE, BOSS_NAMES, HIDDEN))
CONSTELLATIONS = [name for k, name in enumerate(CONSTELLATIONS) if k < 3 or k - 2 not in REMOVED]
TIERS = len(LEVELS)
assert len(ORE) == TIERS == 20 and len(REGIONS) == 10 and len(CONSTELLATIONS) == TIERS + 2

# Idle actions of tier i earn 2,880 XP/hour at tier 1 and 15% more per tier,
# whatever the action length, times the skill's pace (decision 79). Pace 1.0
# reaches 99 in about BASE_HOURS_TO_MAX hours on the fastest route; a skill
# with pace 0.8 takes 1/0.8 as long. Production skills (cooking, alchemy,
# crafting, enhancing) are faster, about 3,000 hours, because their inputs
# must be gathered first. Whole-number XP per action rounds the tier-1 pace
# by a few percent; from tier 2 on it is within about 2%.
BASE_HOURS_TO_MAX = 4000
CURVE_POWER = 2.0  # time for level L grows as L^2: slow late levels, quick early ones
SKILL_PACE = {
    'woodcutting': 1.00, 'fishing': 0.95, 'herbalism': 0.92, 'mining': 0.88,
    'cooking': 1.35, 'alchemy': 1.32, 'smelting': 1.30, 'crafting': 1.30, 'enhancing': 1.27, 'starweaving': 0.66,
}
def idle_action(i, base_seconds, skill=None):
    raw = base_seconds + 1.6 * i
    return round(raw), round(2880 * 1.15 ** i * raw / 3600 * SKILL_PACE.get(skill, 1.0))

def regions_for_tier(tier):
    """Every resource source area that intentionally contains this tier."""
    return [name for name, low, high in RESOURCE_REGION_BANDS if low <= tier <= high]

def home_region(tier):
    return regions_for_tier(tier)[0]

def xp_curve():
    """Cumulative XP per level. The time for each level (always using the best
    unlocked tier at pace 1.0) rises as level^CURVE_POWER and the fastest route
    to 99 is BASE_HOURS_TO_MAX hours; XP per level is that time at the tier's
    XP/hour, rounded to three significant figures and kept strictly increasing."""
    rate = [2880 * 1.15 ** i for i in range(TIERS)]  # pace 1.0, unrounded
    tier_at = lambda level: max(t for t in range(TIERS) if LEVELS[t] <= level)
    weights = [level ** CURVE_POWER for level in range(1, MAX_LEVEL)]
    scale = BASE_HOURS_TO_MAX / sum(weights)
    def sig3(x):
        step = 10 ** max(0, len(str(int(x))) - 3)
        return int(round(x / step) * step)
    need = [sig3(scale * w * rate[tier_at(level)]) for level, w in zip(range(1, MAX_LEVEL), weights)]
    for k in range(1, len(need)):
        if need[k] <= need[k - 1]:
            need[k] = need[k - 1] + (10 if need[k - 1] < 10000 else 100)
    cumulative = [0]
    for n in need:
        cumulative.append(cumulative[-1] + n)
    hours = sum(n / rate[tier_at(level)] for level, n in zip(range(1, MAX_LEVEL), need))
    return cumulative, hours

def save(name, obj):
    (DATA / f'{name}.json').write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n')

def table(headers, rows):
    return '| ' + ' | '.join(headers) + ' |\n|' + '|'.join('---' for _ in headers) + '|\n' + ''.join('| ' + ' | '.join(str(x).replace('|', '/') for x in row) + ' |\n' for row in rows)

def page(name, title, intro, headers, rows):
    (DOC / f'{name}.md').write_text(f'# {title}\n\n{intro}\n\n' + table(headers, rows))

skills = [{'id': x, 'name': x.title(), 'min_level': 1, 'max_level': MAX_LEVEL, 'independent_xp': True} for x in ['mining', 'woodcutting', 'fishing', 'cooking', 'herbalism', 'alchemy', 'smelting', 'crafting', 'enhancing', 'combat', 'starweaving']]
save('skills', skills)
curve, curve_hours = xp_curve()
save('xp_curve', {'status': 'proposed', 'shared_curve_independent_skill_xp': True, 'max_level': MAX_LEVEL, 'max_xp': curve[-1],
    'formula': f'time per level grows as level^{CURVE_POWER:g}; XP per level = that time x XP/hour (pace 1.0) of the best tier unlocked at the level, 3 significant figures',
    'fastest_hours_to_max': round(curve_hours),
    'skill_pace': SKILL_PACE,
    'fastest_hours_to_max_by_skill': {skill: round(curve_hours / pace) for skill, pace in SKILL_PACE.items()}, 'levels': [{'level': level, 'cumulative_xp': xp} for level, xp in enumerate(curve, start=1)],
    'at_max_xp': 'XP stops at max_xp; further XP is discarded. Reaching it marks the skill Mastered and grants the mastery buff.',
    'mastery': {'buff_id': 'mastery_placeholder', 'effect': None, 'status': 'placeholder'}})
tiers = [{'tier': i+1, 'unlock_level': level, 'region': home_region(i+1), 'regions': regions_for_tier(i+1), 'status': 'proposed'} for i, level in enumerate(LEVELS)]
save('tiers', tiers)

resources, recipes = [], []
def rid(family, i): return f'{family}_{i+1:02}'
def recipe(output, skill, level, inputs, method='instant', xp=0, unlock=None):
    entry = {'id': f'recipe_{output}', 'output_id': output, 'output_quantity': 1, 'skill': skill, 'required_level': level, 'inputs': [{'item_id': item, 'quantity': qty} for item, qty in inputs], 'method': method, 'skill_xp': xp, 'unlock': unlock or {'type': 'skill_level'}, 'status': 'proposed'}
    recipes.append(entry)
    return entry['id']

for i, level in enumerate(LEVELS):
    t = i+1
    families = {
        'ore': (f'{ORE[i]} Ore', 'mining', 'Gather at a mineral seam; smelt into matching bars'),
        'wood': (f'{WOOD[i]} Log', 'woodcutting', 'Gather at a tree stand; direct material for weapons, bows and staves'),
        'herb': (HERB[i], 'herbalism', 'Gather at a herb patch; alchemy and enhancement practice'),
        'fish': (FISH[i], 'fishing', 'Catch at a fishing spot; food production'),
        'gem': (GEM[i], 'combat', 'Combat material drop; bosses yield more for jewellery and enhancement'),
        'hide': (f'{HIDE[i]} Hide', 'combat', 'Combat material drop; bosses yield more for equipment crafting'),
        'fibre': (FIBRE[i], 'herbalism', 'Gather at a fibre patch; direct equipment crafting material'),
        'bar': (f'{ORE[i]} Bar', 'smelting', 'Instant smelting from same-tier ore; grants Smelting XP'),
        'food': (f'{FISH[i]} '+['Broth','Skewers','Stew','Pie'][i%4], 'cooking', 'Timed cooking; combat recovery food'),
        'potion': (f'{HERB[i]} '+['Tonic','Elixir','Draught','Essence'][i%4], 'alchemy', 'Timed alchemy; temporary consumable'),

    }
    for family, (name, skill, use) in families.items():
        row = {'id': rid(family,i), 'name': name, 'family': family, 'tier': t, 'required_skill': skill, 'required_level': level, 'region': home_region(t), 'regions': regions_for_tier(t), 'use': use, 'trade_policy': 'free', 'status': 'proposed'}
        if family in ['ore','wood','herb','fish','fibre']:
            seconds, xp = idle_action(i, 10, skill)
            row.update({'source': {'type': 'gather', 'skill': skill, 'level': level}, 'base_action_seconds': seconds, 'xp_per_action': xp, 'output_per_action': 1})

        elif family in ['gem','hide']:
            row['source'] = {'type': 'combat_loot', 'tier': t, 'ranks': ['normal', 'elite', 'boss'], 'boss_bonus_quantity': 2}
        else:
            inputs = {
                'bar': [(rid('ore',i),3)],
                'food': [(rid('fish',i),1)], 'potion': [(rid('herb',i),3)],
            }[family]
            method = 'idle_production' if family in ['food','potion'] else 'instant'
            seconds, xp = idle_action(i, 15, skill)
            # Smelting is the direct ore-to-bar progression action. It is
            # instant but awards Smelting XP; other instant production stays
            # XP-neutral and learns through its separate idle training.
            skill_xp = xp if method == 'idle_production' or family == 'bar' else 0
            r = recipe(row['id'], skill, level, inputs, method, skill_xp)
            row['source'] = {'type': 'recipe', 'recipe_id': r}
            if method == 'idle_production': row['base_action_seconds'] = seconds
        if family == 'food': row['effect'] = {'type': 'restore_health', 'amount': 150+150*t}  # HP scale of the 2026-12-08 combat spec (1,200 HP at level 1)
        if family == 'potion':
            # Potion 02 is the canonical direct-health potion. Direct-health
            # consumables use the same automatic threshold path as food;
            # every other potion remains a timed manual buff for a later slice.
            if i == 1:
                row['effect'] = {'type': 'restore_health', 'amount': 450}
            else:
                row['effect'] = {'type': ['attack_bonus','defence_bonus','gather_yield_bonus','healing_bonus'][i%4], 'percent': round(1+t*0.2,1), 'duration_seconds': 1800, 'stacking': 'highest_only_per_effect'}
        resources.append(row)

training = []
for i, level in enumerate(LEVELS):
    for skill, family in [('crafting','bar'),('enhancing','herb')]:
        seconds, xp = idle_action(i, 20, skill)
        training.append({'id': f'train_{skill}_{i+1:02}', 'skill': skill, 'required_level': level, 'input_item': rid(family,i), 'input_quantity': 1, 'base_action_seconds': seconds, 'xp_per_action': xp, 'uses_primary_action_slot': True, 'status': 'proposed'})
save('training', training)

# Starweaving: an idle skill whose study actions grant permanent, capped bonuses to other idle-trained skills.
# Three constellations at level 1, then one per later milestone. All numbers are proposals.
GATHERING = ['mining', 'woodcutting', 'fishing', 'herbalism']
EFFECT_CYCLE = {'gathering': ['yield', 'speed', 'xp'], 'production': ['speed', 'xp'], 'combat': ['xp', 'speed']}
GATHER_OFFSET = {'mining': 0, 'woodcutting': 1, 'fishing': 2, 'herbalism': 0}
TARGETS = ['mining', 'woodcutting', 'fishing'] + [['herbalism', 'cooking', 'alchemy', 'crafting', 'enhancing', 'combat', 'mining', 'woodcutting', 'fishing'][k % 9] for k in range(25)]
BONUS_CAP_PERCENT = 25
constellations, seen = [], Counter()
for k, (name, target) in enumerate(zip(CONSTELLATIONS, TARGETS)):
    t = 0 if k < 3 else k - 2
    group = 'gathering' if target in GATHERING else 'combat' if target == 'combat' else 'production'
    cycle = EFFECT_CYCLE[group]
    effect = cycle[(seen[target] + GATHER_OFFSET.get(target, 0)) % len(cycle)]
    seen[target] += 1
    constellations.append({'id': f'const_{k+1:02}', 'name': name, 'tier': t+1, 'required_level': LEVELS[t], 'target_skill': target, 'effect': effect, 'per_rank_percent': round(1 + 0.08*k, 1), 'ranks': 5, 'cycles_per_rank': 120 + 40*t, 'base_action_seconds': idle_action(t, 30, 'starweaving')[0], 'xp_per_action': idle_action(t, 30, 'starweaving')[1], 'uses_primary_action_slot': True, 'bonus_permanent': True, 'status': 'proposed'})
save('constellations', {'status': 'proposed', 'bonus_cap_percent_per_skill_effect': BONUS_CAP_PERCENT, 'effects': {'yield': 'extra output per gathering cycle, carried fractionally so no randomness is involved', 'speed': 'shorter action cycle: seconds x (1 - bonus)', 'xp': 'more skill XP per cycle: XP x (1 + bonus)'}, 'rules': ['Bonuses apply only to idle training actions, never to instant crafting or enhancing rolls, item caps, attempts, or probabilities.', 'A running action keeps the bonuses it started with; new ranks apply from the next start.', 'Rank progress comes from completed study cycles of that constellation and is never lost.'], 'constellations': constellations})

# Weapon stat lines (decision 68, docs/gameplay/WEAPON_STATS.md). Each weapon
# has a base line of its channel's flat attack. Monster drops additionally use
# their normal/elite/boss rank to select a smaller visible modifier budget;
# crafted and shop equipment retain their fixed tier maximum. Maxima run from
# the tier-1 to the tier-20 value along a curve that is steep in the low tiers
# and flatter later (TIER_GROWTH_SHAPE, decision 75), so a tier-4 item is
# clearly stronger than tier 1; the minimum is WEAPON_FLOOR of the maximum. A line's quality band is rolled first, then a position inside it.
WEAPON_FLOOR = 0.75
WEAPON_BANDS = [('grey', 0.25, 0.00, 0.25), ('white', 0.60, 0.25, 0.75), ('blue', 0.12, 0.75, 0.95), ('gold', 0.03, 0.95, 1.00)]
def weapon_lines(t):
    return (1, 2) if t <= 3 else (1, 3) if t <= 7 else (1, 4) if t <= 11 else (2, 4) if t <= 15 else (2, 5) if t <= 19 else (2, 6)
# id: (label, weight, tier-1 maximum, tier-20 maximum, unit)
WEAPON_OFFENSE = {
    'flatAttack': ('Flat Attack', 17, 3, 60, 'flat'),
    'flatWeaponAttack': ('Flat {channel} Attack', 17, 4, 80, 'flat'),
    'penetration': ('{penetration} Penetration', 15, 1, 12, 'percent'),
    'accuracy': ('Accuracy', 13, 3, 20, 'flat'),
    'attackPercent': ('Attack', 10, 2, 10, 'percent'),
    'damagePercent': ('{damage} Damage', 8, 2, 10, 'percent'),
    'attackSpeed': ('Attack Speed', 7, 1, 8, 'percent'),
    'critChance': ('Crit Chance', 5, 1, 6, 'percent'),
    'critDamage': ('Crit Damage', 4, 4, 30, 'percent'),
    'lifesteal': ('Lifesteal', 2, 0.5, 4, 'percent'),
    'bossDamage': ('Boss Damage', 1, 3, 20, 'percent'),
}
WEAPON_BASE = (8, 230)
WEAPON_ATTRIBUTE = (3, 16)
WEAPON_TYPES = {
    'sword': {'combat_weapon': 'heavy_melee', 'channel': 'Melee', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 1.0, 'attributes': {'strength': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {}},
    'axe': {'combat_weapon': 'heavy_melee', 'channel': 'Melee', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 1.15, 'attributes': {'strength': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {'critDamage': 2, 'attackSpeed': 0.5}},
    'dagger': {'combat_weapon': 'dagger_light', 'channel': 'Melee', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 0.9, 'attributes': {'agility': 60, 'strength': 20, 'luck': 20}, 'weight_multipliers': {'attackSpeed': 2, 'critChance': 2}},
    'bow': {'combat_weapon': 'ranged', 'channel': 'Ranged', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 1.0, 'attributes': {'dexterity': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {'accuracy': 1.5, 'critChance': 1.5}},
    'staff': {'combat_weapon': 'magic', 'channel': 'Magic', 'penetration': 'Magic', 'damage': 'Magic', 'base_multiplier': 1.0, 'attributes': {'intelligence': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {'penetration': 1.5, 'damagePercent': 1.5}},
}
# 1.0 would be plain geometric growth (decision 68); 0.5 front-loads it: a
# tier-4 sword's base attack is 22-29 rather than 10-13, tiers 1 and 20 stay.
TIER_GROWTH_SHAPE = 0.5
def weapon_max(t, low, high):
    return low * (high / low) ** (((t - 1) / (TIERS - 1)) ** TIER_GROWTH_SHAPE)
def weapon_range(maximum, unit):
    if unit == 'flat':
        top = max(1, round(maximum))
        return max(1, round(top * WEAPON_FLOOR)), top
    top = round(maximum, 1)
    return round(top * WEAPON_FLOOR, 1), top
weapon_tiers = []
for i, level in enumerate(LEVELS):
    t = i + 1
    attribute_lines, offense_lines = weapon_lines(t)
    base = {kind: dict(zip(('min', 'max'), weapon_range(weapon_max(t, *WEAPON_BASE) * spec['base_multiplier'], 'flat'))) for kind, spec in WEAPON_TYPES.items()}
    attribute = dict(zip(('min', 'max'), weapon_range(weapon_max(t, *WEAPON_ATTRIBUTE), 'flat')))
    offense = {stat: dict(zip(('min', 'max'), weapon_range(weapon_max(t, low, high), unit))) for stat, (_, _, low, high, unit) in WEAPON_OFFENSE.items()}
    weapon_tiers.append({'tier': t, 'level': level, 'attribute_lines': attribute_lines, 'offense_lines': offense_lines, 'base': base, 'attribute': attribute, 'offense': offense})
save('weapon_stats', {
    'status': 'proposed',
    'version': 'weapon-lines-2026-12-15-steep',
    'floor': WEAPON_FLOOR,
    'bands': [{'id': band, 'chance': chance, 'from': low, 'to': high} for band, chance, low, high in WEAPON_BANDS],
    'rules': [
        'Every weapon has one base attack line. Monster-drop modifier counts depend on both its rolled tier and its normal/elite/boss source rank; crafted and shop equipment use their explicit fixed profile.',
        'The tier fixes modifier capacity and value ranges; a monster source rank selects how much of that capacity is used. Which stat each modifier gets and its value are random.',
        'A weapon never has the same attribute or offense stat twice. Weapons never roll defense stats, Vitality or Wisdom.',
        'A line first rolls its quality band, then a uniform position inside the band; value = min + (max - min) x position, rounded to a whole number (flat) or one decimal (percent).',
        'Rolled values are final; the colour shown is the rolled band.',
    ],
    'offense_stats': [{'id': stat, 'label': label, 'weight': weight, 'unit': unit} for stat, (label, weight, _, _, unit) in WEAPON_OFFENSE.items()],
    'types': WEAPON_TYPES,
    'tiers': weapon_tiers,
})

# Armour and amulet stat lines (decision 69, docs/gameplay/ARMOUR_STATS.md).
# They roll exactly like weapons (same floor and bands): a base line, then the
# attribute and bonus lines their tier fixes. Armour's base line is Flat
# Defense; a full set's base defense is sized from the mitigation constant K
# of the zone matching its tier, so a set cuts damage taken by about 8% (tier
# 1) to 16% (tier 20) before its other lines. Amulets have a Flat Max HP base
# line and draw bonus lines from both the defense and the weapon offense pool
# at half value.
ZONE_K = []
for monster in json.load(open(DATA / 'monsters.json'))['monsters']:
    if monster['zone_k'] not in ZONE_K:
        ZONE_K.append(monster['zone_k'])
ZONE_K.sort()
def zone_k(t):
    position = (t - 1) * (len(ZONE_K) - 1) / (TIERS - 1)
    low = int(position)
    high = min(low + 1, len(ZONE_K) - 1)
    return ZONE_K[low] * (ZONE_K[high] / ZONE_K[low]) ** (position - low)
def armour_set_defense(t, level):
    cut = 0.08 + 0.08 * (t - 1) / (TIERS - 1)
    return cut / (1 - cut) * (zone_k(t) + 100 + level) / 0.86
ARMOUR_SLOTS = {
    'shield': {'share': 8, 'weight_multipliers': {'flatDefense': 1.5, 'damageReduction': 1.5}},
    'helm': {'share': 4, 'weight_multipliers': {'magicResistance': 1.5, 'critResistance': 1.5}},
    'chest': {'share': 9, 'weight_multipliers': {'flatMaxHP': 1.5, 'maxHPPercent': 1.5}},
    'legs': {'share': 6, 'weight_multipliers': {'flatMaxHP': 1.3, 'flatDefense': 1.3}},
    'gloves': {'share': 3, 'weight_multipliers': {'evasion': 1.5}},
    'boots': {'share': 4, 'weight_multipliers': {'evasion': 2}},
}
ARMOUR_SHARE = sum(slot['share'] for slot in ARMOUR_SLOTS.values())
ARMOUR_ATTRIBUTES = {'vitality': 60, 'agility': 20, 'wisdom': 20}
AMULET_ATTRIBUTES = {name: 1 for name in ['strength', 'agility', 'dexterity', 'intelligence', 'vitality', 'wisdom', 'luck']}
AMULET_SCALE = 0.5
AMULET_BASE = (30, 600)
ACCESSORY_SCALE = {'ring': 0.32, 'earring': 0.28}
ACCESSORY_BASE = {'ring': (12, 240), 'earring': (15, 300)}
ACCESSORY_ATTRIBUTES = {'luck': 45, 'agility': 30, 'dexterity': 25}
ACCESSORY_OFFENSE = {
    key: WEAPON_OFFENSE[key] for key in ['attackPercent', 'accuracy', 'critChance', 'critDamage', 'attackSpeed']
}

def armour_lines(t):
    # Capacity must accommodate the boss modifier budget at each tier band.
    return (1, 1) if t <= 3 else (1, 2) if t <= 7 else (1, 3) if t <= 11 else (2, 3) if t <= 15 else (2, 4)
def amulet_lines(t):
    return (1, 2) if t <= 3 else (1, 3) if t <= 11 else (2, 3) if t <= 15 else (2, 4) if t <= 19 else (2, 5)
def accessory_lines(t):
    return (1, 2) if t <= 3 else (1, 3) if t <= 11 else (2, 3) if t <= 15 else (2, 4) if t <= 19 else (2, 5)
# id: (label, weight, tier-1 maximum, tier-20 maximum, unit). None maxima for
# Flat Defense and Magic Resistance follow the set's base defense instead.
ARMOUR_DEFENSE = {
    'flatMaxHP': ('Flat Max HP', 18, 20, 600, 'flat'),
    'flatDefense': ('Flat Defense', 17, None, 0.12, 'flat'),
    'magicResistance': ('Magic Resistance', 15, None, 0.18, 'flat'),
    'maxHPPercent': ('Max HP', 10, 2, 10, 'percent'),
    'evasion': ('Evasion', 9, 1, 6, 'percent'),
    'critResistance': ('Crit Resistance', 6, 2, 12, 'percent'),
    'healingReceived': ('Healing Received', 4, 3, 15, 'percent'),
    'damageReduction': ('Damage Reduction', 2, 1, 6, 'percent'),
}
ACCESSORY_DEFENSE = {
    key: ARMOUR_DEFENSE[key] for key in ['maxHPPercent', 'healingReceived', 'magicResistance', 'critResistance']
}
# Amulet offense lines cannot name a channel: they apply to whichever weapon
# is equipped.
AMULET_OFFENSE_LABELS = {'flatWeaponAttack': 'Flat Weapon Attack', 'penetration': 'Penetration', 'damagePercent': 'Damage'}
def armour_defense_max(stat, t, set_defense):
    _, _, low, high, _ = ARMOUR_DEFENSE[stat]
    return set_defense * high if low is None else weapon_max(t, low, high)
def span(low_high):
    return dict(zip(('min', 'max'), low_high))
armour_tiers = []
for i, level in enumerate(LEVELS):
    t = i + 1
    set_defense = armour_set_defense(t, level)
    a_attr, a_def = armour_lines(t)
    m_attr, m_bonus = amulet_lines(t)
    x_attr, x_bonus = accessory_lines(t)
    armour_tiers.append({
        'tier': t, 'level': level, 'zone_k': round(zone_k(t)), 'set_defense_max': round(set_defense),
        'armour_lines': {'attribute': a_attr, 'defense': a_def},
        'amulet_lines': {'attribute': m_attr, 'bonus': m_bonus},
        'accessory_lines': {'attribute': x_attr, 'bonus': x_bonus},
        'base': {**{slot: span(weapon_range(set_defense * spec['share'] / ARMOUR_SHARE, 'flat')) for slot, spec in ARMOUR_SLOTS.items()},
                 'amulet': span(weapon_range(weapon_max(t, *AMULET_BASE), 'flat')),
                 **{kind: span(weapon_range(weapon_max(t, *ACCESSORY_BASE[kind]), 'flat')) for kind in ACCESSORY_SCALE}},
        'attribute': weapon_tiers[i]['attribute'],
        'defense': {stat: span(weapon_range(armour_defense_max(stat, t, set_defense), spec[4])) for stat, spec in ARMOUR_DEFENSE.items()},
        'amulet_defense': {stat: span(weapon_range(armour_defense_max(stat, t, set_defense) * AMULET_SCALE, spec[4])) for stat, spec in ARMOUR_DEFENSE.items()},
        'amulet_offense': {stat: span(weapon_range(weapon_max(t, spec[2], spec[3]) * AMULET_SCALE, spec[4])) for stat, spec in WEAPON_OFFENSE.items()},
        'accessory_defense': {kind: {stat: span(weapon_range(armour_defense_max(stat, t, set_defense) * ACCESSORY_SCALE[kind], spec[4])) for stat, spec in ACCESSORY_DEFENSE.items()} for kind in ACCESSORY_SCALE},
        'accessory_offense': {kind: {stat: span(weapon_range(weapon_max(t, spec[2], spec[3]) * ACCESSORY_SCALE[kind], spec[4])) for stat, spec in ACCESSORY_OFFENSE.items()} for kind in ACCESSORY_SCALE},
    })
save('armour_stats', {
    'status': 'proposed',
    'version': 'armour-lines-2026-12-15-steep',
    'floor': WEAPON_FLOOR,
    'bands': [{'id': band, 'chance': chance, 'from': low, 'to': high} for band, chance, low, high in WEAPON_BANDS],
    'rules': [
        'Armour and amulets roll like weapons, whatever their source: a base line, then the attribute and bonus lines the tier fixes, with random stats and values.',
        'Armour (shield, helm, chest, legs, gloves, boots) has a Flat Defense base line and rolls only defense lines; attribute lines are Vitality, Agility or Wisdom.',
        'An amulet has a Flat Max HP base line; its bonus lines come from the defense and weapon offense pools together, at half value, and its attribute lines can be any attribute.',
        'Rings and the earring pair have channel-neutral accessory pools: Attack %, Accuracy, Critical Chance, Critical Damage, Attack Speed, Luck/Agility/Dexterity, and lower-weight utility defense. They never roll channel-specific attack, damage or penetration.',
        'An item never has the same attribute or bonus stat twice. Values roll from 75% to 100% of the maximum with the weapon quality bands.',
        "Amulet offense lines apply to the equipped weapon's channel. Healing Received raises every heal during Combat.",
    ],
    'defense_stats': [{'id': stat, 'label': label, 'weight': weight, 'unit': unit} for stat, (label, weight, _, _, unit) in ARMOUR_DEFENSE.items()],
    'amulet_offense_stats': [{'id': stat, 'label': AMULET_OFFENSE_LABELS.get(stat, label), 'weight': weight, 'unit': unit} for stat, (label, weight, _, _, unit) in WEAPON_OFFENSE.items()],
    'accessory_offense_stats': [{'id': stat, 'label': label, 'weight': weight, 'unit': unit} for stat, (label, weight, _, _, unit) in ACCESSORY_OFFENSE.items()],
    'accessory_defense_stats': [{'id': stat, 'label': label, 'weight': weight, 'unit': unit} for stat, (label, weight, _, _, unit) in ACCESSORY_DEFENSE.items()],
    'slots': {**{slot: {'base_stat': 'flatDefense', 'base_label': 'Flat Defense', 'attributes': ARMOUR_ATTRIBUTES, 'weight_multipliers': spec['weight_multipliers']} for slot, spec in ARMOUR_SLOTS.items()},
              'amulet': {'base_stat': 'flatMaxHP', 'base_label': 'Flat Max HP', 'attributes': AMULET_ATTRIBUTES, 'weight_multipliers': {}},
              **{kind: {'base_stat': 'flatMaxHP', 'base_label': 'Flat Max HP', 'attributes': ACCESSORY_ATTRIBUTES, 'weight_multipliers': {}} for kind in ACCESSORY_SCALE}},
    'tiers': armour_tiers,
})

equipment = []
types = [('sword','attack',12),('axe','attack',14),('dagger','attack',10),('bow','attack',12),('staff','magic',12),('shield','defence',10),('helm','defence',6),('chest','defence',12),('legs','defence',8),('gloves','defence',4),('boots','defence',5),('amulet','magic',6),('ring','utility',4),('earring','utility',4)]
for i, level in enumerate(LEVELS):
    t=i+1
    for kind, stat, scale in types:
        material = WOOD[i] if kind in ['bow','staff'] else GEM[i] if kind in ['amulet','ring','earring'] else ORE[i]
        item_id=f'gear_{kind}_{t:02}'
        cap=scale*t
        inputs = [(rid('bar',i),3),(rid('wood',i),1)]
        if kind in ['bow','staff']: inputs=[(rid('wood',i),3),(rid('fibre',i),1)]
        elif kind in ['helm','chest','legs','gloves','boots']: inputs=[(rid('bar',i),3),(rid('hide',i),1)]
        elif kind in ['amulet','ring','earring']: inputs=[(rid('gem',i),1),(rid('bar',i),1)]
        # Field Gear is automatically known at its required Crafting level.
        # Blueprint gates begin after the early Field Gear window (tiers 1–6).
        gated = t>=7 and (t%3==0 or kind in ['staff','amulet','ring','earring'])
        unlock={'type':'boss_blueprint','boss_id':f'boss_{t-1:02}','roll_policy':'use_boss_shared_blueprint_pool'} if gated else {'type':'skill_level'}
        recipe_id=recipe(item_id,'crafting',level,inputs,unlock=unlock)
        if kind in WEAPON_TYPES:
            stat = 'attack' if kind != 'staff' else 'magic'
            low, high = weapon_tiers[i]['base'][kind]['min'], weapon_tiers[i]['base'][kind]['max']
        else:
            stat = 'defence' if kind not in ['amulet','ring','earring'] else 'max_hp'
            low, high = armour_tiers[i]['base'][kind]['min'], armour_tiers[i]['base'][kind]['max']
        equipment.append({'id':item_id,'equipment_code':f'EQ-T{t:02}-{kind.upper()}-BASE','name':f'{material} {kind.title()}','tier':t,'slot':kind,'equip_skill':'combat','equip_level':{3:24,4:28,5:32,6:37}.get(t,level),'primary_stat':stat,'initial_min':low,'initial_max':high,'absolute_cap':high,'stat_rules':'weapon_stats' if kind in WEAPON_TYPES else 'armour_stats','roll_floor':WEAPON_FLOOR,'enhancement_attempts':3+i//6,'enhancement_skill_required':level,'enhancement_material':rid('gem',i),'enhancement_material_quantity':1,'trade_policy':'seal_eligible_bound' if t>=15 else 'free','source':{'type':'recipe','recipe_id':recipe_id},'status':'proposed'})
    kind,stat,scale=types[i%5]
    low, high = weapon_tiers[i]['base'][kind]['min'], weapon_tiers[i]['base'][kind]['max']
    equipment.append({'id':f'hidden_{t:02}','equipment_code':f'EQ-T{t:02}-HIDDEN-{kind.upper()}','name':HIDDEN[i],'tier':t,'slot':kind,'equip_skill':'combat','equip_level':level,'primary_stat':stat,'initial_min':low,'initial_max':high,'absolute_cap':high,'stat_rules':'weapon_stats','roll_floor':0.93 if t>=19 else WEAPON_FLOOR,'enhancement_attempts':4+i//6,'enhancement_skill_required':level,'enhancement_material':rid('gem',i),'enhancement_material_quantity':2,'trade_policy':'seal_eligible_bound','source':{'type':'hidden_boss_drop','boss_id':f'boss_{t:02}'},'status':'proposed'})

# First-region monster-only gear: the documented 19-template catalogue.
# Equipment is concentrated on elites and bosses; the remaining normal targets
# retain their independent gold/resource profiles without equipment.
# Hearthmeadow drops span tiers 1-4 (decision 74). An item's required level is
# fixed per template and does not follow its tier: each drop rolls its tier
# from a small range, the higher tier rarer, so a low-level item can rarely
# come out a better tier. Required level is checked when equipping: a weapon
# against the attribute it trains, other gear against the character's highest
# combat attribute.
HEARTHMEADOW_TIER_WEIGHTS = {
    'normal': [{'tier': 1, 'weight': 80}, {'tier': 2, 'weight': 20}],
    'elite': [{'tier': 2, 'weight': 80}, {'tier': 3, 'weight': 20}],
    'boss': [{'tier': 3, 'weight': 80}, {'tier': 4, 'weight': 20}],
}
HEARTHMEADOW_MONSTER_DROPS = [
    ('hearthmeadow_normal_04_thornback_boar', [('Boarhide Leggings', 'legs', 1)]),
    ('hearthmeadow_normal_05_copper_beetle', [('Carapace Buckler', 'shield', 3)]),
    ('hearthmeadow_normal_07_willow_rootlurker', [('Rootlurker Grips', 'gloves', 5)]),
    ('hearthmeadow_normal_11_young_drakelet', [('Drakelet Scale Cap', 'helm', 8)]),
    ('hearthmeadow_elite_01_thornroot_treant', [('Thornroot Staff', 'staff', 12), ('Treantbark Coat', 'chest', 8)]),
    ('hearthmeadow_elite_02_briarclaw_matriarch', [("Matriarch's Bow", 'bow', 12), ('Briarstep Shoes', 'boots', 10)]),
    ('hearthmeadow_elite_03_copperhorn_charger', [('Copperhorn Blade', 'sword', 12), ('Chargerhide Gauntlets', 'gloves', 15)]),
    ('hearthmeadow_elite_04_old_well_warden', [('Wellwarden Bulwark', 'shield', 18), ('Deepwell Boots', 'boots', 16)]),
    ('hearthmeadow_boss_01_mossback_the_pantry_thief', [('Mossback Hood', 'helm', 15), ('Stolen Apron', 'chest', 18), ("Pantry Thief's Locket", 'amulet', 20), ("Mossback's Gilded Earrings", 'earring', 20)]),
    ('hearthmeadow_boss_02_bramblehorn', [('Bramblehorn Greaves', 'legs', 22), ('Antlered Ring', 'ring', 25), ('Heartbriar Charm', 'amulet', 25)]),
]
for monster_id, item_specs in HEARTHMEADOW_MONSTER_DROPS:
    # Keep every drop template visibly tied to the complete monster slug,
    # not merely the final token of a multi-word Hearthmeadow name.
    slug = monster_id.split('_', 3)[-1]
    rank = 'boss' if '_boss_' in monster_id else 'elite' if '_elite_' in monster_id else 'normal'
    tier_weights = HEARTHMEADOW_TIER_WEIGHTS[rank]
    low_tier, high_tier = tier_weights[0]['tier'], tier_weights[-1]['tier']
    for n, (item_name, kind, level) in enumerate(item_specs):
        if kind in WEAPON_TYPES:
            low, high = weapon_tiers[low_tier-1]['base'][kind]['min'], weapon_tiers[high_tier-1]['base'][kind]['max']
        else:
            low, high = armour_tiers[low_tier-1]['base'][kind]['min'], armour_tiers[high_tier-1]['base'][kind]['max']
        stat = 'attack' if kind in WEAPON_TYPES else 'max_hp' if kind in ['amulet', 'ring', 'earring'] else 'defence'
        floor = {'normal': WEAPON_FLOOR, 'elite': 0.82, 'boss': 0.88}[rank]
        equipment.append({'id':f'gear_hearthmeadow_{slug}_{n+1:02}','equipment_code':f'EQ-T{low_tier:02}-HM-{slug.upper().replace("_", "-")}-{n+1:02}','name':item_name,'tier':low_tier,'tier_weights':tier_weights,'line_rank':rank,'slot':kind,'equip_skill':'combat','equip_level':level,'primary_stat':stat,'initial_min':low,'initial_max':high,'absolute_cap':high,'stat_rules':'weapon_stats' if kind in WEAPON_TYPES else 'armour_stats','roll_floor':floor,'enhancement_attempts':3,'enhancement_skill_required':1,'enhancement_material':'gem_01','enhancement_material_quantity':1,'trade_policy':'free','source':{'type':'monster_drop','monster_id':monster_id},'status':'implemented_first_region'})

# Full encounter gear catalogue.  Each zone deliberately has only four normal
# targets, all four elites, and both bosses carrying gear (4 / 8 / 7 templates).
# This makes ordinary monsters primarily resource targets while predictable
# elite/boss targets own the stronger progression path.  The twelve combat
# zones span the twenty content tiers; the final two zones expose tiers 19-20.
MONSTER_CATALOG = json.load(open(DATA / 'monsters.json'))['monsters']
ZONE_TIERS = {
    'hearthmeadow': (1, 1), 'ironroot_quarry': (2, 2), 'tideglass_coast': (3, 4),
    'thornwatch_marsh': (5, 6), 'sunken_archive': (7, 8), 'stormpeak_range': (9, 10),
    'obsidian_foundry': (11, 12), 'moonveil_necropolis': (13, 14), 'verdant_expanse': (15, 16),
    'crystal_rift': (17, 18), 'voidborne_citadel': (19, 19), 'astral_wastes': (19, 20),
}
ZONE_CODE = {zone: ''.join(word[0] for word in zone.split('_')).upper() for zone in ZONE_TIERS}
DROP_SLOTS = {
    'normal': [('legs',), ('shield',), ('gloves',), ('helm',)],
    'elite': [('staff', 'chest'), ('bow', 'boots'), ('sword', 'gloves'), ('dagger', 'shield')],
    'boss': [('sword', 'chest', 'amulet', 'earring'), ('axe', 'legs', 'ring')],
}

# Decisions 118 and 120: every zone's gear is named after, and drops only
# from, the monster that carries it (like Hearthmeadow). Names live in
# zone_content.py in DROP_SLOTS order.
PER_MONSTER_ZONES = set(zone_content.ZONE_GEAR_NAMES)
NAMED_ZONE_GEAR = {}
for _zone_id, _names in zone_content.ZONE_GEAR_NAMES.items():
    _ids = [f"gear_{_zone_id}_{rank}_{ordinal:02}_{item:02}"
            for rank, groups in DROP_SLOTS.items()
            for ordinal, group in enumerate(groups, start=1)
            for item in range(1, len(group) + 1)]
    assert len(_ids) == len(_names), _zone_id
    NAMED_ZONE_GEAR.update(zip(_ids, _names))

def monster_template(zone_id, monster, ordinal, item_ordinal, kind, tier, floor):
    if kind in WEAPON_TYPES:
        low, high = weapon_tiers[tier-1]['base'][kind]['min'], weapon_tiers[tier-1]['base'][kind]['max']
        stat, rules = 'attack', 'weapon_stats'
    else:
        low, high = armour_tiers[tier-1]['base'][kind]['min'], armour_tiers[tier-1]['base'][kind]['max']
        stat, rules = ('max_hp' if kind in ['amulet', 'ring', 'earring'] else 'defence'), 'armour_stats'
    rank = monster['rank']
    template_id = f"gear_{zone_id}_{rank}_{ordinal:02}_{item_ordinal:02}"
    source = {'type': 'zone_rank_drop', 'zone_id': zone_id, 'rank': rank}
    if zone_id in PER_MONSTER_ZONES:
        source['monster_id'] = monster['monster_id']
    return {
        'id': template_id,
        'equipment_code': f"EQ-T{tier:02}-{ZONE_CODE[zone_id]}-{rank[0].upper()}{ordinal:02}-{item_ordinal:02}",
        'name': NAMED_ZONE_GEAR.get(template_id, f"Tier {tier} {kind.title()} Placeholder {ZONE_CODE[zone_id]} {rank.title()} {ordinal}-{item_ordinal}"),
        'tier': tier, 'line_rank': rank, 'slot': kind, 'equip_skill': 'combat', 'equip_level': LEVELS[tier-1],
        'primary_stat': stat, 'initial_min': low, 'initial_max': high, 'absolute_cap': high,
        'stat_rules': rules, 'roll_floor': floor, 'enhancement_attempts': 3+(tier-1)//6,
        'enhancement_skill_required': LEVELS[tier-1], 'enhancement_material': rid('gem', tier-1),
        'enhancement_material_quantity': 2 if rank == 'boss' else 1,
        'trade_policy': 'seal_eligible_bound' if tier >= 15 else 'free',
        'source': source,
        'status': 'proposed_full_catalogue',
    }

zone_monsters = {}
for monster in MONSTER_CATALOG:
    zone_monsters.setdefault(monster['zone_id'], []).append(monster)
for zone_id, entries in zone_monsters.items():
    if zone_id == 'hearthmeadow':
        continue # Preserves the reviewed named 19-template first-region set above.
    low_tier, high_tier = ZONE_TIERS[zone_id]
    rank_entries = {rank: [m for m in entries if m['rank'] == rank] for rank in DROP_SLOTS}
    for rank, targets in DROP_SLOTS.items():
        for ordinal, slot_group in enumerate(targets, start=1):
            monster = rank_entries[rank][ordinal-1]
            tier = low_tier if rank == 'normal' else high_tier
            floor = {'normal': WEAPON_FLOOR, 'elite': 0.82, 'boss': 0.88}[rank]
            # Endgame bosses and their weapon unique are stronger through a
            # documented, bounded floor rather than extra hidden line rules.
            if high_tier >= 19 and rank == 'boss':
                floor = 0.90
            for item_ordinal, kind in enumerate(slot_group, start=1):
                item_floor = 0.94 if high_tier >= 19 and rank == 'boss' and kind in WEAPON_TYPES else floor
                equipment.append(monster_template(zone_id, monster, ordinal, item_ordinal, kind, tier, item_floor))

bosses=[]
for i, level in enumerate(LEVELS):
    t=i+1
    blueprints=[r['id'] for r in recipes if r['unlock'].get('boss_id')==f'boss_{t:02}']
    bosses.append({'id':f'boss_{t:02}','name':BOSS_NAMES[i],'combat_level':level,'minimum_combat_level':level,'region':home_region(t),'theme':['A stolen household treasure conceals an older oath.','A local guardian has forgotten the people it protects.','An ancient pact resurfaces through ordinary livelihoods.'][i%3],'material_cache':[{'item_id':rid('gem',i),'quantity':1},{'item_id':rid('hide',i),'quantity':2},{'item_id':rid('ore',i),'quantity':3}],'hidden_drop':{'item_id':f'hidden_{t:02}','probability_per_eligible_clear':0.005,'pity':None},'blueprint_pool':blueprints,'blueprint_roll':{'probability_any':0.05 if blueprints else 0,'selection':'uniform_one_from_pool'},'status':'proposed'})

schedule=[]
for slot in range(36):
    minute=slot*40
    # Day offset rotates ALL slots, so the same level is not always tied to the same clock time.
    idx=slot%TIERS
    schedule.append({'slot':slot+1,'spawn_utc':f'{minute//60:02}:{minute%60:02}','day_zero_boss_id':f'boss_{idx+1:02}','daily_boss_index_formula':f'(({slot} + day_index) % {TIERS}) + 1','entry_window_minutes':20,'resolution_minutes_after_spawn':25,'status':'proposed'})

def generic_loot(tier, rank, equipment_drops):
    resource_tier = tier - 1
    gold = {'normal': (2*tier, 4*tier), 'elite': (6*tier, 10*tier), 'boss': (15*tier, 25*tier)}[rank]
    hide = {'normal': (0.35, 1, 1), 'elite': (0.65, 1, 2), 'boss': (1.0, 2, 3)}[rank]
    drops = [
        {'item': rid('hide', resource_tier), 'chance': hide[0], 'min': hide[1], 'max': hide[2]},
        {'item': rid('ore', resource_tier), 'chance': 0.30 if rank == 'normal' else 0.55, 'min': 1, 'max': 1 if rank == 'normal' else 2},
    ]
    if rank != 'normal':
        drops.append({'item': rid('gem', resource_tier), 'chance': 0.25 if rank == 'elite' else 0.75, 'min': 1, 'max': 1 if rank == 'elite' else 2})
    return {'gold': {'min': gold[0], 'max': gold[1]}, 'drops': drops, **({'equipment_drops': equipment_drops} if equipment_drops else {})}

# Zone boss challenges (decision 76). A zone's elites drop its Boss Sigil;
# spending one challenges a zone boss on demand. Each boss win always gives
# its sell-only trophy and only rarely equipment (bad-luck protection lives in
# boss_challenges.json). Hearthmeadow is the first zone with challenges.
# Decision 117: every challenge zone's elites drop its Sigil 20% of the time.
BOSS_SIGIL_CHANCE = 0.20
# Decision 117: Hearthmeadow is the first step of the other zones' gear curve.
# Later zones share one pooled table per rank, so a kill rolls the whole pool;
# Hearthmeadow keeps per-monster targets, so its per-template chances are set
# to give about the same per-kill odds as a tier-1 pool (normal 4%, elite
# ~28%, boss ~42%). Values are per gear template; accessories use half.
HEARTHMEADOW_GEAR_CHANCE = {
    'normal': 0.04,
    'elite': 0.15,
    'hearthmeadow_boss_01_mossback_the_pantry_thief': 0.17,
    'hearthmeadow_boss_02_bramblehorn': 0.25,
}
BOSS_CHALLENGE_ZONES = {
    'hearthmeadow': {
        'sigil': ('sigil_hearthmeadow', 'Hearthmeadow Boss Sigil'),
        'first_boss_id': 'hearthmeadow_boss_01_mossback_the_pantry_thief',
        'final_boss_id': 'hearthmeadow_boss_02_bramblehorn',
        'unlocks_zone_id': 'ironroot_quarry',
        'trophies': {
            'hearthmeadow_boss_01_mossback_the_pantry_thief': ('trophy_pilfered_pantry_hoard', 'Pilfered Pantry Hoard'),
            'hearthmeadow_boss_02_bramblehorn': ('trophy_bramblehorn_antler_shard', 'Bramblehorn Antler Shard'),
        },
    },
    'ironroot_quarry': {
        'sigil': ('sigil_ironroot_quarry', 'Ironroot Quarry Boss Sigil'),
        'first_boss_id': 'ironroot_quarry_boss_01_the_quarry_king',
        'final_boss_id': 'ironroot_quarry_boss_02_the_deep_maw',
        'unlocks_zone_id': 'tideglass_coast',
        'trophies': {
            'ironroot_quarry_boss_01_the_quarry_king': ('trophy_quarry_king_core', 'Quarry King Core'),
            'ironroot_quarry_boss_02_the_deep_maw': ('trophy_deep_maw_fang', 'Deep Maw Fang'),
        },
    },
    'tideglass_coast': {
        'sigil': ('sigil_tideglass_coast', 'Tideglass Coast Boss Sigil'),
        'first_boss_id': 'tideglass_coast_boss_01_the_salt_leviathan',
        'final_boss_id': 'tideglass_coast_boss_02_the_glass_reaper',
        'unlocks_zone_id': 'thornwatch_marsh',
        'trophies': {
            'tideglass_coast_boss_01_the_salt_leviathan': ('trophy_salt_leviathan_scale', 'Salt Leviathan Scale'),
            'tideglass_coast_boss_02_the_glass_reaper': ('trophy_glass_reaper_shard', 'Glass Reaper Shard'),
        },
    },
}
# Decisions 119-120: Thornwatch through Astral Wastes, each opened by the
# previous zone's final boss. Astral Wastes is the end of the chain.
for _zone_id, _unlocks, _trophy_names, _trophy_ids in zone_content.CHALLENGE_CHAIN:
    _first, _final = (f"{m['monster_id']}" for m in MONSTER_CATALOG if m['zone_id'] == _zone_id and m['rank'] == 'boss')
    BOSS_CHALLENGE_ZONES[_zone_id] = {
        'sigil': (f'sigil_{_zone_id}', f"{_zone_id.replace('_', ' ').title()} Boss Sigil"),
        'first_boss_id': _first, 'final_boss_id': _final, 'unlocks_zone_id': _unlocks,
        'trophies': {_first: (_trophy_ids[0], _trophy_names[0]), _final: (_trophy_ids[1], _trophy_names[1])},
    }
RAW_SELL_FAMILIES = ['ore', 'wood', 'herb', 'fish', 'gem', 'hide', 'fibre']
# Decision 127: the shop buys everything except Emblems (granted once, the
# only way to train Vitality, Wisdom and Luck). Raw materials pay 2 x tier;
# anything crafted pays CRAFT_VALUE_ADDED x its ingredients; dropped gear pays
# the crafted value of its tier and slot times its source rank; anything the
# shop also sells pays at most half its shop price (mirrors ad-backend
# basicShopItems), so buying to resell never makes gold.
CRAFT_VALUE_ADDED = 1.2
GEAR_RANK_SELL_WEIGHT = {'normal': 1.0, 'elite': 1.25, 'boss': 1.5}
SHOP_BUY_PRICES = {'potion_02': 10, 'gear_sword_01': 50, 'gear_bow_01': 50, 'gear_staff_01': 50, 'gear_helm_01': 30,
                   'gear_chest_01': 50, 'gear_legs_01': 40, 'gear_boots_01': 30, 'gear_shield_01': 40, 'gear_amulet_01': 60}
AETHER_DUST_SELL_PRICE = 1
TROPHY_SELL_FLOOR = {'first': 30, 'final': 40}


def round5(value):
    return max(5, int(5 * round(value / 5)))

monster_templates = {}
for template in equipment:
    if template['source']['type'] == 'monster_drop':
        monster_templates.setdefault(('monster', template['source']['monster_id']), []).append(template)
    elif template['source']['type'] == 'zone_rank_drop':
        monster_templates.setdefault(('zone_rank', template['source']['zone_id'], template['source']['rank']), []).append(template)
loot_tables = {
    'training_grounds_mock_loot': {'gold': {'min': 1, 'max': 3}, 'drops': [
        {'item': 'hide_01', 'chance': 1.0, 'min': 1, 'max': 1},
        {'item': 'ore_01', 'chance': 0.3, 'min': 1, 'max': 2},
        {'item': 'gem_01', 'chance': 0.05, 'min': 1, 'max': 1},
    ]},
}

# Hearthmeadow's Farm remains random-zone only. Normal monsters are not
# separately selectable, so their material identities must be visible in the
# encounter feed without becoming a fixed-monster farming exploit. The region
# covers tiers 1-3; tier-2 hide/gem ingredients come from elites, while bosses
# offer the tier-3 preview and materially larger bundles.
HEARTHMEADOW_LOOT = {
    'hearthmeadow_normal_01_mossrat': [('fish_01', .25, 1, 1), ('hide_01', .70, 1, 1)],
    'hearthmeadow_normal_02_thistle_sprite': [('herb_01', .65, 1, 1), ('herb_02', .35, 1, 1), ('fibre_01', .50, 1, 1)],
    'hearthmeadow_normal_03_pantry_imp': [('fish_01', .50, 1, 1), ('herb_01', .25, 1, 1), ('ore_01', .20, 1, 1)],
    'hearthmeadow_normal_04_thornback_boar': [('fish_01', .40, 1, 1), ('hide_01', .80, 1, 1), ('herb_01', .15, 1, 1)],
    'hearthmeadow_normal_05_copper_beetle': [('ore_01', .55, 1, 2), ('ore_02', .12, 1, 1), ('gem_01', .12, 1, 1)],
    'hearthmeadow_normal_06_lantern_moth': [('herb_02', .50, 1, 1), ('gem_01', .15, 1, 1), ('fibre_01', .40, 1, 1)],
    'hearthmeadow_normal_07_willow_rootlurker': [('wood_01', .65, 1, 1), ('wood_02', .15, 1, 1), ('fibre_01', .30, 1, 1)],
    'hearthmeadow_normal_08_hollow_wisp': [('gem_01', .35, 1, 1), ('gem_02', .06, 1, 1), ('herb_02', .15, 1, 1)],
    'hearthmeadow_normal_09_meadow_hare': [('hide_01', .75, 1, 1), ('fibre_01', .30, 1, 1), ('herb_01', .25, 1, 1)],
    'hearthmeadow_normal_10_barrow_crow': [('fibre_01', .25, 1, 1), ('gem_01', .15, 1, 1), ('hide_01', .20, 1, 1)],
    'hearthmeadow_normal_11_young_drakelet': [('hide_01', .50, 1, 1), ('gem_01', .15, 1, 1), ('ore_01', .25, 1, 1)],
    'hearthmeadow_normal_12_bramble_warden': [('wood_01', .35, 1, 1), ('herb_02', .40, 1, 1), ('fibre_01', .40, 1, 1)],
    'hearthmeadow_elite_01_thornroot_treant': [('wood_02', .65, 1, 2), ('fibre_02', .50, 1, 2), ('hide_02', .40, 1, 2)],
    'hearthmeadow_elite_02_briarclaw_matriarch': [('hide_02', .75, 1, 2), ('hide_01', .45, 1, 2), ('fibre_02', .30, 1, 1)],
    'hearthmeadow_elite_03_copperhorn_charger': [('ore_02', .70, 1, 2), ('gem_01', .35, 1, 1), ('hide_02', .35, 1, 2)],
    'hearthmeadow_elite_04_old_well_warden': [('gem_02', .40, 1, 1), ('gem_01', .50, 1, 2), ('herb_02', .70, 1, 2)],
    'hearthmeadow_boss_01_mossback_the_pantry_thief': [('fish_01', 1.0, 2, 3), ('herb_01', 1.0, 2, 3), ('herb_02', .75, 1, 2), ('hide_02', 1.0, 2, 3), ('gem_02', .75, 1, 2), ('hide_03', .20, 1, 1), ('gem_03', .12, 1, 1)],
    'hearthmeadow_boss_02_bramblehorn': [('wood_02', 1.0, 2, 3), ('fibre_02', .80, 1, 2), ('hide_02', 1.0, 2, 3), ('gem_02', .75, 1, 2), ('hide_03', .50, 1, 2), ('gem_03', .35, 1, 1)],
}
# Per-monster material tables (decisions 118 and 120): normals drop the zone
# tier with a rare next-tier item, elites and bosses the next tier up.
# Ironroot and Tideglass were authored entry by entry; zones 4-12 expand each
# monster's families with zone_content.expand_loot. Entries are (family, tier,
# chance, min, max). Gold stays on the generic per-tier curve.
ZONE_MONSTER_LOOT = dict(zone_content.EXPLICIT_LOOT)
for _zone_id in zone_content.ZONE_FAMILIES:
    ZONE_MONSTER_LOOT.update(zone_content.expand_loot(
        ZONE_TIERS[_zone_id], _zone_id, [m for m in MONSTER_CATALOG if m['zone_id'] == _zone_id]))
# Per-monster gear keeps each rank's expected items per kill equal to the
# shared pool it replaces (decision 118): an item's chance is the pool rate
# scaled by pool weight / this monster's weight (accessories weigh half).
def per_monster_equipment(templates, pool, rate):
    weight = lambda item: 0.5 if item['slot'] in ['amulet', 'ring', 'earring'] else 1.0
    scale = sum(weight(item) for item in pool) / sum(weight(item) for item in templates)
    return [{'template_id': item['id'], 'chance': round(rate * weight(item) * scale, 4)} for item in templates]

for monster in MONSTER_CATALOG:
    zone_id, rank = monster['zone_id'], monster['rank']
    tier = ZONE_TIERS[zone_id][0] if rank == 'normal' else ZONE_TIERS[zone_id][1]
    templates = monster_templates.get(('monster', monster['monster_id']), []) if zone_id == 'hearthmeadow' else monster_templates.get(('zone_rank', zone_id, rank), [])
    rates = {'normal': 0.01, 'elite': min(0.04 + 0.002*(tier-1), 0.08), 'boss': min(0.10 + 0.005*(tier-1), 0.20)}
    if zone_id in PER_MONSTER_ZONES:
        pool = templates
        templates = [item for item in pool if item['source'].get('monster_id') == monster['monster_id']]
    equipment_drops = [{'template_id': item['id'], 'chance': rates[rank] if item['slot'] not in ['amulet', 'ring', 'earring'] else rates[rank] / 2} for item in templates]
    if zone_id == 'hearthmeadow' and templates:
        base = HEARTHMEADOW_GEAR_CHANCE[monster['monster_id'] if rank == 'boss' else rank]
        equipment_drops = [{'template_id': item['id'], 'chance': round(base / 2 if item['slot'] in ['amulet', 'ring', 'earring'] else base, 6)} for item in templates]
    if zone_id in PER_MONSTER_ZONES and templates:
        equipment_drops = per_monster_equipment(templates, pool, rates[rank])
    loot_entry = generic_loot(tier, rank, equipment_drops)
    if zone_id in PER_MONSTER_ZONES:
        loot_entry['drops'] = [{'item': rid(family, item_tier - 1), 'chance': chance, 'min': low, 'max': high}
                               for family, item_tier, chance, low, high in ZONE_MONSTER_LOOT[monster['monster_id']]]
    if zone_id == 'hearthmeadow':
        gold = {'normal': (2, 4), 'elite': (8, 12), 'boss': (20, 30)}[rank]
        loot_entry = {'gold': {'min': gold[0], 'max': gold[1]}, 'drops': [
            {'item': item, 'chance': chance, 'min': minimum, 'max': maximum}
            for item, chance, minimum, maximum in HEARTHMEADOW_LOOT[monster['monster_id']]
        ]}
        if equipment_drops:
            loot_entry['equipment_drops'] = equipment_drops
    # Later challenge zones get their Sigil and trophy drops at runtime
    # (ApplyChallengeLoot in ad-backend), never in these base tables.
    if zone_id == 'hearthmeadow':
        challenge = BOSS_CHALLENGE_ZONES[zone_id]
        if rank == 'elite':
            loot_entry['drops'].append({'item': challenge['sigil'][0], 'chance': BOSS_SIGIL_CHANCE, 'min': 1, 'max': 1})
        elif rank == 'boss':
            loot_entry['drops'].append({'item': challenge['trophies'][monster['monster_id']][0], 'chance': 1.0, 'min': 1, 'max': 1})
    loot_tables[monster['loot_profile']] = loot_entry
save('loot_tables', {'schema_version': 3, 'status': 'proposed_unbalanced', 'note': 'Generated combat rewards. Each equipment template rolls independently; accessories use half the gear rate. Every monster has its own table, and its gear drops only from it (decisions 117-120). Hearthmeadow gear-carrying normals 4%, elites 15% per template, Mossback 17% and Bramblehorn 25% per gear template; later zones keep the expected gear per kill of the shared rank pools they replaced (normals 4%, elites four times the pool rate per item, bosses scaled by item weight), so the chance of gear per kill still rises zone by zone. Challenge-zone elites drop their Sigil at 20% (added at runtime outside Hearthmeadow). Tiers 19-20 boss weapons have a bounded 94% roll floor. Existing instances are never rerolled.', 'balance_version': 'loot_tables_v9_named_all_zones', 'loot_tables': loot_tables})

# Decision 127: sell prices for every stack item and gear template.
recipe_by_output = {recipe['output_id']: recipe for recipe in recipes}
resource_tier = {resource['id']: resource['tier'] for resource in resources}
_values = {}


def craft_value(item_id):
    if item_id not in _values:
        if item_id.rsplit('_', 1)[0] in RAW_SELL_FAMILIES:
            value = 2 * resource_tier[item_id]
        else:
            recipe = recipe_by_output[item_id]
            ingredients = sum(craft_value(entry['item_id']) * entry['quantity'] for entry in recipe['inputs'])
            value = max(1, int(-(-CRAFT_VALUE_ADDED * ingredients // recipe['output_quantity'])))
        _values[item_id] = value
    return _values[item_id]


def sell_cap(item_id, value):
    return min(value, SHOP_BUY_PRICES[item_id] // 2) if item_id in SHOP_BUY_PRICES else value


stack_sell_prices = {resource['id']: sell_cap(resource['id'], craft_value(resource['id'])) for resource in resources}
stack_sell_prices['aether_dust'] = AETHER_DUST_SELL_PRICE
monster_rank = {monster['monster_id']: monster['rank'] for monster in MONSTER_CATALOG}
crafted_value = {(template['tier'], template['slot']): craft_value(template['id']) for template in equipment if template['source']['type'] == 'recipe'}
equipment_sell_prices = {}
for template in equipment:
    source = template['source']
    rank = {'recipe': 'normal', 'zone_rank_drop': source.get('rank'), 'hidden_boss_drop': 'boss',
            'monster_drop': monster_rank.get(source.get('monster_id'))}[source['type']]
    value = crafted_value[(template['tier'], template['slot'])] * GEAR_RANK_SELL_WEIGHT[rank]
    equipment_sell_prices[template['id']] = sell_cap(template['id'], max(1, round(value)))
for zone_id, challenge in BOSS_CHALLENGE_ZONES.items():
    def gold_mid(rank):
        table = next(loot_tables[m['loot_profile']] for m in MONSTER_CATALOG if m['zone_id'] == zone_id and m['rank'] == rank)
        return (table['gold']['min'] + table['gold']['max']) / 2
    boss_mid = gold_mid('boss')
    stack_sell_prices[challenge['sigil'][0]] = max(10, round5(gold_mid('elite')))
    stack_sell_prices[challenge['trophies'][challenge['first_boss_id']][0]] = max(TROPHY_SELL_FLOOR['first'], round5(boss_mid))
    stack_sell_prices[challenge['trophies'][challenge['final_boss_id']][0]] = max(TROPHY_SELL_FLOOR['final'], round5(1.5 * boss_mid))
stack_sell_prices = dict(sorted(stack_sell_prices.items()))
equipment_sell_prices = dict(sorted(equipment_sell_prices.items()))

save('boss_challenges', {
    'schema_version': 1,
    'status': 'proposed',
    'balance_version': 'boss_challenges_2026_12_18_all_zones',
    'note': 'Zone boss challenges (decision 76): Sigils from elite wins, on-demand personal boss fights with a heal cap and a time limit, bad-luck protection, trophies and shop sell prices. Boss HP and resistances live in monsters.json.',
    'rules': {'heal_cap': 30, 'time_limit_seconds': 300, 'sigil_cap': 5, 'pity_after_dry_wins': 10, 'estimate_seeds': 10000},
    'zones': [
        {
            'zone_id': zone_id,
            'sigil_item_id': challenge['sigil'][0],
            'sigil_name': challenge['sigil'][1],
            'sigil_chance': BOSS_SIGIL_CHANCE,
            'first_boss_id': challenge['first_boss_id'],
            'final_boss_id': challenge['final_boss_id'],
            'unlocks_zone_id': challenge['unlocks_zone_id'],
            'bosses': [
                {'monster_id': monster_id, 'trophy_item_id': trophy[0], 'trophy_name': trophy[1]}
                for monster_id, trophy in challenge['trophies'].items()
            ],
        }
        for zone_id, challenge in BOSS_CHALLENGE_ZONES.items()
    ],
    'sell_prices': stack_sell_prices,
    'equipment_sell_prices': equipment_sell_prices,
})

# A compact, generated balance contract ties the supplied monster curve to the
# generated equipment curve. It does not rewrite the supplied encounter stats:
# it makes their relationship reviewable and rejects accidental progression
# regressions in validate_content.py.
combat_balance_zones = []
for order, (zone_id, entries) in enumerate(zone_monsters.items(), start=1):
    low_tier, high_tier = ZONE_TIERS[zone_id]
    ranks = {}
    for rank in ['normal', 'elite', 'boss']:
        group = [m for m in entries if m['rank'] == rank]
        ranks[rank] = {
            'count': len(group),
            'average_hp': round(sum(m['max_hp'] for m in group) / len(group)),
            'average_outgoing_attack': round(sum(max(m['physical_attack'], m['magic_attack']) for m in group) / len(group), 1),
        }
    combat_balance_zones.append({
        'order': order, 'zone_id': zone_id, 'tier_min': low_tier, 'tier_max': high_tier,
        'reference_player': {
            'equip_level': LEVELS[high_tier-1],
            'weapon_base_max': weapon_tiers[high_tier-1]['base']['sword']['max'],
            'armour_set_defense_max': armour_tiers[high_tier-1]['set_defense_max'],
            'accessory_roll_floor_max': max(e['roll_floor'] for e in equipment if e['source']['type'] in {'monster_drop', 'zone_rank_drop'} and e['tier'] == high_tier),
        },
        'monster_ranks': ranks,
    })
combat_balance = {'schema_version': 1, 'status': 'proposed_balance_validation', 'note': 'Generated against the canonical tiered weapon and armour base ranges. It is a validation anchor, not a player-facing power-score gate or a promise that the full catalogue is active.', 'zones': combat_balance_zones}
save('combat_balance', combat_balance)
page('combat_balance', 'Combat equipment and monster balance anchors', 'Generated proposed validation anchors. Each row compares a zone\'s supplied monster averages with the highest equipment tier intended for that zone. It is not runtime activation or a player-facing power-score system.', ['Zone','Tier band','Equip level','Weapon base max','Full armour defense max','Normal HP / attack','Elite HP / attack','Boss HP / attack'], [(z['zone_id'], f"{z['tier_min']}–{z['tier_max']}", z['reference_player']['equip_level'], z['reference_player']['weapon_base_max'], z['reference_player']['armour_set_defense_max'], f"{z['monster_ranks']['normal']['average_hp']} / {z['monster_ranks']['normal']['average_outgoing_attack']}", f"{z['monster_ranks']['elite']['average_hp']} / {z['monster_ranks']['elite']['average_outgoing_attack']}", f"{z['monster_ranks']['boss']['average_hp']} / {z['monster_ranks']['boss']['average_outgoing_attack']}") for z in combat_balance_zones])

from crafting_profiles import apply as apply_crafting_profiles, write_tables as write_crafting_tables
apply_crafting_profiles(resources, equipment, recipes, json.load(open(DATA / 'boss_challenges.json')))
save('resources',resources)
from equipment_names import apply_names
apply_names(equipment, MONSTER_CATALOG)
save('equipment',equipment)
save('recipes',recipes)
save('bosses',bosses)
save('boss_schedule',{'timezone':'UTC','epoch':'2026-12-05','day_index_definition':'whole UTC calendar days since epoch, modulo rotation; convert to local time only for display','spawns_per_day':36,'rotation_days':TIERS,'slots':schedule})
save('trade_items',[{'id':'trade_writ','name':'Trade Writ','source':'real_money_shop','price':None,'status':'proposed_policy_for_confirmed_paid_unlock_requirement','effect':'grant_one_successful_transfer_permission_on_seal_eligible_bound_instance','on_transfer':'consume_permission_and_bind_to_recipient','on_cancelled_listing':'permission_retained_on_item','restores_enhancement_attempts':False,'changes_stats':False,'bypasses_equip_requirements':False,'tradable':False}])

names={r['id']:r['name'] for r in resources+equipment}
for family in sorted(set(r['family'] for r in resources)):
    group=[r for r in resources if r['family']==family]
    page(family, family.replace('_',' ').title()+' catalogue',f'Proposed content. Each skill has {MAX_LEVEL} levels; these {TIERS} entries mark unlock milestones. Source and level refer to the named skill, not total character level. Ores and logs list every region they are found in, home region first.', ['ID','Name','Skill level','Region','Use'], [(r['id'],r['name'],f"{r['required_skill']} {r['required_level']}",', '.join(r.get('regions',[r['region']])),r['use']) for r in group])
page('equipment','Equipment and weapons','Proposed templates. Every template has a stable equipment code and disclosed base range. Weapons (sword, axe, dagger, bow, staff and hidden boss weapons) roll several stat lines from weapon_stats.json; armour, amulets, rings and earrings use armour_stats.json. Monster target-farming gear is uncraftable: four selected normals, every elite and both bosses in each zone carry templates. Higher floors, not undisclosed line-count exceptions, make elite/boss and tier-19/20 unique gear stronger. Gear uses combat-level equip requirements, set per item rather than by tier; Hearthmeadow drops roll their tier from a range, the higher tier rarer (decision 74).', ['Code','ID','Name','Combat level','Tiers','Stat','Initial range','Roll floor','Absolute cap','Attempts','Trade policy','Source'], [(e['equipment_code'],e['id'],e['name'],e['equip_level'],'–'.join(str(x['tier']) for x in e['tier_weights'][::len(e['tier_weights'])-1]) if e.get('tier_weights') else e['tier'],e['primary_stat'],f"{e['initial_min']}–{e['initial_max']}",f"{e['roll_floor']:.0%}",e['absolute_cap'],e['enhancement_attempts'],e['trade_policy'],e['source'].get('recipe_id',e['source'].get('boss_id',e['source'].get('monster_id')))) for e in equipment])
def weapon_cell(r, unit):
    suffix = '%' if unit == 'percent' else ''
    return f"{r['min']}{suffix}–{r['max']}{suffix}"
page('weapon_stats','Weapon stat lines','Proposed (decision 68). Each weapon has a base line, then the attribute and offense lines its tier fixes. Values roll from 75% to 100% of the maximum; the quality band is grey (bottom quarter, 25% of rolls), white (60%), blue (75–95% of the range, 12%) or gold (top 5%, 3%). Base attack shown for swords and bows; axes ×1.15, daggers ×0.90. Offense odds: ' + ', '.join(f"{label.format(channel='Weapon', penetration='Armour/Magic', damage='Physical/Magic')} {weight}" for label, weight, *_ in WEAPON_OFFENSE.values()) + ' (weights, adjusted per weapon type).', ['Tier','Level','Lines (attribute + offense)','Base attack','Attribute']+[WEAPON_OFFENSE[k][0].format(channel='Weapon', penetration='Armour/Magic', damage='Phys/Magic') for k in WEAPON_OFFENSE], [(w['tier'], w['level'], f"{w['attribute_lines']} + {w['offense_lines']}", weapon_cell(w['base']['sword'],'flat'), weapon_cell(w['attribute'],'flat'))+tuple(weapon_cell(w['offense'][k], WEAPON_OFFENSE[k][4]) for k in WEAPON_OFFENSE) for w in weapon_tiers])
page('armour_stats','Armour and accessory stat lines','Proposed (decisions 69 and 71). Armour, amulets and accessories roll like weapons: a base line, then the attribute and bonus lines their tier fixes, with the same 75% floor and grey/white/blue/gold bands. Armour (shield, helm, chest, legs, gloves, boots) has a Flat Defense base line. An amulet keeps its mixed defense/weapon-offense semantics. Rings and earrings have a channel-neutral, slightly offense-oriented pool. Defense odds: ' + ', '.join(f"{label} {weight}" for label, weight, *_ in ARMOUR_DEFENSE.values()) + ' (weights, adjusted per slot).', ['Tier','Level','Zone K','Armour lines','Amulet lines','Accessory lines','Shield','Helm','Chest','Legs','Gloves','Boots','Amulet base','Ring base','Earring base','Attribute']+[ARMOUR_DEFENSE[k][0] for k in ARMOUR_DEFENSE], [(a['tier'], a['level'], a['zone_k'], f"{a['armour_lines']['attribute']} + {a['armour_lines']['defense']}", f"{a['amulet_lines']['attribute']} + {a['amulet_lines']['bonus']}", f"{a['accessory_lines']['attribute']} + {a['accessory_lines']['bonus']}")+tuple(weapon_cell(a['base'][k],'flat') for k in ['shield','helm','chest','legs','gloves','boots','amulet','ring','earring'])+(weapon_cell(a['attribute'],'flat'),)+tuple(weapon_cell(a['defense'][k], ARMOUR_DEFENSE[k][4]) for k in ARMOUR_DEFENSE) for a in armour_tiers])
page('recipes','Production and equipment recipes','Proposed ingredients and unlocks. Smelting instantly makes each bar from three of the same-tier ore, grants Smelting XP and never accepts an alloy/mixed-ore input. Tier-1 through tier-6 crafted gear is automatically known at its required Crafting level; it has no recipe-drop item. Equipment consumes direct hides or fibre where relevant, never leather or cloth. Boss blueprint entries reference a previous-tier encounter; they do not require the crafted output. Blueprint 5% is the chance of any blueprint from that boss pool, not 5% independently per recipe.', ['Recipe','Output','Skill level','Inputs','Method','Unlock'],[(r['id'],names[r['output_id']],f"{r['skill']} {r['required_level']}",', '.join(f"{x['quantity']} × {names[x['item_id']]}" for x in r['inputs']),r['method'],r['unlock'].get('item_id', r['unlock'].get('boss_id','automatic at skill level'))) for r in recipes])
page('training','Crafting and enhancing training','Proposed balance. Smelting gains XP directly while converting ore to bars. Crafting trains from bars and Enhancing from herbs; there is no tanning, weaving or assembly intermediate. Only one primary idle action can run; maximum session duration is eight hours.', ['ID','Skill level','Material','Seconds','XP'],[(r['id'],f"{r['skill']} {r['required_level']}",names[r['input_item']],r['base_action_seconds'],r['xp_per_action']) for r in training])
page('constellations','Starweaving constellations','Proposed balance. Studying a constellation is an idle action in the one action slot. Each completed study cycle charts its stars; every rank adds a permanent bonus to the target skill. Total bonus per skill and effect is capped at '+str(BONUS_CAP_PERCENT)+'%. See ../../gameplay/STARWEAVING.md.', ['ID','Name','Starweaving level','Target skill','Effect','Per rank','Ranks','Cycles per rank','Seconds','XP'],[(c['id'],c['name'],c['required_level'],c['target_skill'],c['effect'],f"+{c['per_rank_percent']}%",c['ranks'],c['cycles_per_rank'],c['base_action_seconds'],c['xp_per_action']) for c in constellations])
page('bosses','Legacy world bosses and hidden weapons',f'Superseded {TIERS}-boss proposal retained for history. The final supplied encounter contract is in ../encounters/README.md.', ['Boss ID','Name','Combat level','Region','Hidden weapon','Blueprints'],[(b['id'],b['name'],b['combat_level'],b['region'],names[b['hidden_drop']['item_id']],len(b['blueprint_pool'])) for b in bosses])
page('boss_schedule','Legacy daily world boss spawn slots','Superseded 36-spawn proposal retained for history. The final supplied World Boss contract is in ../encounters/README.md.', ['Slot','UTC spawn','Day zero boss','Daily rotation formula'],[(s['slot'],s['spawn_utc'],s['day_zero_boss_id'],s['daily_boss_index_formula']) for s in schedule])
index = f'# Content catalogue index\n\nGenerated economy tables are proposed and editable. Every individual skill has {MAX_LEVEL} levels on one shared XP curve (fastest route to {MAX_LEVEL}: about {min(curve_hours / pace for pace in SKILL_PACE.values()):,.0f}–{max(curve_hours / pace for pace in SKILL_PACE.values()):,.0f} hours, depending on the skill); there are {TIERS} item tiers, not {TIERS} skill levels. The final supplied monster and World Boss encounter contract is indexed below but kept in `catalogue/encounters/`.\n\n'
index += table(['Family','Entries','Catalogue'],[(f,len([r for r in resources if r['family']==f]),f'[{f}](tables/{f}.md)') for f in sorted(set(r['family'] for r in resources))])
index += '\n' + table(['Content','Count','Catalogue'], [('Craftable equipment',len(types)*TIERS,'[Equipment](tables/equipment.md)'),('Hidden boss weapons',TIERS,'[Equipment](tables/equipment.md)'),('Monster-exclusive target-farming gear',sum(1 for e in equipment if e['source']['type'] in {'monster_drop','zone_rank_drop'}),'[Equipment](tables/equipment.md)'),('Weapon stat-line tiers',len(weapon_tiers),'[Weapon stat lines](tables/weapon_stats.md)'),('Armour and accessory stat-line tiers',len(armour_tiers),'[Armour and amulet stat lines](tables/armour_stats.md)'),('Combat balance anchors',len(combat_balance_zones),'[Combat balance](tables/combat_balance.md)'),('All recipes',len(recipes),'[Recipes](tables/recipes.md)'),('Training actions',len(training),'[Training](tables/training.md)'),('Starweaving constellations',len(constellations),'[Constellations](tables/constellations.md)'),('Legacy proposed world bosses',len(bosses),'[Legacy bosses](tables/bosses.md)'),('Legacy daily boss spawns',36,'[Legacy schedule](tables/boss_schedule.md)'),('Final catalog monsters',216,'[Encounter catalogue](encounters/README.md)'),('Combat loot profiles',len(loot_tables)-1,'[Encounter catalogue](encounters/README.md#generated-combat-loot-and-active-first-region-scope)'),('Final World Bosses',4,'[World Boss system](encounters/WORLD_BOSS_SYSTEM.md)')])
index += '\n## Per-skill milestones\n\n' + table(['Tier','Relevant skill level','Home region','Ores found here','Logs found here'], [(t['tier'],t['unlock_level'],t['region'],', '.join(r['name'] for r in resources if r['family']=='ore' and t['region'] in r['regions']),', '.join(r['name'] for r in resources if r['family']=='wood' and t['region'] in r['regions'])) for t in tiers])
xp_rows = [(level, f'{xp:,}', f'{curve[level]-xp:,}' if level < MAX_LEVEL else 'max') for level, xp in enumerate(curve, start=1)]
index += f'\n## XP curve\n\nShared by every skill and combat attribute. XP stops at {curve[-1]:,} (level {MAX_LEVEL}); reaching it marks the skill Mastered (buff to be designed). At pace 1.0 an idle action earns 2,880 XP/hour at tier 1 and 15% more per tier; each skill has its own pace (decision 79), so the fastest route to 99 takes {min(curve_hours / pace for pace in SKILL_PACE.values()):,.0f}–{max(curve_hours / pace for pace in SKILL_PACE.values()):,.0f} hours depending on the skill.\n\n' + table(['Level','Total XP','XP to next'], xp_rows)
(CATALOGUE/'INDEX.md').write_text(index)
write_crafting_tables(resources, equipment, recipes)
print(json.dumps({'resources':len(resources),'equipment':len(equipment),'recipes':len(recipes),'bosses':len(bosses),'spawns_per_day':len(schedule),'independent_skills':len(skills)}))
