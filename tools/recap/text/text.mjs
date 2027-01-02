#!/usr/bin/env node
// Texts the grown-ups a weekly learning recap for Paws & Keys. Runs wholly on the home server: it reads the kids' saves the way the game
// does (read only, no key), works out the week (recap.js), has the local model word it, checks the wording (wording.js), and sends the
// text through the house iMessage webhook. No packages needed, only Node 18 or newer. Setup and undo: INSTALL.md.
//
//   node text.mjs                the scheduled run. Does nothing unless a recap is due. Texts people only if the config says "sending": "on"
//   node text.mjs --dry          this week so far, printed here. Sends nothing, records nothing
//   node text.mjs --sample       the same, texted to the config's "sample_to" person only, marked as a sample. Records nothing
//   add --plain to skip the model
import fs from 'node:fs'; import http from 'node:http'; import https from 'node:https'; import os from 'node:os'; import path from 'node:path'; import {pathToFileURL} from 'node:url';
import {makeFacts, weekOf, snapshot, mondayOf, addDays, rangeText} from './recap.js';
import {promptFor, checkText} from './wording.js';

const MIN = 60000;
const PARTS = new Intl.DateTimeFormat('en-CA', {timeZone:'America/New_York', year:'numeric', month:'2-digit', day:'2-digit', hour:'2-digit', hourCycle:'h23'});
const eastern = ms => { const o = {}; for(const x of PARTS.formatToParts(new Date(ms))) o[x.type] = x.value; return {date:`${o.year}-${o.month}-${o.day}`, hour:+o.hour}; };

/* ---- when ---- Mondays from 7 AM Eastern for the week just ended (until 9 PM, in case the server was off). Once, on Sunday January 3, 2027
   from 10 AM to noon, for the week so far. */
const EARLY = {week:'2026-12-28', date:'2027-01-03', hour:10};
export function due(ms){
  const {date, hour} = eastern(ms);
  if(date === EARLY.date) return hour >= EARLY.hour && hour < 12 ? {mon:EARLY.week, early:true} : null;
  const mon = addDays(date, -7);
  return mondayOf(date) === date && hour >= 7 && hour < 21 && mon >= EARLY.week ? {mon, early:false} : null;
}
// what --dry and --sample show: this week so far, or on a Monday the week just ended
export function current(ms){ const {date} = eastern(ms), mon = mondayOf(date); return mon === date ? {mon: addDays(mon, -7), early:false} : {mon, early:true}; }

/* ---- asking other machines. Plain http(s) and not fetch, because fetch gives up on a model that takes over 5 minutes ---- */
function ask(url, body, ms){
  return new Promise((ok, bad) => {
    const u = new URL(url), data = body === undefined ? null : JSON.stringify(body); let timer;
    const end = (f, x) => { clearTimeout(timer); f(x); };
    const req = (u.protocol === 'https:' ? https : http).request(u, {method: data ? 'POST' : 'GET', headers: {'User-Agent':'paws-recap-text/1', ...(data ? {'Content-Type':'application/json', 'Content-Length':Buffer.byteLength(data)} : {})}}, res => {
      let s = ''; res.setEncoding('utf8'); res.on('data', c => { s += c; if(s.length > 2e7) req.destroy(Object.assign(new Error('too big'), {code:'TOO_BIG'})); });
      res.on('end', () => end(ok, {status:res.statusCode, text:s})); res.on('error', e => end(bad, e)); });
    timer = setTimeout(() => req.destroy(Object.assign(new Error('timed out'), {code:'TIMED_OUT'})), ms);
    req.on('error', e => end(bad, e)); if(data) req.write(data); req.end();
  });
}
const sleep = ms => new Promise(r => setTimeout(r, ms));
const code = e => String(e && e.code || e && e.name || 'error');   // never the message: it could hold a phone number or a kid's text

