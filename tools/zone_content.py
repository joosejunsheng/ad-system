"""Authored identity for combat zones 2-12 (decisions 118 and 120).

Hearthmeadow's hand-reviewed set lives in build_catalogue.py. Every later zone
gets the same treatment from this file: fuller normal-monster names, gear
named after (and dropping only from) the monster that carries it, a themed
material table per monster, and a boss challenge with its Sigil and trophies.

Gear names follow build_catalogue.DROP_SLOTS order: normals 1-4 carry one item
each (legs, shield, gloves, helm); elites 1-4 carry two each (staff+chest,
bow+boots, sword+gloves, dagger+shield); boss 1 carries sword, chest, amulet,
earring and boss 2 axe, legs, ring.
"""

# Display names for normals whose catalogue name is one generic word. IDs,
# stats and art keys never change.
NORMAL_NAMES = {
    'ironroot_quarry': ['Quarry Mole', 'Clockwork Harrier', 'Drill Automaton', 'Ore Gnawer', 'Slag Lizard', 'Brass Wasp',
                        'Rubble Golem', 'Fuse Spark', 'Tunnel Rat', 'Wandering Mine', 'Shaft Bat', 'Cart Gremlin'],
    'tideglass_coast': ['Glassback Crab', 'Brine Gull', 'Tide Nymph', 'Kelp Stalker', 'Lantern Eel', 'Barnacle Brute',
                        'Glasswork Drone', 'Tidepool Lurker', 'Foam Wisp', 'Drowned Raider', 'Glass Ray', 'Shell Mimic'],
    'thornwatch_marsh': ['Bogshell Tortoise', 'Mire Gnat', 'Fen Hexer', 'Bile Toad', 'Reed Stalker', 'Marsh Crocodile',
                         'Bog Husk', 'Giant Siltworm', 'Fen Kite', 'Fenlight Wisp', 'Mire Ghoul', 'Peat Slime'],
    'sunken_archive': ['Stacks Sentinel', 'Paper Familiar', 'Drowned Curator', 'Vellum Gnawer', 'Ink Eel', 'Shelf Golem',
                       'Tome Mimic', 'Sunken Archer', 'Hollow Scholar', 'Candle Wisp', 'Gilt Scarab', 'Living Folio'],
    'stormpeak_range': ['Thunder Ram', 'Storm Roc', 'Static Wisp', 'Snow Lynx', 'Squall Drake', 'Highland Yak',
                        'Granite Golem', 'Ridge Stormhunter', 'Frozen Husk', 'Sleet Sprite', 'Crag Condor', 'Cliff Ibex'],
    'obsidian_foundry': ['Furnace Hound', 'Bellows Drone', 'Ember Wisp', 'Slag Skitterer', 'Magma Serpent', 'Anvil Brute',
                         'Foundry Guardian', 'Soot Rifleman', 'Cinder Husk', 'Forge Spark', 'Obsidian Beetle', 'Smoke Shade'],
    'moonveil_necropolis': ['Gravebound Revenant', 'Silver Moonbat', 'Wailing Specter', 'Crypt Skulker', 'Pale Soulflame',
                            'Bone Tombbreaker', 'Coffin Mimic', 'Skeletal Archer', 'Grave Shade', 'Moonlit Wisp', 'Tomb Scarab',
                            'Ossuary Priest'],
    'verdant_expanse': ['Canopy Gorilla', 'Jade Mantis', 'Bloom Oracle', 'Striped Thorncat', 'Drifting Sunspore', 'Jungle Brute',
                        'Bark Guardian', 'Vine Stalker', 'Overgrown Husk', 'Pollen Sprite', 'Emerald Beetle', 'Moss Slime'],
    'crystal_rift': ['Quartz Golem', 'Prism Shardwing', 'Refracted Wisp', 'Glint Stalker', 'Singing Crystal', 'Geode Brute',
                     'Facet Guardian', 'Shard Marksman', 'Crystallized Husk', 'Glimmer Sprite', 'Crystal Scarab', 'Rift Ooze'],
    'voidborne_citadel': ['Void Sentinel', 'Nether Imp', 'Shadow Adept', 'Citadel Hound', 'Null Spark', 'Warped Brute',
                          'Gate Guardian', 'Void Cultist', 'Fallen Legionnaire', 'Umbral Wisp', 'Abyss Scarab', 'Void Slime'],
    'astral_wastes': ['Star Carapace', 'Astral Wisp', 'Starfall Acolyte', 'Dune Riftstalker', 'Comet Drake', 'Hollowstar Brute',
                      'Orbit Sentinel', 'Wasteland Ranger', 'Fallen Constellation', 'Stardust Sprite', 'Meteor Scarab',
                      'Nebula Ooze'],
}

