// The home model writes one short paragraph per kid: last week's high point, then the advice. It never supplies a fact.
// It is shown only those two lines, and a paragraph is used only if it says the same as they do. If not, that kid gets the plain lines.
import {LESSONS} from './lessons.js';

const line = (k, a) => (k.lines.find(l => l[0] === a) || [])[1] || '';
// the two lines the model gets: what happened (the high point, or the lessons line in a week without one) and the advice
const given = k => { const hp = line(k, 'High point'); return {what: hp || 'lessons: ' + line(k, 'Lessons'), hp, help: line(k, 'What would help')}; };

export function promptFor(f, n){
  const k = f.kids[n], g = given(k), [was, now] = f.early ? ['This week', 'the coming week'] : ['Last week', 'this week'];   // early: sent on the week's own Sunday
  return `Write a short paragraph for an email to two parents about how ${k.name} did in a typing game.

${was}, ${k.name}: ${g.what}
Advice for ${now}: ${g.help}

First write one sentence that says what happened ${was.toLowerCase()}. Then write one or two sentences with the advice. Use at most 40 words in total.
Rules:
- Say only what is written above. Add no other advice, reason, praise or opinion.
- Copy numbers and lesson names exactly, and put numbers only in the first sentence.
- Do not mention a goal, a target or a speed to reach unless the advice does.
- Do not write "high point", "highest point", "best moment" or "highlight". Just say what happened.
- Write ${k.name} or "they", never he, she, him, her or his.
- No greeting, sign-off, list, title, emoji or dashes.

An example about another kid. ${was}, Kim: passed Home Words at 9 words a minute after 2 earlier tries. Advice for ${now}: One short lesson on most days.
Kim passed Home Words at 9 words a minute after 2 earlier tries. One short lesson on most days would help ${f.early ? 'in ' : ''}${now}.

Now write the paragraph about ${k.name}. Reply with the paragraph only.`;
}

const WORDS = {zero:0,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10,eleven:11,twelve:12,thirteen:13,fourteen:14,fifteen:15,sixteen:16,seventeen:17,eighteen:18,nineteen:19,twenty:20,thirty:30,forty:40,fifty:50,hundred:100,dozen:12};
const digits = s => s.replace(/\b(zero|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|hundred|dozen)\b/gi, w => WORDS[w.toLowerCase()]);
const kind = after => /^\s*(%|percent)/i.test(after) ? '%' : /^\s*(words?\b|wpm)/i.test(after) ? 'words'
  : (after.match(/^\s*(?:\w+ ){0,2}?(lesson|day|tr(?:y|ies)\b|badge)/i) || ['', 'any'])[1].toLowerCase().slice(0, 2);
function numbers(s){ const t = digits(s), out = []; for(const m of t.matchAll(/\d+(?:\.\d+)?/g)){ const after = t.slice(m.index + m[0].length); out.push([+m[0], kind(after)]); } return out; }
const KNOWN = [...new Set(LESSONS.map(l => l[0]))].filter(t => t.length > 2);
const has = (s, t) => new RegExp('(^|[^A-Za-z0-9])' + t.replace(/[.*+?$^{}()|[\]\\]/g, '\\$&') + '($|[^A-Za-z0-9])').test(s);

// What the advice part has to say for each kind of advice (types from help() in recap.js). Lesson names in the advice are always required.
const MUST = {restart:/\blesson/i, days:/\blesson.*\b(most|more) days\b|\b(most|more) days\b.*\blesson/i, slowlesson:/\bslow|\baccura|\bkeys right\b/i, stuck:/\b(keep|taking|goal)\b/i, slow:/\bslow|\baccura|\bkeys right\b/i,
  redo:/\b(replay|again|another|practi[cs]|go back|repeat|revisit)/i, fastlesson:/\b(another|again|more|retry|try|faster|speed)\b/i, met:/\b(another|again|more|retry|try)\b/i, dip:/\bnothing\b/i, same:/\bsame pace\b|\bnothing\b/i, new:/\bnew lesson/i};
// Things that are only true for some kinds of advice
const ONLY = [
  [/\b(same|steady|current|this) pace\b|\bnothing (needs |has )?to (change|fix)\b|\bno changes?\b|\bkeep (it|this|that) up\b|\bkeep up\b/i, ['same', 'dip'], 'says to keep things as they are, which is not the advice'],
  [/\bslow/i, ['slow', 'slowlesson'], 'says to slow down, which is not the advice'],
  [/\b(faster|quicker|speed(ing)? up|more speed)\b/i, ['fastlesson'], 'says to go faster, which is not the advice'],
  [/\b(most|more|every|each) days?\b|\bdaily\b|\bmore (often|practice|lessons?)\b/i, ['days', 'restart'], 'asks for more practice, which is not the advice'],
  [/\bneeds? to (reach|get|type|hit|be|go|pass)\b|\bneeds? (about |at least )?\d|\b(target|aim\w*|reach\w*|short of|required?|requires)\b|(?<!easier )\bgoals?\b/i, ['stuck', 'met'], 'talks about a goal, which is not the advice'],
  [/\balready (reached|met|hit)\b|\breached\b|\bc[oa]me down\b/i, ['met'], 'says a goal was already reached, and it was not'],
  [/\btaking a while\b/i, ['stuck'], 'says a lesson is taking a while, which is not the advice']];