export async function readSaves(cfg){
  let why = '';
  for(let n = 0; n < 3; n++){
    if(n) await sleep(cfg.wait_ms ?? 30000);
    try{
      const r = await ask(cfg.saves_url, undefined, MIN), j = JSON.parse(r.text);
      if(r.status === 200 && j.ok === true && Array.isArray(j.players)) return j.players;
      why = `answered ${r.status}`;
    }catch(e){ why = code(e); }
  }
  throw new Error('the saves could not be read: ' + why);
}

/* ---- the words ---- one paragraph per kid from the model, checked against the facts, or the plain lines */
async function wordKid(cfg, f, n, until, log){
  let note = '';
  for(let t = 0; t < 3 && Date.now() < until; t++){
    try{
      const r = await ask(cfg.ollama + '/api/chat', {model:cfg.model, stream:false, think:false, messages:[{role:'user', content:promptFor(f, n) + note}], options:{temperature:.4, num_predict:220}}, Math.max(1, until - Date.now()));
      if(r.status !== 200) throw {code:'HTTP_' + r.status};
      const c = checkText(f, n, String(JSON.parse(r.text).message.content)); log(`kid ${n + 1}, try ${t + 1}: ${c.ok ? 'used' : 'refused'}`);
      if(c.ok) return c.text;
      note = `\n\nYour last try was refused because it ${c.why}. Write it again.`;
    }catch(e){ log(`kid ${n + 1}, try ${t + 1}: no answer from the model (${code(e)})`); }
  }
  return '';
}
const line = (k, a) => (k.lines.find(l => l[0] === a) || [])[1] || '';
const dot = s => /[.!?]$/.test(s) ? s : s + '.';
const n_ = (n, one) => `${n} ${one}${n === 1 ? '' : 's'}`;
function numbers(w){
  if(!w.days) return 'No lessons this time.';
  const s = [w.passed.length ? `${n_(w.passed.length, 'lesson')} passed` : w.tried.length ? `${n_(w.tried.length, 'lesson')} tried, none passed yet` : 'Only replays of old lessons'];
  s[0] += ` on ${n_(w.days, 'day')}.`;
  if(w.fresh.length) s.push(`About ${w.wpm} words a minute${w.wpmWas === null ? '' : w.wpmWas === w.wpm ? ', same as the week before' : ` (${w.wpmWas} the week before)`}, ${w.acc}% right.`);
  return s.join(' ');
}
export function compose(f, ws, paras, {mon, early}, {sample = false, today = ''} = {}){
  const when = !early ? rangeText(mon) : rangeText(mon).split(' to ')[0] + (today === addDays(mon, 6) ? ' to Sunday morning' : ' to now');
  const kids = f.kids.map((k, n) => {
    const hp = line(k, 'High point'), help = `What would help: ${dot(line(k, 'What would help'))}`, body = paras[n] ? `${paras[n]} ${numbers(ws[n])}` : hp ? `${k.name} ${dot(hp)} ${numbers(ws[n])} ${help}` : `${numbers(ws[n])} ${help}`;
    return (body.startsWith(k.name) ? '' : k.name + ': ') + body; });
  const gone = /(\d+ saves?) could not be read/.exec(f.foot);
  return [`${sample ? 'Sample. ' : ''}Paws & Keys, ${when}`, ...kids, ...(gone ? [gone[0] + '.'] : []), 'No need to reply.'].join('\n\n');
}

