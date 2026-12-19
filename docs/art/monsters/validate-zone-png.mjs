import assert from 'node:assert/strict';
import { readFile, access } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { resolve, join } from 'node:path';
const root = fileURLToPath(new URL('.', import.meta.url));
const frontend = resolve(root, '../../../../ad-frontend/public/items/monsters');
const batch = process.argv[2] ?? '1-2';
assert.ok(['1-2', '3-6'].includes(batch), 'Expected batch 1-2 or 3-6.');
const count = batch === '1-2' ? 36 : 72;
const jobs = JSON.parse(await readFile(join(root, `zone-${batch}-prompts.json`), 'utf8'));
assert.equal(jobs.length, count);
assert.equal(new Set(jobs.map(row => row.monster_id)).size, count);
for (const { monster_id: id } of jobs) {
  const bytes = await readFile(join(root, 'svg', `${id}.png`));
  assert.deepEqual(bytes.subarray(0, 8), Buffer.from([137,80,78,71,13,10,26,10]), id);
  const width = bytes.readUInt32BE(16), height = bytes.readUInt32BE(20);
  assert.ok(Math.min(width, height) >= 256 && Math.max(width, height) / Math.min(width, height) <= 1.25, `Near-square portrait: ${id}`);
  assert.equal(bytes[25], 6, `RGBA image: ${id}`);
  assert.deepEqual(await readFile(join(frontend, `${id}.png`)), bytes, id);
  for (const [label, directory] of [['source', join(root, 'svg')], ['frontend', frontend]]) {
    await assert.rejects(access(join(directory, `${id}.svg`)), { code: 'ENOENT' });
    await access(join(root, `archive/zone-${batch}-svg-2026-12-19`, label, `${id}.svg`));
  }
}
console.log(`${count} RGBA portrait PNGs match runtime; ${count * 2} SVG originals archived and absent from active folders.`);
