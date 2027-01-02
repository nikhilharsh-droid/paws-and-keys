// Works out one kid's week from a Paws & Keys save, and writes the email. No network or database here, so it can be tested alone.
// Speed log entries (save.wpmLog) are [day, words a minute, accuracy %, lesson number]; entries from before December have day ''.
import {LESSONS, LESSON_ORDER, EASY_SB, EXTRA_EASE} from './lessons.js';

const obj = x => x && typeof x === 'object' && !Array.isArray(x) ? x : {};
const arr = x => Array.isArray(x) ? x : [];
const avg = a => a.reduce((s, x) => s + x, 0) / a.length;
const day = (d, n) => { const t = new Date(d + 'T12:00:00Z'); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); };
export const addDays = day;
export const mondayOf = d => day(d, -((new Date(d + 'T12:00:00Z').getUTCDay() + 6) % 7));
const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const md = d => MON[+d.slice(5, 7) - 1] + ' ' + +d.slice(8);
export const rangeText = mon => { const a = md(mon), b = md(day(mon, 6)); return a.slice(0, 3) === b.slice(0, 3) ? `${a} to ${b.slice(4)}` : `${a} to ${b}`; };
const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
const n_ = (n, one, many = one + 's') => `${n} ${n === 1 ? one : many}`;
const title = i => LESSONS[i] ? LESSONS[i][0].replace(/ ([.,;])$/, (m, c) => ' ' + {'.':'Period', ',':'Comma', ';':'Semicolon'}[c]) : `lesson ${i}`;   // the lesson called "X and ." would read as a typo
const KEY = {'!':'the exclamation mark', '?':'the question mark', "'":'the apostrophe', ';':'the semicolon', ',':'the comma', '.':'the period', '/':'the slash', '⇧':'capital letters'};
const keyName = k => KEY[k] || k.toUpperCase();

/* ---- the game's own goal rules (app.js: lessonBase, lessonAcc, lessonTarget) ---- */
const stars = (p, i) => p.notYet && p.notYet.has(i) ? 0 : +(obj(obj(p.lessons)[i]).stars) || 0;
const easy = (p, i) => LESSONS[i] && LESSONS[i][1] === 8 && EASY_SB.kids.includes(p.id);
function base(p, i){
  const L = LESSONS[i], std = obj(p.settings).speedLevel === 'standard';
  if(!L || i === 0 || L[4]) return 0;
  if(L[2]) return (std ? L[2][1] : L[2][0]) - (easy(p, i) ? EASY_SB.wpm : 0);
  return std ? Math.min(20, 8 + Math.floor((i - 1) / 2)) : Math.min(12, 5 + Math.floor((i - 1) / 3));
}
const needAcc = (p, i) => { const a = LESSONS[i] ? LESSONS[i][3] : 0; return Math.round((a && easy(p, i) ? Math.min(a, EASY_SB.acc) : a) * 100); };
export function target(p, i){
  const b = base(p, i), e = obj(p.ease);
  if(!b || stars(p, i)) return b;
  const room = Math.max(0, Math.min(3, b - Math.ceil(b * .7)));
  const off = obj(p.settings).autoEase === false ? 0 : Math.min(room, Math.max(+obj(obj(e.lessons)[i]).off || 0, +e.carry || 0));
  return b - off - ((EXTRA_EASE[p.id] || {})[i] || 0);
}
const nextLesson = p => LESSON_ORDER.find(i => !stars(p, i));

/* Which log entry was the first pass of lesson i (-1 if not passed). The log doesn't say, so go by the game's record of eased
   passes and pass dates, then by the first entry that met the goal. */
function passIndex(p, log, i){
  if(!stars(p, i)) return -1;
  const at = log.map((e, k) => k).filter(k => log[k][3] === i);
  if(!at.length) return -1;
  if(!log[at[0]][0]) return at[0];   // finished before dates were kept
  const ok = k => log[k][2] >= needAcc(p, i), b = base(p, i);
  const eased = arr(obj(p.ease).log).find(x => x && x.i === i && x.pass);
  if(eased){ const on = at.filter(k => log[k][0] === eased.d), hit = on.find(k => ok(k) && log[k][1] >= eased.to); if(hit !== undefined) return hit; if(on.length) return on[on.length - 1]; }
  const done = obj(obj(obj(p.ease).lessons)[i]).done;
  if(done){ const on = at.filter(k => log[k][0] === done && ok(k)); if(on.length) return on.find(k => log[k][1] >= b) ?? on.reduce((m, k) => log[k][1] > log[m][1] ? k : m); }
  const met = at.find(k => ok(k) && log[k][1] >= b);
  return met !== undefined ? met : at[at.length - 1];
}

