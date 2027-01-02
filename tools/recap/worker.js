// "paws-recap" Worker: emails the grown-ups a weekly learning recap for Paws & Keys, Mondays about 7 AM Eastern, for the Monday
// to Sunday just ended. It only READS the game's saves (SAVES binding) and keeps its own notes in a small database (LOG binding).
// Optional: a model on the home server words part of it overnight, by calling /wording with a secret (see README.md).
// Nothing on the web can start a send: only the schedule does. Without the secret, every address answers 404.
import {makeFacts, render, snapshot, mondayOf, addDays} from './recap.js';
import {promptFor, checkText} from './wording.js';
import {SAMPLE} from './sample.js';

const FROM = {email:'paws@nikhilharsh.com', name:'Paws & Keys'};
const split = s => String(s || '').split(',').map(x => x.trim()).filter(Boolean);
const PARTS = new Intl.DateTimeFormat('en-CA', {timeZone:'America/New_York', year:'numeric', month:'2-digit', day:'2-digit', hour:'2-digit', hourCycle:'h23'});
function eastern(ms){ const o = {}; for(const x of PARTS.formatToParts(new Date(ms))) o[x.type] = x.value; return {date:`${o.year}-${o.month}-${o.day}`, hour:+o.hour}; }

// The schedule fires at :00 and :10 past 11:00 and 12:00 UTC on Mondays. In summer 11:00 UTC is 7 AM Eastern, in winter 12:00 is.
// Before 7 AM Eastern it does nothing. Later firings only pick up an address that failed or was missed.
export function lastWeek(ms, firstWeek, fromHour){
  const {date, hour} = eastern(ms), mon = addDays(date, -7);
  return mondayOf(date) === date && hour >= fromHour && hour < 12 && mon >= (firstWeek || '') ? mon : null;
}

// A one-time change Nikhil asked for: the first recap went out on Sunday, January 3, 2027 at 10 AM Eastern instead of Monday. It has its
// own cron ("0,10 15 3 1 *"). Monday then finds that week already sent. This entry does nothing on any other day.
const EARLY = {week:'2026-12-28', date:'2027-01-03', hour:10};
// what there is to send (or, with words = true, to word) right now: {mon, early}, or null
export function due(ms, firstWeek, words = false){
  const {date, hour} = eastern(ms);
  if(date === EARLY.date) return (words ? hour < EARLY.hour : hour >= EARLY.hour && hour < 12) ? {mon: EARLY.week, early: true} : null;
  const mon = words && hour >= 7 ? null : lastWeek(ms, firstWeek, words ? 0 : 7);
  return mon ? {mon, early: false} : null;
}

async function loadKids(env, mon){
  const prev = await env.LOG.prepare('SELECT state FROM recap_weeks WHERE week=?1').bind(addDays(mon, -7)).first();
  let before = {}; try{ before = JSON.parse(prev.state) || {}; }catch(e){}
  const kids = [];
  for(const id of split(env.KIDS)){
    const r = await env.SAVES.prepare('SELECT data FROM players WHERE player_id=?1 AND deleted=0 ORDER BY updated DESC LIMIT 1').bind(id).first();
    let p = null; try{ p = JSON.parse(r.data); }catch(e){}
    if(p && typeof p === 'object'){ p.id = id; kids.push({p, before: before[id]}); } else kids.push({missing:true});
  }
  return kids;
}

// One row per week and address, claimed before sending, so an address never gets the same week twice.
// 'failed' (the mail service said no) is tried again by the next firing. 'sending' means we never heard back: leave it alone.
async function claim(env, key, addr, now){
  const a = await env.LOG.prepare("INSERT OR IGNORE INTO recap_sends (key, address, status, tries, at) VALUES (?1,?2,'sending',1,?3)").bind(key, addr, now).run();
  if(a.meta.changes === 1) return true;
  const b = await env.LOG.prepare("UPDATE recap_sends SET status='sending', tries=tries+1, at=?3 WHERE key=?1 AND address=?2 AND status='failed'").bind(key, addr, now).run();
  return b.meta.changes === 1;
}

const tables = env => env.LOG.batch([
  env.LOG.prepare('CREATE TABLE IF NOT EXISTS recap_sends (key TEXT NOT NULL, address TEXT NOT NULL, status TEXT NOT NULL, tries INTEGER NOT NULL, at INTEGER NOT NULL, note TEXT, PRIMARY KEY (key, address))'),
  env.LOG.prepare('CREATE TABLE IF NOT EXISTS recap_weeks (week TEXT PRIMARY KEY, facts TEXT NOT NULL, state TEXT NOT NULL, wording TEXT, at INTEGER NOT NULL)')]);

async function freshFacts(env, mon, early){
  const kids = await loadKids(env, mon);
  if(!kids.some(k => k.p)) throw new Error('no save could be read');
  return {facts: makeFacts(kids, mon, early), state: Object.fromEntries(kids.filter(k => k.p).map(k => [k.p.id, snapshot(k.p, early ? addDays(mon, 6) : '')]))};
}
// the week's facts, worked out once and then kept, so the wording is checked against exactly what is sent.
// A week that isn't over yet is worked out again each time until its first email is claimed.
async function weekRow(env, {mon, early}, now){
  const get = () => env.LOG.prepare('SELECT facts, wording FROM recap_weeks WHERE week=?1').bind(mon).first();
  let r = await get();
  const again = r && (early || JSON.parse(r.facts).early) && !(await env.LOG.prepare('SELECT COUNT(*) AS c FROM recap_sends WHERE key=?1').bind(mon).first()).c;
  if(!r || again){
    const f = await freshFacts(env, mon, early);
    await env.LOG.prepare('INSERT INTO recap_weeks (week, facts, state, at) VALUES (?1,?2,?3,?4) ON CONFLICT(week) DO ' + (again ? 'UPDATE SET facts=?2, state=?3, at=?4' : 'NOTHING')).bind(mon, JSON.stringify(f.facts), JSON.stringify(f.state), now).run();
    r = await get();
  }
  let w = []; try{ w = JSON.parse(r.wording) || []; }catch(e){}
  return {facts: JSON.parse(r.facts), wording: w};
}

