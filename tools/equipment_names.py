"""Apply authored regional equipment display names without changing gameplay."""
import json
from pathlib import Path

DISPLAY_NAMES = json.loads(Path(__file__).with_name('equipment_display_names.json').read_text())

def apply_names(equipment, monsters):
    for item in equipment:
        if item['source']['type'] in {'monster_drop', 'zone_rank_drop'} and item['id'] in DISPLAY_NAMES:
            item['name'] = DISPLAY_NAMES[item['id']]
    return equipment
