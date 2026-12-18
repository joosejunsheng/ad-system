"""Content-side contract for Go Catalog.ApplyChallengeLoot.

Configured rewards absent from frozen base loot are supplied by the runtime
per-monster overlay. Existing entries must agree exactly; base loot is not edited.
"""
def validate_challenge_reward(drops, item_id, chance):
    assert item_id and 0 < chance <= 1
    expected = {'item': item_id, 'chance': chance, 'min': 1, 'max': 1}
    matches = [drop for drop in drops if drop['item'] == item_id]
    assert len(matches) <= 1, ('duplicate challenge reward', item_id)
    for drop in matches:
        assert all(drop.get(key) == value for key, value in expected.items()), (item_id, drop)
    return expected