// keys that are weak now: this week's and last week's lesson keys if the game has them (under 92% right in 8+ tries),
// otherwise keys missed often in games (under 85% right in 10+ tries), skipping any not pressed since the last email
function weakKeys(p, mon, before){
  const kw = obj(obj(p.prac).kw), all = {};
  const add = src => { for(const [k, x] of Object.entries(obj(src))) if(Array.isArray(x)){ const a = all[k] || (all[k] = [0, 0]); a[0] += +x[0] || 0; a[1] += +x[1] || 0; } };
  if(kw.wk === mon){ add(kw.cur); add(kw.prev); } else if(kw.wk === day(mon, -7)) add(kw.cur);
  const share = x => x[1] / (x[0] + x[1]);
  if(Object.values(all).reduce((s, x) => s + x[0] + x[1], 0) >= 100)
    return {where:'lessons', keys: Object.entries(all).filter(([, x]) => x[0] + x[1] >= 8 && share(x) > .08).sort((a, b) => share(b[1]) - share(a[1])).slice(0, 3).map(e => e[0])};
  const g = Object.entries(obj(p.gameKeys)).filter(([k, x]) => Array.isArray(x) && x[0] + x[1] >= 10 && share(x) > .15 && !(before && before[k] === x[0] + '/' + x[1]));
  return {where:'games', keys: g.sort((a, b) => share(b[1]) - share(a[1])).slice(0, 3).map(e => e[0])};
}

/* What to remember for next week: the game key counts, so an old weak spot in a key nobody pressed isn't repeated.
   When a recap goes out before its week is over, `cut` says what that last day already held, so the rest of it is counted next time. */
export function snapshot(p, cutDay){
  const g = {}; for(const [k, x] of Object.entries(obj(p.gameKeys))) if(Array.isArray(x)) g[k] = x[0] + '/' + x[1];
  if(!cutDay) return {keys: g};
  const on = ms => +ms > 0 && etDay(+ms) === cutDay, badge = obj(p.badges);
  return {keys: g, cut: {d: cutDay, n: speedLog(p).filter(e => e[0] === cutDay).length, seen: [...Object.values(obj(obj(p.gyms).b)), badge.elite4, badge.champion].filter(on).map(Number),
    rev: arr(obj(p.prac).rev).filter(r => r && r.d === cutDay).length}};
}
const speedLog = p => arr(p.wpmLog).filter(e => Array.isArray(e) && e.length === 4 && typeof e[0] === 'string' && Number.isFinite(e[1]) && Number.isFinite(e[2]));

