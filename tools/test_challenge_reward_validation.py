import unittest
from challenge_reward_validation import validate_challenge_reward

class ChallengeRewards(unittest.TestCase):
    def test_missing_is_supplied_by_runtime_overlay(self):
        self.assertEqual(validate_challenge_reward([], 'sigil_test', .05), {'item':'sigil_test','chance':.05,'min':1,'max':1})
    def test_existing_is_preserved(self):
        reward={'item':'trophy_test','chance':1.0,'min':1,'max':1}
        self.assertEqual(validate_challenge_reward([reward], 'trophy_test', 1.0), reward)
    def test_wrong_existing_chance_rejected(self):
        with self.assertRaises(AssertionError): validate_challenge_reward([{'item':'s','chance':.5,'min':1,'max':1}], 's', .05)
    def test_wrong_existing_quantity_rejected(self):
        with self.assertRaises(AssertionError): validate_challenge_reward([{'item':'s','chance':.05,'min':2,'max':2}], 's', .05)
    def test_unrelated_materials_untouched(self):
        drops=[{'item':'ore_02','chance':1,'min':1,'max':3}]; original=[dict(drops[0])]
        validate_challenge_reward(drops,'s',.05); self.assertEqual(drops,original)
if __name__ == '__main__': unittest.main()
