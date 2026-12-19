const { chromium } = require(process.argv[2] + '/node_modules/playwright-core');
const fs = require('fs');
const S = process.argv[2], OUT = S + '/pk/ref';
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox'] });
  const p = await (await b.newContext()).newPage();
  await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' }).catch(()=>{});
  await p.waitForFunction(() => typeof critterSVG === 'function' && typeof CRITTERS === 'object', null, { timeout: 20000 });
  const list = await p.evaluate(async () => {
    const out = [];
    const toPng = (svg, size, bg) => new Promise((ok) => { const img = new Image(); img.onload = () => { const c = document.createElement('canvas'); c.width = c.height = size; const g = c.getContext('2d'); if (bg) { g.fillStyle = bg; g.fillRect(0,0,size,size); } g.drawImage(img, 0, 0, size, size); ok(c.toDataURL('image/png')); }; img.onerror = () => ok(null); setTimeout(() => ok(null), 4000); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); });
    for (const c of CRITTERS) for (let s = 0; s <= c.evo.length; s++) {
      const f = critterForm(c, s);
      const full = critterSVG(f, 'cr');
      const box = document.createElement('div'); box.innerHTML = full; const d = box.firstElementChild; const fullX = new XMLSerializer().serializeToString(d.cloneNode(true));
      [...d.children].forEach(el => { if (!['defs', 'g'].includes(el.tagName)) el.remove(); });
      const body = new XMLSerializer().serializeToString(d);
      out.push({ key: c.id + '-' + s, id: c.id, stage: s, name: f.name, base: c.name, hab: c.hab, fact: c.fact, a: f.a, body: await toPng(body, 320, null), ref: await toPng(fullX.replace(/<ellipse cx="60" cy="112"[^>]*(\/>|><\/ellipse>)/, ''), 512, '#ffffff') });
    }
    return out;
  });
  for (const x of list) { if (!x.body || !x.ref) { console.log('fail', x.key); continue; } fs.writeFileSync(`${OUT}/${x.key}.body.png`, Buffer.from(x.body.split(',')[1], 'base64')); fs.writeFileSync(`${OUT}/${x.key}.ref.png`, Buffer.from(x.ref.split(',')[1], 'base64')); delete x.body; delete x.ref; }
  fs.writeFileSync(S + '/pk/critters.json', JSON.stringify(list, null, 1));
  console.log(list.length, 'forms;', [...new Set(list.map(x=>x.hab))].length, 'habitats');
  await b.close();
})();
