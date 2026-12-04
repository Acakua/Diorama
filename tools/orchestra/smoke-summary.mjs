// Prints the smoke-page.js result saved by: node tools/orchestra/playtest.mjs eval-file tools/orchestra/smoke-page.js > FILE
//   node tools/orchestra/smoke-summary.mjs FILE [notePrefixRegex]
// The eval output is a JSON string, sometimes printed with escaped quotes; this unwraps it. Observations only.
import { readFileSync } from 'node:fs';
const [file, pat = '^(box|dawn|guest|run30|crane|quality)'] = process.argv.slice(2);
let t = readFileSync(file, 'utf8').trim(); t = t.slice(t.indexOf('{') - (t[t.indexOf('{') - 1] === '"' ? 1 : 0));
let j; try { j = JSON.parse(t) } catch { j = JSON.parse(t.replace(/\\"/g, '"').replace(/^"|"$/g, '')) }
if (typeof j === 'string') j = JSON.parse(j);
console.log('pass:', j.pass, '| console errors:', j.errors);
for (const f of j.fail) console.log('FAIL', f);
const re = new RegExp(pat);
for (const k of Object.keys(j.notes)) if (re.test(k)) console.log(k, JSON.stringify(j.notes[k]));
