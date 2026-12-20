// Usage: node render.js <start_sec> <end_sec> <out.mp4> [workers]
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');

const [start = 0, end = 43.95, out = 'out/video.mp4', W = 3] = process.argv.slice(2);
const FPS = 30, s = +start, e = +end, workers = +W;
const dir = path.join(__dirname, 'build', 'frames');
fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
const total = Math.round((e - s) * FPS);

(async () => {
  const browser = await chromium.launch();
  const url = 'file://' + path.join(__dirname, process.env.TEMPLATE || 'template.html');
  let next = 0; const t0 = Date.now();
  await Promise.all([...Array(workers)].map(async () => {
    const page = await browser.newPage({ viewport: { width: 1080, height: +(process.env.H || 1920) } });
    await page.goto(url); await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    while (next < total) {
      const i = next++;
      await page.evaluate(t => window.renderFrame(t), s + i / FPS);
      await page.screenshot({ path: path.join(dir, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 93 });
      if (i % 150 === 0) console.log(`frame ${i}/${total}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
  }));
  await browser.close();
  fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(dir, '%05d.jpg'),
    '-ss', String(s), '-t', String(e - s), '-i', path.join(__dirname, 'assets', 'song.wav'),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: 'inherit' });
  console.log('done', out);
})();
