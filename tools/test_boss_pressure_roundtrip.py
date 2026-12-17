"""Cross-repository Go serialization contract; no canonical files are written.

Requires Go and a sibling ad-backend checkout (or AD_BACKEND_ROOT). The Go
bridge builds in the temporary directory, not either repository. Missing
integration dependencies are reported as skips, never as roundtrip evidence.
"""
import copy
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from apply_boss_pressure import apply_profiles
from test_apply_boss_pressure import audited_runtime_profile


GO_BRIDGE = r'''
package main

import (
    "encoding/json"
    "fmt"
    "os"

    "github.com/joosejunsheng/ad-backend/internal/combat"
    "github.com/joosejunsheng/ad-backend/internal/content"
)

func main() {
    var profile combat.MonsterProfile
    if len(os.Args) == 1 {
        if err := json.NewDecoder(os.Stdin).Decode(&profile); err != nil { panic(err) }
    } else {
        catalog, err := content.LoadCatalog(os.Args[1], nil)
        if err != nil { panic(err) }
        var ok bool
        profile, ok = catalog.Monster(os.Args[2])
        if !ok { panic(fmt.Sprintf("missing monster %s", os.Args[2])) }
    }
    if err := combat.ValidateMonster(profile); err != nil { panic(err) }
    if err := json.NewEncoder(os.Stdout).Encode(profile); err != nil { panic(err) }
}
'''


class GoPressureRoundtripTests(unittest.TestCase):
    def test_real_go_profile_roundtrips_through_converter_and_catalog_loader(self):
        backend = Path(os.environ.get('AD_BACKEND_ROOT',
                       Path(__file__).resolve().parents[2] / 'ad-backend')).resolve()
        if not shutil.which('go') or not (backend / 'go.mod').is_file():
            self.skipTest('Go and ad-backend checkout required for actual serialization roundtrip')
        profile = audited_runtime_profile()
        source = {
            'monster_id': profile['monsterId'], 'name': profile['name'],
            'zone_id': profile['zoneId'], 'zone_name': profile['zoneName'],
            'zone_k': profile['zoneK'], 'rank': profile['rank'], 'family': profile['family'],
            'counter_tags': profile['counterTags'], 'base_xp': profile['baseXp'],
            'loot_profile': profile['lootProfile'],
        }
        before = copy.deepcopy(source)
        with tempfile.TemporaryDirectory(prefix='boss-pressure-roundtrip-') as directory:
            scratch = Path(directory)
            (scratch / 'go.mod').write_text(
                'module github.com/joosejunsheng/ad-backend/pressurecontracttest\n\n'
                'go 1.24\n\nrequire github.com/joosejunsheng/ad-backend v0.0.0\n'
                f'replace github.com/joosejunsheng/ad-backend => {json.dumps(str(backend))}\n')
            (scratch / 'main.go').write_text(GO_BRIDGE)
            binary = scratch / 'bridge'
            build = subprocess.run(['go', 'build', '-mod=mod', '-o', str(binary), '.'],
                                   cwd=scratch, text=True, capture_output=True, timeout=120)
            self.assertEqual(build.returncode, 0, build.stderr)
            serialized = subprocess.run([str(binary)], input=json.dumps(profile),
                                        text=True, capture_output=True, timeout=30)
            self.assertEqual(serialized.returncode, 0, serialized.stderr)
            actual = json.loads(serialized.stdout)
            self.assertEqual(actual, profile)
            self.assertIn('monsterId', actual)
            self.assertNotIn('id', actual)
            converted = apply_profiles([source], [actual], expected_bosses=1)
            self.assertEqual(source, before)
            catalog_path = scratch / 'monsters.json'
            catalog_path.write_text(json.dumps({
                'schema_version': '2.0', 'balance_version': 'pressure-roundtrip-test',
                'monster_count': 1, 'monsters': converted,
            }))
            restored = subprocess.run([str(binary), str(catalog_path), profile['monsterId']],
                                      text=True, capture_output=True, timeout=30)
            self.assertEqual(restored.returncode, 0, restored.stderr)
            # Fraction/percentage conversions can introduce float rounding only.
            reloaded = json.loads(restored.stdout)
            for rate in ('accuracy', 'evasion', 'critChance', 'critDamage', 'critResistance'):
                self.assertAlmostEqual(reloaded.pop(rate), actual.pop(rate), places=12)
            # Every remaining skill, pressure, stat and identity field is exact.
            self.assertEqual(reloaded, actual)


if __name__ == '__main__':
    unittest.main()
