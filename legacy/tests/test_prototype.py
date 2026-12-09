import json
import random
import sqlite3
import tempfile
import threading
import unittest
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from prototype.game import Game, GameError, HOURS_8, XP, level

class Clock:
    def __init__(self): self.value=1000000
    def __call__(self): return self.value
    def advance(self, seconds): self.value+=seconds

class PrototypeTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.path=Path(self.temp.name)/'save.sqlite3'
        self.clock=Clock()
        self.game=Game(self.path,clock=self.clock,rng=random.Random(1))

    def tearDown(self): self.temp.cleanup()

    def act(self, op, payload=None, rid=None):
        return self.game.transact(op,payload or {},rid or str(uuid.uuid4()))

    def start(self, action):
        current=self.game.transact()['action']
        return self.act('start',dict(action=action,expected_action=current['id'] if current else None))

    def seed(self, inventory=None, xp=None):
        with sqlite3.connect(self.path) as db:
            s=json.loads(db.execute('SELECT body FROM save').fetchone()[0])
            if inventory: s['inventory'].update(inventory)
            if xp: s['xp'].update(xp)
            db.execute('UPDATE save SET body=?',(json.dumps(s),))

    def test_offline_restart_and_duplicate_read(self):
        self.start('ore_01');self.clock.advance(7200)
        restarted=Game(self.path,clock=self.clock)
        s=restarted.transact()
        self.assertEqual(s['inventory']['ore_01'],720)
        self.assertEqual(restarted.transact()['inventory']['ore_01'],720)
        self.assertEqual(s['action']['credited'],720)

    def test_eight_hour_cap_without_refresh_extension(self):
        first=self.start('ore_01');deadline=first['action']['deadline']
        self.clock.advance(3600)
        self.assertEqual(self.game.transact()['action']['deadline'],deadline)
        self.clock.advance(20*3600)
        s=self.game.transact()
        self.assertEqual(s['inventory']['ore_01'],2880)
        self.assertIsNone(s['action'])
        self.clock.advance(3600)
        self.assertEqual(self.game.transact()['inventory']['ore_01'],2880)

    def test_partial_cycles_survive_reads_but_stop_discards_partial(self):
        s=self.start('ore_01');self.clock.advance(9)
        self.assertEqual(self.game.transact()['inventory'].get('ore_01',0),0)
        self.clock.advance(1)
        self.assertEqual(self.game.transact()['inventory']['ore_01'],1)
        self.clock.advance(9)
        self.act('stop',{'expected_action':s['action']['id']})
        self.start('ore_01');self.clock.advance(1)
        self.assertEqual(self.game.transact()['inventory']['ore_01'],1)

    def test_material_depletion_stops_training(self):
        self.seed({'craft_practice_01':2});self.start('train_crafting_01')
        self.clock.advance(3600);s=self.game.transact()
        self.assertEqual(s['inventory']['craft_practice_01'],0)
        self.assertIsNone(s['action'])
        self.assertEqual(next(x for x in s['skills'] if x['id']=='crafting')['xp'],30)
        self.assertEqual(s['last_action']['cycles'],2)

    def test_action_switch_settles_old_and_has_one_action(self):
        self.start('ore_01');self.clock.advance(35)
        s=self.start('wood_01')
        self.assertEqual(s['inventory']['ore_01'],3)
        self.clock.advance(10);s=self.game.transact()
        self.assertEqual(s['inventory']['wood_01'],1)
        self.assertEqual(s['inventory']['ore_01'],3)

    def test_start_retry_does_not_reset_timer(self):
        rid=str(uuid.uuid4());p={'action':'ore_01','expected_action':None}
        first=self.act('start',p,rid)
        self.clock.advance(600)
        retry=self.act('start',p,rid)
        self.assertEqual(first['action']['deadline'],retry['action']['deadline'])
        self.assertEqual(retry['inventory']['ore_01'],60)
        with self.assertRaises(GameError): self.act('start',{'action':'wood_01'},rid)

    def test_concurrent_settlement_and_crafting_are_exactly_once(self):
        self.start('ore_01');self.clock.advance(100)
        with ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(lambda _:self.game.transact(),range(4)))
        self.assertTrue(all(s['inventory']['ore_01']==10 for s in results))
        rid=str(uuid.uuid4())
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda _:self.act('craft',{'recipe':'recipe_bar_01'},rid),range(4)))
        s=self.game.transact()
        self.assertEqual(s['inventory']['ore_01'],7)
        self.assertEqual(s['inventory']['bar_01'],1)

    def test_failure_rolls_back_reward_and_checkpoint_together(self):
        self.start('ore_01');self.clock.advance(100)
        with patch.object(self.game,'mutate',side_effect=RuntimeError('simulated failure before commit')):
            with self.assertRaises(RuntimeError): self.act('craft',{'recipe':'recipe_bar_01'})
        with sqlite3.connect(self.path) as db:
            s=json.loads(db.execute('SELECT body FROM save').fetchone()[0])
        self.assertEqual(s['action']['credited'],0)
        self.assertEqual(s['inventory'].get('ore_01',0),0)
        self.assertEqual(Game(self.path,clock=self.clock).transact()['inventory']['ore_01'],10)

    def test_instant_crafting_costs_no_xp_and_retry_keeps_same_roll(self):
        self.seed({'bar_01':3,'wood_01':1});rid=str(uuid.uuid4());p={'recipe':'recipe_gear_sword_01'}
        s=self.act('craft',p,rid);retry=self.act('craft',p,rid)
        self.assertEqual(s['equipment'],retry['equipment'])
        self.assertEqual(len(s['equipment']),1)
        self.assertEqual(next(x for x in s['skills'] if x['id']=='crafting')['xp'],0)
        self.assertTrue(6<=s['equipment'][0]['stat']<=9)

    def test_failed_enhance_consumes_attempt_without_destroying(self):
        self.seed({'bar_01':3,'wood_01':1,'gem_01':3})
        s=self.act('craft',{'recipe':'recipe_gear_sword_01'});item=s['equipment'][0]
        with patch.object(self.game.rng,'random',return_value=.99):
            after=self.act('enhance',{'item':item['id']})
        self.assertEqual(after['equipment'][0]['stat'],item['stat'])
        self.assertEqual(after['equipment'][0]['attempts'],item['attempts']-1)
        self.assertEqual(after['inventory']['gem_01'],2)
        self.assertEqual(next(x for x in after['skills'] if x['id']=='enhancing')['xp'],0)

    def test_enhance_caps_and_exhausted_attempts(self):
        self.seed({'bar_01':3,'wood_01':1,'gem_01':20}, {'enhancing':XP[-1]})
        s=self.act('craft',{'recipe':'recipe_gear_sword_01'});item=s['equipment'][0]
        with patch.object(self.game.rng,'random',return_value=0):
            for _ in range(3):
                if s['equipment'][0]['stat']>=12: break
                s=self.act('enhance',{'item':item['id']})
        self.assertLessEqual(s['equipment'][0]['stat'],12)
        with self.assertRaises(GameError): self.act('enhance',{'item':item['id']})

    def test_quest_rewards_once_and_complete_workshop_loop(self):
        self.seed({'ore_01':30,'wood_01':10})
        s=self.act('quest');self.assertEqual(s['gold'],50)
        with self.assertRaises(GameError): self.act('quest')
        self.act('craft',{'recipe':'recipe_bar_01','count':3})
        self.act('craft',{'recipe':'recipe_gear_sword_01'})
        s=self.act('quest');self.assertEqual(s['gold'],150)
        with self.assertRaises(GameError): self.act('quest')
        self.assertEqual(self.game.transact()['gold'],150)

    def test_skill_gates_and_independent_level_caps(self):
        with self.assertRaises(GameError): self.start('ore_02')
        self.seed(xp={'mining':XP[-1]+1000000})
        s=self.start('ore_02')
        self.assertEqual(next(x for x in s['skills'] if x['id']=='mining')['level'],150)
        self.assertEqual(next(x for x in s['skills'] if x['id']=='woodcutting')['level'],1)

    def test_dev_clock_is_opt_in_and_retry_safe(self):
        with self.assertRaises(GameError): self.act('advance',{'seconds':3600})
        self.game=Game(self.path,clock=self.clock,dev_tools=True)
        self.start('ore_01');rid=str(uuid.uuid4())
        self.act('advance',{'seconds':3600},rid)
        self.act('advance',{'seconds':3600},rid)
        self.assertEqual(self.game.transact()['inventory']['ore_01'],360)

    def test_changed_client_values_cannot_award_items(self):
        with self.assertRaises(GameError): self.act('grant',{'ore_01':999999})
        with self.assertRaises(GameError): self.act('craft',{'recipe':'recipe_bar_01','count':-1})
        with self.assertRaises(GameError): self.act('craft',{'recipe':'recipe_bar_01','count':True})
        self.assertEqual(self.game.transact()['inventory'],{})

    def test_starweaving_study_charts_constellation_and_grants_xp(self):
        self.start('const_01');self.clock.advance(3600)
        s=self.game.transact()
        self.assertEqual(s['constellations']['const_01'],120)
        self.assertEqual(next(x for x in s['skills'] if x['id']=='starweaving')['xp'],120*24)
        self.assertEqual(s['inventory'],{})
        self.assertEqual(self.game.transact()['constellations']['const_01'],120)

    def test_starweaving_bonus_is_permanent_capped_and_snapshotted_at_start(self):
        self.seed()
        with sqlite3.connect(self.path) as db:
            s=json.loads(db.execute('SELECT body FROM save').fetchone()[0]);s['constellations']={'const_02':240,'const_01':10**6}
            db.execute('UPDATE save SET body=?',(json.dumps(s),))
        view=self.game.transact()
        bonus={(b['skill'],b['effect']):b['percent'] for b in view['bonuses']}
        self.assertEqual(bonus[('woodcutting','speed')],2.2)  # 2 ranks of 1.1%
        self.assertEqual(bonus[('mining','yield')],5.0)        # capped at 5 ranks
        action=self.start('wood_01')['action']
        self.assertAlmostEqual(action['rule']['seconds'],10*(1-0.022))
        with sqlite3.connect(self.path) as db:
            s=json.loads(db.execute('SELECT body FROM save').fetchone()[0]);s['constellations']['const_02']=600
            db.execute('UPDATE save SET body=?',(json.dumps(s),))
        self.assertAlmostEqual(self.game.transact()['action']['rule']['seconds'],10*(1-0.022))

    def test_yield_bonus_is_deterministic_and_not_duplicated(self):
        with sqlite3.connect(self.path) as db:
            s=json.loads(db.execute('SELECT body FROM save').fetchone()[0]);s['constellations']={'const_01':600}
            db.execute('UPDATE save SET body=?',(json.dumps(s),))
        self.start('ore_01');self.clock.advance(1000)
        self.assertEqual(self.game.transact()['inventory']['ore_01'],105)  # 100 cycles + 5% yield
        self.assertEqual(self.game.transact()['inventory']['ore_01'],105)
        self.clock.advance(10)
        self.assertEqual(self.game.transact()['inventory']['ore_01'],106)

    def test_old_save_without_starweaving_is_migrated(self):
        with sqlite3.connect(self.path) as db:
            s=json.loads(db.execute('SELECT body FROM save').fetchone()[0]);del s['xp']['starweaving'];del s['constellations']
            db.execute('UPDATE save SET body=?',(json.dumps(s),))
        view=self.game.transact()
        self.assertEqual(next(x for x in view['skills'] if x['id']=='starweaving')['level'],1)
        self.start('const_01')

if __name__=='__main__': unittest.main()
