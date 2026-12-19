import assert from 'node:assert/strict';
import { readFile, access } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { resolve, join } from 'node:path';
const root = fileURLToPath(new URL('.', import.meta.url));
const frontend = resolve(root, '../../../../ad-frontend/public/items/monsters');
const jobs = JSON.parse(await readFile(join(root, 'zone-1-2-prompts.json'), 'utf8'));
assert.equal(jobs.length, 36);
assert.equal(new Set(jobs.map(row => row.monster_id)).size, 36);
for (const { monster_id: id } of jobs) {
  const bytes = await readFile(join(root, 'svg', `${id}.png`));
  assert.deepEqual(bytes.subarray(0, 8), Buffer.from([137,80,78,71,13,10,26,10]), id);
  assert.equal(bytes.readUInt32BE(16), bytes.readUInt32BE(20), `Square image: ${id}`);
  assert.ok(bytes.readUInt32BE(16) >= 256, id);
  assert.equal(bytes[25], 6, `RGBA image: ${id}`);
  assert.deepEqual(await readFile(join(frontend, `${id}.png`)), bytes, id);
  for (const [label, directory] of [['source', join(root, 'svg')], ['frontend', frontend]]) {
    await assert.rejects(access(join(directory, `${id}.svg`)), { code: 'ENOENT' });
    await access(join(root, 'archive/zone-1-2-svg-2026-12-19', label, `${id}.svg`));
  }
}
console.log('36 square RGBA PNGs match runtime; 72 SVG originals archived and absent from active folders.');
