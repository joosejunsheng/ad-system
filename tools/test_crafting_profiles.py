"""Identity, material reachability and targeted reconciliation regression."""
import copy
import json
import unittest
from crafting_profiles import DATA, apply

class CraftingProfilesTest(unittest.TestCase):
    def test_existing_identity_and_non_circular_sources(self):
        read = lambda name: json.loads((DATA / (name + '.json')).read_text())
        resources, equipment, recipes = [read(n) for n in ('resources','equipment','recipes')]
        original = copy.deepcopy((resources, equipment, recipes))
        apply(resources, equipment, recipes, read('boss_challenges'))
        self.assertEqual(original, (resources,equipment,recipes), 'targeted generation must be idempotent')
        crafted = [e for e in equipment if e['source']['type']=='recipe']
        self.assertEqual(len(crafted),280)
        recipe_by_id = {r['id']:r for r in recipes}
        resource_by_id = {r['id']:r for r in resources}
        for e in crafted:
            recipe = recipe_by_id[e['source']['recipe_id']]
            self.assertEqual(recipe['output_id'], e['id'])
            tier = e['tier']
            if tier <= 6: continue
            self.assertTrue(any(d['tier']==tier and d['source']['type'] in ('monster_drop','zone_rank_drop') for d in equipment), f'no independent essence source for {tier}')
            extra = [i for i in recipe['inputs'] if i['item_id'].startswith('crafting_')]
            self.assertEqual(len(extra),2)
            for i in extra:
                self.assertEqual(resource_by_id[i['item_id']]['tier'],tier)
            if tier >= 15:
                blueprint=resource_by_id[recipe['unlock']['item_id']]
                self.assertEqual(blueprint['source']['type'],'crafting_drop')
                self.assertNotIn(blueprint['id'], [i['item_id'] for i in recipe['inputs']])

if __name__ == '__main__': unittest.main()