# Nineteen gear names per zone, in DROP_SLOTS order (see module docstring).
ZONE_GEAR_NAMES = {
    'ironroot_quarry': [
        'Molehide Breeches', 'Harrier Wing Buckler', 'Drillbit Gauntlets', 'Gnawer Tooth Helm',
        'Wardenflame Staff', 'Forgewarden Cuirass', "Siren's Echo Bow", 'Quarrysong Boots',
        "Foreman's Razor", 'Razorwing Grips', "Surveyor's Spike", 'Slagplate Shield',
        'Kingsvein Blade', 'Bedrock Hauberk', 'Crown Core Amulet', 'Kingsvein Earrings',
        'Mawsplitter Axe', 'Deep Maw Greaves', 'Deepfang Ring'],
    'tideglass_coast': [
        'Crabshell Legguards', 'Gullwing Targe', 'Nymphweave Gloves', 'Kelpcrown Helm',
        'Coralspire Staff', 'Bastion Coralplate', 'Stormwake Longbow', 'Wavestride Boots',
        'Riptide Saber', 'Undertow Grips', "Captain's Saltknife", 'Saltforged Bulwark',
        'Leviathan Fang Blade', 'Saltscale Mail', 'Abyssal Pearl Amulet', 'Tidecaller Earrings',
        'Glassreap Axe', 'Shardwoven Greaves', "Reaper's Lens Ring"],
    'thornwatch_marsh': [
        'Tortoiseshell Legguards', 'Gnatwing Buckler', 'Hexwoven Gloves', 'Bile Toad Hood',
        'Rotfen Staff', 'Behemoth Hide Coat', 'Plagueglass Bow', 'Witchwalk Boots',
        'Needlewing Blade', 'Broodsilk Gloves', 'Mirewatch Sickle', "Reaper's Mire Shield",
        'Hydrafang Sword', 'Hydrascale Hauberk', 'Hydra Eye Amulet', 'Hydra Tooth Earrings',
        "Thorn King's Axe", 'Briarcrown Greaves', 'Thorn Signet Ring'],
    'sunken_archive': [
        'Stacksteel Greaves', 'Origami Buckler', "Curator's Gloves", 'Vellum Helm',
        "Indexer's Rod", 'Catalogue Cuirass', "Lecturer's Longbow", 'Abyssal Slippers',
        'Marginalia Blade', 'Inkstained Grips', "Archivist's Letter Knife", 'Waterlogged Tome Shield',
        'Black Tome Blade', 'Blackbinding Mail', 'Ink-Heart Amulet', 'Quill Earrings',
        "Librarian's Axe", 'Drowned Greaves', 'Seal of the Stacks'],
    'stormpeak_range': [
        'Ramhorn Legguards', 'Rocfeather Shield', 'Static Gloves', 'Lynxfur Hood',
        'Tempest Staff', 'Titanplate Cuirass', 'Froststorm Bow', "Oracle's Snowtreads",
        'Skyfang Sabre', 'Alpha Pelt Grips', 'Thunderclad Dirk', "Champion's Stormshield",
        'Stormcrown Blade', 'Squallscale Mail', 'Eye of the Storm Amulet', 'Thunderclap Earrings',
        'Whiteout Axe', 'Avalanche Greaves', 'Frostbite Ring'],
    'obsidian_foundry': [
        'Houndplate Greaves', 'Bellows Buckler', 'Emberweave Gloves', 'Slagshell Helm',
        'Obsidian Staff', 'Juggernaut Plate', 'Crucible Bow', "Seer's Ashen Boots",
        "Executioner's Blade", 'Sootstep Gauntlets', "Marshal's Rivet Dagger", 'Forgeheart Bulwark',
        'Anvilborn Sword', 'Worldforge Cuirass', 'Anvil Heart Amulet', 'Hammerspark Earrings',
        "Emperor's Cinder Axe", 'Cinderguard Greaves', 'Ember Crown Ring'],
    'moonveil_necropolis': [
        'Gravebound Greaves', 'Moonbat Wing Shield', 'Wailing Wraps', "Skulker's Cowl",
        'Mausoleum Staff', "Guardian's Tomb Plate", "Necromancer's Bonebow", 'Moonveil Slippers',
        'Gravewind Blade', "Assassin's Grave Gloves", "Crypt Lord's Stiletto", 'Cryptstone Shield',
        "Regent's Pale Sword", 'Pale Court Mail', "Regent's Locket", 'Moonpale Earrings',
        'Moon Eater Axe', 'Eclipse Greaves', 'Devoured Moon Ring'],
    'verdant_expanse': [
        'Gorillahide Greaves', 'Mantis Shell Shield', 'Bloomweave Gloves', 'Thorncat Hood',
        'Ironbark Staff', 'Elderbark Cuirass', 'Venombloom Bow', "Seer's Petal Boots",
        'Razorvine Blade', 'Panther Claw Grips', "Warchief's Fang Dagger", 'Primal Hide Shield',
        'Rootking Blade', 'Heartwood Mail', 'Seed of Ages Amulet', 'Rootcurl Earrings',
        'Verdant Maw Axe', 'Mawvine Greaves', 'Overgrowth Ring'],
    'crystal_rift': [
        'Quartzplate Greaves', 'Shardwing Shield', 'Refraction Gloves', 'Glint Helm',
        'Prismatic Staff', 'Bulwark Crystal Plate', 'Choirsong Bow', 'Shardstep Boots',
        'Riftclaw Blade', 'Prowler Grips', "Warden's Shard Dagger", 'Crystal Warden Shield',
        "Crystal King's Sword", 'Faceted Royal Mail', 'Kingsprism Amulet', 'Facet Earrings',
        'Riftsplitter Axe', 'Sovereign Greaves', 'Ring of the Rift'],
    'voidborne_citadel': [
        'Voidplate Greaves', 'Imp Horn Buckler', "Adept's Shadow Gloves", 'Houndskull Helm',
        'Citadel Staff', 'Bulwark Voidmail', "Cantor's Hymnbow", 'Void Cantor Boots',
        'Nightrift Blade', 'Riftstalker Grips', 'Dread Dagger', "Marshal's Dread Shield",
        "Null Commander's Blade", 'Nullplate Cuirass', 'Null Sigil Amulet', "Commander's Earrings",
        "Herald's Void Axe", 'Voidwalk Greaves', "Herald's Ring"],
    'astral_wastes': [
        'Carapace Greaves', 'Wisplight Shield', "Acolyte's Starwraps", 'Riftstalker Helm',
        'Eclipse Staff', "Arbiter's Eclipse Plate", "Seer's Starbow", 'Astral Treads',
        'Phaseclaw Blade', 'Phase Grips', 'Starforged Dirk', "Executioner's Starshield",
        "Devourer's Fang", 'Event Horizon Mail', 'Singularity Amulet', 'Starhunger Earrings',
        'Last Light Axe', 'Dying Star Greaves', 'Ring of the Last Star'],
}

