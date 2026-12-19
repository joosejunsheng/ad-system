import assert from 'node:assert/strict';
import { access, copyFile, mkdir, readFile, rename } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { join, resolve } from 'node:path';
import { crc32 } from 'node:zlib';
const root = fileURLToPath(new URL('.', import.meta.url));
const art = resolve(root, '..');
const runtime = resolve(root, '../../../../ad-frontend/public/items');
const roster = JSON.parse(await readFile(join(root, 'six-zone-loot-roster.json'), 'utf8'));
const fresh = roster.filter(row => !row.existing_png);
assert.equal(roster.length, 203);
assert.equal(fresh.length, 185);
assert.equal(new Set(roster.map(row => row.id)).size, roster.length);
const exists = async path => { try { await access(path); return true; } catch (error) { if (error.code === 'ENOENT') return false; throw error; } };
const locations = row => {
  assert.match(row.id, /^[a-z][a-z0-9_]+$/);
  const familyRoot = join(art, row.kind === 'equipment' ? 'equipment' : 'items');
  return { familyRoot, dirs: [['source', join(familyRoot, 'svg')], ['frontend', join(runtime, row.kind === 'equipment' ? 'equipment' : 'materials')]] };
};
const validate = (bytes, id) => {
  assert.deepEqual(bytes.subarray(0, 8), Buffer.from([137,80,78,71,13,10,26,10]), id);
  assert.equal(bytes[25], 6, `RGBA: ${id}`);
  const width = bytes.readUInt32BE(16), height = bytes.readUInt32BE(20);
  assert.ok(Math.min(width, height) >= 256 && Math.max(width, height) / Math.min(width, height) <= 1.25, `Portrait proportions: ${id}`);
  let offset = 8, lastType = '';
  while (offset < bytes.length) {
    const length = bytes.readUInt32BE(offset);
    const end = offset + 12 + length;
    assert.ok(end <= bytes.length, `Truncated PNG: ${id}`);
    assert.equal(crc32(bytes.subarray(offset + 4, end - 4)), bytes.readUInt32BE(end - 4), `PNG chunk checksum: ${id}`);
    lastType = bytes.toString('ascii', offset + 4, offset + 8);
    offset = end;
  }
  assert.equal(lastType, 'IEND', `PNG terminator: ${id}`);
};
if (process.argv[2] !== '--check') {
  const mapping = JSON.parse(await readFile(process.argv[2], 'utf8'));
  assert.deepEqual(Object.keys(mapping).sort(), fresh.map(row => row.id).sort());
  // Preflight every output and destination before changing any active art.
  for (const row of fresh) {
    const bytes = await readFile(mapping[row.id]); validate(bytes, row.id);
    const { familyRoot, dirs } = locations(row);
    for (const [label, dir] of dirs) {
      const png = join(dir, `${row.id}.png`);
      if (await exists(png)) assert.deepEqual(await readFile(png), bytes, `Different existing PNG: ${png}`);
      const svg = join(dir, `${row.id}.svg`);
      const backup = join(familyRoot, 'archive/six-zone-loot-svg-2026-12-19', label, `${row.id}.svg`);
      assert.ok(await exists(svg) || await exists(backup), `Missing original: ${svg}`);
      assert.ok(!(await exists(svg) && await exists(backup)), `Archive already exists: ${backup}`);
    }
  }
  for (const row of fresh) {
    const { familyRoot, dirs } = locations(row);
    for (const [label, dir] of dirs) {
      await copyFile(mapping[row.id], join(dir, `${row.id}.png`));
      const svg = join(dir, `${row.id}.svg`);
      if (await exists(svg)) {
        const archive = join(familyRoot, 'archive/six-zone-loot-svg-2026-12-19', label);
        await mkdir(archive, { recursive: true });
        await rename(svg, join(archive, `${row.id}.svg`));
      }
    }
  }
}
for (const row of roster) {
  const { familyRoot, dirs } = locations(row);
  const source = await readFile(join(dirs[0][1], `${row.id}.png`)); validate(source, row.id);
  assert.deepEqual(await readFile(join(dirs[1][1], `${row.id}.png`)), source, row.id);
  for (const [label, dir] of dirs) {
    assert.ok(!(await exists(join(dir, `${row.id}.svg`))), `Active SVG remains: ${row.id}`);
    if (!row.existing_png) await access(join(familyRoot, 'archive/six-zone-loot-svg-2026-12-19', label, `${row.id}.svg`));
  }
}
console.log('Verified all 203 loot PNGs; 185 replacements and 370 archived SVG originals, with 18 existing PNGs retained.');