export function weekOf(save, mon, before){
  const p = {...save, notYet: new Set()};
  const full = speedLog(p), sun = day(mon, 6), pMon = day(mon, -7), pSun = day(mon, -1);
  // if last week's recap went out early on its Sunday, what came after it that day counts here instead
  const cut = before && before.cut && before.cut.d === pSun ? before.cut : null;
  const pass = {}; for(const e of full) if(!(e[3] in pass)) pass[e[3]] = passIndex(p, full, e[3]);
  // as of Sunday night: anything typed after that, like a lesson on Monday before breakfast, belongs to next week
  for(const i of Object.keys(pass)) if(pass[i] >= 0 && full[pass[i]][0] > sun){ p.notYet.add(+i); pass[i] = -1; }
  const log = full.filter(e => e[0] <= sun);
  let seen = 0; const late = new Set(); if(cut) log.forEach((e, k) => { if(e[0] === cut.d && ++seen > cut.n) late.add(k); });
  const all = log.map((e, k) => ({d:e[0], wpm:e[1], acc:e[2], i:e[3], k, replay: pass[e[3]] >= 0 && k > pass[e[3]]}));
  const now = all.filter(x => x.d >= mon || late.has(x.k)), was = all.filter(x => x.d >= pMon && x.d <= pSun && !late.has(x.k)), fresh = now.filter(x => !x.replay), wasFresh = was.filter(x => !x.replay);
  const mean = (xs, f) => xs.length ? Math.round(avg(xs.map(f))) : null;
  const passed = fresh.filter(x => x.k === pass[x.i]), tried = [...new Set(fresh.filter(x => !stars(p, x.i)).map(x => x.i))];
  const inWeek = ms => { if(!(+ms > 0)) return false; const d = etDay(+ms); return d >= mon && d <= sun || !!cut && d === cut.d && !cut.seen.includes(+ms); };
  const gymB = Object.values(obj(obj(p.gyms).b)).filter(ms => +ms > 0 && etDay(+ms) <= sun), badge = obj(p.badges);
  return {name: cap(String(p.name || 'Player')), now, was, fresh, wasFresh, passed, tried,
    days: new Set(now.map(x => x.d)).size, wasDays: new Set(was.map(x => x.d)).size,
    wpm: mean(fresh, x => x.wpm), wpmWas: mean(wasFresh, x => x.wpm), acc: mean(fresh, x => x.acc), accWas: mean(wasFresh, x => x.acc),
    triesBefore: x => log.filter((e, k) => e[3] === x.i && k < x.k).length,
    bestBefore: Math.max(0, ...log.filter((e, k) => e[0] < mon && !late.has(k)).map(e => e[1])),
    gyms: gymB.filter(inWeek).length, gymsAll: gymB.length, elite: inWeek(badge.elite4), champion: inWeek(badge.champion),
    review: [...(cut ? arr(obj(p.prac).rev).filter(r => r && r.d === cut.d).slice(cut.rev) : []), ...arr(obj(p.prac).rev).filter(r => r && r.d >= mon && r.d <= sun)].slice(-1)[0] || null,
    late: late.size ? cut.d : '',
    weak: weakKeys(p, mon, before && before.keys), next: nextLesson(p), p};
}
const ET = new Intl.DateTimeFormat('en-CA', {timeZone:'America/New_York', year:'numeric', month:'2-digit', day:'2-digit'});
const etDay = ms => ET.format(new Date(ms));
const cap = s => (s = s.replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 30), s ? s[0].toUpperCase() + s.slice(1) : 'Player');

/* ---- words ---- */
const vs = (a, b, unit) => b === null ? '' : a === b ? ', the same as before' : a > b ? `, up from ${b}${unit}` : `, down from ${b}${unit}`;

function highPoint(w){
  const bits = [];
  const hard = w.passed.map(x => ({x, t: w.triesBefore(x)})).sort((a, b) => b.t - a.t)[0], quick = w.passed.slice().sort((a, b) => b.wpm - a.wpm)[0];
  if(hard && hard.t >= 2) bits.push(`passed ${title(hard.x.i)} at ${hard.x.wpm} words a minute after ${hard.t} earlier tries`);
  else if(quick && quick.wpm > w.bestBefore) bits.push(`set a new speed record of ${quick.wpm} words a minute in ${title(quick.i)}`);
  else if(quick) bits.push(`passed ${title(quick.i)} at ${quick.wpm} words a minute`);
  if(w.champion) bits.push('beat the Champion'); else if(w.elite) bits.push('beat all of the Elite Four');
  else if(w.gyms) bits.push(w.gyms === 8 ? 'earned all 8 gym badges' : w.gymsAll === 8 ? `earned the last ${w.gyms > 1 ? w.gyms + ' ' : ''}of the 8 gym badges` : `earned ${n_(w.gyms, 'gym badge')}`);
  if(!bits.length && w.review && arr(w.review.L).length && arr(w.review.L).every(x => x[1])) bits.push('remembered every lesson in the weekly check-up');
  return bits.slice(0, 2).join(' and ');
}

function lessonsLine(w){
  const s = [];
  if(w.passed.length) s.push(`${w.passed.length} passed (${w.passed.map(x => title(x.i)).join(', ')})`);
  if(w.tried.length) s.push(`${w.tried.length} tried (${w.tried.map(title).join(', ')})`);
  const old = new Set(w.now.filter(x => x.replay).map(x => x.i)).size;
  if(!s.length && old) s.push(`only replays of ${n_(old, 'old lesson')}`);
  if(!s.length) return 'none' + (w.wasDays ? `, after ${n_(w.wasDays, 'day')} the week before` : '');
  return s.join(' and ') + `, on ${n_(w.days, 'day')}` + (w.wasDays && w.wasDays !== w.days ? ` (${w.wasDays} the week before)` : '');
}