# Ironroot and Tideglass were authored entry by entry (decision 118):
# (family, tier, chance, min, max).
EXPLICIT_LOOT = {
    'ironroot_quarry_normal_01_mole': [('hide', 2, .75, 1, 1), ('ore', 2, .35, 1, 1), ('gem', 3, .08, 1, 1)],
    'ironroot_quarry_normal_02_harrier': [('fibre', 2, .45, 1, 1), ('ore', 2, .40, 1, 1), ('gem', 2, .12, 1, 1)],
    'ironroot_quarry_normal_03_driller': [('ore', 2, .65, 1, 2), ('ore', 3, .12, 1, 1), ('gem', 2, .15, 1, 1)],
    'ironroot_quarry_normal_04_gnawer': [('hide', 2, .60, 1, 1), ('ore', 2, .45, 1, 1), ('gem', 2, .12, 1, 1)],
    'ironroot_quarry_normal_05_lizard': [('hide', 2, .70, 1, 1), ('ore', 2, .30, 1, 1), ('gem', 2, .15, 1, 1)],
    'ironroot_quarry_normal_06_wasp': [('ore', 2, .45, 1, 1), ('fibre', 2, .35, 1, 1), ('gem', 2, .12, 1, 1)],
    'ironroot_quarry_normal_07_golem': [('ore', 2, .70, 1, 2), ('gem', 2, .20, 1, 1), ('ore', 3, .10, 1, 1)],
    'ironroot_quarry_normal_08_spark': [('gem', 2, .40, 1, 1), ('ore', 2, .25, 1, 1), ('gem', 3, .06, 1, 1)],
    'ironroot_quarry_normal_09_rat': [('hide', 2, .70, 1, 1), ('fish', 2, .25, 1, 1), ('herb', 2, .20, 1, 1)],
    'ironroot_quarry_normal_10_mine': [('ore', 2, .55, 1, 1), ('gem', 2, .25, 1, 1), ('ore', 3, .12, 1, 1)],
    'ironroot_quarry_normal_11_bat': [('hide', 2, .55, 1, 1), ('fibre', 2, .30, 1, 1), ('herb', 2, .25, 1, 1)],
    'ironroot_quarry_normal_12_gremlin': [('wood', 2, .45, 1, 1), ('ore', 2, .40, 1, 1), ('fibre', 2, .25, 1, 1)],
    'ironroot_quarry_elite_01_forge_warden': [('ore', 3, .70, 1, 2), ('gem', 3, .35, 1, 1), ('ore', 2, .45, 1, 2)],
    'ironroot_quarry_elite_02_quarry_siren': [('gem', 3, .50, 1, 2), ('herb', 3, .40, 1, 2), ('gem', 2, .40, 1, 1)],
    'ironroot_quarry_elite_03_razorwing_foreman': [('hide', 3, .65, 1, 2), ('ore', 3, .45, 1, 2), ('fibre', 3, .30, 1, 1)],
    'ironroot_quarry_elite_04_molten_surveyor': [('ore', 3, .60, 1, 2), ('gem', 3, .40, 1, 1), ('wood', 3, .35, 1, 2)],
    'ironroot_quarry_boss_01_the_quarry_king': [('ore', 3, 1.0, 2, 3), ('gem', 3, 1.0, 2, 3), ('ore', 2, .75, 1, 2), ('hide', 3, .75, 1, 2), ('gem', 4, .20, 1, 1), ('ore', 4, .12, 1, 1)],
    'ironroot_quarry_boss_02_the_deep_maw': [('hide', 3, 1.0, 2, 3), ('ore', 3, 1.0, 2, 3), ('gem', 3, .75, 1, 2), ('fish', 3, .50, 1, 2), ('hide', 4, .35, 1, 2), ('gem', 4, .30, 1, 1)],
    'tideglass_coast_normal_01_crab': [('hide', 3, .70, 1, 1), ('fish', 3, .40, 1, 1), ('gem', 4, .08, 1, 1)],
    'tideglass_coast_normal_02_gull': [('fibre', 3, .45, 1, 1), ('fish', 3, .50, 1, 1), ('hide', 3, .20, 1, 1)],
    'tideglass_coast_normal_03_nymph': [('herb', 3, .55, 1, 1), ('gem', 3, .20, 1, 1), ('gem', 4, .06, 1, 1)],
    'tideglass_coast_normal_04_stalker': [('fibre', 3, .65, 1, 1), ('herb', 3, .30, 1, 1), ('wood', 3, .20, 1, 1)],
    'tideglass_coast_normal_05_eel': [('fish', 3, .70, 1, 2), ('hide', 3, .30, 1, 1), ('gem', 3, .12, 1, 1)],
    'tideglass_coast_normal_06_brute': [('hide', 3, .70, 1, 1), ('ore', 3, .30, 1, 1), ('hide', 4, .10, 1, 1)],
    'tideglass_coast_normal_07_drone': [('gem', 3, .45, 1, 1), ('ore', 3, .35, 1, 1), ('gem', 4, .08, 1, 1)],
    'tideglass_coast_normal_08_lurker': [('hide', 3, .55, 1, 1), ('fish', 3, .40, 1, 1), ('herb', 3, .20, 1, 1)],
    'tideglass_coast_normal_09_wisp': [('herb', 3, .40, 1, 1), ('gem', 3, .30, 1, 1), ('fibre', 3, .20, 1, 1)],
    'tideglass_coast_normal_10_raider': [('wood', 3, .45, 1, 1), ('ore', 3, .35, 1, 1), ('gem', 3, .15, 1, 1)],
    'tideglass_coast_normal_11_ray': [('fish', 3, .55, 1, 1), ('hide', 3, .35, 1, 1), ('gem', 3, .12, 1, 1)],
    'tideglass_coast_normal_12_mimic': [('gem', 3, .35, 1, 1), ('ore', 3, .30, 1, 1), ('gem', 4, .10, 1, 1)],
    'tideglass_coast_elite_01_coral_bastion': [('gem', 4, .65, 1, 2), ('ore', 4, .45, 1, 2), ('fibre', 4, .30, 1, 1)],
    'tideglass_coast_elite_02_stormwake_siren': [('herb', 4, .65, 1, 2), ('gem', 4, .40, 1, 1), ('fish', 4, .45, 1, 2)],
    'tideglass_coast_elite_03_riptide_stalker': [('hide', 4, .70, 1, 2), ('fish', 4, .40, 1, 2), ('hide', 3, .45, 1, 2)],
    'tideglass_coast_elite_04_saltforged_captain': [('ore', 4, .65, 1, 2), ('wood', 4, .45, 1, 2), ('gem', 4, .30, 1, 1)],
    'tideglass_coast_boss_01_the_salt_leviathan': [('fish', 4, 1.0, 2, 3), ('hide', 4, 1.0, 2, 3), ('gem', 4, .75, 1, 2), ('herb', 4, .60, 1, 2), ('hide', 5, .25, 1, 1), ('gem', 5, .15, 1, 1)],
    'tideglass_coast_boss_02_the_glass_reaper': [('gem', 4, 1.0, 2, 3), ('ore', 4, 1.0, 2, 3), ('fibre', 4, .75, 1, 2), ('gem', 3, .75, 1, 2), ('gem', 5, .30, 1, 1), ('ore', 5, .12, 1, 1)],
}

