/* uso: node render.cjs saida/ [--quadros 0,40,254] [--de 0 --ate 390] [--w 720]
   Precisa de: npm i three (nesta pasta ou acima, ou THREE_DIR=/caminho/three/build), playwright com Chromium e ffmpeg. */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http');
const A = process.argv.slice(2), op = (n, d) => { const i = A.indexOf('--' + n); return i < 0 ? d : A[i + 1]; }, out = path.resolve(A[0] || 'saida'), raiz = path.resolve(__dirname, '..');
const TD = process.env.THREE_DIR || path.join(path.dirname(require.resolve('three', { paths: [__dirname, process.cwd()] })), '.');
const TIPO = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), base = u.startsWith('/three/') ? TD : raiz, p = path.join(base, u.startsWith('/three/') ? u.slice(7) : u); if (!p.startsWith(base) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TIPO[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
srv.listen(0, '127.0.0.1', async () => {
  fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); let erro = 0;
  p.on('pageerror', e => { console.error('ERRO', e.message); erro = 1; }); p.on('console', m => m.type() === 'error' && console.error(m.text().slice(0, 600)));
  await p.goto(`http://127.0.0.1:${srv.address().port}/kit3d/index.html?parado&w=${op('w', 720)}`); await p.waitForFunction('window.pronto', null, { timeout: 120000 }).catch(() => erro = 1);
  if (!erro) { const N = await p.evaluate('N'), Q = op('quadros') ? op('quadros').split(',').map(Number) : [...Array(Math.min(N, +op('ate', N)) - +op('de', 0)).keys()].map(i => i + +op('de', 0)), t0 = Date.now();
    for (const f of Q) { const d = await p.evaluate(f => { desenhar(f); return document.getElementById('c').toDataURL('image/jpeg', .96); }, f); fs.writeFileSync(path.join(out, String(f).padStart(5, '0') + '.jpg'), Buffer.from(d.split(',')[1], 'base64')); } console.log(Q.length, 'quadros,', ((Date.now() - t0) / 1000 / Q.length).toFixed(2), 's cada'); }
  await b.close(); srv.close(); process.exit(erro);
});
