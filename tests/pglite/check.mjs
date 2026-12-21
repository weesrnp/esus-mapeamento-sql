import { PGlite } from '@electric-sql/pglite';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const work = path.join(here, 'work');
const sql = JSON.parse(fs.readFileSync(path.join(work, 'queries.json'), 'utf8'));
const db = new PGlite();
const errors = [];

const version = (await db.query('SHOW server_version')).rows;
console.log('PGlite:', version);

await db.exec(fs.readFileSync(path.join(work, 'schema.sql'), 'utf8'));

const staging = sql.find(([p]) => p.includes('04_ddl_da_camada'));
const fn = sql.find(([, s]) => /^CREATE.*FUNCTION/i.test(s));
for (const [p, s] of [staging, fn]) {
  try {
    await db.exec(s);
    console.log('DDL_OK', p);
  } catch (e) {
    errors.push([p, e.code, e.message]);
    console.log('DDL_FALHA', p, e.code, e.message);
  }
}

const result = [];
for (const [p, s, review] of sql) {
  if ([staging[0], fn[0]].includes(p)) continue;
  if (!/^(SELECT|WITH)\b/i.test(s)) {
    result.push({ p, skip: 'not SELECT' });
    continue;
  }
  try {
    await db.exec('BEGIN READ ONLY');
    await db.query('EXPLAIN ' + s);
    await db.query(s);
    result.push({ p, ok: true, review });
  } catch (e) {
    result.push({ p, ok: false, code: e.code, message: e.message });
  } finally {
    await db.exec('ROLLBACK');
  }
}

const okCount = result.filter((r) => r.ok).length;
const revCount = result.filter((r) => r.ok && r.review).length;
console.log(`analiticas: ${okCount}/${result.length} OK | revisar: ${revCount} | ddl_erros: ${errors.length}`);
for (const e of result.filter((r) => !r.ok)) console.log('FALHA', e);

fs.writeFileSync(path.join(work, 'results.json'), JSON.stringify({ version, ddlErrors: errors, result }, null, 2));
await db.close();
process.exitCode = Number(errors.length > 0 || result.some((r) => !r.ok));