# Zones 4-12 (decision 120): each monster's material families in order of
# importance, expanded by expand_loot. Normals list 3 families, elites 3 and
# bosses 4; the order matches the zone's monsters (12 normals, 4 elites, 2 bosses).
ZONE_FAMILIES = {
    'thornwatch_marsh': [
        'hide fish gem', 'fibre herb gem', 'herb gem fibre', 'fish herb gem', 'fibre wood herb', 'hide fish hide',
        'fibre wood gem', 'hide fish ore', 'hide fibre herb', 'herb gem fibre', 'hide ore gem', 'herb fish gem',
        'hide wood ore', 'herb gem fibre', 'fibre hide herb', 'ore hide gem',
        'hide fish herb gem', 'wood fibre herb gem'],
    'sunken_archive': [
        'ore gem ore', 'fibre gem herb', 'fibre gem herb', 'hide fibre hide', 'fish gem fish', 'ore gem ore',
        'wood gem gem', 'wood fibre ore', 'herb fibre gem', 'gem herb gem', 'hide gem ore', 'fibre wood gem',
        'ore gem fibre', 'herb gem fish', 'fibre hide gem', 'fish fibre wood',
        'fibre gem wood herb', 'fish herb gem fibre'],
    'stormpeak_range': [
        'hide ore hide', 'hide fibre gem', 'gem herb gem', 'hide herb hide', 'hide gem gem', 'hide fibre herb',
        'ore gem ore', 'wood hide ore', 'hide fibre gem', 'herb gem fibre', 'hide fibre gem', 'hide herb gem',
        'ore gem hide', 'herb gem fibre', 'hide fibre herb', 'ore hide wood',
        'hide gem ore herb', 'hide fibre gem fish'],
    'obsidian_foundry': [
        'ore hide gem', 'ore fibre gem', 'gem herb gem', 'hide ore hide', 'hide gem fish', 'ore gem ore',
        'ore gem gem', 'wood ore fibre', 'hide fibre ore', 'gem ore gem', 'hide gem ore', 'fibre gem herb',
        'ore gem hide', 'gem herb ore', 'hide fibre ore', 'ore gem wood',
        'ore gem hide wood', 'gem ore herb fibre'],
    'moonveil_necropolis': [
        'ore fibre gem', 'hide fibre herb', 'fibre gem herb', 'hide fibre gem', 'gem herb gem', 'ore gem ore',
        'wood gem gem', 'wood fibre ore', 'fibre herb gem', 'herb gem gem', 'hide gem ore', 'herb gem fibre',
        'ore gem wood', 'herb gem fibre', 'fibre hide gem', 'ore hide gem',
        'gem fibre ore herb', 'gem herb hide fish'],
    'verdant_expanse': [
        'hide wood fibre', 'fibre herb hide', 'herb gem herb', 'hide herb hide', 'herb fibre gem', 'hide fish hide',
        'wood herb wood', 'wood hide fibre', 'wood fibre gem', 'herb gem fibre', 'hide gem wood', 'herb fish gem',
        'wood herb gem', 'herb fibre gem', 'hide fibre herb', 'hide wood ore',
        'wood herb fibre gem', 'hide fish herb wood'],
    'crystal_rift': [
        'gem ore gem', 'fibre gem hide', 'gem herb gem', 'hide gem hide', 'gem ore gem', 'ore gem ore',
        'gem ore gem', 'wood gem fibre', 'hide fibre gem', 'herb gem fibre', 'hide gem ore', 'herb fish gem',
        'gem ore hide', 'gem herb fibre', 'hide gem fibre', 'ore gem wood',
        'gem ore hide herb', 'gem herb fibre fish'],
    'voidborne_citadel': [
        'ore gem ore', 'fibre herb gem', 'herb gem fibre', 'hide herb hide', 'gem ore gem', 'hide ore hide',
        'ore gem gem', 'herb fibre gem', 'ore hide gem', 'gem herb gem', 'hide gem ore', 'herb fish gem',
        'ore gem hide', 'gem herb fibre', 'hide fibre gem', 'ore hide wood',
        'ore hide gem fibre', 'gem herb fibre fish'],
    'astral_wastes': [
        'ore gem ore', 'gem herb gem', 'herb gem fibre', 'hide gem hide', 'hide gem gem', 'hide ore hide',
        'ore gem gem', 'wood hide fibre', 'gem herb gem', 'herb gem fibre', 'hide gem ore', 'herb fish gem',
        'ore gem hide', 'gem herb fibre', 'hide fibre gem', 'ore gem wood',
        'hide gem ore herb', 'gem fibre herb ore'],
}

