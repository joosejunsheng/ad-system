"""Region-led monster equipment display names. IDs and gameplay fields stay stable."""
ENDGAME_REGIONS = {'voidborne_citadel', 'astral_wastes'}
SLOTS = {'helm': 'Helm', 'chest': 'Chestplate', 'legs': 'Leggings', 'gloves': 'Gloves', 'boots': 'Boots', 'earring': 'Earrings'}

def apply_names(equipment, monsters):
    monsters = {m['monster_id']: m for m in monsters}
    for item in equipment:
        source = item['source']
        if source['type'] not in {'monster_drop', 'zone_rank_drop'}:
            continue
        monster = monsters[source['monster_id']]
        if monster['zone_id'] in ENDGAME_REGIONS:
            continue
        slot = SLOTS.get(item['slot'], item['slot'].title())
        if monster['rank'] == 'boss':
            prefix = monster['name'].removeprefix('The ')
            if prefix == 'Mossback the Pantry Thief':
                prefix = 'Mossback'
        else:
            prefix = monster['zone_name']
            if monster['rank'] == 'elite':
                prefix += ' Elite'
        if item['id'] == 'gear_hearthmeadow_old_well_warden_02':
            prefix = 'Hearthmeadow Warden'
        item['name'] = f'{prefix} {slot}'
    return equipment