// where the next lesson stands: not tried yet, short on accuracy, short on speed, or tried with a goal that has since come down to meet it
function nextTry(w){
  const i = w.next, p = w.p; if(i === undefined) return {state:'done'};
  const tries = w.fresh.filter(x => x.i === i), need = target(p, i), acc = needAcc(p, i); if(!tries.length) return {i, state:'new', n:0};
  const right = tries.filter(x => x.acc >= acc), top = f => tries.reduce((m, x) => Math.max(m, f(x)), 0);
  if(!right.length) return {i, state:'accuracy', n:tries.length, best:top(x => x.acc), need:acc};
  const best = right.reduce((m, x) => Math.max(m, x.wpm), 0);
  return {i, state: best >= need ? 'met' : 'speed', n:tries.length, best, need};
}
function nextLine(w){
  const t = nextTry(w);
  return t.state === 'done' ? 'every lesson is finished' : t.state === 'new' ? title(t.i)
    : t.state === 'accuracy' ? `${title(t.i)} again. Best so far is ${t.best}% right, and it needs ${t.need}%.`
    : t.state === 'met' ? `${title(t.i)} again. The goal is now ${t.need} words a minute, a speed already reached once.`
    : `${title(t.i)} again. Best so far is ${t.best} words a minute, and it needs ${t.need}.`;
}

// One suggestion per kid: the first rule that fits. `type` and `lessons` go with it so the model's wording can be held to the same advice
// (wording.js, ADVICE). No numbers in here: goals and scores stay in the "Next lesson" line, where they can't be mixed up with others.
export function help(w){
  const n = w.fresh.length, t = nextTry(w), name = t.i === undefined ? '' : title(t.i), h = (type, text, lessons = []) => ({type, text, lessons});
  if(!w.days) return h('restart', 'One short lesson would get things going again.');
  if(w.days <= 2 && n < 4) return h('days', 'One short lesson on most days. ' + (n ? (w.acc >= 95 ? 'Accuracy is good, so practice should help more than an easier goal.' : 'There was too little practice to say more.') : 'Replays are fine, but a new lesson teaches more.'));
  if(t.n >= 3 && t.state === 'accuracy') return h('slowlesson', `Going slower on ${name}. Speed isn't what's holding it up, accuracy is.`, [name]);
  if(t.n >= 3 && t.state === 'speed') return h('stuck', `${name} is taking a while. The game lowers its speed goal by itself after close tries, so keep going.`, [name]);
  if(w.acc !== null && w.acc < 92) return h('slow', 'Slowing down a little. Getting the keys right comes before speed.');
  const redo = w.review ? arr(w.review.L).filter(x => !x[1]).map(x => title(x[0])) : [];
  if(redo.length) return h('redo', `Replaying ${list(redo)}, which didn't stick in the check-up.`, redo);
  if(t.state === 'accuracy') return h('slowlesson', `Another go at ${name}, a little slower, to get more keys right.`, [name]);
  if(t.state === 'speed') return h('fastlesson', `Another go at ${name}, a little faster than last time.`, [name]);
  if(t.state === 'met') return h('met', `Another go at ${name}. Its goal has come down to a speed already reached once.`, [name]);
  if(n >= 3 && w.wasFresh.length >= 3 && w.wpmWas - w.wpm >= 3) return h('dip', 'Nothing to fix yet. Speed often dips when lessons get harder.');
  return n ? h('same', 'Nothing to change. Keep the same pace.') : h('new', `A new lesson, since ${w.early ? 'this' : 'last'} week was only replays.`);
}

