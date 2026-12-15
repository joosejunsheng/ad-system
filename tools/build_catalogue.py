"""Seed proposed game content and matching Markdown tables. Standard library only."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/content'
CATALOGUE = ROOT / 'docs/catalogue'
DOC = CATALOGUE / 'tables'
DATA.mkdir(parents=True, exist_ok=True)
DOC.mkdir(parents=True, exist_ok=True)

ORE = 'Copper|Tin|Iron|Coalstone|Silver|Gold|Cobalt|Nickel|Chromite|Titanium|Mithril|Adamant|Orichalcum|Froststeel|Embersteel|Stormsilver|Mooniron|Sunsteel|Duskmetal|Dawnmetal|Voidiron|Astralite|Dragonite|Godglass|Aetherium|Worldheart'.split('|')
WOOD = 'Willow|Birch|Pine|Oak|Maple|Ash|Cedar|Walnut|Yew|Ironwood|Amberwood|Witchhazel|Silverbark|Frostpine|Emberash|Stormcedar|Moonwillow|Sunwood|Duskelm|Dawnbeech|Voidroot|Starbough|Dragonwood|Godroot|Aetherbloom|Worldtree'.split('|')
HERB = 'Dewmint|Meadowleaf|Bitterroot|Honeybell|Foxsage|Riverbalm|Thornmoss|Cinderfern|Bluecap|Silvernettle|Amberlotus|Witchbloom|Spiritreed|Frostlily|Emberthorn|Stormsage|Moonpetal|Sunorchid|Duskshade|Dawnclover|Voidmoss|Starflower|Dragonbasil|Godtear|Aetherlotus|Worldseed'.split('|')
FISH = 'Pond Minnow|Brook Perch|River Trout|Silver Carp|Redfin Bass|Marsh Eel|Lake Salmon|Stone Catfish|Bluegill Bream|Ironjaw Pike|Amber Koi|Witchwater Loach|Ghostfin|Frost Char|Ember Snapper|Stormray|Moon Carp|Sunscale Tuna|Dusk Angler|Dawn Sturgeon|Void Eel|Starfin|Dragon Gar|Sacred Marlin|Aether Skate|Worldsea Leviathan Fry'.split('|')
GEM = 'Quartz|Agate|Jasper|Carnelian|Citrine|Garnet|Amethyst|Aquamarine|Sapphire|Ruby|Amber|Opal|Spirit Pearl|Frost Diamond|Ember Topaz|Storm Tourmaline|Moonstone|Sunstone|Dusk Onyx|Dawn Zircon|Void Obsidian|Astral Beryl|Dragon Garnet|Divine Prism|Aether Crystal|Worldheart Diamond'.split('|')
HIDE = 'Mossrat|Bramble Hare|Grove Boar|Hill Wolf|Reed Stag|Marsh Crocodile|Cave Bear|Ash Jackal|Lake Drake|Ironhide Bison|Amber Manticore|Hex Panther|Spirit Elk|Frost Wyvern|Ember Salamander|Storm Roc|Moon Lynx|Sun Lion|Dusk Basilisk|Dawn Griffin|Void Stalker|Star Wyrm|Ancient Dragon|Temple Chimera|Aether Serpent|Worldroot Behemoth'.split('|')
FIBRE = 'Flax|Nettle|Hemp|Cotton|River Reed|Marsh Silk|Cave Floss|Ashgrass|Blue Linen|Ironvine|Amber Silk|Witch Thread|Spirit Cotton|Frost Flax|Ember Silk|Storm Floss|Moon Linen|Sun Cotton|Dusk Thread|Dawn Silk|Void Fibre|Star Silk|Dragon Floss|Sacred Linen|Aether Thread|Worldweave'.split('|')
REGIONS = 'Hearthmeadow|Briarwood Hills|Reedwater Marsh|Cinderfall Pass|Azure Basin|Amberfen|Whispering Vale|Frostfire March|Moonlit Coast|Twilight Highlands|Hollow Between|Dragonspire|Worldroot Crown'.split('|')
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
REGIONS = [region for k, region in enumerate(REGIONS) if k not in (6, 7, 9)]
CONSTELLATIONS = [name for k, name in enumerate(CONSTELLATIONS) if k < 3 or k - 2 not in REMOVED]
TIERS = len(LEVELS)
assert len(ORE) == TIERS == 20 and len(REGIONS) * 2 == TIERS and len(CONSTELLATIONS) == TIERS + 2

# Idle actions of tier i earn 2,880 XP/hour at tier 1 and 15% more per tier,
# whatever the action length, so every idle skill levels at the same pace.
def idle_action(i, base_seconds):
    raw = base_seconds + 1.6 * i
    return round(raw), round(2880 * 1.15 ** i * raw / 3600)

def gather_regions(family, i):
    """Ores and logs are found in their home region and one neighbour, so a
    region offers three or four of each instead of exactly two. Ores lean the
    low tier forward and the high tier back; logs do the opposite."""
    home = i // 2
    first = i % 2 == 0
    neighbour = (home + 1 if first else home - 1) if family == 'ore' else (home - 1 if first else home + 1)
    return [REGIONS[home]] + ([REGIONS[neighbour]] if 0 <= neighbour < len(REGIONS) else [])

def xp_curve():
    """Cumulative XP per level. The time for each level (always gathering the
    best unlocked tier) rises as level^1.5 and the fastest route to 99 is about
    700 hours; XP per level is that time at the tier's XP/hour, rounded to three
    significant figures and kept strictly increasing."""
    rate = [xp * 3600 / seconds for seconds, xp in (idle_action(i, 10) for i in range(TIERS))]
    tier_at = lambda level: max(t for t in range(TIERS) if LEVELS[t] <= level)
    weights = [level ** 1.5 for level in range(1, MAX_LEVEL)]
    scale = 700 / sum(weights)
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

skills = [{'id': x, 'name': x.title(), 'min_level': 1, 'max_level': MAX_LEVEL, 'independent_xp': True} for x in ['mining', 'woodcutting', 'fishing', 'cooking', 'herbalism', 'alchemy', 'crafting', 'enhancing', 'combat', 'starweaving']]
save('skills', skills)
curve, curve_hours = xp_curve()
save('xp_curve', {'status': 'proposed', 'shared_curve_independent_skill_xp': True, 'max_level': MAX_LEVEL, 'max_xp': curve[-1],
    'formula': 'time per level grows as level^1.5; XP per level = that time x XP/hour of the best tier unlocked at the level, 3 significant figures',
    'fastest_hours_to_max': round(curve_hours), 'levels': [{'level': level, 'cumulative_xp': xp} for level, xp in enumerate(curve, start=1)],
    'at_max_xp': 'XP stops at max_xp; further XP is discarded. Reaching it marks the skill Mastered and grants the mastery buff.',
    'mastery': {'buff_id': 'mastery_placeholder', 'effect': None, 'status': 'placeholder'}})
tiers = [{'tier': i+1, 'unlock_level': level, 'region': REGIONS[i//2], 'status': 'proposed'} for i, level in enumerate(LEVELS)]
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
        'ore': (f'{ORE[i]} Ore', 'mining', 'Gather at a mineral seam; bars and practice materials'),
        'wood': (f'{WOOD[i]} Log', 'woodcutting', 'Gather at a tree stand; bows, staves, and practice materials'),
        'herb': (HERB[i], 'herbalism', 'Gather at a herb patch; alchemy and enhancement practice'),
        'fish': (FISH[i], 'fishing', 'Catch at a fishing spot; food production'),
        'gem': (GEM[i], 'combat', 'Boss material cache; jewellery and enhancement'),
        'hide': (f'{HIDE[i]} Hide', 'combat', 'Boss material cache; leather production'),
        'fibre': (FIBRE[i], 'herbalism', 'Gather at a fibre patch; cloth production'),
        'bar': (f'{ORE[i]} Bar', 'crafting', 'Instant refining; no crafting XP'),
        'leather': (f'{HIDE[i]} Leather', 'crafting', 'Instant tanning; no crafting XP'),
        'cloth': (f'{FIBRE[i]} Cloth', 'crafting', 'Instant weaving; no crafting XP'),
        'food': (f'{FISH[i]} '+['Broth','Skewers','Stew','Pie'][i%4], 'cooking', 'Timed cooking; combat recovery food'),
        'potion': (f'{HERB[i]} '+['Tonic','Elixir','Draught','Essence'][i%4], 'alchemy', 'Timed alchemy; temporary consumable'),
        'craft_practice': (f'{ORE[i]} Practice Assembly', 'crafting', 'Instant preparation; consumed by idle crafting training'),
        'enhance_practice': (f'{HERB[i]} Practice Matrix', 'enhancing', 'Instant preparation; consumed by idle enhancing training'),
    }
    for family, (name, skill, use) in families.items():
        row = {'id': rid(family,i), 'name': name, 'family': family, 'tier': t, 'required_skill': skill, 'required_level': level, 'region': REGIONS[i//2], 'use': use, 'trade_policy': 'free', 'status': 'proposed'}
        if family in ['ore','wood','herb','fish','fibre']:
            seconds, xp = idle_action(i, 10)
            row.update({'source': {'type': 'gather', 'skill': skill, 'level': level}, 'base_action_seconds': seconds, 'xp_per_action': xp, 'output_per_action': 1})
            if family in ['ore', 'wood']:
                row['regions'] = gather_regions(family, i)
        elif family in ['gem','hide']:
            row['source'] = {'type': 'boss_cache', 'boss_id': f'boss_{t:02}', 'quantity': 1}
        else:
            inputs = {
                'bar': [(rid('ore',i),3)], 'leather': [(rid('hide',i),2)], 'cloth': [(rid('fibre',i),3)],
                'food': [(rid('fish',i),1)], 'potion': [(rid('herb',i),3)],
                'craft_practice': [(rid('ore',i),2),(rid('wood',i),1)],
                'enhance_practice': [(rid('herb',i),2),(rid('ore',i),1)],
            }[family]
            method = 'idle_production' if family in ['food','potion'] else 'instant'
            seconds, xp = idle_action(i, 15)
            r = recipe(row['id'], skill, level, inputs, method, xp if method == 'idle_production' else 0)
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
    for skill, family in [('crafting','craft_practice'),('enhancing','enhance_practice')]:
        seconds, xp = idle_action(i, 20)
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
    constellations.append({'id': f'const_{k+1:02}', 'name': name, 'tier': t+1, 'required_level': LEVELS[t], 'target_skill': target, 'effect': effect, 'per_rank_percent': round(1 + 0.08*k, 1), 'ranks': 5, 'cycles_per_rank': 120 + 40*t, 'base_action_seconds': idle_action(t, 30)[0], 'xp_per_action': idle_action(t, 30)[1], 'uses_primary_action_slot': True, 'bonus_permanent': True, 'status': 'proposed'})
save('constellations', {'status': 'proposed', 'bonus_cap_percent_per_skill_effect': BONUS_CAP_PERCENT, 'effects': {'yield': 'extra output per gathering cycle, carried fractionally so no randomness is involved', 'speed': 'shorter action cycle: seconds x (1 - bonus)', 'xp': 'more skill XP per cycle: XP x (1 + bonus)'}, 'rules': ['Bonuses apply only to idle training actions, never to instant crafting or enhancing rolls, item caps, attempts, or probabilities.', 'A running action keeps the bonuses it started with; new ranks apply from the next start.', 'Rank progress comes from completed study cycles of that constellation and is never lost.'], 'constellations': constellations})

# Weapon stat lines (decision 68, docs/gameplay/WEAPON_STATS.md). Every
# weapon, crafted, dropped or bought, rolls the same way: a base line of its
# channel's flat attack, a fixed number of attribute and offense lines for its
# tier, and a value for each line inside the tier's range. Maxima grow
# geometrically from tier 1 to tier 20; the minimum is WEAPON_FLOOR of the
# maximum. A line's quality band is rolled first, then a position inside it.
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
WEAPON_BASE = (8, 200)
WEAPON_ATTRIBUTE = (3, 16)
WEAPON_TYPES = {
    'sword': {'combat_weapon': 'heavy_melee', 'channel': 'Melee', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 1.0, 'attributes': {'strength': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {}},
    'axe': {'combat_weapon': 'heavy_melee', 'channel': 'Melee', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 1.15, 'attributes': {'strength': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {'critDamage': 2, 'attackSpeed': 0.5}},
    'dagger': {'combat_weapon': 'dagger_light', 'channel': 'Melee', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 0.85, 'attributes': {'agility': 60, 'strength': 20, 'luck': 20}, 'weight_multipliers': {'attackSpeed': 2, 'critChance': 2}},
    'bow': {'combat_weapon': 'ranged', 'channel': 'Ranged', 'penetration': 'Armour', 'damage': 'Physical', 'base_multiplier': 1.0, 'attributes': {'dexterity': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {'accuracy': 1.5, 'critChance': 1.5}},
    'staff': {'combat_weapon': 'magic', 'channel': 'Magic', 'penetration': 'Magic', 'damage': 'Magic', 'base_multiplier': 1.0, 'attributes': {'intelligence': 60, 'agility': 20, 'luck': 20}, 'weight_multipliers': {'penetration': 1.5, 'damagePercent': 1.5}},
}
def weapon_max(t, low, high):
    return low * (high / low) ** ((t - 1) / (TIERS - 1))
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
    'version': 'weapon-lines-2026-12-15',
    'floor': WEAPON_FLOOR,
    'bands': [{'id': band, 'chance': chance, 'from': low, 'to': high} for band, chance, low, high in WEAPON_BANDS],
    'rules': [
        'Every weapon rolls the same way whatever its source: crafted, dropped by a monster or boss, or bought.',
        'The tier fixes how many attribute and offense lines a weapon has; which stat each line gets and its value are random.',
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
    'boots': {'share': 4, 'weight_multipliers': {'evasion': 2}},
}
ARMOUR_SHARE = sum(slot['share'] for slot in ARMOUR_SLOTS.values())
ARMOUR_ATTRIBUTES = {'vitality': 60, 'agility': 20, 'wisdom': 20}
AMULET_ATTRIBUTES = {name: 1 for name in ['strength', 'agility', 'dexterity', 'intelligence', 'vitality', 'wisdom', 'luck']}
AMULET_SCALE = 0.5
AMULET_BASE = (30, 600)
def armour_lines(t):
    return (1, 1) if t <= 3 else (1, 2) if t <= 11 else (2, 2) if t <= 15 else (2, 3)
def amulet_lines(t):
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
    armour_tiers.append({
        'tier': t, 'level': level, 'zone_k': round(zone_k(t)), 'set_defense_max': round(set_defense),
        'armour_lines': {'attribute': a_attr, 'defense': a_def},
        'amulet_lines': {'attribute': m_attr, 'bonus': m_bonus},
        'base': {**{slot: span(weapon_range(set_defense * spec['share'] / ARMOUR_SHARE, 'flat')) for slot, spec in ARMOUR_SLOTS.items()},
                 'amulet': span(weapon_range(weapon_max(t, *AMULET_BASE), 'flat'))},
        'attribute': weapon_tiers[i]['attribute'],
        'defense': {stat: span(weapon_range(armour_defense_max(stat, t, set_defense), spec[4])) for stat, spec in ARMOUR_DEFENSE.items()},
        'amulet_defense': {stat: span(weapon_range(armour_defense_max(stat, t, set_defense) * AMULET_SCALE, spec[4])) for stat, spec in ARMOUR_DEFENSE.items()},
        'amulet_offense': {stat: span(weapon_range(weapon_max(t, spec[2], spec[3]) * AMULET_SCALE, spec[4])) for stat, spec in WEAPON_OFFENSE.items()},
    })
save('armour_stats', {
    'status': 'proposed',
    'version': 'armour-lines-2026-12-15',
    'floor': WEAPON_FLOOR,
    'bands': [{'id': band, 'chance': chance, 'from': low, 'to': high} for band, chance, low, high in WEAPON_BANDS],
    'rules': [
        'Armour and amulets roll like weapons, whatever their source: a base line, then the attribute and bonus lines the tier fixes, with random stats and values.',
        'Armour (shield, helm, chest, legs, boots) has a Flat Defense base line and rolls only defense lines; attribute lines are Vitality, Agility or Wisdom.',
        'An amulet has a Flat Max HP base line; its bonus lines come from the defense and weapon offense pools together, at half value, and its attribute lines can be any attribute.',
        'An item never has the same attribute or bonus stat twice. Values roll from 75% to 100% of the maximum with the weapon quality bands.',
        "Amulet offense lines apply to the equipped weapon's channel. Healing Received raises every heal during Combat.",
    ],
    'defense_stats': [{'id': stat, 'label': label, 'weight': weight, 'unit': unit} for stat, (label, weight, _, _, unit) in ARMOUR_DEFENSE.items()],
    'amulet_offense_stats': [{'id': stat, 'label': AMULET_OFFENSE_LABELS.get(stat, label), 'weight': weight, 'unit': unit} for stat, (label, weight, _, _, unit) in WEAPON_OFFENSE.items()],
    'slots': {**{slot: {'base_stat': 'flatDefense', 'base_label': 'Flat Defense', 'attributes': ARMOUR_ATTRIBUTES, 'weight_multipliers': spec['weight_multipliers']} for slot, spec in ARMOUR_SLOTS.items()},
              'amulet': {'base_stat': 'flatMaxHP', 'base_label': 'Flat Max HP', 'attributes': AMULET_ATTRIBUTES, 'weight_multipliers': {}}},
    'tiers': armour_tiers,
})

equipment = []
types = [('sword','attack',12),('axe','attack',14),('dagger','attack',10),('bow','attack',12),('staff','magic',12),('shield','defence',10),('helm','defence',6),('chest','defence',12),('legs','defence',8),('boots','defence',5),('amulet','magic',6)]
for i, level in enumerate(LEVELS):
    t=i+1
    for kind, stat, scale in types:
        material = WOOD[i] if kind in ['bow','staff'] else GEM[i] if kind == 'amulet' else ORE[i]
        item_id=f'gear_{kind}_{t:02}'
        cap=scale*t
        inputs = [(rid('bar',i),3),(rid('wood',i),1)]
        if kind in ['bow','staff']: inputs=[(rid('wood',i),3),(rid('cloth',i),1)]
        elif kind in ['helm','chest','legs','boots']: inputs=[(rid('bar',i),3),(rid('leather',i),1)]
        elif kind == 'amulet': inputs=[(rid('gem',i),1),(rid('bar',i),1)]
        gated = t>=4 and (t%3==0 or kind in ['staff','amulet'])
        unlock={'type':'boss_blueprint','boss_id':f'boss_{t-1:02}','roll_policy':'use_boss_shared_blueprint_pool'} if gated else {'type':'skill_level'}
        recipe_id=recipe(item_id,'crafting',level,inputs,unlock=unlock)
        if kind in WEAPON_TYPES:
            stat = 'attack' if kind != 'staff' else 'magic'
            low, high = weapon_tiers[i]['base'][kind]['min'], weapon_tiers[i]['base'][kind]['max']
        else:
            stat = 'defence' if kind != 'amulet' else 'max_hp'
            low, high = armour_tiers[i]['base'][kind]['min'], armour_tiers[i]['base'][kind]['max']
        equipment.append({'id':item_id,'name':f'{material} {kind.title()}','tier':t,'slot':kind,'equip_skill':'combat','equip_level':level,'primary_stat':stat,'initial_min':low,'initial_max':high,'absolute_cap':high,'stat_rules':'weapon_stats' if kind in WEAPON_TYPES else 'armour_stats','enhancement_attempts':3+i//6,'enhancement_skill_required':level,'enhancement_material':rid('gem',i),'enhancement_material_quantity':1,'trade_policy':'seal_eligible_bound' if t>=15 else 'free','source':{'type':'recipe','recipe_id':recipe_id},'status':'proposed'})
    kind,stat,scale=types[i%5]
    low, high = weapon_tiers[i]['base'][kind]['min'], weapon_tiers[i]['base'][kind]['max']
    equipment.append({'id':f'hidden_{t:02}','name':HIDDEN[i],'tier':t,'slot':kind,'equip_skill':'combat','equip_level':level,'primary_stat':stat,'initial_min':low,'initial_max':high,'absolute_cap':high,'stat_rules':'weapon_stats','enhancement_attempts':4+i//6,'enhancement_skill_required':level,'enhancement_material':rid('gem',i),'enhancement_material_quantity':2,'trade_policy':'seal_eligible_bound','source':{'type':'hidden_boss_drop','boss_id':f'boss_{t:02}'},'status':'proposed'})

bosses=[]
for i, level in enumerate(LEVELS):
    t=i+1
    blueprints=[r['id'] for r in recipes if r['unlock'].get('boss_id')==f'boss_{t:02}']
    bosses.append({'id':f'boss_{t:02}','name':BOSS_NAMES[i],'combat_level':level,'minimum_combat_level':level,'region':REGIONS[i//2],'theme':['A stolen household treasure conceals an older oath.','A local guardian has forgotten the people it protects.','An ancient pact resurfaces through ordinary livelihoods.'][i%3],'material_cache':[{'item_id':rid('gem',i),'quantity':1},{'item_id':rid('hide',i),'quantity':2},{'item_id':rid('ore',i),'quantity':3}],'hidden_drop':{'item_id':f'hidden_{t:02}','probability_per_eligible_clear':0.005,'pity':None},'blueprint_pool':blueprints,'blueprint_roll':{'probability_any':0.05 if blueprints else 0,'selection':'uniform_one_from_pool'},'status':'proposed'})

schedule=[]
for slot in range(36):
    minute=slot*40
    # Day offset rotates ALL slots, so the same level is not always tied to the same clock time.
    idx=slot%TIERS
    schedule.append({'slot':slot+1,'spawn_utc':f'{minute//60:02}:{minute%60:02}','day_zero_boss_id':f'boss_{idx+1:02}','daily_boss_index_formula':f'(({slot} + day_index) % {TIERS}) + 1','entry_window_minutes':20,'resolution_minutes_after_spawn':25,'status':'proposed'})

save('resources',resources)
save('equipment',equipment)
save('recipes',recipes)
save('bosses',bosses)
save('boss_schedule',{'timezone':'UTC','epoch':'2026-12-05','day_index_definition':'whole UTC calendar days since epoch, modulo rotation; convert to local time only for display','spawns_per_day':36,'rotation_days':TIERS,'slots':schedule})
save('trade_items',[{'id':'trade_writ','name':'Trade Writ','source':'real_money_shop','price':None,'status':'proposed_policy_for_confirmed_paid_unlock_requirement','effect':'grant_one_successful_transfer_permission_on_seal_eligible_bound_instance','on_transfer':'consume_permission_and_bind_to_recipient','on_cancelled_listing':'permission_retained_on_item','restores_enhancement_attempts':False,'changes_stats':False,'bypasses_equip_requirements':False,'tradable':False}])

names={r['id']:r['name'] for r in resources+equipment}
for family in sorted(set(r['family'] for r in resources)):
    group=[r for r in resources if r['family']==family]
    page(family, family.replace('_',' ').title()+' catalogue',f'Proposed content. Each skill has {MAX_LEVEL} levels; these {TIERS} entries mark unlock milestones. Source and level refer to the named skill, not total character level. Ores and logs list every region they are found in, home region first.', ['ID','Name','Skill level','Region','Use'], [(r['id'],r['name'],f"{r['required_skill']} {r['required_level']}",', '.join(r.get('regions',[r['region']])),r['use']) for r in group])
page('equipment','Equipment and weapons','Proposed templates. Weapons (sword, axe, dagger, bow, staff and the hidden boss weapons) roll several stat lines from weapon_stats.json; their initial range is the base attack line, see [Weapon stat lines](weapon_stats.md). Armour and amulets roll stat lines from armour_stats.json; their initial range is the base line (Flat Defense, or Flat Max HP for amulets), see [Armour and amulet stat lines](armour_stats.md). Gear uses combat-level equip requirements.', ['ID','Name','Combat level','Stat','Initial range','Absolute cap','Attempts','Trade policy','Source'], [(e['id'],e['name'],e['equip_level'],e['primary_stat'],f"{e['initial_min']}–{e['initial_max']}",e['absolute_cap'],e['enhancement_attempts'],e['trade_policy'],e['source'].get('recipe_id',e['source'].get('boss_id'))) for e in equipment])
def weapon_cell(r, unit):
    suffix = '%' if unit == 'percent' else ''
    return f"{r['min']}{suffix}–{r['max']}{suffix}"
page('weapon_stats','Weapon stat lines','Proposed (decision 68). Each weapon has a base line, then the attribute and offense lines its tier fixes. Values roll from 75% to 100% of the maximum; the quality band is grey (bottom quarter, 25% of rolls), white (60%), blue (75–95% of the range, 12%) or gold (top 5%, 3%). Base attack shown for swords and bows; axes ×1.15, daggers ×0.85. Offense odds: ' + ', '.join(f"{label.format(channel='Weapon', penetration='Armour/Magic', damage='Physical/Magic')} {weight}" for label, weight, *_ in WEAPON_OFFENSE.values()) + ' (weights, adjusted per weapon type).', ['Tier','Level','Lines (attribute + offense)','Base attack','Attribute']+[WEAPON_OFFENSE[k][0].format(channel='Weapon', penetration='Armour/Magic', damage='Phys/Magic') for k in WEAPON_OFFENSE], [(w['tier'], w['level'], f"{w['attribute_lines']} + {w['offense_lines']}", weapon_cell(w['base']['sword'],'flat'), weapon_cell(w['attribute'],'flat'))+tuple(weapon_cell(w['offense'][k], WEAPON_OFFENSE[k][4]) for k in WEAPON_OFFENSE) for w in weapon_tiers])
page('armour_stats','Armour and amulet stat lines','Proposed (decision 69). Armour and amulets roll like weapons: a base line, then the attribute and bonus lines their tier fixes, with the same 75% floor and grey/white/blue/gold bands. Armour (shield, helm, chest, legs, boots) has a Flat Defense base line sized so a full set matches its zone\'s mitigation constant, and rolls defense lines. An amulet has a Flat Max HP base line and rolls bonus lines from both the defense and the weapon offense pools at half value. Defense odds: ' + ', '.join(f"{label} {weight}" for label, weight, *_ in ARMOUR_DEFENSE.values()) + ' (weights, adjusted per slot).', ['Tier','Level','Zone K','Armour lines','Amulet lines','Shield','Helm','Chest','Legs','Boots','Amulet base','Attribute']+[ARMOUR_DEFENSE[k][0] for k in ARMOUR_DEFENSE], [(a['tier'], a['level'], a['zone_k'], f"{a['armour_lines']['attribute']} + {a['armour_lines']['defense']}", f"{a['amulet_lines']['attribute']} + {a['amulet_lines']['bonus']}")+tuple(weapon_cell(a['base'][k],'flat') for k in ['shield','helm','chest','legs','boots','amulet'])+(weapon_cell(a['attribute'],'flat'),)+tuple(weapon_cell(a['defense'][k], ARMOUR_DEFENSE[k][4]) for k in ARMOUR_DEFENSE) for a in armour_tiers])
page('recipes','Production and equipment recipes','Proposed ingredients and unlocks. Instant crafting/enhancing preparation grants no skill XP. Boss blueprint entries reference a previous-tier encounter; they do not require the crafted output. Blueprint 5% is the chance of any blueprint from that boss pool, not 5% independently per recipe.', ['Recipe','Output','Skill level','Inputs','Method','Unlock'],[(r['id'],names[r['output_id']],f"{r['skill']} {r['required_level']}",', '.join(f"{x['quantity']} × {names[x['item_id']]}" for x in r['inputs']),r['method'],r['unlock'].get('boss_id','automatic at skill level')) for r in recipes])
page('training','Crafting and enhancing training','Proposed balance. Each action consumes one practice material. Only one primary idle action can run; maximum session duration is eight hours.', ['ID','Skill level','Material','Seconds','XP'],[(r['id'],f"{r['skill']} {r['required_level']}",names[r['input_item']],r['base_action_seconds'],r['xp_per_action']) for r in training])
page('constellations','Starweaving constellations','Proposed balance. Studying a constellation is an idle action in the one action slot. Each completed study cycle charts its stars; every rank adds a permanent bonus to the target skill. Total bonus per skill and effect is capped at '+str(BONUS_CAP_PERCENT)+'%. See ../../gameplay/STARWEAVING.md.', ['ID','Name','Starweaving level','Target skill','Effect','Per rank','Ranks','Cycles per rank','Seconds','XP'],[(c['id'],c['name'],c['required_level'],c['target_skill'],c['effect'],f"+{c['per_rank_percent']}%",c['ranks'],c['cycles_per_rank'],c['base_action_seconds'],c['xp_per_action']) for c in constellations])
page('bosses','Legacy world bosses and hidden weapons',f'Superseded {TIERS}-boss proposal retained for history. The final supplied encounter contract is in ../encounters/README.md.', ['Boss ID','Name','Combat level','Region','Hidden weapon','Blueprints'],[(b['id'],b['name'],b['combat_level'],b['region'],names[b['hidden_drop']['item_id']],len(b['blueprint_pool'])) for b in bosses])
page('boss_schedule','Legacy daily world boss spawn slots','Superseded 36-spawn proposal retained for history. The final supplied World Boss contract is in ../encounters/README.md.', ['Slot','UTC spawn','Day zero boss','Daily rotation formula'],[(s['slot'],s['spawn_utc'],s['day_zero_boss_id'],s['daily_boss_index_formula']) for s in schedule])
index = f'# Content catalogue index\n\nGenerated economy tables are proposed and editable. Every individual skill has {MAX_LEVEL} levels on one shared XP curve (fastest route to {MAX_LEVEL}: about {round(curve_hours)} hours); there are {TIERS} item tiers, not {TIERS} skill levels. The final supplied monster and World Boss encounter contract is indexed below but kept in `catalogue/encounters/`.\n\n'
index += table(['Family','Entries','Catalogue'],[(f,len([r for r in resources if r['family']==f]),f'[{f}](tables/{f}.md)') for f in sorted(set(r['family'] for r in resources))])
index += '\n' + table(['Content','Count','Catalogue'], [('Craftable equipment',len(types)*TIERS,'[Equipment](tables/equipment.md)'),('Hidden boss weapons',TIERS,'[Equipment](tables/equipment.md)'),('Weapon stat-line tiers',len(weapon_tiers),'[Weapon stat lines](tables/weapon_stats.md)'),('Armour and amulet stat-line tiers',len(armour_tiers),'[Armour and amulet stat lines](tables/armour_stats.md)'),('All recipes',len(recipes),'[Recipes](tables/recipes.md)'),('Training actions',len(training),'[Training](tables/training.md)'),('Starweaving constellations',len(constellations),'[Constellations](tables/constellations.md)'),('Legacy proposed world bosses',len(bosses),'[Legacy bosses](tables/bosses.md)'),('Legacy daily boss spawns',36,'[Legacy schedule](tables/boss_schedule.md)'),('Final catalog monsters',216,'[Encounter catalogue](encounters/README.md)'),('Active first-region loot profiles',2,'[Encounter catalogue](encounters/README.md#active-first-region-loot)'),('Final World Bosses',4,'[World Boss system](encounters/WORLD_BOSS_SYSTEM.md)')])
index += '\n## Per-skill milestones\n\n' + table(['Tier','Relevant skill level','Home region','Ores found here','Logs found here'], [(t['tier'],t['unlock_level'],t['region'],', '.join(r['name'] for r in resources if r['family']=='ore' and t['region'] in r['regions']),', '.join(r['name'] for r in resources if r['family']=='wood' and t['region'] in r['regions'])) for t in tiers])
xp_rows = [(level, f'{xp:,}', f'{curve[level]-xp:,}' if level < MAX_LEVEL else 'max') for level, xp in enumerate(curve, start=1)]
index += f'\n## XP curve\n\nShared by every skill and combat attribute. XP stops at {curve[-1]:,} (level {MAX_LEVEL}); reaching it marks the skill Mastered (buff to be designed). Every idle action earns 2,880 XP/hour at tier 1 and 15% more per tier.\n\n' + table(['Level','Total XP','XP to next'], xp_rows)
(CATALOGUE/'INDEX.md').write_text(index)
print(json.dumps({'resources':len(resources),'equipment':len(equipment),'recipes':len(recipes),'bosses':len(bosses),'spawns_per_day':len(schedule),'independent_skills':len(skills)}))
