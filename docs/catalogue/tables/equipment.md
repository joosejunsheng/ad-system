# Equipment and weapons

Proposed templates. Every template has a stable equipment code and disclosed base range. Weapons (sword, axe, dagger, bow, staff and hidden boss weapons) roll several stat lines from weapon_stats.json; armour, amulets, rings and earrings use armour_stats.json. Monster target-farming gear is uncraftable: four selected normals, every elite and both bosses in each zone carry templates. Higher floors, not undisclosed line-count exceptions, make elite/boss and tier-19/20 unique gear stronger. Gear uses combat-level equip requirements, set per item rather than by tier; Hearthmeadow drops roll their tier from a range, the higher tier rarer (decision 74).

| Code | ID | Name | Combat level | Tiers | Stat | Initial range | Roll floor | Absolute cap | Attempts | Trade policy | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EQ-T01-SWORD-BASE | gear_sword_01 | Copper Sword | 1 | 1 | attack | 6–8 | 75% | 8 | 3 | free | recipe_gear_sword_01 |
| EQ-T01-AXE-BASE | gear_axe_01 | Copper Axe | 1 | 1 | attack | 7–9 | 75% | 9 | 3 | free | recipe_gear_axe_01 |
| EQ-T01-DAGGER-BASE | gear_dagger_01 | Copper Dagger | 1 | 1 | attack | 5–7 | 75% | 7 | 3 | free | recipe_gear_dagger_01 |
| EQ-T01-BOW-BASE | gear_bow_01 | Willow Bow | 1 | 1 | attack | 6–8 | 75% | 8 | 3 | free | recipe_gear_bow_01 |
| EQ-T01-STAFF-BASE | gear_staff_01 | Willow Staff | 1 | 1 | magic | 6–8 | 75% | 8 | 3 | free | recipe_gear_staff_01 |
| EQ-T01-SHIELD-BASE | gear_shield_01 | Copper Shield | 1 | 1 | defence | 6–8 | 75% | 8 | 3 | free | recipe_gear_shield_01 |
| EQ-T01-HELM-BASE | gear_helm_01 | Copper Helm | 1 | 1 | defence | 3–4 | 75% | 4 | 3 | free | recipe_gear_helm_01 |
| EQ-T01-CHEST-BASE | gear_chest_01 | Copper Chest | 1 | 1 | defence | 7–9 | 75% | 9 | 3 | free | recipe_gear_chest_01 |
| EQ-T01-LEGS-BASE | gear_legs_01 | Copper Legs | 1 | 1 | defence | 4–6 | 75% | 6 | 3 | free | recipe_gear_legs_01 |
| EQ-T01-GLOVES-BASE | gear_gloves_01 | Copper Gloves | 1 | 1 | defence | 2–3 | 75% | 3 | 3 | free | recipe_gear_gloves_01 |
| EQ-T01-BOOTS-BASE | gear_boots_01 | Copper Boots | 1 | 1 | defence | 3–4 | 75% | 4 | 3 | free | recipe_gear_boots_01 |
| EQ-T01-AMULET-BASE | gear_amulet_01 | Quartz Amulet | 1 | 1 | max_hp | 22–30 | 75% | 30 | 3 | free | recipe_gear_amulet_01 |
| EQ-T01-RING-BASE | gear_ring_01 | Quartz Ring | 1 | 1 | max_hp | 9–12 | 75% | 12 | 3 | free | recipe_gear_ring_01 |
| EQ-T01-EARRING-BASE | gear_earring_01 | Quartz Earring | 1 | 1 | max_hp | 11–15 | 75% | 15 | 3 | free | recipe_gear_earring_01 |
| EQ-T01-HIDDEN-SWORD | hidden_01 | Pantry Keyblade | 1 | 1 | attack | 6–8 | 75% | 8 | 4 | seal_eligible_bound | boss_01 |
| EQ-T02-SWORD-BASE | gear_sword_02 | Tin Sword | 3 | 2 | attack | 13–17 | 75% | 17 | 3 | free | recipe_gear_sword_02 |
| EQ-T02-AXE-BASE | gear_axe_02 | Tin Axe | 3 | 2 | attack | 15–20 | 75% | 20 | 3 | free | recipe_gear_axe_02 |
| EQ-T02-DAGGER-BASE | gear_dagger_02 | Tin Dagger | 3 | 2 | attack | 12–16 | 75% | 16 | 3 | free | recipe_gear_dagger_02 |
| EQ-T02-BOW-BASE | gear_bow_02 | Birch Bow | 3 | 2 | attack | 13–17 | 75% | 17 | 3 | free | recipe_gear_bow_02 |
| EQ-T02-STAFF-BASE | gear_staff_02 | Birch Staff | 3 | 2 | magic | 13–17 | 75% | 17 | 3 | free | recipe_gear_staff_02 |
| EQ-T02-SHIELD-BASE | gear_shield_02 | Tin Shield | 3 | 2 | defence | 8–11 | 75% | 11 | 3 | free | recipe_gear_shield_02 |
| EQ-T02-HELM-BASE | gear_helm_02 | Tin Helm | 3 | 2 | defence | 4–5 | 75% | 5 | 3 | free | recipe_gear_helm_02 |
| EQ-T02-CHEST-BASE | gear_chest_02 | Tin Chest | 3 | 2 | defence | 9–12 | 75% | 12 | 3 | free | recipe_gear_chest_02 |
| EQ-T02-LEGS-BASE | gear_legs_02 | Tin Legs | 3 | 2 | defence | 6–8 | 75% | 8 | 3 | free | recipe_gear_legs_02 |
| EQ-T02-GLOVES-BASE | gear_gloves_02 | Tin Gloves | 3 | 2 | defence | 3–4 | 75% | 4 | 3 | free | recipe_gear_gloves_02 |
| EQ-T02-BOOTS-BASE | gear_boots_02 | Tin Boots | 3 | 2 | defence | 4–5 | 75% | 5 | 3 | free | recipe_gear_boots_02 |
| EQ-T02-AMULET-BASE | gear_amulet_02 | Agate Amulet | 3 | 2 | max_hp | 45–60 | 75% | 60 | 3 | free | recipe_gear_amulet_02 |
| EQ-T02-RING-BASE | gear_ring_02 | Agate Ring | 3 | 2 | max_hp | 18–24 | 75% | 24 | 3 | free | recipe_gear_ring_02 |
| EQ-T02-EARRING-BASE | gear_earring_02 | Agate Earring | 3 | 2 | max_hp | 22–30 | 75% | 30 | 3 | free | recipe_gear_earring_02 |
| EQ-T02-HIDDEN-AXE | hidden_02 | Briar Oath | 3 | 2 | attack | 15–20 | 75% | 20 | 4 | seal_eligible_bound | boss_02 |
| EQ-T03-SWORD-BASE | gear_sword_03 | Iron Sword | 24 | 3 | attack | 18–24 | 75% | 24 | 3 | free | recipe_gear_sword_03 |
| EQ-T03-AXE-BASE | gear_axe_03 | Iron Axe | 24 | 3 | attack | 20–27 | 75% | 27 | 3 | free | recipe_gear_axe_03 |
| EQ-T03-DAGGER-BASE | gear_dagger_03 | Iron Dagger | 24 | 3 | attack | 16–21 | 75% | 21 | 3 | free | recipe_gear_dagger_03 |
| EQ-T03-BOW-BASE | gear_bow_03 | Pine Bow | 24 | 3 | attack | 18–24 | 75% | 24 | 3 | free | recipe_gear_bow_03 |
| EQ-T03-STAFF-BASE | gear_staff_03 | Pine Staff | 24 | 3 | magic | 18–24 | 75% | 24 | 3 | free | recipe_gear_staff_03 |
| EQ-T03-SHIELD-BASE | gear_shield_03 | Iron Shield | 24 | 3 | defence | 10–14 | 75% | 14 | 3 | free | recipe_gear_shield_03 |
| EQ-T03-HELM-BASE | gear_helm_03 | Iron Helm | 24 | 3 | defence | 5–7 | 75% | 7 | 3 | free | recipe_gear_helm_03 |
| EQ-T03-CHEST-BASE | gear_chest_03 | Iron Chest | 24 | 3 | defence | 12–16 | 75% | 16 | 3 | free | recipe_gear_chest_03 |
| EQ-T03-LEGS-BASE | gear_legs_03 | Iron Legs | 24 | 3 | defence | 8–11 | 75% | 11 | 3 | free | recipe_gear_legs_03 |
| EQ-T03-GLOVES-BASE | gear_gloves_03 | Iron Gloves | 24 | 3 | defence | 4–5 | 75% | 5 | 3 | free | recipe_gear_gloves_03 |
| EQ-T03-BOOTS-BASE | gear_boots_03 | Iron Boots | 24 | 3 | defence | 5–7 | 75% | 7 | 3 | free | recipe_gear_boots_03 |
| EQ-T03-AMULET-BASE | gear_amulet_03 | Jasper Amulet | 24 | 3 | max_hp | 59–79 | 75% | 79 | 3 | free | recipe_gear_amulet_03 |
| EQ-T03-RING-BASE | gear_ring_03 | Jasper Ring | 24 | 3 | max_hp | 24–32 | 75% | 32 | 3 | free | recipe_gear_ring_03 |
| EQ-T03-EARRING-BASE | gear_earring_03 | Jasper Earring | 24 | 3 | max_hp | 30–40 | 75% | 40 | 3 | free | recipe_gear_earring_03 |
| EQ-T03-HIDDEN-DAGGER | hidden_03 | Howl Between Leaves | 6 | 3 | attack | 16–21 | 75% | 21 | 4 | seal_eligible_bound | boss_03 |
| EQ-T04-SWORD-BASE | gear_sword_04 | Coalstone Sword | 28 | 4 | attack | 22–30 | 75% | 30 | 3 | free | recipe_gear_sword_04 |
| EQ-T04-AXE-BASE | gear_axe_04 | Coalstone Axe | 28 | 4 | attack | 26–35 | 75% | 35 | 3 | free | recipe_gear_axe_04 |
| EQ-T04-DAGGER-BASE | gear_dagger_04 | Coalstone Dagger | 28 | 4 | attack | 20–27 | 75% | 27 | 3 | free | recipe_gear_dagger_04 |
| EQ-T04-BOW-BASE | gear_bow_04 | Oak Bow | 28 | 4 | attack | 22–30 | 75% | 30 | 3 | free | recipe_gear_bow_04 |
| EQ-T04-STAFF-BASE | gear_staff_04 | Oak Staff | 28 | 4 | magic | 22–30 | 75% | 30 | 3 | free | recipe_gear_staff_04 |
| EQ-T04-SHIELD-BASE | gear_shield_04 | Coalstone Shield | 28 | 4 | defence | 14–19 | 75% | 19 | 3 | free | recipe_gear_shield_04 |
| EQ-T04-HELM-BASE | gear_helm_04 | Coalstone Helm | 28 | 4 | defence | 8–10 | 75% | 10 | 3 | free | recipe_gear_helm_04 |
| EQ-T04-CHEST-BASE | gear_chest_04 | Coalstone Chest | 28 | 4 | defence | 16–21 | 75% | 21 | 3 | free | recipe_gear_chest_04 |
| EQ-T04-LEGS-BASE | gear_legs_04 | Coalstone Legs | 28 | 4 | defence | 10–14 | 75% | 14 | 3 | free | recipe_gear_legs_04 |
| EQ-T04-GLOVES-BASE | gear_gloves_04 | Coalstone Gloves | 28 | 4 | defence | 5–7 | 75% | 7 | 3 | free | recipe_gear_gloves_04 |
| EQ-T04-BOOTS-BASE | gear_boots_04 | Coalstone Boots | 28 | 4 | defence | 8–10 | 75% | 10 | 3 | free | recipe_gear_boots_04 |
| EQ-T04-AMULET-BASE | gear_amulet_04 | Carnelian Amulet | 28 | 4 | max_hp | 74–99 | 75% | 99 | 3 | free | recipe_gear_amulet_04 |
| EQ-T04-RING-BASE | gear_ring_04 | Carnelian Ring | 28 | 4 | max_hp | 29–39 | 75% | 39 | 3 | free | recipe_gear_ring_04 |
| EQ-T04-EARRING-BASE | gear_earring_04 | Carnelian Earring | 28 | 4 | max_hp | 37–49 | 75% | 49 | 3 | free | recipe_gear_earring_04 |
| EQ-T04-HIDDEN-BOW | hidden_04 | Wellkeeper’s Promise | 9 | 4 | attack | 22–30 | 75% | 30 | 4 | seal_eligible_bound | boss_04 |
| EQ-T05-SWORD-BASE | gear_sword_05 | Silver Sword | 32 | 5 | attack | 28–37 | 75% | 37 | 3 | free | recipe_gear_sword_05 |
| EQ-T05-AXE-BASE | gear_axe_05 | Silver Axe | 32 | 5 | attack | 32–43 | 75% | 43 | 3 | free | recipe_gear_axe_05 |
| EQ-T05-DAGGER-BASE | gear_dagger_05 | Silver Dagger | 32 | 5 | attack | 26–34 | 75% | 34 | 3 | free | recipe_gear_dagger_05 |
| EQ-T05-BOW-BASE | gear_bow_05 | Maple Bow | 32 | 5 | attack | 28–37 | 75% | 37 | 3 | free | recipe_gear_bow_05 |
| EQ-T05-STAFF-BASE | gear_staff_05 | Maple Staff | 32 | 5 | magic | 28–37 | 75% | 37 | 3 | free | recipe_gear_staff_05 |
| EQ-T05-SHIELD-BASE | gear_shield_05 | Silver Shield | 32 | 5 | defence | 18–24 | 75% | 24 | 3 | free | recipe_gear_shield_05 |
| EQ-T05-HELM-BASE | gear_helm_05 | Silver Helm | 32 | 5 | defence | 9–12 | 75% | 12 | 3 | free | recipe_gear_helm_05 |
| EQ-T05-CHEST-BASE | gear_chest_05 | Silver Chest | 32 | 5 | defence | 20–27 | 75% | 27 | 3 | free | recipe_gear_chest_05 |
| EQ-T05-LEGS-BASE | gear_legs_05 | Silver Legs | 32 | 5 | defence | 14–18 | 75% | 18 | 3 | free | recipe_gear_legs_05 |
| EQ-T05-GLOVES-BASE | gear_gloves_05 | Silver Gloves | 32 | 5 | defence | 7–9 | 75% | 9 | 3 | free | recipe_gear_gloves_05 |
| EQ-T05-BOOTS-BASE | gear_boots_05 | Silver Boots | 32 | 5 | defence | 9–12 | 75% | 12 | 3 | free | recipe_gear_boots_05 |
| EQ-T05-AMULET-BASE | gear_amulet_05 | Citrine Amulet | 32 | 5 | max_hp | 89–119 | 75% | 119 | 3 | free | recipe_gear_amulet_05 |
| EQ-T05-RING-BASE | gear_ring_05 | Citrine Ring | 32 | 5 | max_hp | 35–47 | 75% | 47 | 3 | free | recipe_gear_ring_05 |
| EQ-T05-EARRING-BASE | gear_earring_05 | Citrine Earring | 32 | 5 | max_hp | 44–59 | 75% | 59 | 3 | free | recipe_gear_earring_05 |
| EQ-T05-HIDDEN-STAFF | hidden_05 | Antler of Returning | 12 | 5 | magic | 28–37 | 75% | 37 | 4 | seal_eligible_bound | boss_05 |
| EQ-T06-SWORD-BASE | gear_sword_06 | Gold Sword | 37 | 6 | attack | 34–45 | 75% | 45 | 3 | free | recipe_gear_sword_06 |
| EQ-T06-AXE-BASE | gear_axe_06 | Gold Axe | 37 | 6 | attack | 39–52 | 75% | 52 | 3 | free | recipe_gear_axe_06 |
| EQ-T06-DAGGER-BASE | gear_dagger_06 | Gold Dagger | 37 | 6 | attack | 30–40 | 75% | 40 | 3 | free | recipe_gear_dagger_06 |
| EQ-T06-BOW-BASE | gear_bow_06 | Ash Bow | 37 | 6 | attack | 34–45 | 75% | 45 | 3 | free | recipe_gear_bow_06 |
| EQ-T06-STAFF-BASE | gear_staff_06 | Ash Staff | 37 | 6 | magic | 34–45 | 75% | 45 | 3 | free | recipe_gear_staff_06 |
| EQ-T06-SHIELD-BASE | gear_shield_06 | Gold Shield | 37 | 6 | defence | 22–30 | 75% | 30 | 3 | free | recipe_gear_shield_06 |
| EQ-T06-HELM-BASE | gear_helm_06 | Gold Helm | 37 | 6 | defence | 11–15 | 75% | 15 | 3 | free | recipe_gear_helm_06 |
| EQ-T06-CHEST-BASE | gear_chest_06 | Gold Chest | 37 | 6 | defence | 26–34 | 75% | 34 | 3 | free | recipe_gear_chest_06 |
| EQ-T06-LEGS-BASE | gear_legs_06 | Gold Legs | 37 | 6 | defence | 17–23 | 75% | 23 | 3 | free | recipe_gear_legs_06 |
| EQ-T06-GLOVES-BASE | gear_gloves_06 | Gold Gloves | 37 | 6 | defence | 8–11 | 75% | 11 | 3 | free | recipe_gear_gloves_06 |
| EQ-T06-BOOTS-BASE | gear_boots_06 | Gold Boots | 37 | 6 | defence | 11–15 | 75% | 15 | 3 | free | recipe_gear_boots_06 |
| EQ-T06-AMULET-BASE | gear_amulet_06 | Garnet Amulet | 37 | 6 | max_hp | 104–139 | 75% | 139 | 3 | free | recipe_gear_amulet_06 |
| EQ-T06-RING-BASE | gear_ring_06 | Garnet Ring | 37 | 6 | max_hp | 42–56 | 75% | 56 | 3 | free | recipe_gear_ring_06 |
| EQ-T06-EARRING-BASE | gear_earring_06 | Garnet Earring | 37 | 6 | max_hp | 52–70 | 75% | 70 | 3 | free | recipe_gear_earring_06 |
| EQ-T06-HIDDEN-SWORD | hidden_06 | Miremother’s Mercy | 16 | 6 | attack | 34–45 | 75% | 45 | 4 | seal_eligible_bound | boss_06 |
| EQ-T07-SWORD-BASE | gear_sword_07 | Cobalt Sword | 20 | 7 | attack | 40–53 | 75% | 53 | 4 | free | recipe_gear_sword_07 |
| EQ-T07-AXE-BASE | gear_axe_07 | Cobalt Axe | 20 | 7 | attack | 46–61 | 75% | 61 | 4 | free | recipe_gear_axe_07 |
| EQ-T07-DAGGER-BASE | gear_dagger_07 | Cobalt Dagger | 20 | 7 | attack | 36–48 | 75% | 48 | 4 | free | recipe_gear_dagger_07 |
| EQ-T07-BOW-BASE | gear_bow_07 | Cedar Bow | 20 | 7 | attack | 40–53 | 75% | 53 | 4 | free | recipe_gear_bow_07 |
| EQ-T07-STAFF-BASE | gear_staff_07 | Cedar Staff | 20 | 7 | magic | 40–53 | 75% | 53 | 4 | free | recipe_gear_staff_07 |
| EQ-T07-SHIELD-BASE | gear_shield_07 | Cobalt Shield | 20 | 7 | defence | 28–38 | 75% | 38 | 4 | free | recipe_gear_shield_07 |
| EQ-T07-HELM-BASE | gear_helm_07 | Cobalt Helm | 20 | 7 | defence | 14–19 | 75% | 19 | 4 | free | recipe_gear_helm_07 |
| EQ-T07-CHEST-BASE | gear_chest_07 | Cobalt Chest | 20 | 7 | defence | 32–42 | 75% | 42 | 4 | free | recipe_gear_chest_07 |
| EQ-T07-LEGS-BASE | gear_legs_07 | Cobalt Legs | 20 | 7 | defence | 21–28 | 75% | 28 | 4 | free | recipe_gear_legs_07 |
| EQ-T07-GLOVES-BASE | gear_gloves_07 | Cobalt Gloves | 20 | 7 | defence | 10–14 | 75% | 14 | 4 | free | recipe_gear_gloves_07 |
| EQ-T07-BOOTS-BASE | gear_boots_07 | Cobalt Boots | 20 | 7 | defence | 14–19 | 75% | 19 | 4 | free | recipe_gear_boots_07 |
| EQ-T07-AMULET-BASE | gear_amulet_07 | Amethyst Amulet | 20 | 7 | max_hp | 122–162 | 75% | 162 | 4 | free | recipe_gear_amulet_07 |
| EQ-T07-RING-BASE | gear_ring_07 | Amethyst Ring | 20 | 7 | max_hp | 49–65 | 75% | 65 | 4 | free | recipe_gear_ring_07 |
| EQ-T07-EARRING-BASE | gear_earring_07 | Amethyst Earring | 20 | 7 | max_hp | 61–81 | 75% | 81 | 4 | free | recipe_gear_earring_07 |
| EQ-T07-HIDDEN-AXE | hidden_07 | Silent Bell | 20 | 7 | attack | 46–61 | 75% | 61 | 5 | seal_eligible_bound | boss_07 |
| EQ-T08-SWORD-BASE | gear_sword_08 | Nickel Sword | 24 | 8 | attack | 46–61 | 75% | 61 | 4 | free | recipe_gear_sword_08 |
| EQ-T08-AXE-BASE | gear_axe_08 | Nickel Axe | 24 | 8 | attack | 53–71 | 75% | 71 | 4 | free | recipe_gear_axe_08 |
| EQ-T08-DAGGER-BASE | gear_dagger_08 | Nickel Dagger | 24 | 8 | attack | 41–55 | 75% | 55 | 4 | free | recipe_gear_dagger_08 |
| EQ-T08-BOW-BASE | gear_bow_08 | Walnut Bow | 24 | 8 | attack | 46–61 | 75% | 61 | 4 | free | recipe_gear_bow_08 |
| EQ-T08-STAFF-BASE | gear_staff_08 | Walnut Staff | 24 | 8 | magic | 46–61 | 75% | 61 | 4 | free | recipe_gear_staff_08 |
| EQ-T08-SHIELD-BASE | gear_shield_08 | Nickel Shield | 24 | 8 | defence | 35–47 | 75% | 47 | 4 | free | recipe_gear_shield_08 |
| EQ-T08-HELM-BASE | gear_helm_08 | Nickel Helm | 24 | 8 | defence | 17–23 | 75% | 23 | 4 | free | recipe_gear_helm_08 |
| EQ-T08-CHEST-BASE | gear_chest_08 | Nickel Chest | 24 | 8 | defence | 40–53 | 75% | 53 | 4 | free | recipe_gear_chest_08 |
| EQ-T08-LEGS-BASE | gear_legs_08 | Nickel Legs | 24 | 8 | defence | 26–35 | 75% | 35 | 4 | free | recipe_gear_legs_08 |
| EQ-T08-GLOVES-BASE | gear_gloves_08 | Nickel Gloves | 24 | 8 | defence | 14–18 | 75% | 18 | 4 | free | recipe_gear_gloves_08 |
| EQ-T08-BOOTS-BASE | gear_boots_08 | Nickel Boots | 24 | 8 | defence | 17–23 | 75% | 23 | 4 | free | recipe_gear_boots_08 |
| EQ-T08-AMULET-BASE | gear_amulet_08 | Aquamarine Amulet | 24 | 8 | max_hp | 139–185 | 75% | 185 | 4 | free | recipe_gear_amulet_08 |
| EQ-T08-RING-BASE | gear_ring_08 | Aquamarine Ring | 24 | 8 | max_hp | 56–74 | 75% | 74 | 4 | free | recipe_gear_ring_08 |
| EQ-T08-EARRING-BASE | gear_earring_08 | Aquamarine Earring | 24 | 8 | max_hp | 69–92 | 75% | 92 | 4 | free | recipe_gear_earring_08 |
| EQ-T08-HIDDEN-DAGGER | hidden_08 | Ashen Testament | 24 | 8 | attack | 41–55 | 75% | 55 | 5 | seal_eligible_bound | boss_08 |
| EQ-T09-SWORD-BASE | gear_sword_09 | Chromite Sword | 28 | 9 | attack | 53–71 | 75% | 71 | 4 | free | recipe_gear_sword_09 |
| EQ-T09-AXE-BASE | gear_axe_09 | Chromite Axe | 28 | 9 | attack | 61–81 | 75% | 81 | 4 | free | recipe_gear_axe_09 |
| EQ-T09-DAGGER-BASE | gear_dagger_09 | Chromite Dagger | 28 | 9 | attack | 48–64 | 75% | 64 | 4 | free | recipe_gear_dagger_09 |
| EQ-T09-BOW-BASE | gear_bow_09 | Yew Bow | 28 | 9 | attack | 53–71 | 75% | 71 | 4 | free | recipe_gear_bow_09 |
| EQ-T09-STAFF-BASE | gear_staff_09 | Yew Staff | 28 | 9 | magic | 53–71 | 75% | 71 | 4 | free | recipe_gear_staff_09 |
| EQ-T09-SHIELD-BASE | gear_shield_09 | Chromite Shield | 28 | 9 | defence | 42–56 | 75% | 56 | 4 | free | recipe_gear_shield_09 |
| EQ-T09-HELM-BASE | gear_helm_09 | Chromite Helm | 28 | 9 | defence | 21–28 | 75% | 28 | 4 | free | recipe_gear_helm_09 |
| EQ-T09-CHEST-BASE | gear_chest_09 | Chromite Chest | 28 | 9 | defence | 47–63 | 75% | 63 | 4 | free | recipe_gear_chest_09 |
| EQ-T09-LEGS-BASE | gear_legs_09 | Chromite Legs | 28 | 9 | defence | 32–42 | 75% | 42 | 4 | free | recipe_gear_legs_09 |
| EQ-T09-GLOVES-BASE | gear_gloves_09 | Chromite Gloves | 28 | 9 | defence | 16–21 | 75% | 21 | 4 | free | recipe_gear_gloves_09 |
| EQ-T09-BOOTS-BASE | gear_boots_09 | Chromite Boots | 28 | 9 | defence | 21–28 | 75% | 28 | 4 | free | recipe_gear_boots_09 |
| EQ-T09-AMULET-BASE | gear_amulet_09 | Sapphire Amulet | 28 | 9 | max_hp | 158–210 | 75% | 210 | 4 | free | recipe_gear_amulet_09 |
| EQ-T09-RING-BASE | gear_ring_09 | Sapphire Ring | 28 | 9 | max_hp | 63–84 | 75% | 84 | 4 | free | recipe_gear_ring_09 |
| EQ-T09-EARRING-BASE | gear_earring_09 | Sapphire Earring | 28 | 9 | max_hp | 79–105 | 75% | 105 | 4 | free | recipe_gear_earring_09 |
| EQ-T09-HIDDEN-BOW | hidden_09 | Drowned Horizon | 28 | 9 | attack | 53–71 | 75% | 71 | 5 | seal_eligible_bound | boss_09 |
| EQ-T10-SWORD-BASE | gear_sword_10 | Titanium Sword | 32 | 10 | attack | 61–81 | 75% | 81 | 4 | free | recipe_gear_sword_10 |
| EQ-T10-AXE-BASE | gear_axe_10 | Titanium Axe | 32 | 10 | attack | 70–93 | 75% | 93 | 4 | free | recipe_gear_axe_10 |
| EQ-T10-DAGGER-BASE | gear_dagger_10 | Titanium Dagger | 32 | 10 | attack | 55–73 | 75% | 73 | 4 | free | recipe_gear_dagger_10 |
| EQ-T10-BOW-BASE | gear_bow_10 | Ironwood Bow | 32 | 10 | attack | 61–81 | 75% | 81 | 4 | free | recipe_gear_bow_10 |
| EQ-T10-STAFF-BASE | gear_staff_10 | Ironwood Staff | 32 | 10 | magic | 61–81 | 75% | 81 | 4 | free | recipe_gear_staff_10 |
| EQ-T10-SHIELD-BASE | gear_shield_10 | Titanium Shield | 32 | 10 | defence | 50–67 | 75% | 67 | 4 | free | recipe_gear_shield_10 |
| EQ-T10-HELM-BASE | gear_helm_10 | Titanium Helm | 32 | 10 | defence | 25–33 | 75% | 33 | 4 | free | recipe_gear_helm_10 |
| EQ-T10-CHEST-BASE | gear_chest_10 | Titanium Chest | 32 | 10 | defence | 56–75 | 75% | 75 | 4 | free | recipe_gear_chest_10 |
| EQ-T10-LEGS-BASE | gear_legs_10 | Titanium Legs | 32 | 10 | defence | 38–50 | 75% | 50 | 4 | free | recipe_gear_legs_10 |
| EQ-T10-GLOVES-BASE | gear_gloves_10 | Titanium Gloves | 32 | 10 | defence | 19–25 | 75% | 25 | 4 | free | recipe_gear_gloves_10 |
| EQ-T10-BOOTS-BASE | gear_boots_10 | Titanium Boots | 32 | 10 | defence | 25–33 | 75% | 33 | 4 | free | recipe_gear_boots_10 |
| EQ-T10-AMULET-BASE | gear_amulet_10 | Ruby Amulet | 32 | 10 | max_hp | 177–236 | 75% | 236 | 4 | free | recipe_gear_amulet_10 |
| EQ-T10-RING-BASE | gear_ring_10 | Ruby Ring | 32 | 10 | max_hp | 70–94 | 75% | 94 | 4 | free | recipe_gear_ring_10 |
| EQ-T10-EARRING-BASE | gear_earring_10 | Ruby Earring | 32 | 10 | max_hp | 88–118 | 75% | 118 | 4 | free | recipe_gear_earring_10 |
| EQ-T10-HIDDEN-STAFF | hidden_10 | Regent’s Last Word | 32 | 10 | magic | 61–81 | 75% | 81 | 5 | seal_eligible_bound | boss_10 |
| EQ-T11-SWORD-BASE | gear_sword_11 | Mithril Sword | 37 | 11 | attack | 68–91 | 75% | 91 | 4 | free | recipe_gear_sword_11 |
| EQ-T11-AXE-BASE | gear_axe_11 | Mithril Axe | 37 | 11 | attack | 79–105 | 75% | 105 | 4 | free | recipe_gear_axe_11 |
| EQ-T11-DAGGER-BASE | gear_dagger_11 | Mithril Dagger | 37 | 11 | attack | 62–82 | 75% | 82 | 4 | free | recipe_gear_dagger_11 |
| EQ-T11-BOW-BASE | gear_bow_11 | Amberwood Bow | 37 | 11 | attack | 68–91 | 75% | 91 | 4 | free | recipe_gear_bow_11 |
| EQ-T11-STAFF-BASE | gear_staff_11 | Amberwood Staff | 37 | 11 | magic | 68–91 | 75% | 91 | 4 | free | recipe_gear_staff_11 |
| EQ-T11-SHIELD-BASE | gear_shield_11 | Mithril Shield | 37 | 11 | defence | 61–81 | 75% | 81 | 4 | free | recipe_gear_shield_11 |
| EQ-T11-HELM-BASE | gear_helm_11 | Mithril Helm | 37 | 11 | defence | 30–40 | 75% | 40 | 4 | free | recipe_gear_helm_11 |
| EQ-T11-CHEST-BASE | gear_chest_11 | Mithril Chest | 37 | 11 | defence | 68–91 | 75% | 91 | 4 | free | recipe_gear_chest_11 |
| EQ-T11-LEGS-BASE | gear_legs_11 | Mithril Legs | 37 | 11 | defence | 46–61 | 75% | 61 | 4 | free | recipe_gear_legs_11 |
| EQ-T11-GLOVES-BASE | gear_gloves_11 | Mithril Gloves | 37 | 11 | defence | 22–30 | 75% | 30 | 4 | free | recipe_gear_gloves_11 |
| EQ-T11-BOOTS-BASE | gear_boots_11 | Mithril Boots | 37 | 11 | defence | 30–40 | 75% | 40 | 4 | free | recipe_gear_boots_11 |
| EQ-T11-AMULET-BASE | gear_amulet_11 | Amber Amulet | 37 | 11 | max_hp | 198–264 | 75% | 264 | 4 | free | recipe_gear_amulet_11 |
| EQ-T11-RING-BASE | gear_ring_11 | Amber Ring | 37 | 11 | max_hp | 79–105 | 75% | 105 | 4 | free | recipe_gear_ring_11 |
| EQ-T11-EARRING-BASE | gear_earring_11 | Amber Earring | 37 | 11 | max_hp | 99–132 | 75% | 132 | 4 | free | recipe_gear_earring_11 |
| EQ-T11-HIDDEN-SWORD | hidden_11 | Amber Farewell | 37 | 11 | attack | 68–91 | 75% | 91 | 5 | seal_eligible_bound | boss_11 |
| EQ-T12-SWORD-BASE | gear_sword_12 | Adamant Sword | 42 | 12 | attack | 77–103 | 75% | 103 | 4 | free | recipe_gear_sword_12 |
| EQ-T12-AXE-BASE | gear_axe_12 | Adamant Axe | 42 | 12 | attack | 88–118 | 75% | 118 | 4 | free | recipe_gear_axe_12 |
| EQ-T12-DAGGER-BASE | gear_dagger_12 | Adamant Dagger | 42 | 12 | attack | 70–93 | 75% | 93 | 4 | free | recipe_gear_dagger_12 |
| EQ-T12-BOW-BASE | gear_bow_12 | Witchhazel Bow | 42 | 12 | attack | 77–103 | 75% | 103 | 4 | free | recipe_gear_bow_12 |
| EQ-T12-STAFF-BASE | gear_staff_12 | Witchhazel Staff | 42 | 12 | magic | 77–103 | 75% | 103 | 4 | free | recipe_gear_staff_12 |
| EQ-T12-SHIELD-BASE | gear_shield_12 | Adamant Shield | 42 | 12 | defence | 73–97 | 75% | 97 | 4 | free | recipe_gear_shield_12 |
| EQ-T12-HELM-BASE | gear_helm_12 | Adamant Helm | 42 | 12 | defence | 36–48 | 75% | 48 | 4 | free | recipe_gear_helm_12 |
| EQ-T12-CHEST-BASE | gear_chest_12 | Adamant Chest | 42 | 12 | defence | 82–109 | 75% | 109 | 4 | free | recipe_gear_chest_12 |
| EQ-T12-LEGS-BASE | gear_legs_12 | Adamant Legs | 42 | 12 | defence | 55–73 | 75% | 73 | 4 | free | recipe_gear_legs_12 |
| EQ-T12-GLOVES-BASE | gear_gloves_12 | Adamant Gloves | 42 | 12 | defence | 27–36 | 75% | 36 | 4 | free | recipe_gear_gloves_12 |
| EQ-T12-BOOTS-BASE | gear_boots_12 | Adamant Boots | 42 | 12 | defence | 36–48 | 75% | 48 | 4 | free | recipe_gear_boots_12 |
| EQ-T12-AMULET-BASE | gear_amulet_12 | Opal Amulet | 42 | 12 | max_hp | 220–293 | 75% | 293 | 4 | free | recipe_gear_amulet_12 |
| EQ-T12-RING-BASE | gear_ring_12 | Opal Ring | 42 | 12 | max_hp | 88–117 | 75% | 117 | 4 | free | recipe_gear_ring_12 |
| EQ-T12-EARRING-BASE | gear_earring_12 | Opal Earring | 42 | 12 | max_hp | 110–147 | 75% | 147 | 4 | free | recipe_gear_earring_12 |
| EQ-T12-HIDDEN-AXE | hidden_12 | The Unkind Joke | 42 | 12 | attack | 88–118 | 75% | 118 | 5 | seal_eligible_bound | boss_12 |
| EQ-T13-SWORD-BASE | gear_sword_13 | Mooniron Sword | 47 | 13 | attack | 86–115 | 75% | 115 | 5 | free | recipe_gear_sword_13 |
| EQ-T13-AXE-BASE | gear_axe_13 | Mooniron Axe | 47 | 13 | attack | 100–133 | 75% | 133 | 5 | free | recipe_gear_axe_13 |
| EQ-T13-DAGGER-BASE | gear_dagger_13 | Mooniron Dagger | 47 | 13 | attack | 78–104 | 75% | 104 | 5 | free | recipe_gear_dagger_13 |
| EQ-T13-BOW-BASE | gear_bow_13 | Moonwillow Bow | 47 | 13 | attack | 86–115 | 75% | 115 | 5 | free | recipe_gear_bow_13 |
| EQ-T13-STAFF-BASE | gear_staff_13 | Moonwillow Staff | 47 | 13 | magic | 86–115 | 75% | 115 | 5 | free | recipe_gear_staff_13 |
| EQ-T13-SHIELD-BASE | gear_shield_13 | Mooniron Shield | 47 | 13 | defence | 86–115 | 75% | 115 | 5 | free | recipe_gear_shield_13 |
| EQ-T13-HELM-BASE | gear_helm_13 | Mooniron Helm | 47 | 13 | defence | 44–58 | 75% | 58 | 5 | free | recipe_gear_helm_13 |
| EQ-T13-CHEST-BASE | gear_chest_13 | Mooniron Chest | 47 | 13 | defence | 98–130 | 75% | 130 | 5 | free | recipe_gear_chest_13 |
| EQ-T13-LEGS-BASE | gear_legs_13 | Mooniron Legs | 47 | 13 | defence | 65–87 | 75% | 87 | 5 | free | recipe_gear_legs_13 |
| EQ-T13-GLOVES-BASE | gear_gloves_13 | Mooniron Gloves | 47 | 13 | defence | 32–43 | 75% | 43 | 5 | free | recipe_gear_gloves_13 |
| EQ-T13-BOOTS-BASE | gear_boots_13 | Mooniron Boots | 47 | 13 | defence | 44–58 | 75% | 58 | 5 | free | recipe_gear_boots_13 |
| EQ-T13-AMULET-BASE | gear_amulet_13 | Moonstone Amulet | 47 | 13 | max_hp | 243–324 | 75% | 324 | 5 | free | recipe_gear_amulet_13 |
| EQ-T13-RING-BASE | gear_ring_13 | Moonstone Ring | 47 | 13 | max_hp | 98–130 | 75% | 130 | 5 | free | recipe_gear_ring_13 |
| EQ-T13-EARRING-BASE | gear_earring_13 | Moonstone Earring | 47 | 13 | max_hp | 122–162 | 75% | 162 | 5 | free | recipe_gear_earring_13 |
| EQ-T13-HIDDEN-DAGGER | hidden_13 | Hunter’s Lost Moon | 47 | 13 | attack | 78–104 | 75% | 104 | 6 | seal_eligible_bound | boss_13 |
| EQ-T14-SWORD-BASE | gear_sword_14 | Sunsteel Sword | 52 | 14 | attack | 97–129 | 75% | 129 | 5 | free | recipe_gear_sword_14 |
| EQ-T14-AXE-BASE | gear_axe_14 | Sunsteel Axe | 52 | 14 | attack | 111–148 | 75% | 148 | 5 | free | recipe_gear_axe_14 |
| EQ-T14-DAGGER-BASE | gear_dagger_14 | Sunsteel Dagger | 52 | 14 | attack | 87–116 | 75% | 116 | 5 | free | recipe_gear_dagger_14 |
| EQ-T14-BOW-BASE | gear_bow_14 | Sunwood Bow | 52 | 14 | attack | 97–129 | 75% | 129 | 5 | free | recipe_gear_bow_14 |
| EQ-T14-STAFF-BASE | gear_staff_14 | Sunwood Staff | 52 | 14 | magic | 97–129 | 75% | 129 | 5 | free | recipe_gear_staff_14 |
| EQ-T14-SHIELD-BASE | gear_shield_14 | Sunsteel Shield | 52 | 14 | defence | 104–138 | 75% | 138 | 5 | free | recipe_gear_shield_14 |
| EQ-T14-HELM-BASE | gear_helm_14 | Sunsteel Helm | 52 | 14 | defence | 52–69 | 75% | 69 | 5 | free | recipe_gear_helm_14 |
| EQ-T14-CHEST-BASE | gear_chest_14 | Sunsteel Chest | 52 | 14 | defence | 117–156 | 75% | 156 | 5 | free | recipe_gear_chest_14 |
| EQ-T14-LEGS-BASE | gear_legs_14 | Sunsteel Legs | 52 | 14 | defence | 78–104 | 75% | 104 | 5 | free | recipe_gear_legs_14 |
| EQ-T14-GLOVES-BASE | gear_gloves_14 | Sunsteel Gloves | 52 | 14 | defence | 39–52 | 75% | 52 | 5 | free | recipe_gear_gloves_14 |
| EQ-T14-BOOTS-BASE | gear_boots_14 | Sunsteel Boots | 52 | 14 | defence | 52–69 | 75% | 69 | 5 | free | recipe_gear_boots_14 |
| EQ-T14-AMULET-BASE | gear_amulet_14 | Sunstone Amulet | 52 | 14 | max_hp | 268–358 | 75% | 358 | 5 | free | recipe_gear_amulet_14 |
| EQ-T14-RING-BASE | gear_ring_14 | Sunstone Ring | 52 | 14 | max_hp | 107–143 | 75% | 143 | 5 | free | recipe_gear_ring_14 |
| EQ-T14-EARRING-BASE | gear_earring_14 | Sunstone Earring | 52 | 14 | max_hp | 134–179 | 75% | 179 | 5 | free | recipe_gear_earring_14 |
| EQ-T14-HIDDEN-BOW | hidden_14 | Sunless Crownblade | 52 | 14 | attack | 97–129 | 75% | 129 | 6 | seal_eligible_bound | boss_14 |
| EQ-T15-SWORD-BASE | gear_sword_15 | Voidiron Sword | 58 | 15 | attack | 107–143 | 75% | 143 | 5 | seal_eligible_bound | recipe_gear_sword_15 |
| EQ-T15-AXE-BASE | gear_axe_15 | Voidiron Axe | 58 | 15 | attack | 123–164 | 75% | 164 | 5 | seal_eligible_bound | recipe_gear_axe_15 |
| EQ-T15-DAGGER-BASE | gear_dagger_15 | Voidiron Dagger | 58 | 15 | attack | 97–129 | 75% | 129 | 5 | seal_eligible_bound | recipe_gear_dagger_15 |
| EQ-T15-BOW-BASE | gear_bow_15 | Voidroot Bow | 58 | 15 | attack | 107–143 | 75% | 143 | 5 | seal_eligible_bound | recipe_gear_bow_15 |
| EQ-T15-STAFF-BASE | gear_staff_15 | Voidroot Staff | 58 | 15 | magic | 107–143 | 75% | 143 | 5 | seal_eligible_bound | recipe_gear_staff_15 |
| EQ-T15-SHIELD-BASE | gear_shield_15 | Voidiron Shield | 58 | 15 | defence | 124–166 | 75% | 166 | 5 | seal_eligible_bound | recipe_gear_shield_15 |
| EQ-T15-HELM-BASE | gear_helm_15 | Voidiron Helm | 58 | 15 | defence | 62–83 | 75% | 83 | 5 | seal_eligible_bound | recipe_gear_helm_15 |
| EQ-T15-CHEST-BASE | gear_chest_15 | Voidiron Chest | 58 | 15 | defence | 140–186 | 75% | 186 | 5 | seal_eligible_bound | recipe_gear_chest_15 |
| EQ-T15-LEGS-BASE | gear_legs_15 | Voidiron Legs | 58 | 15 | defence | 93–124 | 75% | 124 | 5 | seal_eligible_bound | recipe_gear_legs_15 |
| EQ-T15-GLOVES-BASE | gear_gloves_15 | Voidiron Gloves | 58 | 15 | defence | 46–62 | 75% | 62 | 5 | seal_eligible_bound | recipe_gear_gloves_15 |
| EQ-T15-BOOTS-BASE | gear_boots_15 | Voidiron Boots | 58 | 15 | defence | 62–83 | 75% | 83 | 5 | seal_eligible_bound | recipe_gear_boots_15 |
| EQ-T15-AMULET-BASE | gear_amulet_15 | Void Obsidian Amulet | 58 | 15 | max_hp | 295–393 | 75% | 393 | 5 | seal_eligible_bound | recipe_gear_amulet_15 |
| EQ-T15-RING-BASE | gear_ring_15 | Void Obsidian Ring | 58 | 15 | max_hp | 118–157 | 75% | 157 | 5 | seal_eligible_bound | recipe_gear_ring_15 |
| EQ-T15-EARRING-BASE | gear_earring_15 | Void Obsidian Earring | 58 | 15 | max_hp | 147–196 | 75% | 196 | 5 | seal_eligible_bound | recipe_gear_earring_15 |
| EQ-T15-HIDDEN-STAFF | hidden_15 | Hunger Beyond | 58 | 15 | magic | 107–143 | 75% | 143 | 6 | seal_eligible_bound | boss_15 |
| EQ-T16-SWORD-BASE | gear_sword_16 | Astralite Sword | 64 | 16 | attack | 118–158 | 75% | 158 | 5 | seal_eligible_bound | recipe_gear_sword_16 |
| EQ-T16-AXE-BASE | gear_axe_16 | Astralite Axe | 64 | 16 | attack | 136–182 | 75% | 182 | 5 | seal_eligible_bound | recipe_gear_axe_16 |
| EQ-T16-DAGGER-BASE | gear_dagger_16 | Astralite Dagger | 64 | 16 | attack | 106–142 | 75% | 142 | 5 | seal_eligible_bound | recipe_gear_dagger_16 |
| EQ-T16-BOW-BASE | gear_bow_16 | Starbough Bow | 64 | 16 | attack | 118–158 | 75% | 158 | 5 | seal_eligible_bound | recipe_gear_bow_16 |
| EQ-T16-STAFF-BASE | gear_staff_16 | Starbough Staff | 64 | 16 | magic | 118–158 | 75% | 158 | 5 | seal_eligible_bound | recipe_gear_staff_16 |
| EQ-T16-SHIELD-BASE | gear_shield_16 | Astralite Shield | 64 | 16 | defence | 148–198 | 75% | 198 | 5 | seal_eligible_bound | recipe_gear_shield_16 |
| EQ-T16-HELM-BASE | gear_helm_16 | Astralite Helm | 64 | 16 | defence | 74–99 | 75% | 99 | 5 | seal_eligible_bound | recipe_gear_helm_16 |
| EQ-T16-CHEST-BASE | gear_chest_16 | Astralite Chest | 64 | 16 | defence | 166–222 | 75% | 222 | 5 | seal_eligible_bound | recipe_gear_chest_16 |
| EQ-T16-LEGS-BASE | gear_legs_16 | Astralite Legs | 64 | 16 | defence | 111–148 | 75% | 148 | 5 | seal_eligible_bound | recipe_gear_legs_16 |
| EQ-T16-GLOVES-BASE | gear_gloves_16 | Astralite Gloves | 64 | 16 | defence | 56–74 | 75% | 74 | 5 | seal_eligible_bound | recipe_gear_gloves_16 |
| EQ-T16-BOOTS-BASE | gear_boots_16 | Astralite Boots | 64 | 16 | defence | 74–99 | 75% | 99 | 5 | seal_eligible_bound | recipe_gear_boots_16 |
| EQ-T16-AMULET-BASE | gear_amulet_16 | Astral Beryl Amulet | 64 | 16 | max_hp | 322–430 | 75% | 430 | 5 | seal_eligible_bound | recipe_gear_amulet_16 |
| EQ-T16-RING-BASE | gear_ring_16 | Astral Beryl Ring | 64 | 16 | max_hp | 129–172 | 75% | 172 | 5 | seal_eligible_bound | recipe_gear_ring_16 |
| EQ-T16-EARRING-BASE | gear_earring_16 | Astral Beryl Earring | 64 | 16 | max_hp | 161–215 | 75% | 215 | 5 | seal_eligible_bound | recipe_gear_earring_16 |
| EQ-T16-HIDDEN-SWORD | hidden_16 | Constellation’s Fall | 64 | 16 | attack | 118–158 | 75% | 158 | 6 | seal_eligible_bound | boss_16 |
| EQ-T17-SWORD-BASE | gear_sword_17 | Dragonite Sword | 71 | 17 | attack | 130–174 | 75% | 174 | 5 | seal_eligible_bound | recipe_gear_sword_17 |
| EQ-T17-AXE-BASE | gear_axe_17 | Dragonite Axe | 71 | 17 | attack | 151–201 | 75% | 201 | 5 | seal_eligible_bound | recipe_gear_axe_17 |
| EQ-T17-DAGGER-BASE | gear_dagger_17 | Dragonite Dagger | 71 | 17 | attack | 118–157 | 75% | 157 | 5 | seal_eligible_bound | recipe_gear_dagger_17 |
| EQ-T17-BOW-BASE | gear_bow_17 | Dragonwood Bow | 71 | 17 | attack | 130–174 | 75% | 174 | 5 | seal_eligible_bound | recipe_gear_bow_17 |
| EQ-T17-STAFF-BASE | gear_staff_17 | Dragonwood Staff | 71 | 17 | magic | 130–174 | 75% | 174 | 5 | seal_eligible_bound | recipe_gear_staff_17 |
| EQ-T17-SHIELD-BASE | gear_shield_17 | Dragonite Shield | 71 | 17 | defence | 177–236 | 75% | 236 | 5 | seal_eligible_bound | recipe_gear_shield_17 |
| EQ-T17-HELM-BASE | gear_helm_17 | Dragonite Helm | 71 | 17 | defence | 88–118 | 75% | 118 | 5 | seal_eligible_bound | recipe_gear_helm_17 |
| EQ-T17-CHEST-BASE | gear_chest_17 | Dragonite Chest | 71 | 17 | defence | 199–265 | 75% | 265 | 5 | seal_eligible_bound | recipe_gear_chest_17 |
| EQ-T17-LEGS-BASE | gear_legs_17 | Dragonite Legs | 71 | 17 | defence | 133–177 | 75% | 177 | 5 | seal_eligible_bound | recipe_gear_legs_17 |
| EQ-T17-GLOVES-BASE | gear_gloves_17 | Dragonite Gloves | 71 | 17 | defence | 66–88 | 75% | 88 | 5 | seal_eligible_bound | recipe_gear_gloves_17 |
| EQ-T17-BOOTS-BASE | gear_boots_17 | Dragonite Boots | 71 | 17 | defence | 88–118 | 75% | 118 | 5 | seal_eligible_bound | recipe_gear_boots_17 |
| EQ-T17-AMULET-BASE | gear_amulet_17 | Dragon Garnet Amulet | 71 | 17 | max_hp | 352–469 | 75% | 469 | 5 | seal_eligible_bound | recipe_gear_amulet_17 |
| EQ-T17-RING-BASE | gear_ring_17 | Dragon Garnet Ring | 71 | 17 | max_hp | 141–188 | 75% | 188 | 5 | seal_eligible_bound | recipe_gear_ring_17 |
| EQ-T17-EARRING-BASE | gear_earring_17 | Dragon Garnet Earring | 71 | 17 | max_hp | 176–234 | 75% | 234 | 5 | seal_eligible_bound | recipe_gear_earring_17 |
| EQ-T17-HIDDEN-AXE | hidden_17 | Varkhoss’s Regret | 71 | 17 | attack | 151–201 | 75% | 201 | 6 | seal_eligible_bound | boss_17 |
| EQ-T18-SWORD-BASE | gear_sword_18 | Godglass Sword | 78 | 18 | attack | 144–192 | 75% | 192 | 5 | seal_eligible_bound | recipe_gear_sword_18 |
| EQ-T18-AXE-BASE | gear_axe_18 | Godglass Axe | 78 | 18 | attack | 166–221 | 75% | 221 | 5 | seal_eligible_bound | recipe_gear_axe_18 |
| EQ-T18-DAGGER-BASE | gear_dagger_18 | Godglass Dagger | 78 | 18 | attack | 130–173 | 75% | 173 | 5 | seal_eligible_bound | recipe_gear_dagger_18 |
| EQ-T18-BOW-BASE | gear_bow_18 | Godroot Bow | 78 | 18 | attack | 144–192 | 75% | 192 | 5 | seal_eligible_bound | recipe_gear_bow_18 |
| EQ-T18-STAFF-BASE | gear_staff_18 | Godroot Staff | 78 | 18 | magic | 144–192 | 75% | 192 | 5 | seal_eligible_bound | recipe_gear_staff_18 |
| EQ-T18-SHIELD-BASE | gear_shield_18 | Godglass Shield | 78 | 18 | defence | 211–281 | 75% | 281 | 5 | seal_eligible_bound | recipe_gear_shield_18 |
| EQ-T18-HELM-BASE | gear_helm_18 | Godglass Helm | 78 | 18 | defence | 106–141 | 75% | 141 | 5 | seal_eligible_bound | recipe_gear_helm_18 |
| EQ-T18-CHEST-BASE | gear_chest_18 | Godglass Chest | 78 | 18 | defence | 237–316 | 75% | 316 | 5 | seal_eligible_bound | recipe_gear_chest_18 |
| EQ-T18-LEGS-BASE | gear_legs_18 | Godglass Legs | 78 | 18 | defence | 158–211 | 75% | 211 | 5 | seal_eligible_bound | recipe_gear_legs_18 |
| EQ-T18-GLOVES-BASE | gear_gloves_18 | Godglass Gloves | 78 | 18 | defence | 79–105 | 75% | 105 | 5 | seal_eligible_bound | recipe_gear_gloves_18 |
| EQ-T18-BOOTS-BASE | gear_boots_18 | Godglass Boots | 78 | 18 | defence | 106–141 | 75% | 141 | 5 | seal_eligible_bound | recipe_gear_boots_18 |
| EQ-T18-AMULET-BASE | gear_amulet_18 | Divine Prism Amulet | 78 | 18 | max_hp | 382–510 | 75% | 510 | 5 | seal_eligible_bound | recipe_gear_amulet_18 |
| EQ-T18-RING-BASE | gear_ring_18 | Divine Prism Ring | 78 | 18 | max_hp | 153–204 | 75% | 204 | 5 | seal_eligible_bound | recipe_gear_ring_18 |
| EQ-T18-EARRING-BASE | gear_earring_18 | Divine Prism Earring | 78 | 18 | max_hp | 191–255 | 75% | 255 | 5 | seal_eligible_bound | recipe_gear_earring_18 |
| EQ-T18-HIDDEN-DAGGER | hidden_18 | Prayer Without a God | 78 | 18 | attack | 130–173 | 75% | 173 | 6 | seal_eligible_bound | boss_18 |
| EQ-T19-SWORD-BASE | gear_sword_19 | Aetherium Sword | 86 | 19 | attack | 158–210 | 75% | 210 | 6 | seal_eligible_bound | recipe_gear_sword_19 |
| EQ-T19-AXE-BASE | gear_axe_19 | Aetherium Axe | 86 | 19 | attack | 182–242 | 75% | 242 | 6 | seal_eligible_bound | recipe_gear_axe_19 |
| EQ-T19-DAGGER-BASE | gear_dagger_19 | Aetherium Dagger | 86 | 19 | attack | 142–189 | 75% | 189 | 6 | seal_eligible_bound | recipe_gear_dagger_19 |
| EQ-T19-BOW-BASE | gear_bow_19 | Aetherbloom Bow | 86 | 19 | attack | 158–210 | 75% | 210 | 6 | seal_eligible_bound | recipe_gear_bow_19 |
| EQ-T19-STAFF-BASE | gear_staff_19 | Aetherbloom Staff | 86 | 19 | magic | 158–210 | 75% | 210 | 6 | seal_eligible_bound | recipe_gear_staff_19 |
| EQ-T19-SHIELD-BASE | gear_shield_19 | Aetherium Shield | 86 | 19 | defence | 252–336 | 75% | 336 | 6 | seal_eligible_bound | recipe_gear_shield_19 |
| EQ-T19-HELM-BASE | gear_helm_19 | Aetherium Helm | 86 | 19 | defence | 126–168 | 75% | 168 | 6 | seal_eligible_bound | recipe_gear_helm_19 |
| EQ-T19-CHEST-BASE | gear_chest_19 | Aetherium Chest | 86 | 19 | defence | 284–378 | 75% | 378 | 6 | seal_eligible_bound | recipe_gear_chest_19 |
| EQ-T19-LEGS-BASE | gear_legs_19 | Aetherium Legs | 86 | 19 | defence | 189–252 | 75% | 252 | 6 | seal_eligible_bound | recipe_gear_legs_19 |
| EQ-T19-GLOVES-BASE | gear_gloves_19 | Aetherium Gloves | 86 | 19 | defence | 94–126 | 75% | 126 | 6 | seal_eligible_bound | recipe_gear_gloves_19 |
| EQ-T19-BOOTS-BASE | gear_boots_19 | Aetherium Boots | 86 | 19 | defence | 126–168 | 75% | 168 | 6 | seal_eligible_bound | recipe_gear_boots_19 |
| EQ-T19-AMULET-BASE | gear_amulet_19 | Aether Crystal Amulet | 86 | 19 | max_hp | 416–554 | 75% | 554 | 6 | seal_eligible_bound | recipe_gear_amulet_19 |
| EQ-T19-RING-BASE | gear_ring_19 | Aether Crystal Ring | 86 | 19 | max_hp | 166–222 | 75% | 222 | 6 | seal_eligible_bound | recipe_gear_ring_19 |
| EQ-T19-EARRING-BASE | gear_earring_19 | Aether Crystal Earring | 86 | 19 | max_hp | 208–277 | 75% | 277 | 6 | seal_eligible_bound | recipe_gear_earring_19 |
| EQ-T19-HIDDEN-BOW | hidden_19 | Coil of Becoming | 86 | 19 | attack | 158–210 | 93% | 210 | 7 | seal_eligible_bound | boss_19 |
| EQ-T20-SWORD-BASE | gear_sword_20 | Worldheart Sword | 95 | 20 | attack | 172–230 | 75% | 230 | 6 | seal_eligible_bound | recipe_gear_sword_20 |
| EQ-T20-AXE-BASE | gear_axe_20 | Worldheart Axe | 95 | 20 | attack | 198–264 | 75% | 264 | 6 | seal_eligible_bound | recipe_gear_axe_20 |
| EQ-T20-DAGGER-BASE | gear_dagger_20 | Worldheart Dagger | 95 | 20 | attack | 155–207 | 75% | 207 | 6 | seal_eligible_bound | recipe_gear_dagger_20 |
| EQ-T20-BOW-BASE | gear_bow_20 | Worldtree Bow | 95 | 20 | attack | 172–230 | 75% | 230 | 6 | seal_eligible_bound | recipe_gear_bow_20 |
| EQ-T20-STAFF-BASE | gear_staff_20 | Worldtree Staff | 95 | 20 | magic | 172–230 | 75% | 230 | 6 | seal_eligible_bound | recipe_gear_staff_20 |
| EQ-T20-SHIELD-BASE | gear_shield_20 | Worldheart Shield | 95 | 20 | defence | 301–401 | 75% | 401 | 6 | seal_eligible_bound | recipe_gear_shield_20 |
| EQ-T20-HELM-BASE | gear_helm_20 | Worldheart Helm | 95 | 20 | defence | 151–201 | 75% | 201 | 6 | seal_eligible_bound | recipe_gear_helm_20 |
| EQ-T20-CHEST-BASE | gear_chest_20 | Worldheart Chest | 95 | 20 | defence | 338–451 | 75% | 451 | 6 | seal_eligible_bound | recipe_gear_chest_20 |
| EQ-T20-LEGS-BASE | gear_legs_20 | Worldheart Legs | 95 | 20 | defence | 226–301 | 75% | 301 | 6 | seal_eligible_bound | recipe_gear_legs_20 |
| EQ-T20-GLOVES-BASE | gear_gloves_20 | Worldheart Gloves | 95 | 20 | defence | 112–150 | 75% | 150 | 6 | seal_eligible_bound | recipe_gear_gloves_20 |
| EQ-T20-BOOTS-BASE | gear_boots_20 | Worldheart Boots | 95 | 20 | defence | 151–201 | 75% | 201 | 6 | seal_eligible_bound | recipe_gear_boots_20 |
| EQ-T20-AMULET-BASE | gear_amulet_20 | Worldheart Diamond Amulet | 95 | 20 | max_hp | 450–600 | 75% | 600 | 6 | seal_eligible_bound | recipe_gear_amulet_20 |
| EQ-T20-RING-BASE | gear_ring_20 | Worldheart Diamond Ring | 95 | 20 | max_hp | 180–240 | 75% | 240 | 6 | seal_eligible_bound | recipe_gear_ring_20 |
| EQ-T20-EARRING-BASE | gear_earring_20 | Worldheart Diamond Earring | 95 | 20 | max_hp | 225–300 | 75% | 300 | 6 | seal_eligible_bound | recipe_gear_earring_20 |
| EQ-T20-HIDDEN-STAFF | hidden_20 | Root of All Roads | 95 | 20 | magic | 172–230 | 93% | 230 | 7 | seal_eligible_bound | boss_20 |
| EQ-T01-HM-THORNBACK-BOAR-01 | gear_hearthmeadow_thornback_boar_01 | Hearthmeadow Leggings | 1 | 1–2 | defence | 4–8 | 75% | 8 | 3 | free | hearthmeadow_normal_04_thornback_boar |
| EQ-T01-HM-COPPER-BEETLE-01 | gear_hearthmeadow_copper_beetle_01 | Hearthmeadow Shield | 3 | 1–2 | defence | 6–11 | 75% | 11 | 3 | free | hearthmeadow_normal_05_copper_beetle |
| EQ-T01-HM-WILLOW-ROOTLURKER-01 | gear_hearthmeadow_willow_rootlurker_01 | Hearthmeadow Gloves | 5 | 1–2 | defence | 2–4 | 75% | 4 | 3 | free | hearthmeadow_normal_07_willow_rootlurker |
| EQ-T01-HM-YOUNG-DRAKELET-01 | gear_hearthmeadow_young_drakelet_01 | Hearthmeadow Helm | 8 | 1–2 | defence | 3–5 | 75% | 5 | 3 | free | hearthmeadow_normal_11_young_drakelet |
| EQ-T02-HM-THORNROOT-TREANT-01 | gear_hearthmeadow_thornroot_treant_01 | Hearthmeadow Elite Staff | 12 | 2–3 | attack | 13–24 | 82% | 24 | 3 | free | hearthmeadow_elite_01_thornroot_treant |
| EQ-T02-HM-THORNROOT-TREANT-02 | gear_hearthmeadow_thornroot_treant_02 | Hearthmeadow Elite Chestplate | 8 | 2–3 | defence | 9–16 | 82% | 16 | 3 | free | hearthmeadow_elite_01_thornroot_treant |
| EQ-T02-HM-BRIARCLAW-MATRIARCH-01 | gear_hearthmeadow_briarclaw_matriarch_01 | Hearthmeadow Elite Bow | 12 | 2–3 | attack | 13–24 | 82% | 24 | 3 | free | hearthmeadow_elite_02_briarclaw_matriarch |
| EQ-T02-HM-BRIARCLAW-MATRIARCH-02 | gear_hearthmeadow_briarclaw_matriarch_02 | Hearthmeadow Elite Boots | 10 | 2–3 | defence | 4–7 | 82% | 7 | 3 | free | hearthmeadow_elite_02_briarclaw_matriarch |
| EQ-T02-HM-COPPERHORN-CHARGER-01 | gear_hearthmeadow_copperhorn_charger_01 | Hearthmeadow Elite Sword | 12 | 2–3 | attack | 13–24 | 82% | 24 | 3 | free | hearthmeadow_elite_03_copperhorn_charger |
| EQ-T02-HM-COPPERHORN-CHARGER-02 | gear_hearthmeadow_copperhorn_charger_02 | Hearthmeadow Elite Gloves | 15 | 2–3 | defence | 3–5 | 82% | 5 | 3 | free | hearthmeadow_elite_03_copperhorn_charger |
| EQ-T02-HM-OLD-WELL-WARDEN-01 | gear_hearthmeadow_old_well_warden_01 | Hearthmeadow Elite Shield | 18 | 2–3 | defence | 8–14 | 82% | 14 | 3 | free | hearthmeadow_elite_04_old_well_warden |
| EQ-T02-HM-OLD-WELL-WARDEN-02 | gear_hearthmeadow_old_well_warden_02 | Hearthmeadow Warden Boots | 16 | 2–3 | defence | 4–7 | 82% | 7 | 3 | free | hearthmeadow_elite_04_old_well_warden |
| EQ-T03-HM-MOSSBACK-THE-PANTRY-THIEF-01 | gear_hearthmeadow_mossback_the_pantry_thief_01 | Mossback Helm | 15 | 3–4 | defence | 5–10 | 88% | 10 | 3 | free | hearthmeadow_boss_01_mossback_the_pantry_thief |
| EQ-T03-HM-MOSSBACK-THE-PANTRY-THIEF-02 | gear_hearthmeadow_mossback_the_pantry_thief_02 | Mossback Chestplate | 18 | 3–4 | defence | 12–21 | 88% | 21 | 3 | free | hearthmeadow_boss_01_mossback_the_pantry_thief |
| EQ-T03-HM-MOSSBACK-THE-PANTRY-THIEF-03 | gear_hearthmeadow_mossback_the_pantry_thief_03 | Mossback Amulet | 20 | 3–4 | max_hp | 59–99 | 88% | 99 | 3 | free | hearthmeadow_boss_01_mossback_the_pantry_thief |
| EQ-T03-HM-MOSSBACK-THE-PANTRY-THIEF-04 | gear_hearthmeadow_mossback_the_pantry_thief_04 | Mossback Earrings | 20 | 3–4 | max_hp | 30–49 | 88% | 49 | 3 | free | hearthmeadow_boss_01_mossback_the_pantry_thief |
| EQ-T03-HM-BRAMBLEHORN-01 | gear_hearthmeadow_bramblehorn_01 | Bramblehorn Leggings | 22 | 3–4 | defence | 8–14 | 88% | 14 | 3 | free | hearthmeadow_boss_02_bramblehorn |
| EQ-T03-HM-BRAMBLEHORN-02 | gear_hearthmeadow_bramblehorn_02 | Bramblehorn Ring | 25 | 3–4 | max_hp | 24–39 | 88% | 39 | 3 | free | hearthmeadow_boss_02_bramblehorn |
| EQ-T03-HM-BRAMBLEHORN-03 | gear_hearthmeadow_bramblehorn_03 | Bramblehorn Amulet | 25 | 3–4 | max_hp | 59–99 | 88% | 99 | 3 | free | hearthmeadow_boss_02_bramblehorn |
| EQ-T02-IQ-N01-01 | gear_ironroot_quarry_normal_01_01 | Ironroot Quarry Leggings | 3 | 2 | defence | 6–8 | 75% | 8 | 3 | free | ironroot_quarry_normal_01_mole |
| EQ-T02-IQ-N02-01 | gear_ironroot_quarry_normal_02_01 | Ironroot Quarry Shield | 3 | 2 | defence | 8–11 | 75% | 11 | 3 | free | ironroot_quarry_normal_02_harrier |
| EQ-T02-IQ-N03-01 | gear_ironroot_quarry_normal_03_01 | Ironroot Quarry Gloves | 3 | 2 | defence | 3–4 | 75% | 4 | 3 | free | ironroot_quarry_normal_03_driller |
| EQ-T02-IQ-N04-01 | gear_ironroot_quarry_normal_04_01 | Ironroot Quarry Helm | 3 | 2 | defence | 4–5 | 75% | 5 | 3 | free | ironroot_quarry_normal_04_gnawer |
| EQ-T02-IQ-E01-01 | gear_ironroot_quarry_elite_01_01 | Ironroot Quarry Elite Staff | 3 | 2 | attack | 13–17 | 82% | 17 | 3 | free | ironroot_quarry_elite_01_forge_warden |
| EQ-T02-IQ-E01-02 | gear_ironroot_quarry_elite_01_02 | Ironroot Quarry Elite Chestplate | 3 | 2 | defence | 9–12 | 82% | 12 | 3 | free | ironroot_quarry_elite_01_forge_warden |
| EQ-T02-IQ-E02-01 | gear_ironroot_quarry_elite_02_01 | Ironroot Quarry Elite Bow | 3 | 2 | attack | 13–17 | 82% | 17 | 3 | free | ironroot_quarry_elite_02_quarry_siren |
| EQ-T02-IQ-E02-02 | gear_ironroot_quarry_elite_02_02 | Ironroot Quarry Elite Boots | 3 | 2 | defence | 4–5 | 82% | 5 | 3 | free | ironroot_quarry_elite_02_quarry_siren |
| EQ-T02-IQ-E03-01 | gear_ironroot_quarry_elite_03_01 | Ironroot Quarry Elite Sword | 3 | 2 | attack | 13–17 | 82% | 17 | 3 | free | ironroot_quarry_elite_03_razorwing_foreman |
| EQ-T02-IQ-E03-02 | gear_ironroot_quarry_elite_03_02 | Ironroot Quarry Elite Gloves | 3 | 2 | defence | 3–4 | 82% | 4 | 3 | free | ironroot_quarry_elite_03_razorwing_foreman |
| EQ-T02-IQ-E04-01 | gear_ironroot_quarry_elite_04_01 | Ironroot Quarry Elite Dagger | 3 | 2 | attack | 12–16 | 82% | 16 | 3 | free | ironroot_quarry_elite_04_molten_surveyor |
| EQ-T02-IQ-E04-02 | gear_ironroot_quarry_elite_04_02 | Ironroot Quarry Elite Shield | 3 | 2 | defence | 8–11 | 82% | 11 | 3 | free | ironroot_quarry_elite_04_molten_surveyor |
| EQ-T02-IQ-B01-01 | gear_ironroot_quarry_boss_01_01 | Quarry King Sword | 3 | 2 | attack | 13–17 | 88% | 17 | 3 | free | ironroot_quarry_boss_01_the_quarry_king |
| EQ-T02-IQ-B01-02 | gear_ironroot_quarry_boss_01_02 | Quarry King Chestplate | 3 | 2 | defence | 9–12 | 88% | 12 | 3 | free | ironroot_quarry_boss_01_the_quarry_king |
| EQ-T02-IQ-B01-03 | gear_ironroot_quarry_boss_01_03 | Quarry King Amulet | 3 | 2 | max_hp | 45–60 | 88% | 60 | 3 | free | ironroot_quarry_boss_01_the_quarry_king |
| EQ-T02-IQ-B01-04 | gear_ironroot_quarry_boss_01_04 | Quarry King Earrings | 3 | 2 | max_hp | 22–30 | 88% | 30 | 3 | free | ironroot_quarry_boss_01_the_quarry_king |
| EQ-T02-IQ-B02-01 | gear_ironroot_quarry_boss_02_01 | Deep Maw Axe | 3 | 2 | attack | 15–20 | 88% | 20 | 3 | free | ironroot_quarry_boss_02_the_deep_maw |
| EQ-T02-IQ-B02-02 | gear_ironroot_quarry_boss_02_02 | Deep Maw Leggings | 3 | 2 | defence | 6–8 | 88% | 8 | 3 | free | ironroot_quarry_boss_02_the_deep_maw |
| EQ-T02-IQ-B02-03 | gear_ironroot_quarry_boss_02_03 | Deep Maw Ring | 3 | 2 | max_hp | 18–24 | 88% | 24 | 3 | free | ironroot_quarry_boss_02_the_deep_maw |
| EQ-T03-TC-N01-01 | gear_tideglass_coast_normal_01_01 | Tideglass Coast Leggings | 6 | 3 | defence | 8–11 | 75% | 11 | 3 | free | tideglass_coast_normal_01_crab |
| EQ-T03-TC-N02-01 | gear_tideglass_coast_normal_02_01 | Tideglass Coast Shield | 6 | 3 | defence | 10–14 | 75% | 14 | 3 | free | tideglass_coast_normal_02_gull |
| EQ-T03-TC-N03-01 | gear_tideglass_coast_normal_03_01 | Tideglass Coast Gloves | 6 | 3 | defence | 4–5 | 75% | 5 | 3 | free | tideglass_coast_normal_03_nymph |
| EQ-T03-TC-N04-01 | gear_tideglass_coast_normal_04_01 | Tideglass Coast Helm | 6 | 3 | defence | 5–7 | 75% | 7 | 3 | free | tideglass_coast_normal_04_stalker |
| EQ-T04-TC-E01-01 | gear_tideglass_coast_elite_01_01 | Tideglass Coast Elite Staff | 9 | 4 | attack | 22–30 | 82% | 30 | 3 | free | tideglass_coast_elite_01_coral_bastion |
| EQ-T04-TC-E01-02 | gear_tideglass_coast_elite_01_02 | Tideglass Coast Elite Chestplate | 9 | 4 | defence | 16–21 | 82% | 21 | 3 | free | tideglass_coast_elite_01_coral_bastion |
| EQ-T04-TC-E02-01 | gear_tideglass_coast_elite_02_01 | Tideglass Coast Elite Bow | 9 | 4 | attack | 22–30 | 82% | 30 | 3 | free | tideglass_coast_elite_02_stormwake_siren |
| EQ-T04-TC-E02-02 | gear_tideglass_coast_elite_02_02 | Tideglass Coast Elite Boots | 9 | 4 | defence | 8–10 | 82% | 10 | 3 | free | tideglass_coast_elite_02_stormwake_siren |
| EQ-T04-TC-E03-01 | gear_tideglass_coast_elite_03_01 | Tideglass Coast Elite Sword | 9 | 4 | attack | 22–30 | 82% | 30 | 3 | free | tideglass_coast_elite_03_riptide_stalker |
| EQ-T04-TC-E03-02 | gear_tideglass_coast_elite_03_02 | Tideglass Coast Elite Gloves | 9 | 4 | defence | 5–7 | 82% | 7 | 3 | free | tideglass_coast_elite_03_riptide_stalker |
| EQ-T04-TC-E04-01 | gear_tideglass_coast_elite_04_01 | Tideglass Coast Elite Dagger | 9 | 4 | attack | 20–27 | 82% | 27 | 3 | free | tideglass_coast_elite_04_saltforged_captain |
| EQ-T04-TC-E04-02 | gear_tideglass_coast_elite_04_02 | Tideglass Coast Elite Shield | 9 | 4 | defence | 14–19 | 82% | 19 | 3 | free | tideglass_coast_elite_04_saltforged_captain |
| EQ-T04-TC-B01-01 | gear_tideglass_coast_boss_01_01 | Salt Leviathan Sword | 9 | 4 | attack | 22–30 | 88% | 30 | 3 | free | tideglass_coast_boss_01_the_salt_leviathan |
| EQ-T04-TC-B01-02 | gear_tideglass_coast_boss_01_02 | Salt Leviathan Chestplate | 9 | 4 | defence | 16–21 | 88% | 21 | 3 | free | tideglass_coast_boss_01_the_salt_leviathan |
| EQ-T04-TC-B01-03 | gear_tideglass_coast_boss_01_03 | Salt Leviathan Amulet | 9 | 4 | max_hp | 74–99 | 88% | 99 | 3 | free | tideglass_coast_boss_01_the_salt_leviathan |
| EQ-T04-TC-B01-04 | gear_tideglass_coast_boss_01_04 | Salt Leviathan Earrings | 9 | 4 | max_hp | 37–49 | 88% | 49 | 3 | free | tideglass_coast_boss_01_the_salt_leviathan |
| EQ-T04-TC-B02-01 | gear_tideglass_coast_boss_02_01 | Glass Reaper Axe | 9 | 4 | attack | 26–35 | 88% | 35 | 3 | free | tideglass_coast_boss_02_the_glass_reaper |
| EQ-T04-TC-B02-02 | gear_tideglass_coast_boss_02_02 | Glass Reaper Leggings | 9 | 4 | defence | 10–14 | 88% | 14 | 3 | free | tideglass_coast_boss_02_the_glass_reaper |
| EQ-T04-TC-B02-03 | gear_tideglass_coast_boss_02_03 | Glass Reaper Ring | 9 | 4 | max_hp | 29–39 | 88% | 39 | 3 | free | tideglass_coast_boss_02_the_glass_reaper |
| EQ-T05-TM-N01-01 | gear_thornwatch_marsh_normal_01_01 | Thornwatch Marsh Leggings | 12 | 5 | defence | 14–18 | 75% | 18 | 3 | free | thornwatch_marsh_normal_01_tortoise |
| EQ-T05-TM-N02-01 | gear_thornwatch_marsh_normal_02_01 | Thornwatch Marsh Shield | 12 | 5 | defence | 18–24 | 75% | 24 | 3 | free | thornwatch_marsh_normal_02_gnat |
| EQ-T05-TM-N03-01 | gear_thornwatch_marsh_normal_03_01 | Thornwatch Marsh Gloves | 12 | 5 | defence | 7–9 | 75% | 9 | 3 | free | thornwatch_marsh_normal_03_hexer |
| EQ-T05-TM-N04-01 | gear_thornwatch_marsh_normal_04_01 | Thornwatch Marsh Helm | 12 | 5 | defence | 9–12 | 75% | 12 | 3 | free | thornwatch_marsh_normal_04_toad |
| EQ-T06-TM-E01-01 | gear_thornwatch_marsh_elite_01_01 | Thornwatch Marsh Elite Staff | 16 | 6 | attack | 34–45 | 82% | 45 | 3 | free | thornwatch_marsh_elite_01_rotfen_behemoth |
| EQ-T06-TM-E01-02 | gear_thornwatch_marsh_elite_01_02 | Thornwatch Marsh Elite Chestplate | 16 | 6 | defence | 26–34 | 82% | 34 | 3 | free | thornwatch_marsh_elite_01_rotfen_behemoth |
| EQ-T06-TM-E02-01 | gear_thornwatch_marsh_elite_02_01 | Thornwatch Marsh Elite Bow | 16 | 6 | attack | 34–45 | 82% | 45 | 3 | free | thornwatch_marsh_elite_02_plagueglass_witch |
| EQ-T06-TM-E02-02 | gear_thornwatch_marsh_elite_02_02 | Thornwatch Marsh Elite Boots | 16 | 6 | defence | 11–15 | 82% | 15 | 3 | free | thornwatch_marsh_elite_02_plagueglass_witch |
| EQ-T06-TM-E03-01 | gear_thornwatch_marsh_elite_03_01 | Thornwatch Marsh Elite Sword | 16 | 6 | attack | 34–45 | 82% | 45 | 3 | free | thornwatch_marsh_elite_03_needlewing_broodmother |
| EQ-T06-TM-E03-02 | gear_thornwatch_marsh_elite_03_02 | Thornwatch Marsh Elite Gloves | 16 | 6 | defence | 8–11 | 82% | 11 | 3 | free | thornwatch_marsh_elite_03_needlewing_broodmother |
| EQ-T06-TM-E04-01 | gear_thornwatch_marsh_elite_04_01 | Thornwatch Marsh Elite Dagger | 16 | 6 | attack | 30–40 | 82% | 40 | 3 | free | thornwatch_marsh_elite_04_mirewatch_reaper |
| EQ-T06-TM-E04-02 | gear_thornwatch_marsh_elite_04_02 | Thornwatch Marsh Elite Shield | 16 | 6 | defence | 22–30 | 82% | 30 | 3 | free | thornwatch_marsh_elite_04_mirewatch_reaper |
| EQ-T06-TM-B01-01 | gear_thornwatch_marsh_boss_01_01 | Bog Hydra Sword | 16 | 6 | attack | 34–45 | 88% | 45 | 3 | free | thornwatch_marsh_boss_01_the_bog_hydra |
| EQ-T06-TM-B01-02 | gear_thornwatch_marsh_boss_01_02 | Bog Hydra Chestplate | 16 | 6 | defence | 26–34 | 88% | 34 | 3 | free | thornwatch_marsh_boss_01_the_bog_hydra |
| EQ-T06-TM-B01-03 | gear_thornwatch_marsh_boss_01_03 | Bog Hydra Amulet | 16 | 6 | max_hp | 104–139 | 88% | 139 | 3 | free | thornwatch_marsh_boss_01_the_bog_hydra |
| EQ-T06-TM-B01-04 | gear_thornwatch_marsh_boss_01_04 | Bog Hydra Earrings | 16 | 6 | max_hp | 52–70 | 88% | 70 | 3 | free | thornwatch_marsh_boss_01_the_bog_hydra |
| EQ-T06-TM-B02-01 | gear_thornwatch_marsh_boss_02_01 | Thorn King Axe | 16 | 6 | attack | 39–52 | 88% | 52 | 3 | free | thornwatch_marsh_boss_02_the_thorn_king |
| EQ-T06-TM-B02-02 | gear_thornwatch_marsh_boss_02_02 | Thorn King Leggings | 16 | 6 | defence | 17–23 | 88% | 23 | 3 | free | thornwatch_marsh_boss_02_the_thorn_king |
| EQ-T06-TM-B02-03 | gear_thornwatch_marsh_boss_02_03 | Thorn King Ring | 16 | 6 | max_hp | 42–56 | 88% | 56 | 3 | free | thornwatch_marsh_boss_02_the_thorn_king |
| EQ-T07-SA-N01-01 | gear_sunken_archive_normal_01_01 | Sunken Archive Leggings | 20 | 7 | defence | 21–28 | 75% | 28 | 4 | free | sunken_archive_normal_01_sentinel |
| EQ-T07-SA-N02-01 | gear_sunken_archive_normal_02_01 | Sunken Archive Shield | 20 | 7 | defence | 28–38 | 75% | 38 | 4 | free | sunken_archive_normal_02_familiar |
| EQ-T07-SA-N03-01 | gear_sunken_archive_normal_03_01 | Sunken Archive Gloves | 20 | 7 | defence | 10–14 | 75% | 14 | 4 | free | sunken_archive_normal_03_curator |
| EQ-T07-SA-N04-01 | gear_sunken_archive_normal_04_01 | Sunken Archive Helm | 20 | 7 | defence | 14–19 | 75% | 19 | 4 | free | sunken_archive_normal_04_gnawer |
| EQ-T08-SA-E01-01 | gear_sunken_archive_elite_01_01 | Sunken Archive Elite Staff | 24 | 8 | attack | 46–61 | 82% | 61 | 4 | free | sunken_archive_elite_01_grand_indexer |
| EQ-T08-SA-E01-02 | gear_sunken_archive_elite_01_02 | Sunken Archive Elite Chestplate | 24 | 8 | defence | 40–53 | 82% | 53 | 4 | free | sunken_archive_elite_01_grand_indexer |
| EQ-T08-SA-E02-01 | gear_sunken_archive_elite_02_01 | Sunken Archive Elite Bow | 24 | 8 | attack | 46–61 | 82% | 61 | 4 | free | sunken_archive_elite_02_abyssal_lecturer |
| EQ-T08-SA-E02-02 | gear_sunken_archive_elite_02_02 | Sunken Archive Elite Boots | 24 | 8 | defence | 17–23 | 82% | 23 | 4 | free | sunken_archive_elite_02_abyssal_lecturer |
| EQ-T08-SA-E03-01 | gear_sunken_archive_elite_03_01 | Sunken Archive Elite Sword | 24 | 8 | attack | 46–61 | 82% | 61 | 4 | free | sunken_archive_elite_03_margin_stalker |
| EQ-T08-SA-E03-02 | gear_sunken_archive_elite_03_02 | Sunken Archive Elite Gloves | 24 | 8 | defence | 14–18 | 82% | 18 | 4 | free | sunken_archive_elite_03_margin_stalker |
| EQ-T08-SA-E04-01 | gear_sunken_archive_elite_04_01 | Sunken Archive Elite Dagger | 24 | 8 | attack | 41–55 | 82% | 55 | 4 | free | sunken_archive_elite_04_flooded_archivist |
| EQ-T08-SA-E04-02 | gear_sunken_archive_elite_04_02 | Sunken Archive Elite Shield | 24 | 8 | defence | 35–47 | 82% | 47 | 4 | free | sunken_archive_elite_04_flooded_archivist |
| EQ-T08-SA-B01-01 | gear_sunken_archive_boss_01_01 | Black Tome Sword | 24 | 8 | attack | 46–61 | 88% | 61 | 4 | free | sunken_archive_boss_01_the_black_tome |
| EQ-T08-SA-B01-02 | gear_sunken_archive_boss_01_02 | Black Tome Chestplate | 24 | 8 | defence | 40–53 | 88% | 53 | 4 | free | sunken_archive_boss_01_the_black_tome |
| EQ-T08-SA-B01-03 | gear_sunken_archive_boss_01_03 | Black Tome Amulet | 24 | 8 | max_hp | 139–185 | 88% | 185 | 4 | free | sunken_archive_boss_01_the_black_tome |
| EQ-T08-SA-B01-04 | gear_sunken_archive_boss_01_04 | Black Tome Earrings | 24 | 8 | max_hp | 69–92 | 88% | 92 | 4 | free | sunken_archive_boss_01_the_black_tome |
| EQ-T08-SA-B02-01 | gear_sunken_archive_boss_02_01 | Drowned Librarian Axe | 24 | 8 | attack | 53–71 | 88% | 71 | 4 | free | sunken_archive_boss_02_the_drowned_librarian |
| EQ-T08-SA-B02-02 | gear_sunken_archive_boss_02_02 | Drowned Librarian Leggings | 24 | 8 | defence | 26–35 | 88% | 35 | 4 | free | sunken_archive_boss_02_the_drowned_librarian |
| EQ-T08-SA-B02-03 | gear_sunken_archive_boss_02_03 | Drowned Librarian Ring | 24 | 8 | max_hp | 56–74 | 88% | 74 | 4 | free | sunken_archive_boss_02_the_drowned_librarian |
| EQ-T09-SR-N01-01 | gear_stormpeak_range_normal_01_01 | Stormpeak Range Leggings | 28 | 9 | defence | 32–42 | 75% | 42 | 4 | free | stormpeak_range_normal_01_ram |
| EQ-T09-SR-N02-01 | gear_stormpeak_range_normal_02_01 | Stormpeak Range Shield | 28 | 9 | defence | 42–56 | 75% | 56 | 4 | free | stormpeak_range_normal_02_roc |
| EQ-T09-SR-N03-01 | gear_stormpeak_range_normal_03_01 | Stormpeak Range Gloves | 28 | 9 | defence | 16–21 | 75% | 21 | 4 | free | stormpeak_range_normal_03_wisp |
| EQ-T09-SR-N04-01 | gear_stormpeak_range_normal_04_01 | Stormpeak Range Helm | 28 | 9 | defence | 21–28 | 75% | 28 | 4 | free | stormpeak_range_normal_04_lynx |
| EQ-T10-SR-E01-01 | gear_stormpeak_range_elite_01_01 | Stormpeak Range Elite Staff | 32 | 10 | attack | 61–81 | 82% | 81 | 4 | free | stormpeak_range_elite_01_tempest_titan |
| EQ-T10-SR-E01-02 | gear_stormpeak_range_elite_01_02 | Stormpeak Range Elite Chestplate | 32 | 10 | defence | 56–75 | 82% | 75 | 4 | free | stormpeak_range_elite_01_tempest_titan |
| EQ-T10-SR-E02-01 | gear_stormpeak_range_elite_02_01 | Stormpeak Range Elite Bow | 32 | 10 | attack | 61–81 | 82% | 81 | 4 | free | stormpeak_range_elite_02_froststorm_oracle |
| EQ-T10-SR-E02-02 | gear_stormpeak_range_elite_02_02 | Stormpeak Range Elite Boots | 32 | 10 | defence | 25–33 | 82% | 33 | 4 | free | stormpeak_range_elite_02_froststorm_oracle |
| EQ-T10-SR-E03-01 | gear_stormpeak_range_elite_03_01 | Stormpeak Range Elite Sword | 32 | 10 | attack | 61–81 | 82% | 81 | 4 | free | stormpeak_range_elite_03_skyfang_alpha |
| EQ-T10-SR-E03-02 | gear_stormpeak_range_elite_03_02 | Stormpeak Range Elite Gloves | 32 | 10 | defence | 19–25 | 82% | 25 | 4 | free | stormpeak_range_elite_03_skyfang_alpha |
| EQ-T10-SR-E04-01 | gear_stormpeak_range_elite_04_01 | Stormpeak Range Elite Dagger | 32 | 10 | attack | 55–73 | 82% | 73 | 4 | free | stormpeak_range_elite_04_thunderclad_champion |
| EQ-T10-SR-E04-02 | gear_stormpeak_range_elite_04_02 | Stormpeak Range Elite Shield | 32 | 10 | defence | 50–67 | 82% | 67 | 4 | free | stormpeak_range_elite_04_thunderclad_champion |
| EQ-T10-SR-B01-01 | gear_stormpeak_range_boss_01_01 | Storm Crown Sword | 32 | 10 | attack | 61–81 | 88% | 81 | 4 | free | stormpeak_range_boss_01_the_storm_crown |
| EQ-T10-SR-B01-02 | gear_stormpeak_range_boss_01_02 | Storm Crown Chestplate | 32 | 10 | defence | 56–75 | 88% | 75 | 4 | free | stormpeak_range_boss_01_the_storm_crown |
| EQ-T10-SR-B01-03 | gear_stormpeak_range_boss_01_03 | Storm Crown Amulet | 32 | 10 | max_hp | 177–236 | 88% | 236 | 4 | free | stormpeak_range_boss_01_the_storm_crown |
| EQ-T10-SR-B01-04 | gear_stormpeak_range_boss_01_04 | Storm Crown Earrings | 32 | 10 | max_hp | 88–118 | 88% | 118 | 4 | free | stormpeak_range_boss_01_the_storm_crown |
| EQ-T10-SR-B02-01 | gear_stormpeak_range_boss_02_01 | White Death Axe | 32 | 10 | attack | 70–93 | 88% | 93 | 4 | free | stormpeak_range_boss_02_the_white_death |
| EQ-T10-SR-B02-02 | gear_stormpeak_range_boss_02_02 | White Death Leggings | 32 | 10 | defence | 38–50 | 88% | 50 | 4 | free | stormpeak_range_boss_02_the_white_death |
| EQ-T10-SR-B02-03 | gear_stormpeak_range_boss_02_03 | White Death Ring | 32 | 10 | max_hp | 70–94 | 88% | 94 | 4 | free | stormpeak_range_boss_02_the_white_death |
| EQ-T11-OF-N01-01 | gear_obsidian_foundry_normal_01_01 | Obsidian Foundry Leggings | 37 | 11 | defence | 46–61 | 75% | 61 | 4 | free | obsidian_foundry_normal_01_hound |
| EQ-T11-OF-N02-01 | gear_obsidian_foundry_normal_02_01 | Obsidian Foundry Shield | 37 | 11 | defence | 61–81 | 75% | 81 | 4 | free | obsidian_foundry_normal_02_drone |
| EQ-T11-OF-N03-01 | gear_obsidian_foundry_normal_03_01 | Obsidian Foundry Gloves | 37 | 11 | defence | 22–30 | 75% | 30 | 4 | free | obsidian_foundry_normal_03_wisp |
| EQ-T11-OF-N04-01 | gear_obsidian_foundry_normal_04_01 | Obsidian Foundry Helm | 37 | 11 | defence | 30–40 | 75% | 40 | 4 | free | obsidian_foundry_normal_04_skitterer |
| EQ-T12-OF-E01-01 | gear_obsidian_foundry_elite_01_01 | Obsidian Foundry Elite Staff | 42 | 12 | attack | 77–103 | 82% | 103 | 4 | free | obsidian_foundry_elite_01_obsidian_juggernaut |
| EQ-T12-OF-E01-02 | gear_obsidian_foundry_elite_01_02 | Obsidian Foundry Elite Chestplate | 42 | 12 | defence | 82–109 | 82% | 109 | 4 | free | obsidian_foundry_elite_01_obsidian_juggernaut |
| EQ-T12-OF-E02-01 | gear_obsidian_foundry_elite_02_01 | Obsidian Foundry Elite Bow | 42 | 12 | attack | 77–103 | 82% | 103 | 4 | free | obsidian_foundry_elite_02_crucible_seer |
| EQ-T12-OF-E02-02 | gear_obsidian_foundry_elite_02_02 | Obsidian Foundry Elite Boots | 42 | 12 | defence | 36–48 | 82% | 48 | 4 | free | obsidian_foundry_elite_02_crucible_seer |
| EQ-T12-OF-E03-01 | gear_obsidian_foundry_elite_03_01 | Obsidian Foundry Elite Sword | 42 | 12 | attack | 77–103 | 82% | 103 | 4 | free | obsidian_foundry_elite_03_sootstep_executioner |
| EQ-T12-OF-E03-02 | gear_obsidian_foundry_elite_03_02 | Obsidian Foundry Elite Gloves | 42 | 12 | defence | 27–36 | 82% | 36 | 4 | free | obsidian_foundry_elite_03_sootstep_executioner |
| EQ-T12-OF-E04-01 | gear_obsidian_foundry_elite_04_01 | Obsidian Foundry Elite Dagger | 42 | 12 | attack | 70–93 | 82% | 93 | 4 | free | obsidian_foundry_elite_04_forgeheart_marshal |
| EQ-T12-OF-E04-02 | gear_obsidian_foundry_elite_04_02 | Obsidian Foundry Elite Shield | 42 | 12 | defence | 73–97 | 82% | 97 | 4 | free | obsidian_foundry_elite_04_forgeheart_marshal |
| EQ-T12-OF-B01-01 | gear_obsidian_foundry_boss_01_01 | World Anvil Sword | 42 | 12 | attack | 77–103 | 88% | 103 | 4 | free | obsidian_foundry_boss_01_the_world_anvil |
| EQ-T12-OF-B01-02 | gear_obsidian_foundry_boss_01_02 | World Anvil Chestplate | 42 | 12 | defence | 82–109 | 88% | 109 | 4 | free | obsidian_foundry_boss_01_the_world_anvil |
| EQ-T12-OF-B01-03 | gear_obsidian_foundry_boss_01_03 | World Anvil Amulet | 42 | 12 | max_hp | 220–293 | 88% | 293 | 4 | free | obsidian_foundry_boss_01_the_world_anvil |
| EQ-T12-OF-B01-04 | gear_obsidian_foundry_boss_01_04 | World Anvil Earrings | 42 | 12 | max_hp | 110–147 | 88% | 147 | 4 | free | obsidian_foundry_boss_01_the_world_anvil |
| EQ-T12-OF-B02-01 | gear_obsidian_foundry_boss_02_01 | Cinder Emperor Axe | 42 | 12 | attack | 88–118 | 88% | 118 | 4 | free | obsidian_foundry_boss_02_the_cinder_emperor |
| EQ-T12-OF-B02-02 | gear_obsidian_foundry_boss_02_02 | Cinder Emperor Leggings | 42 | 12 | defence | 55–73 | 88% | 73 | 4 | free | obsidian_foundry_boss_02_the_cinder_emperor |
| EQ-T12-OF-B02-03 | gear_obsidian_foundry_boss_02_03 | Cinder Emperor Ring | 42 | 12 | max_hp | 88–117 | 88% | 117 | 4 | free | obsidian_foundry_boss_02_the_cinder_emperor |
| EQ-T13-MN-N01-01 | gear_moonveil_necropolis_normal_01_01 | Moonveil Necropolis Leggings | 47 | 13 | defence | 65–87 | 75% | 87 | 5 | free | moonveil_necropolis_normal_01_revenant |
| EQ-T13-MN-N02-01 | gear_moonveil_necropolis_normal_02_01 | Moonveil Necropolis Shield | 47 | 13 | defence | 86–115 | 75% | 115 | 5 | free | moonveil_necropolis_normal_02_moonbat |
| EQ-T13-MN-N03-01 | gear_moonveil_necropolis_normal_03_01 | Moonveil Necropolis Gloves | 47 | 13 | defence | 32–43 | 75% | 43 | 5 | free | moonveil_necropolis_normal_03_specter |
| EQ-T13-MN-N04-01 | gear_moonveil_necropolis_normal_04_01 | Moonveil Necropolis Helm | 47 | 13 | defence | 44–58 | 75% | 58 | 5 | free | moonveil_necropolis_normal_04_skulker |
| EQ-T14-MN-E01-01 | gear_moonveil_necropolis_elite_01_01 | Moonveil Necropolis Elite Staff | 52 | 14 | attack | 97–129 | 82% | 129 | 5 | free | moonveil_necropolis_elite_01_mausoleum_guardian |
| EQ-T14-MN-E01-02 | gear_moonveil_necropolis_elite_01_02 | Moonveil Necropolis Elite Chestplate | 52 | 14 | defence | 117–156 | 82% | 156 | 5 | free | moonveil_necropolis_elite_01_mausoleum_guardian |
| EQ-T14-MN-E02-01 | gear_moonveil_necropolis_elite_02_01 | Moonveil Necropolis Elite Bow | 52 | 14 | attack | 97–129 | 82% | 129 | 5 | free | moonveil_necropolis_elite_02_moonveil_necromancer |
| EQ-T14-MN-E02-02 | gear_moonveil_necropolis_elite_02_02 | Moonveil Necropolis Elite Boots | 52 | 14 | defence | 52–69 | 82% | 69 | 5 | free | moonveil_necropolis_elite_02_moonveil_necromancer |
| EQ-T14-MN-E03-01 | gear_moonveil_necropolis_elite_03_01 | Moonveil Necropolis Elite Sword | 52 | 14 | attack | 97–129 | 82% | 129 | 5 | free | moonveil_necropolis_elite_03_gravewind_assassin |
| EQ-T14-MN-E03-02 | gear_moonveil_necropolis_elite_03_02 | Moonveil Necropolis Elite Gloves | 52 | 14 | defence | 39–52 | 82% | 52 | 5 | free | moonveil_necropolis_elite_03_gravewind_assassin |
| EQ-T14-MN-E04-01 | gear_moonveil_necropolis_elite_04_01 | Moonveil Necropolis Elite Dagger | 52 | 14 | attack | 87–116 | 82% | 116 | 5 | free | moonveil_necropolis_elite_04_crypt_lord |
| EQ-T14-MN-E04-02 | gear_moonveil_necropolis_elite_04_02 | Moonveil Necropolis Elite Shield | 52 | 14 | defence | 104–138 | 82% | 138 | 5 | free | moonveil_necropolis_elite_04_crypt_lord |
| EQ-T14-MN-B01-01 | gear_moonveil_necropolis_boss_01_01 | Pale Regent Sword | 52 | 14 | attack | 97–129 | 88% | 129 | 5 | free | moonveil_necropolis_boss_01_the_pale_regent |
| EQ-T14-MN-B01-02 | gear_moonveil_necropolis_boss_01_02 | Pale Regent Chestplate | 52 | 14 | defence | 117–156 | 88% | 156 | 5 | free | moonveil_necropolis_boss_01_the_pale_regent |
| EQ-T14-MN-B01-03 | gear_moonveil_necropolis_boss_01_03 | Pale Regent Amulet | 52 | 14 | max_hp | 268–358 | 88% | 358 | 5 | free | moonveil_necropolis_boss_01_the_pale_regent |
| EQ-T14-MN-B01-04 | gear_moonveil_necropolis_boss_01_04 | Pale Regent Earrings | 52 | 14 | max_hp | 134–179 | 88% | 179 | 5 | free | moonveil_necropolis_boss_01_the_pale_regent |
| EQ-T14-MN-B02-01 | gear_moonveil_necropolis_boss_02_01 | Moon Eater Axe | 52 | 14 | attack | 111–148 | 88% | 148 | 5 | free | moonveil_necropolis_boss_02_the_moon_eater |
| EQ-T14-MN-B02-02 | gear_moonveil_necropolis_boss_02_02 | Moon Eater Leggings | 52 | 14 | defence | 78–104 | 88% | 104 | 5 | free | moonveil_necropolis_boss_02_the_moon_eater |
| EQ-T14-MN-B02-03 | gear_moonveil_necropolis_boss_02_03 | Moon Eater Ring | 52 | 14 | max_hp | 107–143 | 88% | 143 | 5 | free | moonveil_necropolis_boss_02_the_moon_eater |
| EQ-T15-VE-N01-01 | gear_verdant_expanse_normal_01_01 | Verdant Expanse Leggings | 58 | 15 | defence | 93–124 | 75% | 124 | 5 | seal_eligible_bound | verdant_expanse_normal_01_gorilla |
| EQ-T15-VE-N02-01 | gear_verdant_expanse_normal_02_01 | Verdant Expanse Shield | 58 | 15 | defence | 124–166 | 75% | 166 | 5 | seal_eligible_bound | verdant_expanse_normal_02_mantis |
| EQ-T15-VE-N03-01 | gear_verdant_expanse_normal_03_01 | Verdant Expanse Gloves | 58 | 15 | defence | 46–62 | 75% | 62 | 5 | seal_eligible_bound | verdant_expanse_normal_03_oracle |
| EQ-T15-VE-N04-01 | gear_verdant_expanse_normal_04_01 | Verdant Expanse Helm | 58 | 15 | defence | 62–83 | 75% | 83 | 5 | seal_eligible_bound | verdant_expanse_normal_04_thorncat |
| EQ-T16-VE-E01-01 | gear_verdant_expanse_elite_01_01 | Verdant Expanse Elite Staff | 64 | 16 | attack | 118–158 | 82% | 158 | 5 | seal_eligible_bound | verdant_expanse_elite_01_elder_ironbark |
| EQ-T16-VE-E01-02 | gear_verdant_expanse_elite_01_02 | Verdant Expanse Elite Chestplate | 64 | 16 | defence | 166–222 | 82% | 222 | 5 | seal_eligible_bound | verdant_expanse_elite_01_elder_ironbark |
| EQ-T16-VE-E02-01 | gear_verdant_expanse_elite_02_01 | Verdant Expanse Elite Bow | 64 | 16 | attack | 118–158 | 82% | 158 | 5 | seal_eligible_bound | verdant_expanse_elite_02_venom_bloom_seer |
| EQ-T16-VE-E02-02 | gear_verdant_expanse_elite_02_02 | Verdant Expanse Elite Boots | 64 | 16 | defence | 74–99 | 82% | 99 | 5 | seal_eligible_bound | verdant_expanse_elite_02_venom_bloom_seer |
| EQ-T16-VE-E03-01 | gear_verdant_expanse_elite_03_01 | Verdant Expanse Elite Sword | 64 | 16 | attack | 118–158 | 82% | 158 | 5 | seal_eligible_bound | verdant_expanse_elite_03_razorvine_panther |
| EQ-T16-VE-E03-02 | gear_verdant_expanse_elite_03_02 | Verdant Expanse Elite Gloves | 64 | 16 | defence | 56–74 | 82% | 74 | 5 | seal_eligible_bound | verdant_expanse_elite_03_razorvine_panther |
| EQ-T16-VE-E04-01 | gear_verdant_expanse_elite_04_01 | Verdant Expanse Elite Dagger | 64 | 16 | attack | 106–142 | 82% | 142 | 5 | seal_eligible_bound | verdant_expanse_elite_04_primal_warchief |
| EQ-T16-VE-E04-02 | gear_verdant_expanse_elite_04_02 | Verdant Expanse Elite Shield | 64 | 16 | defence | 148–198 | 82% | 198 | 5 | seal_eligible_bound | verdant_expanse_elite_04_primal_warchief |
| EQ-T16-VE-B01-01 | gear_verdant_expanse_boss_01_01 | Root King Sword | 64 | 16 | attack | 118–158 | 88% | 158 | 5 | seal_eligible_bound | verdant_expanse_boss_01_the_root_king |
| EQ-T16-VE-B01-02 | gear_verdant_expanse_boss_01_02 | Root King Chestplate | 64 | 16 | defence | 166–222 | 88% | 222 | 5 | seal_eligible_bound | verdant_expanse_boss_01_the_root_king |
| EQ-T16-VE-B01-03 | gear_verdant_expanse_boss_01_03 | Root King Amulet | 64 | 16 | max_hp | 322–430 | 88% | 430 | 5 | seal_eligible_bound | verdant_expanse_boss_01_the_root_king |
| EQ-T16-VE-B01-04 | gear_verdant_expanse_boss_01_04 | Root King Earrings | 64 | 16 | max_hp | 161–215 | 88% | 215 | 5 | seal_eligible_bound | verdant_expanse_boss_01_the_root_king |
| EQ-T16-VE-B02-01 | gear_verdant_expanse_boss_02_01 | Verdant Maw Axe | 64 | 16 | attack | 136–182 | 88% | 182 | 5 | seal_eligible_bound | verdant_expanse_boss_02_the_verdant_maw |
| EQ-T16-VE-B02-02 | gear_verdant_expanse_boss_02_02 | Verdant Maw Leggings | 64 | 16 | defence | 111–148 | 88% | 148 | 5 | seal_eligible_bound | verdant_expanse_boss_02_the_verdant_maw |
| EQ-T16-VE-B02-03 | gear_verdant_expanse_boss_02_03 | Verdant Maw Ring | 64 | 16 | max_hp | 129–172 | 88% | 172 | 5 | seal_eligible_bound | verdant_expanse_boss_02_the_verdant_maw |
| EQ-T17-CR-N01-01 | gear_crystal_rift_normal_01_01 | Crystal Rift Leggings | 71 | 17 | defence | 133–177 | 75% | 177 | 5 | seal_eligible_bound | crystal_rift_normal_01_golem |
| EQ-T17-CR-N02-01 | gear_crystal_rift_normal_02_01 | Crystal Rift Shield | 71 | 17 | defence | 177–236 | 75% | 236 | 5 | seal_eligible_bound | crystal_rift_normal_02_shardwing |
| EQ-T17-CR-N03-01 | gear_crystal_rift_normal_03_01 | Crystal Rift Gloves | 71 | 17 | defence | 66–88 | 75% | 88 | 5 | seal_eligible_bound | crystal_rift_normal_03_wisp |
| EQ-T17-CR-N04-01 | gear_crystal_rift_normal_04_01 | Crystal Rift Helm | 71 | 17 | defence | 88–118 | 75% | 118 | 5 | seal_eligible_bound | crystal_rift_normal_04_stalker |
| EQ-T18-CR-E01-01 | gear_crystal_rift_elite_01_01 | Crystal Rift Elite Staff | 78 | 18 | attack | 144–192 | 82% | 192 | 5 | seal_eligible_bound | crystal_rift_elite_01_prismatic_bulwark |
| EQ-T18-CR-E01-02 | gear_crystal_rift_elite_01_02 | Crystal Rift Elite Chestplate | 78 | 18 | defence | 237–316 | 82% | 316 | 5 | seal_eligible_bound | crystal_rift_elite_01_prismatic_bulwark |
| EQ-T18-CR-E02-01 | gear_crystal_rift_elite_02_01 | Crystal Rift Elite Bow | 78 | 18 | attack | 144–192 | 82% | 192 | 5 | seal_eligible_bound | crystal_rift_elite_02_choir_of_shards |
| EQ-T18-CR-E02-02 | gear_crystal_rift_elite_02_02 | Crystal Rift Elite Boots | 78 | 18 | defence | 106–141 | 82% | 141 | 5 | seal_eligible_bound | crystal_rift_elite_02_choir_of_shards |
| EQ-T18-CR-E03-01 | gear_crystal_rift_elite_03_01 | Crystal Rift Elite Sword | 78 | 18 | attack | 144–192 | 82% | 192 | 5 | seal_eligible_bound | crystal_rift_elite_03_riftclaw_prowler |
| EQ-T18-CR-E03-02 | gear_crystal_rift_elite_03_02 | Crystal Rift Elite Gloves | 78 | 18 | defence | 79–105 | 82% | 105 | 5 | seal_eligible_bound | crystal_rift_elite_03_riftclaw_prowler |
| EQ-T18-CR-E04-01 | gear_crystal_rift_elite_04_01 | Crystal Rift Elite Dagger | 78 | 18 | attack | 130–173 | 82% | 173 | 5 | seal_eligible_bound | crystal_rift_elite_04_crystal_warden |
| EQ-T18-CR-E04-02 | gear_crystal_rift_elite_04_02 | Crystal Rift Elite Shield | 78 | 18 | defence | 211–281 | 82% | 281 | 5 | seal_eligible_bound | crystal_rift_elite_04_crystal_warden |
| EQ-T18-CR-B01-01 | gear_crystal_rift_boss_01_01 | Crystal King Sword | 78 | 18 | attack | 144–192 | 88% | 192 | 5 | seal_eligible_bound | crystal_rift_boss_01_the_crystal_king |
| EQ-T18-CR-B01-02 | gear_crystal_rift_boss_01_02 | Crystal King Chestplate | 78 | 18 | defence | 237–316 | 88% | 316 | 5 | seal_eligible_bound | crystal_rift_boss_01_the_crystal_king |
| EQ-T18-CR-B01-03 | gear_crystal_rift_boss_01_03 | Crystal King Amulet | 78 | 18 | max_hp | 382–510 | 88% | 510 | 5 | seal_eligible_bound | crystal_rift_boss_01_the_crystal_king |
| EQ-T18-CR-B01-04 | gear_crystal_rift_boss_01_04 | Crystal King Earrings | 78 | 18 | max_hp | 191–255 | 88% | 255 | 5 | seal_eligible_bound | crystal_rift_boss_01_the_crystal_king |
| EQ-T18-CR-B02-01 | gear_crystal_rift_boss_02_01 | Rift Sovereign Axe | 78 | 18 | attack | 166–221 | 88% | 221 | 5 | seal_eligible_bound | crystal_rift_boss_02_the_rift_sovereign |
| EQ-T18-CR-B02-02 | gear_crystal_rift_boss_02_02 | Rift Sovereign Leggings | 78 | 18 | defence | 158–211 | 88% | 211 | 5 | seal_eligible_bound | crystal_rift_boss_02_the_rift_sovereign |
| EQ-T18-CR-B02-03 | gear_crystal_rift_boss_02_03 | Rift Sovereign Ring | 78 | 18 | max_hp | 153–204 | 88% | 204 | 5 | seal_eligible_bound | crystal_rift_boss_02_the_rift_sovereign |
| EQ-T19-VC-N01-01 | gear_voidborne_citadel_normal_01_01 | Voidplate Greaves | 86 | 19 | defence | 189–252 | 75% | 252 | 6 | seal_eligible_bound | voidborne_citadel_normal_01_sentinel |
| EQ-T19-VC-N02-01 | gear_voidborne_citadel_normal_02_01 | Imp Horn Buckler | 86 | 19 | defence | 252–336 | 75% | 336 | 6 | seal_eligible_bound | voidborne_citadel_normal_02_imp |
| EQ-T19-VC-N03-01 | gear_voidborne_citadel_normal_03_01 | Adept's Shadow Gloves | 86 | 19 | defence | 94–126 | 75% | 126 | 6 | seal_eligible_bound | voidborne_citadel_normal_03_adept |
| EQ-T19-VC-N04-01 | gear_voidborne_citadel_normal_04_01 | Houndskull Helm | 86 | 19 | defence | 126–168 | 75% | 168 | 6 | seal_eligible_bound | voidborne_citadel_normal_04_hound |
| EQ-T19-VC-E01-01 | gear_voidborne_citadel_elite_01_01 | Citadel Staff | 86 | 19 | attack | 158–210 | 82% | 210 | 6 | seal_eligible_bound | voidborne_citadel_elite_01_citadel_bulwark |
| EQ-T19-VC-E01-02 | gear_voidborne_citadel_elite_01_02 | Bulwark Voidmail | 86 | 19 | defence | 284–378 | 82% | 378 | 6 | seal_eligible_bound | voidborne_citadel_elite_01_citadel_bulwark |
| EQ-T19-VC-E02-01 | gear_voidborne_citadel_elite_02_01 | Cantor's Hymnbow | 86 | 19 | attack | 158–210 | 82% | 210 | 6 | seal_eligible_bound | voidborne_citadel_elite_02_void_cantor |
| EQ-T19-VC-E02-02 | gear_voidborne_citadel_elite_02_02 | Void Cantor Boots | 86 | 19 | defence | 126–168 | 82% | 168 | 6 | seal_eligible_bound | voidborne_citadel_elite_02_void_cantor |
| EQ-T19-VC-E03-01 | gear_voidborne_citadel_elite_03_01 | Nightrift Blade | 86 | 19 | attack | 158–210 | 82% | 210 | 6 | seal_eligible_bound | voidborne_citadel_elite_03_night_riftstalker |
| EQ-T19-VC-E03-02 | gear_voidborne_citadel_elite_03_02 | Riftstalker Grips | 86 | 19 | defence | 94–126 | 82% | 126 | 6 | seal_eligible_bound | voidborne_citadel_elite_03_night_riftstalker |
| EQ-T19-VC-E04-01 | gear_voidborne_citadel_elite_04_01 | Dread Dagger | 86 | 19 | attack | 142–189 | 82% | 189 | 6 | seal_eligible_bound | voidborne_citadel_elite_04_dread_marshal |
| EQ-T19-VC-E04-02 | gear_voidborne_citadel_elite_04_02 | Marshal's Dread Shield | 86 | 19 | defence | 252–336 | 82% | 336 | 6 | seal_eligible_bound | voidborne_citadel_elite_04_dread_marshal |
| EQ-T19-VC-B01-01 | gear_voidborne_citadel_boss_01_01 | Null Commander's Blade | 86 | 19 | attack | 158–210 | 94% | 210 | 6 | seal_eligible_bound | voidborne_citadel_boss_01_the_null_commander |
| EQ-T19-VC-B01-02 | gear_voidborne_citadel_boss_01_02 | Nullplate Cuirass | 86 | 19 | defence | 284–378 | 90% | 378 | 6 | seal_eligible_bound | voidborne_citadel_boss_01_the_null_commander |
| EQ-T19-VC-B01-03 | gear_voidborne_citadel_boss_01_03 | Null Sigil Amulet | 86 | 19 | max_hp | 416–554 | 90% | 554 | 6 | seal_eligible_bound | voidborne_citadel_boss_01_the_null_commander |
| EQ-T19-VC-B01-04 | gear_voidborne_citadel_boss_01_04 | Commander's Earrings | 86 | 19 | max_hp | 208–277 | 90% | 277 | 6 | seal_eligible_bound | voidborne_citadel_boss_01_the_null_commander |
| EQ-T19-VC-B02-01 | gear_voidborne_citadel_boss_02_01 | Herald's Void Axe | 86 | 19 | attack | 182–242 | 94% | 242 | 6 | seal_eligible_bound | voidborne_citadel_boss_02_the_void_herald |
| EQ-T19-VC-B02-02 | gear_voidborne_citadel_boss_02_02 | Voidwalk Greaves | 86 | 19 | defence | 189–252 | 90% | 252 | 6 | seal_eligible_bound | voidborne_citadel_boss_02_the_void_herald |
| EQ-T19-VC-B02-03 | gear_voidborne_citadel_boss_02_03 | Herald's Ring | 86 | 19 | max_hp | 166–222 | 90% | 222 | 6 | seal_eligible_bound | voidborne_citadel_boss_02_the_void_herald |
| EQ-T19-AW-N01-01 | gear_astral_wastes_normal_01_01 | Carapace Greaves | 86 | 19 | defence | 189–252 | 75% | 252 | 6 | seal_eligible_bound | astral_wastes_normal_01_carapace |
| EQ-T19-AW-N02-01 | gear_astral_wastes_normal_02_01 | Wisplight Shield | 86 | 19 | defence | 252–336 | 75% | 336 | 6 | seal_eligible_bound | astral_wastes_normal_02_wisp |
| EQ-T19-AW-N03-01 | gear_astral_wastes_normal_03_01 | Acolyte's Starwraps | 86 | 19 | defence | 94–126 | 75% | 126 | 6 | seal_eligible_bound | astral_wastes_normal_03_acolyte |
| EQ-T19-AW-N04-01 | gear_astral_wastes_normal_04_01 | Riftstalker Helm | 86 | 19 | defence | 126–168 | 75% | 168 | 6 | seal_eligible_bound | astral_wastes_normal_04_riftstalker |
| EQ-T20-AW-E01-01 | gear_astral_wastes_elite_01_01 | Eclipse Staff | 95 | 20 | attack | 172–230 | 82% | 230 | 6 | seal_eligible_bound | astral_wastes_elite_01_eclipse_arbiter |
| EQ-T20-AW-E01-02 | gear_astral_wastes_elite_01_02 | Arbiter's Eclipse Plate | 95 | 20 | defence | 338–451 | 82% | 451 | 6 | seal_eligible_bound | astral_wastes_elite_01_eclipse_arbiter |
| EQ-T20-AW-E02-01 | gear_astral_wastes_elite_02_01 | Seer's Starbow | 95 | 20 | attack | 172–230 | 82% | 230 | 6 | seal_eligible_bound | astral_wastes_elite_02_astral_seer |
| EQ-T20-AW-E02-02 | gear_astral_wastes_elite_02_02 | Astral Treads | 95 | 20 | defence | 151–201 | 82% | 201 | 6 | seal_eligible_bound | astral_wastes_elite_02_astral_seer |
| EQ-T20-AW-E03-01 | gear_astral_wastes_elite_03_01 | Phaseclaw Blade | 95 | 20 | attack | 172–230 | 82% | 230 | 6 | seal_eligible_bound | astral_wastes_elite_03_phaseclaw_alpha |
| EQ-T20-AW-E03-02 | gear_astral_wastes_elite_03_02 | Phase Grips | 95 | 20 | defence | 112–150 | 82% | 150 | 6 | seal_eligible_bound | astral_wastes_elite_03_phaseclaw_alpha |
| EQ-T20-AW-E04-01 | gear_astral_wastes_elite_04_01 | Starforged Dirk | 95 | 20 | attack | 155–207 | 82% | 207 | 6 | seal_eligible_bound | astral_wastes_elite_04_starforged_executioner |
| EQ-T20-AW-E04-02 | gear_astral_wastes_elite_04_02 | Executioner's Starshield | 95 | 20 | defence | 301–401 | 82% | 401 | 6 | seal_eligible_bound | astral_wastes_elite_04_starforged_executioner |
| EQ-T20-AW-B01-01 | gear_astral_wastes_boss_01_01 | Devourer's Fang | 95 | 20 | attack | 172–230 | 94% | 230 | 6 | seal_eligible_bound | astral_wastes_boss_01_the_astral_devourer |
| EQ-T20-AW-B01-02 | gear_astral_wastes_boss_01_02 | Event Horizon Mail | 95 | 20 | defence | 338–451 | 90% | 451 | 6 | seal_eligible_bound | astral_wastes_boss_01_the_astral_devourer |
| EQ-T20-AW-B01-03 | gear_astral_wastes_boss_01_03 | Singularity Amulet | 95 | 20 | max_hp | 450–600 | 90% | 600 | 6 | seal_eligible_bound | astral_wastes_boss_01_the_astral_devourer |
| EQ-T20-AW-B01-04 | gear_astral_wastes_boss_01_04 | Starhunger Earrings | 95 | 20 | max_hp | 225–300 | 90% | 300 | 6 | seal_eligible_bound | astral_wastes_boss_01_the_astral_devourer |
| EQ-T20-AW-B02-01 | gear_astral_wastes_boss_02_01 | Last Light Axe | 95 | 20 | attack | 198–264 | 94% | 264 | 6 | seal_eligible_bound | astral_wastes_boss_02_the_last_star |
| EQ-T20-AW-B02-02 | gear_astral_wastes_boss_02_02 | Dying Star Greaves | 95 | 20 | defence | 226–301 | 90% | 301 | 6 | seal_eligible_bound | astral_wastes_boss_02_the_last_star |
| EQ-T20-AW-B02-03 | gear_astral_wastes_boss_02_03 | Ring of the Last Star | 95 | 20 | max_hp | 180–240 | 90% | 240 | 6 | seal_eligible_bound | astral_wastes_boss_02_the_last_star |