/* ---- this script's own record, in the state folder: one file per week, and one per week and person, made before the text is sent ---- */
const readJson = f => { try{ return JSON.parse(fs.readFileSync(f, 'utf8')); }catch(e){ if(e.code === 'ENOENT') return null; throw new Error('a record file could not be read: ' + path.basename(f)); } };
const writeJson = (f, o) => { const t = f + '.new'; fs.writeFileSync(t, JSON.stringify(o, null, 1), {mode:0o600}); fs.renameSync(t, f); };
const weekFile = (cfg, mon) => path.join(cfg.state_dir, `week-${mon}.json`), sentFile = (cfg, mon, id) => path.join(cfg.state_dir, `sent-${mon}-${id}.json`);
// true only for the one run that may text this person this week. Only a text that certainly did not go out ('failed') is tried again
function claim(cfg, mon, id, now){
  const f = sentFile(cfg, mon, id), old = readJson(f);
  if(old && old.status !== 'failed') return false;
  if(old){ try{ fs.renameSync(f, f.replace(/\.json$/, `.failed-${old.at}`)); }catch(e){ return false; } }
  try{ fs.writeFileSync(f, JSON.stringify({status:'sending', at:now}), {flag:'wx', mode:0o600}); return true; }catch(e){ if(e.code === 'EEXIST') return false; throw e; }
}
// 'sent', 'failed' (it never reached the webhook, so trying again is safe) or 'unsure' (it may have gone out, so leave it)
async function textTo(cfg, person, message){
  let r; try{ r = await ask(cfg.webhook, {to:person.phone, message}, 2 * MIN); }
  catch(e){ return ['ECONNREFUSED', 'ENOTFOUND', 'EHOSTUNREACH', 'ENETUNREACH', 'EAI_AGAIN'].includes(e.code) ? ['failed', code(e)] : ['unsure', code(e)]; }
  let j = null; try{ j = JSON.parse(r.text); }catch(e){}
  if(r.status === 200 && j && j.ok === true && (j.bbStatus === undefined || j.bbStatus === 200)) return ['sent', ''];
  return [r.status === 404 ? 'failed' : 'unsure', `HTTP_${r.status}` + (j && Number.isInteger(j.bbStatus) ? ` bb ${j.bbStatus}` : '')];
}

async function build(cfg, job, now, log, {plain = false, sample = false} = {}){
  const players = await readSaves(cfg), prev = readJson(weekFile(cfg, addDays(job.mon, -7))), before = prev && prev.state || {};
  const kids = cfg.kids.map(id => { const p = players.find(x => x && x.id === id); return p ? {p, before:before[id]} : {missing:true}; }), have = kids.filter(k => k.p);
  if(!have.length) throw new Error('none of the kids in the config are in the saves');
  const f = makeFacts(kids, job.mon, job.early), ws = have.map(k => weekOf(k.p, job.mon, k.before)), paras = [], until = Date.now() + (cfg.model_minutes ?? 30) * MIN;
  for(let n = 0; n < f.kids.length; n++) paras.push(plain ? '' : await wordKid(cfg, f, n, until, log));
  return {message: compose(f, ws, paras, job, {sample, today:eastern(now).date}), state: Object.fromEntries(have.map(k => [k.p.id, snapshot(k.p, job.early ? addDays(job.mon, 6) : '')]))};
}

