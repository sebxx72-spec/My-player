// Sirf chand frames ki tasveerein banata hai, taake render se pehle design check kar sako.
//
// Usage:  node stills.js 2.5 8 20 38
// Env:    TEMPLATE=template.html  W=1080  H=1080  PREFIX=v1_  PNG=1
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const tpl = process.env.TEMPLATE || 'template.html', pre = process.env.PREFIX || '';
const W = +(process.env.W || 1080), H = +(process.env.H || 1080);
(async () => {
  fs.mkdirSync(path.join(__dirname, 'out/stills'), { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto('file://' + path.join(__dirname, tpl));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  for (const t of process.argv.slice(2)) {
    await p.evaluate(t => renderFrame(t), +t);
    const f = path.join(__dirname, `out/stills/${pre}t_${t}.${process.env.PNG ? 'png' : 'jpg'}`);
    await p.screenshot({ path: f, ...(process.env.PNG ? {} : { type: 'jpeg', quality: 90 }) });
    console.log(f);
  }
  await b.close();
})();
