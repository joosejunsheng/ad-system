// Preserve edited SVG originals before activating generated zone portraits.
import { readFile, copyFile, rename, mkdir, access } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { resolve, join } from 'node:path';
const root = fileURLToPath(new URL('.', import.meta.url));
const frontend = resolve(root, '../../../../ad-frontend/public/items/monsters');
const batch = process.argv[3] ?? '1-2';
if (!['1-2', '3-6'].includes(batch)) throw new Error('Expected batch 1-2 or 3-6.');
const jobs = JSON.parse(await readFile(join(root, `zone-${batch}-prompts.json`), 'utf8'));
const mapping = JSON.parse(await readFile(process.argv[2], 'utf8'));
const expected = jobs.map(row => row.monster_id).sort();
if (expected.length !== (batch === '1-2' ? 36 : 72) || JSON.stringify(Object.keys(mapping).sort()) !== JSON.stringify(expected)) throw new Error(`Expected all zone ${batch} portraits.`);
const exists = async path => { try { await access(path); return true; } catch (error) { if (error.code === 'ENOENT') return false; throw error; } };
// Preflight the whole batch before modifying active art.
for (const id of expected) {
  const bytes = await readFile(mapping[id]);
  if (!bytes.subarray(0, 8).equals(Buffer.from([137,80,78,71,13,10,26,10])) || bytes[25] !== 6) throw new Error(`Expected RGBA PNG: ${id}`);
  for (const [label, directory] of [['source', join(root, 'svg')], ['frontend', frontend]]) {
    const png = join(directory, `${id}.png`);
    if (await exists(png) && !(await readFile(png)).equals(bytes)) throw new Error(`Different PNG exists: ${png}`);
    const backup = join(root, `archive/zone-${batch}-svg-2026-12-19`, label, `${id}.svg`);
    if (await exists(join(directory, `${id}.svg`)) && await exists(backup)) throw new Error(`Archive already exists: ${backup}`);
  }
}
for (const id of expected) {
  for (const [label, directory] of [['source', join(root, 'svg')], ['frontend', frontend]]) {
    await copyFile(mapping[id], join(directory, `${id}.png`));
    const svg = join(directory, `${id}.svg`);
    if (await exists(svg)) {
      const archive = join(root, `archive/zone-${batch}-svg-2026-12-19`, label);
      await mkdir(archive, { recursive: true });
      await rename(svg, join(archive, `${id}.svg`));
    }
  }
}
console.log(`Promoted ${expected.length} monster PNGs; original SVGs archived.`);