# Normals cycle through four chance shapes so neighbours differ, as in the
# authored zones: (primary, secondary, rare next-tier third, primary max).
NORMAL_SHAPES = [(.70, .35, .08, 1), (.60, .40, .10, 1), (.65, .30, .12, 2), (.75, .25, .06, 1)]


def expand_loot(zone_tiers, zone_id, monsters):
    """Decision 120 material tables for one zone 4-12: normals drop the zone's
    low tier (third family one tier up, rare), elites and bosses the next tier
    up, bosses with a rare preview of the tier after. Tiers cap at 20, and a
    capped preview that would repeat an item is dropped."""
    low, high = zone_tiers
    normal_tier, upper = low, min(20, max(high, low + 1))
    preview = min(20, upper + 1)
    tables = {}
    for index, (monster, spec) in enumerate(zip(monsters, ZONE_FAMILIES[zone_id])):
        families = spec.split()
        if monster['rank'] == 'normal':
            first, second, third, top = NORMAL_SHAPES[index % len(NORMAL_SHAPES)]
            rows = [(families[0], normal_tier, first, 1, top), (families[1], normal_tier, second, 1, 1),
                    (families[2], min(20, normal_tier + 1), third, 1, 1)]
        elif monster['rank'] == 'elite':
            rows = [(families[0], upper, .65, 1, 2), (families[1], upper, .40, 1, 1), (families[2], normal_tier, .45, 1, 2)]
        else:
            rows = [(families[0], upper, 1.0, 2, 3), (families[1], upper, 1.0, 2, 3), (families[2], upper, .75, 1, 2),
                    (families[3], normal_tier, .75, 1, 2)]
            if preview > upper:
                rows += [(families[0], preview, .25, 1, 1), (families[1], preview, .15, 1, 1)]
        seen, unique = set(), []
        for row in rows:  # one line per item: merge a repeated family/tier
            key = (row[0], row[1])
            if key in seen:
                continue
            seen.add(key)
            unique.append(row)
        tables[monster['monster_id']] = unique
    return tables