export function kidLines(w){
  const L = [['Lessons', lessonsLine(w)]];
  if(w.fresh.length){
    const few = w.fresh.length < 3 ? 'about ' : '';
    L.push(['Speed', `about ${w.wpm} words a minute${vs(w.wpm, w.wpmWas, '')}${w.fresh.length < 3 ? `. That's a rough guide, from only ${n_(w.fresh.length, 'try', 'tries')}` : ''}`]);
    L.push(['Accuracy', `${few}${w.acc}%${vs(w.acc, w.accWas, '%')}`]);
  } else L.push(['Speed', w.days ? 'not measured, since replays of old lessons are left out' : 'nothing to measure']);
  const hp = highPoint(w); if(hp) L.push(['High point', hp]);
  if(w.review){
    const r = arr(w.review.L), ok = r.filter(x => x[1]).map(x => title(x[0])), no = r.filter(x => !x[1]).map(x => title(x[0]));
    if(r.length) L.push(['Check-up', [ok.length ? `remembered ${list(ok)}` : '', no.length ? `needs more practice on ${list(no)}` : ''].filter(Boolean).join(', ')]);
  }
  if(w.weak.keys.length) L.push([`Tricky in ${w.weak.where}`, list(w.weak.keys.map(keyName))]);
  L.push(['Next lesson', nextLine(w)]);
  L.push(['What would help', help(w).text]);
  return L;
}

function topLine(ws, early){
  return ws.map((w, k) => w.passed.length ? `${w.name} passed ${k && ws[0].passed.length ? w.passed.length : n_(w.passed.length, 'lesson')}` : w.fresh.length ? `${w.name} tried ${n_(w.tried.length || 1, 'lesson')} without a pass yet` : w.days ? `${w.name} replayed old lessons` : `${w.name} did no lessons`).join(' and ') + (early ? ' this week, up to Sunday morning.' : ' last week.');
}


/* ---- the finished facts for a week: everything the email says, already in words. Stored once, so the wording is checked
   against exactly what is sent. kids: [{p, before}] or [{missing:true}]. early: it goes out on the week's own Sunday morning ---- */
export function makeFacts(kids, mon, early = false){
  const ws = kids.filter(k => k.p).map(k => ({...weekOf(k.p, mon, k.before), early})), late = (ws.find(w => w.late) || {}).late, gone = kids.length - ws.length;
  return {week: mon, ...(early ? {early} : {}), subject: `Paws & Keys weekly recap: ${rangeText(mon)}${early ? ' (so far)' : ''}`, top: topLine(ws, early),
    kids: ws.map(w => { const {type, lessons} = help(w); return {name: w.name, lines: kidLines(w), advice: {type, lessons}}; }),
    foot: (early ? `This covers Monday to Sunday morning. Anything after that will be in the recap on Monday, ${md(day(mon, 14))}. ` : late ? `This also counts lessons from Sunday, ${md(late)}, after that morning's recap. ` : '') + 'Speed and accuracy leave out replays of old lessons.' + (gone ? ` ${n_(gone, 'save')} could not be read.` : '')};
}
const dot = s => /[.!?]$/.test(s) ? s : s + '.';
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'}[c]));
const WORDED = ['High point', 'What would help'];   // a checked paragraph from the home model stands in for these two lines
export function render(f, wording = []){
  const secs = f.kids.map((k, n) => ({name: k.name, para: wording[n] || '', lines: k.lines.filter(l => !wording[n] || !WORDED.includes(l[0]))}));
  const text = f.top + '\n\n' + secs.map(s => s.name + '\n' + (s.para ? s.para + '\n' : '') + s.lines.map(([a, b]) => `- ${a}: ${dot(b)}`).join('\n')).join('\n\n') + '\n\n' + f.foot + '\n';
  const html = `<div style="font-family:system-ui,-apple-system,Segoe UI,sans-serif;font-size:16px;line-height:1.5;color:#1d2340;max-width:560px"><p style="margin:0 0 12px">${esc(f.top)}</p>`
    + secs.map(s => `<h2 style="font-size:19px;margin:18px 0 6px">${esc(s.name)}</h2>${s.para ? `<p style="margin:0 0 8px">${esc(s.para)}</p>` : ''}<ul style="margin:0;padding-left:20px">${s.lines.map(([a, b]) => `<li style="margin:0 0 5px"><b>${esc(a)}:</b> ${esc(dot(b))}</li>`).join('')}</ul>`).join('')
    + `<p style="color:#666;font-size:14px;margin:18px 0 0">${esc(f.foot)}</p></div>`;
  return {subject: f.subject, text, html};
}
