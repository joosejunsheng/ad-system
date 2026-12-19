// Promote reviewed generated PNGs while preserving both source and frontend SVG edits.
import { readFile, copyFile, rename, mkdir, access } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { resolve, join } from 'node:path';
const root = fileURLToPath(new URL('.', import.meta.url));
const frontend = resolve(root, '../../../../ad-frontend/public/items/materials');
const mapping = JSON.parse(await readFile(process.argv[2], 'utf8'));
const exists = async path => { try { await access(path); return true; } catch { return false; } };
for (const [id, source] of Object.entries(mapping)) {
  if (!/^(wood|fish)_\d{2}$/.test(id)) throw new Error(`Unexpected ID ${id}`);
  const bytes = await readFile(source);
  if (!bytes.subarray(0, 8).equals(Buffer.from([137,80,78,71,13,10,26,10]))) throw new Error(`Invalid PNG ${id}`);
  for (const [label, directory] of [['source', join(root, 'svg')], ['frontend', frontend]]) {
    const target = join(directory, `${id}.png`);
    if (await exists(target)) {
      if (!(await readFile(target)).equals(bytes)) throw new Error(`Different PNG already exists: ${target}`);
    } else await copyFile(source, target);
    const svg = join(directory, `${id}.svg`);
    if (await exists(svg)) {
      const archive = join(root, 'archive/log-fish-svg-2026-12-19', label);
      await mkdir(archive, { recursive: true });
      const backup = join(archive, `${id}.svg`);
      if (await exists(backup)) throw new Error(`Archive exists: ${backup}`);
      await rename(svg, backup);
    }
  }
  console.log(`Promoted ${id}`);
}
