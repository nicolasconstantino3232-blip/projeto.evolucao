/* uso: node render_exemplo.cjs saida/ [arquivo.html]   -> saida/00000.png ... e saida/exemplo.mp4 (precisa de playwright e ffmpeg) */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
(async () => {
  const out = path.resolve(process.argv[2] || 'saida'), html = path.resolve(process.argv[3] || path.join(__dirname, '../assets/cena-exemplo.html'));
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  p.on('pageerror', e => { console.error(e.message); process.exitCode = 1; });
  await p.goto('file://' + html + '#parado'); const n = await p.evaluate(() => window.N);
  for (let f = 0; f < n; f++) {
    const u = await p.evaluate(f => { desenhar(f); return document.querySelector('canvas').toDataURL('image/png'); }, f);
    fs.writeFileSync(path.join(out, String(f).padStart(5, '0') + '.png'), Buffer.from(u.split(',')[1], 'base64'));
  }
  await b.close();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '30', '-i', path.join(out, '%05d.png'), '-pix_fmt', 'yuv420p', '-crf', '17', path.join(out, 'exemplo.mp4')]);
  console.log(n, 'quadros em', out);
})();
