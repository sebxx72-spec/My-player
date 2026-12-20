// Usage: TEMPLATE=template2.html PREFIX=v2_ node stills.js 2 8 16 ...  -> out/stills/<PREFIX>t_<sec>.jpg
// Q='?gs=1' se green-screen mode
const { chromium } = require('playwright'); const path = require('path');
const tpl = process.env.TEMPLATE || 'template.html', pre = process.env.PREFIX || '', q = process.env.Q || '';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: +(process.env.H || 1920) } });
  await p.goto('file://' + path.join(__dirname, tpl) + q); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  for (const t of process.argv.slice(2)) {
    await p.evaluate(t => renderFrame(t), +t);
    await p.screenshot({ path: `out/stills/${pre}t_${t}.${process.env.PNG ? 'png' : 'jpg'}`, ...(process.env.PNG ? {} : { type: 'jpeg', quality: 90 }) });
  }
  await b.close();
})();
