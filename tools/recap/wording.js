// The home model writes one short paragraph per kid. It never supplies a fact: the numbers and lesson names stay in the lines the
// Worker writes, and a paragraph is used only if everything in it matches them. If not, that kid gets the plain lines.
import {LESSONS} from './lessons.js';

export function promptFor(f, n){
  const k = f.kids[n], pick = a => (k.lines.find(l => l[0] === a) || [])[1];
  return `You are writing one short paragraph in a weekly email to two parents about how ${k.name} did in a typing game last week.

Facts about ${k.name}:
${k.lines.map(([a, b]) => `- ${a}: ${b}`).join('\n')}

Write 2 or 3 plain, warm sentences, at most 45 words in total. ${pick('High point') ? 'First say the high point. Then say' : 'Say how the week went. Then say'} what would help next week, in your own words.
Rules:
- Use only the facts above. Copy every number and lesson name exactly. Do not add, compare or work out any number.
- The speed is typing speed. Do not say why something happened, guess about feelings, or add praise the facts do not support.
- Never write he, she, him, her or his. Write ${k.name} or "they".
- No greeting, no sign-off, no list, no title, no emoji, no dashes, at most one exclamation mark.
Reply with the paragraph only.`;
}

const WORDS = {zero:0,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10,eleven:11,twelve:12,thirteen:13,fourteen:14,fifteen:15,sixteen:16,seventeen:17,eighteen:18,nineteen:19,twenty:20,thirty:30,forty:40,fifty:50,hundred:100,dozen:12};
const digits = s => s.replace(/\b(zero|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|hundred|dozen)\b/gi, w => WORDS[w.toLowerCase()]);
const kind = after => /^\s*(%|percent)/i.test(after) ? '%' : /^\s*(words?\b|wpm)/i.test(after) ? 'words'
  : (after.match(/^\s*(?:\w+ ){0,2}?(lesson|day|tr(?:y|ies)\b|badge)/i) || ['', 'any'])[1].toLowerCase().slice(0, 2);
function numbers(s){ const t = digits(s), out = []; for(const m of t.matchAll(/\d+(?:\.\d+)?/g)){ const after = t.slice(m.index + m[0].length); out.push([+m[0], kind(after), after]); } return out; }
// what a number with no noun after it counts, by the line it is in: "(5 the week before)" is days, "up from 17" is words a minute
const BARE = {Lessons:'da', Speed:'words', Accuracy:'%', 'High point':'ba', 'Next lesson':'words'};
const KNOWN = [...new Set(LESSONS.map(l => l[0]))].filter(t => t.length > 2);
const has = (s, t) => new RegExp('(^|[^A-Za-z0-9])' + t.replace(/[.*+?$^{}()|[\]\\]/g, '\\$&') + '($|[^A-Za-z0-9])').test(s);

// tidies the text and returns {ok, text} or {ok:false, why}
export function checkText(f, n, raw){
  const k = f.kids[n], no = why => ({ok:false, why});
  if(!k) return no('no such kid');
  if(typeof raw !== 'string') return no('not text');
  const t = raw.replace(/<think>[\s\S]*?<\/think>/g, ' ').replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/\s*[\u2013\u2014]\s*/g, ', ').replace(/\s+/g, ' ').trim().replace(/^"(.*)"$/, '$1').trim();
  if(t.length < 40) return no('too short');
  if(t.split(' ').length > 60 || t.length > 420) return no('too long');
  if(!/[.!]$/.test(t)) return no('does not end in a sentence');
  if(/[<>{}\[\]*#_|@\\]|https?:|www\./i.test(t) || /[^\x20-\x7e]/.test(t)) return no('has marks or a link that should not be there');
  if((t.match(/!/g) || []).length > 1) return no('more than one exclamation mark');
  if(/\b(he|she|him|her|his|hers|himself|herself)\b/i.test(t)) return no('uses he or she');
  if(/\b(dear|hi|hello|sincerely|regards|as an ai)\b/i.test(t)) return no('has a greeting or sign-off');
  const puff = t.match(/\b(we|we're|our|reading|excited|proud|journey|path|consistent\w*|amazing|incredible)\b/i); if(puff) return no(`says "${puff[0]}", which the facts do not support`);
  for(const [m, o] of f.kids.entries()) if(m !== n && has(t, o.name)) return no('names the other kid');
  const facts = k.lines.map(l => l[0] + ': ' + l[1]).join('. '), allowed = k.lines.flatMap(([a, b]) => numbers(b).map(([v, kd, after]) => [v, kd !== 'an' ? kd : a === 'Lessons' && /^ (passed|tried)/.test(after) ? 'le' : BARE[a] || 'an']));
  for(const [v, kd] of numbers(t)) if(!allowed.some(([a, ak]) => a === v && (kd === 'an' || ak === kd))) return no(`the number ${v} does not match the facts`);
  const d = digits(t);
  for(const m of d.matchAll(/from (?:about |only )?(\d+)[^.\d]{0,40}?\bto (?:about )?(\d+)/gi)) if(![k.speed, k.acc, k.days].some(p => p && p[0] === +m[1] && p[1] === +m[2])) return no('a change does not match the facts');
  for(const m of d.matchAll(/(up|down) from (?:about |only )?(\d+)/gi)) if(![k.speed, k.acc, k.days].some(p => p && p[0] === +m[2] && (m[1].toLowerCase() === 'up' ? p[1] > p[0] : p[1] < p[0]))) return no('a change does not match the facts');
  const rose = [k.speed, k.acc].some(p => p && p[1] > p[0]), fell = [k.speed, k.acc].some(p => p && p[1] < p[0]);
  const say = re => (t.match(re) || []).filter(w => !new RegExp('\\b' + w + '\\b', 'i').test(facts));
  if(!rose && say(/\b(faster|quicker|improv\w+|climb\w*|jump\w*|rose|risen|higher|record)\b/gi).length) return no('says things went up, and they did not');
  if(!fell && say(/\b(slower|dropp\w+|fell|fallen|dip\w*|declin\w+|worse)\b/gi).length) return no('says things went down, and they did not');
  for(const L of KNOWN) if(has(t, L) && !has(facts, L)) return no(`names a lesson that is not in the facts (${L})`);
  for(const m of t.matchAll(/\b[A-Z][a-z']+(?: (?:and |the |of )?[A-Z][a-z']+)+/g)) if(!m[0].split(/ and /).every(x => facts.includes(x) || facts.includes(x.replace(new RegExp('^\\S+ '), '')) || x === k.name)) return no(`names something that is not in the facts (${m[0]})`);
  return {ok:true, text:t};
}