export function checkConfig(cfg){
  const bad = [];
  if(!/^https:\/\//.test(cfg.saves_url || '') && !cfg.testing) bad.push('saves_url must be an https address');
  if(!Array.isArray(cfg.kids) || !cfg.kids.length) bad.push('kids needs the player ids');
  if(!Array.isArray(cfg.people) || !cfg.people.length || cfg.people.some(p => !/^[a-z0-9]{1,20}$/.test(p.id || '') || !/^\+[1-9]\d{7,14}$/.test(p.phone || ''))) bad.push('each person needs an id (small letters and digits) and a phone like +1 and ten digits');
  else { if(new Set(cfg.people.map(p => p.id)).size < cfg.people.length || new Set(cfg.people.map(p => p.phone)).size < cfg.people.length) bad.push('two people share an id or a phone'); if(!cfg.people.some(p => p.id === cfg.sample_to)) bad.push('sample_to must be the id of one of the people'); }
  if(!['on', 'off'].includes(cfg.sending)) bad.push('sending must be "on" or "off"');
  for(const k of ['webhook', 'ollama', 'model', 'state_dir', 'first_week']) if(typeof cfg[k] !== 'string' || !cfg[k]) bad.push(k + ' is missing');
  if(!/^\d{4}-\d\d-\d\d$/.test(cfg.first_week || '') || mondayOf(cfg.first_week) !== cfg.first_week) bad.push('first_week must be a Monday, like 2027-01-04');
  return bad;
}

// returns 0 when all is well (also when nothing is due), 1 when someone should look at it
export async function main(cfg, args, {now = Date.now(), log = console.log} = {}){
  const bad = checkConfig(cfg); if(bad.length){ log('config: ' + bad.join('; ')); return 1; }
  const plain = args.includes('--plain'), known = ['--dry', '--sample', '--plain'];
  if(args.some(a => !known.includes(a)) || args.includes('--dry') && args.includes('--sample')){ log('use one of: (nothing), --dry, --sample; and --plain if you like'); return 1; }
  fs.mkdirSync(cfg.state_dir, {recursive:true, mode:0o700});

  if(args.includes('--dry') || args.includes('--sample')){
    const sample = args.includes('--sample'), {message} = await build(cfg, current(now), now, log, {plain, sample});
    if(!sample){ log('\n' + message + `\n\n(${message.length} characters, nothing sent)`); return 0; }
    const [status, why] = await textTo(cfg, cfg.people.find(p => p.id === cfg.sample_to), message);
    log(`sample to ${cfg.sample_to}: ${status}${why ? ` (${why})` : ''}`); return status === 'sent' ? 0 : 1;
  }

  const job = due(now); if(!job){ log('nothing due'); return 0; }
  let week = readJson(weekFile(cfg, job.mon));
  if(week && week.closed){ log(`week of ${job.mon}: noted only, so it is not texted`); return 0; }
  if(!week){
    // the message is kept with the week, so everyone gets the same text, also on a later try. With sending off, or before first_week, the
    // week is only noted: it went out by email, and the next recap needs to know what that one already covered
    const off = cfg.sending !== 'on' || job.mon < cfg.first_week, {message, state} = await build(cfg, job, now, log, {plain: plain || off});
    week = off ? {closed:true, at:now, state} : {at:now, message, state}; writeJson(weekFile(cfg, job.mon), week);
    if(off){ log(`week of ${job.mon}: ${cfg.sending === 'on' ? 'before first_week' : 'sending is off'}, noted only`); return 0; }
  } else if(cfg.sending !== 'on'){ log('sending is off'); return 0; }
  let trouble = 0;
  for(const p of cfg.people){
    if(!claim(cfg, job.mon, p.id, now)){ const s = (readJson(sentFile(cfg, job.mon, p.id)) || {}).status; log(`${p.id}: already ${s}`); if(s !== 'sent') trouble = 1; continue; }
    const [status, why] = await textTo(cfg, p, week.message);
    writeJson(sentFile(cfg, job.mon, p.id), {status, why, at:now}); log(`${p.id}: ${status}${why ? ` (${why})` : ''}`); if(status !== 'sent') trouble = 1;
  }
  return trouble;
}

if(process.argv[1] && import.meta.url === pathToFileURL(fs.realpathSync(process.argv[1])).href){
  const f = process.env.RECAP_TEXT_CONFIG || path.join(os.homedir(), '.config/paws-recap-text/config.json');
  try{
    if(fs.statSync(f).mode & 0o077) throw new Error('config.json holds phone numbers: run chmod 600 on it');
    let cfg; try{ cfg = JSON.parse(fs.readFileSync(f, 'utf8')); }catch(e){ throw new Error('config.json is not valid JSON'); }
    if(typeof cfg.state_dir === 'string') cfg.state_dir = cfg.state_dir.replace(/^~(?=\/)/, os.homedir());
    process.exitCode = await main(cfg, process.argv.slice(2));
  }catch(e){ console.log('stopped: ' + (e.code === 'ENOENT' ? 'no config file' : e.message)); process.exitCode = 1; }
}