# Boss challenges for zones 4-12 (decisions 119-120). Each final boss opens the
# next zone; Astral Wastes is the end of the chain.
CHALLENGE_CHAIN = [
    ('thornwatch_marsh', 'sunken_archive', ('Bog Hydra Fang', 'Thorn King Crown'),
     ('trophy_bog_hydra_fang', 'trophy_thorn_king_crown')),
    ('sunken_archive', 'stormpeak_range', ('Black Tome Page', "Drowned Librarian's Key"),
     ('trophy_black_tome_page', 'trophy_drowned_librarian_key')),
    ('stormpeak_range', 'obsidian_foundry', ('Storm Crown Shard', 'White Death Frost Core'),
     ('trophy_storm_crown_shard', 'trophy_white_death_frost_core')),
    ('obsidian_foundry', 'moonveil_necropolis', ('World Anvil Fragment', 'Cinder Emperor Ember'),
     ('trophy_world_anvil_fragment', 'trophy_cinder_emperor_ember')),
    ('moonveil_necropolis', 'verdant_expanse', ("Pale Regent's Sceptre", 'Moon Eater Eye'),
     ('trophy_pale_regent_sceptre', 'trophy_moon_eater_eye')),
    ('verdant_expanse', 'crystal_rift', ("Root King's Heartwood", 'Verdant Maw Tusk'),
     ('trophy_root_king_heartwood', 'trophy_verdant_maw_tusk')),
    ('crystal_rift', 'voidborne_citadel', ("Crystal King's Prism", 'Rift Sovereign Core'),
     ('trophy_crystal_king_prism', 'trophy_rift_sovereign_core')),
    ('voidborne_citadel', 'astral_wastes', ("Null Commander's Banner", "Void Herald's Horn"),
     ('trophy_null_commander_banner', 'trophy_void_herald_horn')),
    ('astral_wastes', '', ("Astral Devourer's Maw", 'Last Star Ember'),
     ('trophy_astral_devourer_maw', 'trophy_last_star_ember')),
]
