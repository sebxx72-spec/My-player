// Sirf chand frames ki tasveerein banata hai, taake render se pehle design check kar sako.
//
// Usage:  node stills.js 2.5 8 20 38
// Env:    TEMPLATE=template.html  W=1080  H=1080  PREFIX=v1_  PNG=1
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const tpl = process.env.TEMPLATE || 'template.html', pre = process.env.PREFIX || '';
const W = +(process.env.W || 1080), H = +(process.env.H || 1080);
// --- zaroori cheezon ka check: adhoori setup par chup-chaap mat chalo ---
function requireAssets() {
  const need = ['assets/singer_cut.png', 'assets/girl.png'];
  const miss = need.filter(f => !fs.existsSync(path.join(__dirname, f)));
  if (miss.length) {
    console.error('\nRUKO: ye file nahi mili -> ' + miss.join(', ') +
      '\nUser se singer aur larki ki photo maango, phir cutout.py chala kar inhein banao.' +
      '\n  python cutout.py singer.jpg assets/singer_cut.png' +
      '\n  python cutout.py girl.jpg   assets/girl.png\n');
    process.exit(1);
  }
  const ly = fs.readFileSync(path.join(__dirname, 'lyrics.js'), 'utf8');
  const m = ly.match(/singerEn:\s*"([^"]*)"/);
  if (!m || !m[1].trim()) {
    console.error('\nRUKO: lyrics.js mein singerEn khali hai.' +
      '\nUser se watermark ka naam poochho aur wahan likho.\n');
    process.exit(1);
  }
}
requireAssets();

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
