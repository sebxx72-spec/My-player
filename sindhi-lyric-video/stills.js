// Usage: node stills.js 2 8 16 ...  -> out/stills/t_<sec>.jpg
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'template.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  for (const t of process.argv.slice(2)) { await p.evaluate(t => renderFrame(t), +t); await p.screenshot({ path: `out/stills/t_${t}.jpg`, type: 'jpeg', quality: 90 }); }
  await b.close();
})();
