// Poori video render karta hai: Playwright har frame ka screenshot leta hai, phir ffmpeg audio jodta hai.
//
// Usage:  node render.js <start_sec> <end_sec> <out.mp4> [workers]
// Env:    TEMPLATE=template.html  W=1080  H=1080  FPS=30  AUDIO=assets/song.wav
//
// Misal:  node render.js 0 43.95 out/video.mp4 3
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');

// end na diya ho to lyrics.js ki duration istemal hoti hai (pehle 30 s par kat jata tha)
const DUR = +(fs.readFileSync(path.join(__dirname, 'lyrics.js'), 'utf8').match(/duration:\s*([\d.]+)/) || [0, 30])[1];
const [start = 0, end = DUR, out = 'out/video.mp4', workersArg = 3] = process.argv.slice(2);
const FPS = +(process.env.FPS || 30), s = +start, e = +end, workers = +workersArg;
const W = +(process.env.W || 1080), H = +(process.env.H || 1080);
const tpl = process.env.TEMPLATE || 'template.html';
const audio = path.resolve(__dirname, process.env.AUDIO || 'assets/song.wav');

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

const dir = path.join(__dirname, 'build', 'frames');
fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
const total = Math.round((e - s) * FPS);

(async () => {
  const browser = await chromium.launch();
  const url = 'file://' + path.join(__dirname, tpl);
  let next = 0; const t0 = Date.now();
  await Promise.all([...Array(workers)].map(async () => {
    const page = await browser.newPage({ viewport: { width: W, height: H } });
    await page.goto(url);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    while (next < total) {
      const i = next++;
      await page.evaluate(t => window.renderFrame(t), s + i / FPS);
      await page.screenshot({ path: path.join(dir, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 93 });
      if (i % 150 === 0) console.log(`frame ${i}/${total}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
  }));
  await browser.close();

  fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
  const args = ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(dir, '%05d.jpg')];
  if (fs.existsSync(audio)) args.push('-ss', String(s), '-t', String(e - s), '-i', audio);
  args.push('-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high');
  if (fs.existsSync(audio)) args.push('-c:a', 'aac', '-b:a', '192k', '-shortest');
  args.push('-movflags', '+faststart', out);
  execFileSync('ffmpeg', args, { stdio: 'inherit' });
  console.log('done', out);
})();