// tidies the text and returns {ok, text} or {ok:false, why}
export function checkText(f, n, raw){
  const k = f.kids[n], no = why => ({ok:false, why});
  if(!k || !k.advice || !MUST[k.advice.type]) return no('no such kid');
  if(typeof raw !== 'string') return no('not text');
  const t = raw.replace(/<think>[\s\S]*?<\/think>/g, ' ').replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/\s*[\u2013\u2014]\s*/g, ', ').replace(/\s+/g, ' ').trim().replace(/^"(.*)"$/, '$1').trim();
  const g = given(k), facts = g.what + '. ' + g.help, {type, lessons} = k.advice;
  if(t.length < 40) return no('is too short');
  if(t.split(' ').length > 60 || t.length > 420) return no('is too long');
  if(!/[.!]$/.test(t)) return no('does not end in a sentence');
  if(/[<>{}\[\]*#_|@\\]|https?:|www\./i.test(t) || /[^\x20-\x7e]/.test(t)) return no('has marks or a link that should not be there');
  if((t.match(/!/g) || []).length > 1) return no('has more than one exclamation mark');
  if(/\b(he|she|him|her|his|hers|himself|herself)\b/i.test(t)) return no('uses he or she');
  if(/\b(dear|hi|hello|sincerely|regards|as an ai)\b/i.test(t)) return no('has a greeting or sign-off');
  const vague = t.match(/\b((high|highest|low|lowest|best|top) (point|moment|part|spot)|highlights?|milestone|(great|good|nice|excellent|wonderful|fantastic|awesome) (?!accuracy)\w+|well done|doing (well|great)|did (well|great)|strong|solid|impressive\w*)\b/i);
  if(vague && !has(facts.toLowerCase(), vague[0].toLowerCase())) return no(`says "${vague[0]}", which is vague or adds praise`);
  const puff = t.match(/\b(we|we're|our|reading|excited|proud|journey|path|consistent\w*|amazing|incredible)\b/i); if(puff) return no(`says "${puff[0]}", which the facts do not support`);
  for(const [m, o] of f.kids.entries()) if(m !== n && has(t, o.name)) return no('names the other kid');
  if(has(t, 'Kim')) return no('is about the kid in the example');
  for(const L of KNOWN) if(has(t, L) && !has(facts, L)) return no(`names a lesson that is not in the facts (${L})`);
  // a name in the middle of a sentence has to come from the facts
  for(const m of t.matchAll(/(?<![.!?] |^)\b[A-Z][A-Za-z']*/g)) if(m[0] !== k.name && m[0] !== k.name + "'s" && !has(facts, m[0])) return no(`names something that is not in the facts (${m[0]})`);

  const parts = t.split(/(?<=[.!?]) /), hpNames = KNOWN.filter(L => has(g.what, L)), allowed = numbers(g.what).map(([v, kd]) => [v, kd]);
  for(const [v, kd] of numbers(t)) if(!allowed.some(([a, ak]) => a === v && (kd === 'an' || ak === kd || ak === 'an'))) return no(`has the number ${v}, which does not belong there`);
  if(/\d+ tries\b/i.test(digits(t)) && /\d+ earlier tries/.test(g.what)) return no('leaves out "earlier" in the number of earlier tries');
  if(g.hp) for(const L of hpNames) if(!has(t, L)) return no(`leaves out ${L}, which is what happened`);
  for(const s of parts){
    const names = KNOWN.filter(L => has(s, L));
    if(/\bpass(ed|es|ing)?\b/i.test(s) && !(names.length && names.every(L => has(g.hp, L)))) return no('says something was passed that the facts do not');
    const past = /\b(passed|earned|beat|set a|did|typed|tried|remembered)\b/i.test(s);
    if(f.early && /\bthis week\b/i.test(s) && !past) return no('says this week about the advice, but this week is nearly over');
    if(!f.early && /\bthis week\b/i.test(s) && past) return no('says last week was this week');
  }
  if(f.early && /\blast week\b/i.test(t)) return no('says last week, but the email arrives on Sunday, so it is this week');
  if(!f.early && /\bnext week\b/i.test(t)) return no('says next week, but the email arrives on Monday, so it is this week');
  const trend = (t.match(/\b(up|down) from\b|\bfrom \d+[^.]{0,30} to \d+|\b(improv\w+|climb\w*|jump\w*|rose|risen|higher|record|slower than|dropp\w+|fell|fallen|declin\w+|worse|stayed)\b/gi) || []).find(w => !facts.toLowerCase().includes(w.toLowerCase()));
  if(trend) return no(`says "${trend}", which is not in the facts`);

  // the advice: everything after the sentence about what happened, or the whole text if the model joined them
  const advice = parts.length > 1 ? parts.slice(1).join(' ') : t;
  for(const L of lessons) if(!has(advice, L)) return no(`leaves out ${L} from the advice`);
  if(!MUST[type].test(advice)) return no('does not give the advice');
  for(const [re, types, why] of ONLY) if(!types.includes(type) && re.test(t)) return no(why);
  if(numbers(advice).length && parts.length > 1) return no('puts a number in the advice');
  return {ok:true, text:t};
}
