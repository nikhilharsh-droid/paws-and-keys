// Reads the game's lesson list, order and per-kid goal tweaks out of src/data.js and writes lessons.js for the Worker.
// Run again whenever lessons or goals change in the game:  node genlessons.mjs path/to/src/data.js > lessons.js
import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2], 'utf8');
const grab = (name, end = ';') => { const m = src.match(new RegExp('^const ' + name + ' = ([\\s\\S]*?' + end + ')', 'm')); if(!m) throw new Error('missing ' + name); return m[1].replace(/;\s*$/, ''); };
const ev = s => (0, eval)('(' + s + ')');
const LESSONS = ev(grab('LESSONS', '\\n\\];')).map(l => [l.title, l.stage, l.goal || 0, l.acc || 0, l.kind === 'hands' ? 1 : 0, l.timed ? 1 : 0]);
const order = ev(grab('LESSON_ORDER'));
const m = src.match(/const EASY_SB_KIDS = (\[.*?\]), EASY_SB_WPM = (\d+), EASY_SB_ACC = ([\d.]+)/), x = src.match(/const EXTRA_EASE = (\{.*?\}\});?/) || src.match(/const EXTRA_EASE = (\{[^;]*\});/);
if(order.length !== LESSONS.length || new Set(order).size !== LESSONS.length) throw new Error('order and list differ');
console.log('// Made by genlessons.mjs from the game\'s src/data.js. Do not edit by hand.\n// [title, stage, [gentle, standard] goal or 0, accuracy needed or 0, hands lesson, timed]');
console.log('export const LESSONS = [\n' + LESSONS.map(l => '  ' + JSON.stringify(l)).join(',\n') + '\n];');
console.log('export const LESSON_ORDER = ' + JSON.stringify(order) + ';');
console.log('export const EASY_SB = ' + JSON.stringify({kids: ev(m[1]), wpm: +m[2], acc: +m[3]}) + ';');
console.log('export const EXTRA_EASE = ' + JSON.stringify(ev(x[1])) + ';');
