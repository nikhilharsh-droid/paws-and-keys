/* ===== Paws & Keys: Online Battle =====
   A public lobby: everyone on the Online screen can see each other and send a battle challenge.
   Battles are live: both players type at the same time, and every clean word (no mistakes) hits the other side.
   There is no chat. Players only see a name, a fighter and a battle.
   The live connection is the /api/live WebSocket on the Cloudflare host (play.nikhilharsh.com). */
(function(){
  if(typeof SCREENS === 'undefined' || typeof go !== 'function') return;

  const LIVE_OK = !/github\.io$/.test(location.hostname) && location.protocol !== 'file:';
  const WS_URL = () => (location.protocol === 'https:' ? 'wss://' : 'ws://') + location.host + '/api/live';

  let ws = null, myId = null, lobby = [], fighterChoice = 'pet', battle = null, pending = null, retryT = null;

  /* ---------- fighter: what other players see of you ---------- */
  /* Head start (Dec 16): slower typists get more health and a little more power, matched to their own
     recent lesson speed (last 10 lessons). 22 wpm or faster gets none; the most is +60% health. It shrinks
     as a kid gets faster, so getting faster still pays. The server still clamps max (150) and power (2.2). */
  function typingSpeed(){
    const r = (P.stats && Array.isArray(P.stats.recentWpm)) ? P.stats.recentWpm.filter(x => x > 0) : [];
    return r.length ? r.reduce((a,b)=>a+b,0)/r.length : 6;
  }
  function headStart(){ return Math.min(1.6, Math.max(1, Math.pow(22/typingSpeed(), .75))); }
  function boost(f){
    const h = headStart();
    f.max = Math.min(150, Math.round(f.max*h)); f.power = Math.min(2.2, Math.round(f.power*Math.sqrt(h)*100)/100);
    return f;
  }
  /* Fair battles (Jan 1): like Dash Race, health is matched to each kid's own typing speed, so both kids need about the
     same time to win. A clean word always does the same damage (power 1 for everyone), and health is the seconds a word
     takes this kid times FAIR_K, so a slower typist has more health in step with typing fewer words a second. Kids who type 25+ words a minute also get the server's speedy-hit bonus (1.3x), so their health is
     divided by that. The server clamps health to 30-150, which covers about 6 to 45 words a minute.
     Pet level and critter rarity no longer change online battles. Older pages (Dec 16 head start) still work against this. */
  const FAIR_K = 17;
  const fairSecs = w => .8 * 60 / Math.max(3, w) + .6;
  function fairMax(){ const w = typingSpeed(); return Math.max(30, Math.min(150, Math.round(FAIR_K * fairSecs(w) / (w >= 25 ? 1.3 : 1)))); }
  const fairHits = max => Math.max(1, Math.ceil(max / 9));   // about how many clean words knock out this much health
  function myFighter(){
    const st = typeof playerStage === 'function' ? playerStage(P) : 0;
    if(fighterChoice !== 'pet' && P.critters && P.critters[fighterChoice] && critterById(fighterChoice)){
      const c = critterById(fighterChoice);
      return {kind:'critter', id:c.id, name:c.name, max:fairMax(), power:1};
    }
    const pet = activePet();
    return {kind:'pet', pet:{kind:pet.kind, color:pet.color||'natural', acc:pet.acc||'none'}, stage:st, name:pet.name, max:fairMax(), power:1};
  }
  function headStartNote(){
    return `<p class="note hsnote" style="margin:8px 0 0">⚖️ <b>Fair battles:</b> health is matched to each player's typing speed (yours is about ${Math.round(typingSpeed())} words a minute), so a faster typist has to land more clean hits. Either of you can win!</p>`;
  }
  window.__mpTest = {myFighter, headStart, typingSpeed, fairMax};
  // Draw another player's fighter from a small description, never from their raw markup.
  function fighterArt(f){
    if(!f) return '';
    if(f.kind === 'critter'){ const c = critterById(f.id); return c ? critterSVG(c) : ''; }
    const p = f.pet || {};
    return petSVG({kind:String(p.kind||''), color:String(p.color||'natural'), acc:String(p.acc||'none')}, 'pt', Math.max(0, Math.min(9, +f.stage||0)));
  }

  /* ---------- connection ---------- */
  const onLive = () => currentScreen === 'online' || currentScreen === 'raid';
  const lobbyRender = s => raidMode ? renderRaidLobby(s) : renderLobby(s);
  function sendHello(){ send({t:'hello', name:P.name, fighter: raidMode ? raidFighter() : myFighter()}); }
  function send(o){ if(ws && ws.readyState === 1) ws.send(JSON.stringify(o)); }
  function connect(){
    if(!LIVE_OK || ws) return;
    let me; try{ me = ws = new WebSocket(WS_URL()); }catch(e){ ws = null; return; }
    ws.onopen = () => { if(ws === me) sendHello(); };
    ws.onmessage = e => { if(ws !== me) return; let m; try{ m = JSON.parse(e.data); }catch(err){ return; } onMsg(m); };
    ws.onclose = () => {
      if(ws !== me) return;
      ws = null; myId = null; lobby = [];
      if(battle && !battle.over){ (battle.raid ? raidEnd : battleEnd)({result:'dropped'}); }
      if(onLive()){ lobbyRender('Reconnecting...'); clearTimeout(retryT); retryT = setTimeout(connect, 3000); }
    };
  }
  function disconnect(){ clearTimeout(retryT); if(ws){ const w = ws; ws = null; try{ w.close(); }catch(e){} } }
  document.addEventListener('visibilitychange', () => {
    if(document.hidden && onLive() && !battle) disconnect();
    else if(!document.hidden && onLive() && !ws) connect();
  });

  function onMsg(m){
    if(m.t === 'welcome'){ myId = m.id; }
    else if(m.t === 'lobby'){ lobby = Array.isArray(m.players) ? m.players : []; if(onLive() && !battle && !MODAL) lobbyRender(); }
    else if(m.t === 'challenged'){
      const raidAsk = !!(m.fighter && m.fighter.id === RAID_ID), raceAsk = !!(m.fighter && typeof m.fighter.id === 'string' && m.fighter.id.indexOf('dr_') === 0);   // Dash Race asks (dashrace.js) are never battles
      if(battle || !onLive() || raceAsk || raidAsk !== raidMode){ send({t:'decline', from:m.from}); return; }
      if(raidAsk){ raidAsked(m); return; }
      sfx('pet'); say(`${m.name} wants to battle!`);
      openModal(`<h2>Battle?</h2><div class="caughtrow"><div class="cc">${fighterArt(m.fighter)}<b>${esc(m.name)}</b></div></div><p><b>${esc(m.name)}</b> wants to battle you!</p>
        <div class="acts"><button class="btn" data-m="no">No thanks</button><button class="btn big grass" data-m="yes" data-default>Let's battle!</button></div>`,
        {no:()=>{ closeModal(); send({t:'decline', from:m.from}); renderLobby(); }, yes:()=>{ closeModal(); send({t:'accept', from:m.from}); renderLobby('Starting...'); }});
    }
    else if(m.t === 'declined'){ pending = null; if(onLive() && !battle){ closeModal(); lobbyRender(`${esc(m.name||'They')} said not right now.`); } }
    else if(m.t === 'busy'){ pending = null; if(onLive() && !battle){ closeModal(); lobbyRender(raidMode ? 'They are busy right now. Try again in a moment!' : 'They are already in a battle. Try someone else!'); } }
    else if(m.t === 'start'){ pending = null; closeModal(); (raidMode ? raidStart : battleStart)(m); }
    else if(m.t === 'word' && battle){ (battle.raid ? raidWord : battleWord)(m.word); }
    else if(m.t === 'hit' && battle){ (battle.raid ? raidHit : battleHit)(m); }
    else if(m.t === 'end' && battle){ (battle.raid ? raidEnd : battleEnd)(m); }
  }

  /* ---------- lobby screen ---------- */
  SCREENS.online = () => {
    currentScreen = 'online';
    battle = null; raidMode = false;
    if(!LIVE_OK){
      app.innerHTML = topbar() + `<div class="main wrap"><div class="card" style="max-width:620px;margin:20px auto;padding:22px;text-align:center"><h2>Online Battle</h2><p>Online battles work at <b>play.nikhilharsh.com</b>.</p></div></div>`;
      return;
    }
    renderLobby('Finding players...');
    connect();
    if(ws && ws.readyState === 1) sendHello();
    cleanups.push(() => { if(!battle) disconnect(); });
  };
  function renderLobby(status){
    if(currentScreen !== 'online') return;
    const others = lobby.filter(p => p.id !== myId && !(p.fighter && (p.fighter.id === RAID_ID || String(p.fighter.id || '').indexOf('dr_') === 0)));   // raid and Dash Race players
    const mine = CRITTERS.filter(c => P.critters && P.critters[c.id]);
    const pet = activePet();
    const pick = (id, art, name) => `<button class="pp ${fighterChoice===id?'on':''}" data-act="ofight" data-id="${esc(id)}" style="${fighterChoice===id?'background:#D6F8E1;outline:4px solid var(--grass);outline-offset:2px':''}">${art}<b>${esc(name)}</b></button>`;
    app.innerHTML = topbar() + `<div class="main wrap"><div class="online" style="max-width:980px;margin:0 auto;display:flex;flex-direction:column;gap:14px">
      <div class="card" style="padding:16px 18px;display:flex;flex-direction:column;gap:8px">
        <h2 style="font-size:34px;margin:0">Online Battle</h2>
        <p style="margin:0">Pick a player and send a battle! Both of you type at the same time. <b>Clean words</b> (no mistakes) hit. First to knock out the other wins.</p>
        ${status ? `<p class="note" style="margin:0">${status}</p>` : ''}
      </div>
      <div class="card" style="padding:14px 18px"><h3 style="font-family:var(--display);font-size:22px;margin:0 0 8px">Your fighter</h3>
        <div class="pickpartner" style="justify-content:flex-start">${pick('pet', petSVG(pet), pet.name)}${mine.map(c => { const f = typeof myCritter==='function' ? myCritter(c) : c; return pick(c.id, critterSVG(f), f.name); }).join('')}</div>${headStartNote()}</div>
      <div class="card" style="padding:14px 18px"><h3 style="font-family:var(--display);font-size:22px;margin:0 0 8px">Players online ${others.length ? `(${others.length})` : ''}</h3>
        ${others.length ? `<div class="pickpartner" style="justify-content:flex-start">${others.map(p => `<button class="pp" data-act="ochal" data-id="${esc(p.id)}" ${p.busy?'disabled style="opacity:.5"':''}>${fighterArt(p.fighter)}<b>${esc(p.name)}</b><small>${p.busy ? 'In a battle' : 'Tap to battle'}</small></button>`).join('')}</div>`
          : `<p class="note" style="margin:0">Nobody else is here yet. Stay on this screen and you will see players when they come online.</p>`}
      </div></div></div>`;
    SCR.ofight = b => { fighterChoice = b.dataset.id; sfx('pet'); sendHello(); renderLobby(); };
    SCR.ochal = b => {
      const p = lobby.find(x => x.id === b.dataset.id); if(!p || p.busy) return;
      pending = p.id; send({t:'challenge', to:p.id}); sfx('key');
      openModal(`<h2>Waiting...</h2><div class="caughtrow"><div class="cc">${fighterArt(p.fighter)}<b>${esc(p.name)}</b></div></div><p>Asking <b>${esc(p.name)}</b> to battle.</p><div class="acts"><button class="btn" data-m="cancel" data-default>Cancel</button></div>`,
        {cancel:()=>{ closeModal(); send({t:'cancel', to:p.id}); pending = null; renderLobby(); }});
    };
  }

  /* ---------- live battle ---------- */
  function battleStart(m){
    const me = m.you, foe = m.foe;
    battle = {me, foe, typer:null, over:false, keys:0, firstOK:0, chars:0, clean:0, words:0, start:Date.now()};
    app.innerHTML = topbar() + `<div class="main wrap fit"><div class="typing"><div class="card game-area arena"></div></div></div>`;
    const area = $('.arena');
    area.innerHTML = `<div class="fighter me" id="fMe"><div class="hpbox"><b>${esc(me.name)}</b><div class="hp"><i id="hpMe"></i></div></div><div class="fart">${fighterArt(me.fighter)}</div></div>
      <div class="bmsg" id="bmsg">Battle with <b>${esc(foe.name)}</b>! You need about <b>${fairHits(foe.max)}</b> clean hits and ${esc(foe.name)} needs about <b>${fairHits(me.max)}</b>.</div>
      <div class="fighter foe" id="fFoe"><div class="hpbox"><b>${esc(foe.name)}</b><div class="hp"><i id="hpFoe"></i></div></div><div class="fart">${fighterArt(foe.fighter)}</div></div>`;
    $('.typing').insertAdjacentHTML('beforeend', `<div class="card wordbox"><div class="lbl" id="wlbl">Get ready...</div><div class="line" id="line"></div></div>${keyboardHTML('abcdefghijklmnopqrstuvwxyz ', false)}`);
    requestAnimationFrame(() => layoutDots());
    bars(me.hp, me.max, foe.hp, foe.max);
    say(`Battle with ${foe.name}! Type clean words to hit.`);
    cleanups.push(() => { if(battle && !battle.over){ send({t:'forfeit'}); battle = null; disconnect(); } });
  }
  function bars(mh, mm, fh, fm){
    const a = $('#hpMe'), b = $('#hpFoe'); if(!a || !b) return;
    a.style.width = Math.max(0, mh/mm*100) + '%'; b.style.width = Math.max(0, fh/fm*100) + '%';
    a.classList.toggle('low', mh/mm < .3); b.classList.toggle('low', fh/fm < .3);
  }
  const msg = t => { const el = $('#bmsg'); if(el) el.innerHTML = t; };
  const pop = (sel, text, cls='') => { const el = $(sel); if(!el) return; const d = document.createElement('div'); d.className = 'dmg ' + cls; d.textContent = text; el.appendChild(d); setTimeout(() => d.remove(), 1000); };
  const anim = (sel, cls) => { const el = $(sel); if(!el) return; el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls); };
  function battleWord(word){
    if(!battle || battle.over || !$('#line')) return;
    battle.words++;
    $('#wlbl').textContent = `Word ${battle.words}`;
    battle.typer = makeTyper($('#line'), String(word), {
      onWrong: T => { if(T.errAt.size === 1) msg('Oops, a mistake! This one will miss. Finish the word.'); },
      onDone: T => {
        keyHandler = null;
        battle.keys += T.keys; battle.firstOK += T.firstOK; battle.chars += T.text.length;
        const clean = T.errAt.size === 0; if(clean) battle.clean++;
        send({t:'done', word:T.text, clean});
      }
    });
    keyHandler = k => battle && battle.typer && battle.typer.key(k);
  }
  function battleHit(m){
    if(!battle) return;
    const iHit = m.by === myId;
    if(m.miss){
      if(iHit){ sfx('miss'); anim('#fMe','whiff'); pop('#fMe','miss','miss'); msg('Missed! Clean words always hit.'); }
      else { anim('#fFoe','whiff'); pop('#fFoe','miss','miss'); msg(`${esc(battle.foe.name)} missed!`); }
    } else if(iHit){
      anim('#fMe','lunge'); sfx('hit'); setTimeout(() => anim('#fFoe','hurt'), 220); pop('#fFoe','-' + m.dmg, m.fast ? 'fast' : '');
      msg(m.fast ? `Speedy clean hit! <b>${m.dmg}</b>` : `Clean hit! <b>${m.dmg}</b>`);
    } else {
      anim('#fFoe','lunge-r'); sfx('dig'); setTimeout(() => anim('#fMe','hurt'), 220); pop('#fMe','-' + m.dmg);
      msg(`${esc(battle.foe.name)} hits! <b>${m.dmg}</b>`);
    }
    bars(m.you, battle.me.max, m.foe, battle.foe.max);
  }
  function battleEnd(m){
    if(!battle || battle.over) return;
    battle.over = true; keyHandler = null; try{ kbHighlight(null); }catch(e){}
    const b = battle, result = m.result;
    const win = result === 'win' || result === 'foe-left';
    const acc = b.chars ? b.firstOK / b.chars : 1;
    P.games.battle = P.games.battle || {plays:0, wins:0};
    P.games.online = P.games.online || {plays:0, wins:0};
    P.games.online.plays++; if(win) P.games.online.wins++;
    P.stats.keys += b.keys; P.stats.correct += b.firstOK;
    const coins = result === 'dropped' ? 0 : win ? 13 : 5;
    if(coins) addCoins(coins);
    const goal = result === 'dropped' ? null : recordActivity(Date.now() - b.start);
    const bd = checkBadges(); save();
    if(win){ anim('#fFoe','beaten'); confetti(); sfx('win'); } else sfx('line');
    const title = result === 'win' ? 'You won!' : result === 'foe-left' ? 'You won!' : result === 'lose' ? 'Good battle!' : result === 'draw' ? 'It\'s a tie!' : 'Connection lost';
    const text = result === 'win' ? `You beat <b>${esc(b.foe.name)}</b>!` : result === 'foe-left' ? `<b>${esc(b.foe.name)}</b> left the battle.` : result === 'lose' ? `<b>${esc(b.foe.name)}</b> won this time. Clean words hit hardest!` : result === 'draw' ? 'Time is up and you are even!' : 'The internet dropped. Try again in a moment.';
    say(result === 'win' || result === 'foe-left' ? 'You won the battle!' : result === 'lose' ? 'Good battle! Try again!' : '');
    setTimeout(() => {
      if(currentScreen !== 'online') return;
      openModal(`<h2>${title}</h2><p>${text}</p>
        <div class="stats"><div class="stat"><b>${b.clean}/${b.words}</b><span>clean words</span></div><div class="stat"><b>${Math.round(acc*100)}%</b><span>right on first try</span></div><div class="stat"><b>+${coins}</b><span>coins</span></div></div>
        ${goal ? `<p><b>${goal}</b></p>` : ''}
        <div class="acts"><button class="btn" data-m="home">Home</button><button class="btn big grass" data-m="again" data-default>Find another battle</button></div>`,
        {home:()=>{ battle = null; disconnect(); go('home'); }, again:()=>{ closeModal(); battle = null; renderLobby(); sendHello(); }});
      setTimeout(() => badgeToasts(bd), 900);
    }, win ? 900 : 500);
  }

  /* ---------- Team Raid (Dec 24) ----------
     Two kids on two computers type together against one big boss and share the prize.
     It uses the Online Battle server exactly as it is (no server change). On the Raid screen a kid's fighter is the special id
     'raid', so raid players only see each other there. Words go to the server as "not clean", so the server never takes
     health from either kid; both computers count every finished word, theirs and their teammate's, against the same boss.
     Each kid's fighter "max" carries how many words they usually finish in a raid, so both computers size the boss the same.
     The server ends every match after 2.5 minutes; if the boss still stands then, it gets away. */
  const RAID_ID = 'raid', RAID_HIT = 10, RAID_MS = 148000;
  const RAID_BOSSES = [['geodrake',2],['keyvern',2],['glaciursa',2],['blazewing',2],['frostfox',2],['auroraowl',2],['sunscale',2]];
  let raidMode = false, raidT = [];
  function raidWords(){ const w = Math.max(3, typingSpeed()); return Math.max(8, Math.min(120, Math.round(140 / (4.1*12/w + 1.05)))); }
  function raidFighter(){ return {kind:'critter', id:RAID_ID, name:P.name, max:30 + raidWords(), power:1}; }
  /* Holiday boss lineup (Dec 25): a named boss each day from Dec 26 to Jan 1 (New York date, the same on both computers),
     in clay pictures of their own (cr_rb_{id}-2; the attributes below draw them if a picture can't load). Beating one wins
     its trophy, kept in p.raidTro; a trophy can only be won on its own day. Other days use the giant critter rotation. */
  const RAID_LINEUP = [['12-26','icedragon'],['12-27','basilisk'],['12-28','lavagolem'],['12-29','kraken'],['12-30','shadowowl'],['12-31','fwphoenix'],['01-01','nydragon']];
  const RAID_BOSS_ART = {
    icedragon:{name:'Ice Dragon', a:{shape:'tall',c:'#8FD3FF',b:'#E6F7FF',ears:'horns',wings:'bat',tail:'spike',feet:1,mouth:'fang',pat:'stars',pc:'#FFFFFF',gem:'#FFFFFF',claws:1,crown:1}},
    basilisk:{name:'Basilisk', a:{shape:'long',c:'#3FA34D',b:'#C8F2B0',pat:'stripes',pc:'#2B7A36',tail:'spike',feet:1,ears:'crest',mouth:'fang',eyes:'sparkle',crown:1,gem:'#FFD43B'}},
    lavagolem:{name:'Lava Golem', a:{shape:'tall',c:'#6A5560',b:'#9C8790',pat:'spots',pc:'#FF7A2E',gem:'#FF922B',claws:1,feet:1,mouth:'fang'}},
    kraken:{name:'Storm Kraken', a:{shape:'blob',c:'#4C5FD6',b:'#D6DDFF',pat:'spots',pc:'#2F3FA8',ears:'fin',gem:'#FFE066',eyes:'sparkle',crown:1}},
    shadowowl:{name:'Shadow Owl', a:{shape:'tall',c:'#5B4A8F',b:'#C9BCF2',ears:'crest',wings:'feather',mouth:'beak',gem:'#B6F36A',pat:'stars',pc:'#E9E3FF',feet:1,eyes:'sparkle'}},
    fwphoenix:{name:'Firework Phoenix', a:{shape:'tall',c:'#FF4F86',b:'#FFE0EC',ears:'crest',wings:'feather',tail:'flame',mouth:'beak',feet:1,eyes:'sparkle',pat:'stars',pc:'#FFE27A',gem:'#FFD43B'}},
    nydragon:{name:'New Year Dragon', a:{shape:'tall',c:'#FFC83D',b:'#FFF3BF',ears:'horns',wings:'bat',tail:'spike',feet:1,mouth:'fang',pat:'stars',pc:'#FF5C6C',gem:'#FF5C6C',claws:1,crown:1,eyes:'sparkle'}}
  };
  const raidDay = () => { try{ return typeof etToday === 'function' ? etToday() : dayStr(); }catch(e){ return dayStr(); } };
  const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  const mdLabel = md => MON[+md.slice(0, 2) - 1] + ' ' + (+md.slice(3));
  function lineupBoss(id){ const B = RAID_BOSS_ART[id]; return {id, c:{id:'rb_'+id, name:B.name, stage:2, rare:4, a:B.a}, name:B.name}; }
  function lineupToday(){ const md = raidDay().slice(5), x = RAID_LINEUP.find(r => r[0] === md); return x ? lineupBoss(x[1]) : null; }
  // where today sits in the lineup: before it (-1), on day i, or after it (8)
  function lineupIndex(){ const md = raidDay().slice(5), i = RAID_LINEUP.findIndex(r => r[0] === md); if(i >= 0) return i; return md.slice(0, 2) === '12' ? -1 : 7; }
  function trophyShelf(){
    const now = lineupIndex(), T = P.raidTro || {};
    if(now < 0 && !Object.keys(T).length) return '';
    return `<div class="card rtroshelf"><h3>🏆 Holiday raid trophies <small>${Object.keys(T).length}/${RAID_LINEUP.length}</small></h3><p class="note">A new boss each day until New Year's Day. Beat it with a friend to win its trophy. Each one can only be won on its own day!</p>
      <div class="rtros">${RAID_LINEUP.map(([md, id], i) => { const b = lineupBoss(id), got = !!T[id], today = i === now, gone = !got && i < now;
        return `<div class="rtro${got ? ' got' : ''}${today ? ' today' : ''}${gone ? ' gone' : ''}"><div class="rtroart">${critterSVG(b.c, got || today ? 'cr' : 'cr sil')}</div><div class="rtrobase"></div><b>${got || today || gone ? esc(b.name) : '???'}</b><small>${today ? 'Today!' : got ? 'Won' : gone ? 'Missed' : mdLabel(md)}</small></div>`; }).join('')}</div></div>`;
  }
  function raidBoss(){
    const lb = lineupToday(); if(lb) return lb;
    const list = RAID_BOSSES.filter(([id]) => critterById(id));
    const n = [...dayStr()].reduce((a, ch) => a + ch.charCodeAt(0), 0);
    const [id, f] = list[n % list.length], c = critterForm(critterById(id), f);
    return {c, name:'Giant ' + c.name};
  }
  const raidHP = (a, b) => Math.max(30, Math.round(.7 * (Math.max(0, a - 30) + Math.max(0, b - 30)))) * RAID_HIT;
  const mateArt = () => `<span class="raidmate">🛡️</span>`;
  window.__raidTest = {raidWords, raidFighter, raidBoss, raidHP};

  SCREENS.raid = () => {
    currentScreen = 'raid';
    battle = null; raidMode = true;
    if(!LIVE_OK){
      app.innerHTML = topbar() + `<div class="main wrap"><div class="card" style="max-width:620px;margin:20px auto;padding:22px;text-align:center"><h2>Team Raid</h2><p>Team raids work at <b>play.nikhilharsh.com</b>.</p></div></div>`;
      return;
    }
    renderRaidLobby('Finding your team...');
    connect();
    if(ws && ws.readyState === 1) sendHello();
    cleanups.push(() => { raidMode = false; if(!battle) disconnect(); });
  };
  function renderRaidLobby(status){
    if(currentScreen !== 'raid') return;
    const others = lobby.filter(p => p.id !== myId && p.fighter && p.fighter.id === RAID_ID);
    const B = raidBoss(), R = P.games.raid || {plays:0, wins:0};
    app.innerHTML = topbar() + `<div class="main wrap"><div class="raidlobby">
      <div class="card raidhead"><div class="raidboss">${critterSVG(B.c, 'cr')}</div><div class="raidtxt">
        <h2>Team Raid</h2>
        <p>Today's boss is <b>${esc(B.name)}</b>! Team up with a friend on another computer. Every word either of you finishes hits the boss. Beat it in 2½ minutes and you <b>both</b> win 30 coins.</p>
        ${B.id && !(P.raidTro || {})[B.id] ? `<p class="note">🏆 Beat it today to win the <b>${esc(B.name)} trophy</b>. It's only here today!</p>` : B.id ? `<p class="note">🏆 You won today's <b>${esc(B.name)} trophy</b>! Raid again for coins.</p>` : ''}
        ${R.wins ? `<p class="note">Bosses you've beaten: <b>${R.wins}</b></p>` : ''}
        ${status ? `<p class="note">${status}</p>` : ''}</div></div>
      <div class="card" style="padding:14px 18px"><h3 style="font-family:var(--display);font-size:22px;margin:0 0 8px">Ready to raid ${others.length ? `(${others.length})` : ''}</h3>
        ${others.length ? `<div class="pickpartner" style="justify-content:flex-start">${others.map(p => `<button class="pp" data-act="rinv" data-id="${esc(p.id)}" ${p.busy?'disabled style="opacity:.5"':''}>${mateArt()}<b>${esc(p.name)}</b><small>${p.busy ? 'In a raid' : 'Tap to team up'}</small></button>`).join('')}</div>`
          : `<p class="note" style="margin:0">Nobody is ready yet. Ask your teammate to open <b>Team Raid</b> on their computer. Stay on this screen and their name will show up here.</p>`}
      </div>${trophyShelf()}</div></div>`;
    SCR.rinv = b => {
      const p = lobby.find(x => x.id === b.dataset.id); if(!p || p.busy) return;
      pending = p.id; send({t:'challenge', to:p.id}); sfx('key');
      openModal(`<h2>Waiting...</h2><div class="caughtrow"><div class="cc">${mateArt()}<b>${esc(p.name)}</b></div></div><p>Asking <b>${esc(p.name)}</b> to team up.</p><div class="acts"><button class="btn" data-m="cancel" data-default>Cancel</button></div>`,
        {cancel:()=>{ closeModal(); send({t:'cancel', to:p.id}); pending = null; renderRaidLobby(); }});
    };
  }
  function raidAsked(m){
    sfx('pet'); say(`${m.name} wants to team up!`);
    const B = raidBoss();
    openModal(`<h2>Team up?</h2><div class="caughtrow"><div class="cc">${mateArt()}<b>${esc(m.name)}</b></div><div class="cc raidmini">${critterSVG(B.c, 'cr')}<b>${esc(B.name)}</b></div></div><p><b>${esc(m.name)}</b> wants to beat <b>${esc(B.name)}</b> with you!</p>
      <div class="acts"><button class="btn" data-m="no">Not now</button><button class="btn big grass" data-m="yes" data-default>Let's raid!</button></div>`,
      {no:()=>{ closeModal(); send({t:'decline', from:m.from}); renderRaidLobby(); }, yes:()=>{ closeModal(); send({t:'accept', from:m.from}); renderRaidLobby('Starting...'); }});
  }
  function raidStart(m){
    const me = m.you, mate = m.foe, B = raidBoss(), hp = raidHP(me.max, mate.max);
    battle = {raid:true, me, mate, boss:B, hp, max:hp, mine:0, theirs:0, over:false, keys:0, firstOK:0, chars:0, clean:0, words:0, start:Date.now()};
    const pet = activePet();
    app.innerHTML = topbar() + `<div class="main wrap fit"><div class="typing"><div class="card game-area raidarena">
      <div class="raidtop"><b>${esc(B.name)}</b><div class="hp bosshp"><i id="hpBoss"></i></div><div class="raidclock"><i id="raidClock"></i></div></div>
      <div class="bmsg" id="bmsg">Team up with <b>${esc(mate.name)}</b>! Every word you finish hits the boss.</div>
      <div class="raidfield">
        <div class="fighter rme" id="rMe"><div class="fart">${petSVG(pet)}</div><b>${esc(me.name)}</b><small id="rMeN">0 hits</small></div>
        <div class="fighter rboss" id="rBoss"><div class="fart">${critterSVG(B.c, 'cr')}</div></div>
        <div class="fighter rmate" id="rMate"><div class="fart">${mateArt()}</div><b>${esc(mate.name)}</b><small id="rMateN">0 hits</small></div>
      </div></div></div></div>`;
    $('.typing').insertAdjacentHTML('beforeend', `<div class="card wordbox"><div class="lbl" id="wlbl">Get ready...</div><div class="line" id="line"></div></div>${keyboardHTML('abcdefghijklmnopqrstuvwxyz ', false)}`);
    requestAnimationFrame(() => layoutDots());
    raidBars();
    say(`Team raid with ${mate.name}! Beat the ${B.name}!`);
    const t0 = Date.now();
    raidT.push(setInterval(() => { const c = $('#raidClock'); if(c) c.style.width = Math.max(0, 100 - (Date.now()-t0)/RAID_MS*100) + '%'; }, 500));
    raidT.push(setInterval(() => { if(battle && battle.raid && !battle.over){ anim('#rBoss', 'stomp'); msg('The boss stomps! Keep typing together!'); } }, 13000));
    cleanups.push(() => { raidT.forEach(clearInterval); raidT = []; if(battle && !battle.over){ send({t:'forfeit'}); battle = null; disconnect(); } });
  }
  function raidBars(){
    const b = battle, el = $('#hpBoss'); if(!b || !el) return;
    el.style.width = Math.max(0, b.hp / b.max * 100) + '%'; el.classList.toggle('low', b.hp / b.max < .3);
    const a = $('#rMeN'), c = $('#rMateN');
    if(a) a.textContent = b.mine + (b.mine === 1 ? ' hit' : ' hits'); if(c) c.textContent = b.theirs + (b.theirs === 1 ? ' hit' : ' hits');
  }
  function raidWord(word){
    if(!battle || battle.over || !$('#line')) return;
    battle.words++;
    $('#wlbl').textContent = `Word ${battle.words}`;
    battle.typer = makeTyper($('#line'), String(word), {
      onWrong: T => { if(T.errAt.size === 1) msg('Oops! Fix it and finish the word.'); },
      onDone: T => {
        keyHandler = null;
        battle.keys += T.keys; battle.firstOK += T.firstOK; battle.chars += T.text.length;
        if(T.errAt.size === 0) battle.clean++;
        send({t:'done', word:T.text, clean:false});   // the server never hurts a teammate; both computers count the hit on the boss
      }
    });
    keyHandler = k => battle && battle.typer && battle.typer.key(k);
  }
  function raidHit(m){
    const b = battle; if(!b || b.over) return;
    const mine = m.by === myId;
    if(mine) b.mine++; else b.theirs++;
    b.hp -= RAID_HIT;
    anim(mine ? '#rMe' : '#rMate', 'lunge'); setTimeout(() => anim('#rBoss', 'hurt'), 200);
    pop('#rBoss', '-' + RAID_HIT, mine ? '' : 'mate');
    if(mine){ sfx('hit'); msg('Hit! Keep going!'); } else { sfx('dig'); msg(`${esc(b.mate.name)} hits the boss!`); }
    raidBars();
    if(b.hp <= 0) raidFinish('win');
  }
  function raidEnd(m){
    if(!battle || battle.over) return;
    raidFinish(m.result === 'dropped' ? 'dropped' : m.result === 'foe-left' ? 'left' : 'away');
  }
  function raidFinish(how){
    const b = battle; if(!b || b.over) return;
    b.over = true; keyHandler = null; try{ kbHighlight(null); }catch(e){}
    raidT.forEach(clearInterval); raidT = [];
    const won = how === 'win';
    if(won) send({t:'forfeit'});   // ends the match on the server so both kids are free again
    P.games.raid = P.games.raid || {plays:0, wins:0};
    if(how !== 'dropped'){ P.games.raid.plays++; if(won) P.games.raid.wins++; }
    P.raidTro = P.raidTro || {}; const tro = won && b.boss.id && !P.raidTro[b.boss.id]; if(tro) P.raidTro[b.boss.id] = Date.now();
    P.stats.keys += b.keys; P.stats.correct += b.firstOK;
    const coins = how === 'dropped' ? 0 : won ? 30 : 8;
    if(coins) addCoins(coins);
    const goal = how === 'dropped' ? null : recordActivity(Date.now() - b.start);
    const bd = checkBadges(); save();
    if(won){ anim('#rBoss', 'beaten'); confetti(); sfx('win'); } else sfx('line');
    const title = won ? 'Boss beaten!' : how === 'away' ? 'The boss got away!' : how === 'left' ? 'Your teammate left' : 'Connection lost';
    const text = won ? `You and <b>${esc(b.mate.name)}</b> beat the <b>${esc(b.boss.name)}</b>! You both get 30 coins.`
      : how === 'away' ? `It had <b>${Math.ceil(b.hp / RAID_HIT)}</b> hits left. Type together again and you'll get it!`
      : how === 'left' ? `<b>${esc(b.mate.name)}</b> left the raid.` : 'The internet dropped. Try again in a moment.';
    say(tro ? `You won the ${b.boss.name} trophy!` : won ? 'You beat the boss together!' : how === 'away' ? 'So close! Try again together!' : '');
    setTimeout(() => {
      if(currentScreen !== 'raid') return;
      openModal(`<h2>${title}</h2><p>${text}</p>
        <div class="stats"><div class="stat"><b>${b.mine}</b><span>your hits</span></div><div class="stat"><b>${b.theirs}</b><span>${esc(b.mate.name)}'s hits</span></div><div class="stat"><b>+${coins}</b><span>coins</span></div></div>
        ${tro ? `<div class="rtrowon"><div class="rtro got"><div class="rtroart">${critterSVG(b.boss.c, 'cr')}</div><div class="rtrobase"></div></div><p>🏆 <b>You both won the ${esc(b.boss.name)} trophy!</b> Find it on your trophy shelf in Team Raid.</p></div>` : ''}
        ${goal ? `<p><b>${goal}</b></p>` : ''}
        <div class="acts"><button class="btn" data-m="home">Home</button><button class="btn big grass" data-m="again" data-default>Raid again</button></div>`,
        {home:()=>{ battle = null; disconnect(); go('home'); }, again:()=>{ closeModal(); battle = null; renderRaidLobby(); sendHello(); }});
      setTimeout(() => badgeToasts(bd), 900);
    }, won ? 1000 : 500);
  }

  /* ---------- home tile ---------- */
  const homeOrig = SCREENS.home;
  SCREENS.home = function(){
    homeOrig.apply(this, arguments);
    const tiles = document.querySelector('.tiles'), anchor = tiles && tiles.querySelector('.battlet');
    if(!tiles) return;
    const t = document.createElement('button');
    t.className = 'tile battlet onlinet'; t.dataset.act = 'online';
    t.style.background = 'linear-gradient(135deg,#FFD0E1,#C9F0FF)';
    t.innerHTML = `<h3>Online Battle</h3><p>Battle other players live</p><span class="art" style="font-size:58px;display:grid;place-items:center">⚔️</span>`;
    if(anchor) anchor.after(t); else tiles.appendChild(t);
    SCR.online = () => go('online');
    const r = document.createElement('button');
    r.className = 'tile raidt'; r.dataset.act = 'raidgo';
    r.style.background = 'linear-gradient(135deg,#FFE3A3,#D9C8FF)';
    r.innerHTML = `<h3>Team Raid</h3><p>Beat a giant boss with a friend</p><span class="art raidtileart">${critterSVG(raidBoss().c, 'cr')}</span>`;
    t.after(r);
    SCR.raidgo = () => go('raid');
  };
})();