// true once every address has this week's recap, so the home model isn't asked to word it again
const allSent = async (env, mon) => (await env.LOG.prepare("SELECT COUNT(*) AS c FROM recap_sends WHERE key=?1 AND status='sent'").bind(mon).first()).c >= split(env.PARENT_TO).length;

export async function run(env, ms){
  const test = env.TEST_KEY, job = test ? {mon: env.TEST_WEEK, early: false} : due(ms, env.FIRST_WEEK);
  if(!job) return 'not due';
  const mon = job.mon;
  await tables(env);
  const key = test ? 'test:' + test : mon, to = test ? split(env.PARENT_TO).slice(0, 1) : split(env.PARENT_TO);
  const {facts, wording} = test ? {facts: (await freshFacts(env, mon)).facts, wording: []} : await weekRow(env, job, ms);
  const mail = render(facts, facts.kids.map((k, n) => { const c = wording[n] ? checkText(facts, n, wording[n]) : null; return c && c.ok ? c.text : ''; }));
  const out = [];
  for(const addr of to){
    if(!await claim(env, key, addr, ms)){ out.push('skipped'); continue; }
    let status = 'sent', note = '';
    try{ await env.PARENT_MAIL.send({from:FROM, to:addr, subject:(test ? 'Test: ' : '') + mail.subject, text:mail.text, html:mail.html}); }
    catch(e){ status = 'failed'; note = String(e && (e.code || e.message) || e).slice(0, 200); }
    await env.LOG.prepare('UPDATE recap_sends SET status=?3, note=?4 WHERE key=?1 AND address=?2').bind(key, addr, status, note).run();
    out.push(status);
  }
  return out.join(',');
}

/* ---- the home model's way in: /wording, only with the secret. The Worker holds just the secret's SHA-256 (WORDING_HASH). ---- */
const reply = (o, status = 200) => new Response(JSON.stringify(o), {status, headers:{'Content-Type':'application/json', 'Cache-Control':'no-store'}});
const gone = () => new Response('', {status:404});
async function allowed(request, env){
  const want = String(env.WORDING_HASH || '').toLowerCase(), m = (request.headers.get('Authorization') || '').match(/^Bearer ([A-Za-z0-9_-]{32,128})$/);
  if(!/^[0-9a-f]{64}$/.test(want) || !m) return false;
  const got = [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(m[1])))].map(b => b.toString(16).padStart(2, '0')).join('');
  let diff = 0; for(let i = 0; i < 64; i++) diff |= got.charCodeAt(i) ^ want.charCodeAt(i);
  return diff === 0;
}
// GET  /wording           -> {due, week, items:[{id, prompt}]} on Mondays from midnight to 7 AM Eastern, else {due:false}
// GET  /wording?sample=1  -> the same with made-up facts, for trying the server side any day
// POST /wording {week, items:[{id, text}]} -> {ok, items:[{id, ok, why}]}; good paragraphs are kept until the 7 AM email
export async function wording(request, env, now){
  if(new URL(request.url).pathname !== '/wording' || !await allowed(request, env)) return gone();
  const job = due(now, env.FIRST_WEEK, true), mon = job && job.mon;
  const load = async week => {
    if(week === 'sample') return {facts: SAMPLE, wording: []};
    if(!week || week !== mon) return null;
    await tables(env);
    return await allSent(env, mon) ? null : weekRow(env, job, now);
  };
  if(request.method === 'GET'){
    const week = new URL(request.url).searchParams.get('sample') === '1' ? 'sample' : mon, r = await load(week);
    return reply(r ? {due:true, week, items: r.facts.kids.map((k, id) => ({id, prompt: promptFor(r.facts, id)}))} : {due:false});
  }
  if(request.method !== 'POST' || (+request.headers.get('Content-Length') || 0) > 8000) return reply({ok:false}, 400);
  let b; try{ const t = await request.text(); if(t.length > 8000) throw 0; b = JSON.parse(t); }catch(e){ return reply({ok:false, why:'bad request'}, 400); }
  const r = b && Array.isArray(b.items) ? await load(b.week) : null;
  if(!r) return reply({ok:false, why:'not due'}, 409);
  const keep = r.facts.kids.map((k, n) => r.wording[n] || ''), items = [];
  for(const it of b.items.slice(0, 6)){ const id = it && it.id, c = checkText(r.facts, id, it && it.text); items.push(c.ok ? {id, ok:true} : {id, ok:false, why:c.why}); if(c.ok) keep[id] = c.text; }
  if(b.week !== 'sample') await env.LOG.prepare('UPDATE recap_weeks SET wording=?2 WHERE week=?1').bind(mon, JSON.stringify(keep)).run();
  return reply({ok: items.every(i => i.ok), items});
}

export default {
  async scheduled(event, env){ console.log('recap', await run(env, event.scheduledTime)); },
  async fetch(request, env){ try{ return await wording(request, env, Date.now()); }catch(e){ console.log('wording failed', e && e.message); return new Response('', {status:500}); } }
};
