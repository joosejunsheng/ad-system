#!/usr/bin/env python3
"""Write data/content/combat_xp_curve.json: the combat attributes' own level
curve (decision 159). Skills keep xp_curve.json.

The shared skill curve assumes XP/hour grows 15% per tier. Combat does not:
the balance audit (`go run ./cmd/balanceaudit -mode farm`) measures Hearthmeadow
at about 3,120 XP/hour at level 1 and 4,070 at level 20, and Ironroot Quarry
and Tideglass Coast at arrival gear pay no more. On the shared curve that put
level 20 at about 58 hours and kept players in region 1 for a week.

The curve is exponential (founder direction, same day): each level needs
GROWTH times the XP of the one before, because later monsters pay far more XP
per kill. The XP for level 2 is solved so that the weapon's attribute reaches
99 in HOURS_TO_MAX hours with the default emblem (it takes 75% of each win's
XP), at Hearthmeadow's measured 3,120 XP/hour growing 1.52% per level (its
measured slope from level 1 to 20, extended). Most of the time sits in the
last levels: half of it comes after about level 90.
Levels past 30 depend on later zones' XP, which is not balanced yet; their
hours are this curve's nominal target until those zones are tuned to it.
"""
import json
from pathlib import Path

MAX_LEVEL = 99
GROWTH = 1.085               # each level needs 8.5% more XP than the one before
HOURS_TO_MAX = 4000          # weapon attribute, default emblem (~3,000 h without one)
WEAPON_SHARE = 0.75          # decision 78: 75% of a win's XP to the weapon's attribute
BASE_RATE = 3120             # measured Hearthmeadow XP/hour at level 1
RATE_SLOPE = 0.0152          # measured growth per level (level 1 -> 20)

DATA = Path(__file__).resolve().parents[1] / 'data' / 'content'


def sig3(x):
    step = 10 ** max(0, len(str(int(x))) - 3)
    return int(round(x / step) * step)


def curve():
    rate = lambda level: BASE_RATE * (1 + RATE_SLOPE * (level - 1))
    # XP for level L+1 is first * GROWTH^(L-1); `first` makes the hours add up.
    hours_per_xp = sum(GROWTH ** (level - 1) / (WEAPON_SHARE * rate(level)) for level in range(1, MAX_LEVEL))
    first = HOURS_TO_MAX / hours_per_xp
    need = [max(10, sig3(first * GROWTH ** (level - 1))) for level in range(1, MAX_LEVEL)]
    for k in range(1, len(need)):
        if need[k] <= need[k - 1]:
            need[k] = need[k - 1] + (10 if need[k - 1] < 10000 else 100)
    cumulative = [0]
    for n in need:
        cumulative.append(cumulative[-1] + n)
    # Hours on the model, per level, after rounding.
    spent = [0.0]
    for level, n in zip(range(1, MAX_LEVEL), need):
        spent.append(spent[-1] + n / (WEAPON_SHARE * rate(level)))
    return cumulative, spent


def main():
    cumulative, spent = curve()
    milestones = {str(level): round(spent[level - 1], 1) for level in (2, 10, 11, 15, 20, 22, 25, 30, 40, 50, 60, 75, 90, 99)}
    out = {
        'status': 'proposed',
        'decision': 159,
        'applies_to': 'combat attributes (weapon and emblem tracks); skills use xp_curve.json',
        'max_level': MAX_LEVEL,
        'max_xp': cumulative[-1],
        'formula': f'exponential: each level needs {GROWTH:g}x the XP of the one before; level 2 is set so the weapon attribute reaches 99 in {HOURS_TO_MAX:,} hours with the default emblem '
                   f'({WEAPON_SHARE:g} of each win) at the measured Hearthmeadow rate ({BASE_RATE:,} XP/hour at level 1, +{RATE_SLOPE * 100:g}% per level); 3 significant figures',
        'hours_to_level_with_default_emblem': milestones,
        'levels': [{'level': level, 'cumulative_xp': xp} for level, xp in enumerate(cumulative, start=1)],
    }
    (DATA / 'combat_xp_curve.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(milestones))


if __name__ == '__main__':
    main()
