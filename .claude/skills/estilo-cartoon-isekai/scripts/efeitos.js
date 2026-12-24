/* Efeitos do estilo, em Canvas 2D puro. Tudo é função do quadro: mesmo k entra, mesma imagem sai.
   k = quadros desde o evento (30 fps). Serve no navegador, em Remotion (canvas + useCurrentFrame) ou em node-canvas.
   As durações vêm do livro de regras; mude-as lá antes de mudar aqui. */
(function (g) {
  const TAU = Math.PI * 2;
  const COR = { creme: '#FFF1D0', amarelo: '#F9C846', laranja: '#F47A1F', vermelho: '#C5361B', brasa: '#5A1E14',
    vinho: '#4A1420', tinta: '#241A22', legenda: '#F5B82E' };
  const rnd = (s) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const lim = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const rampa = (f, a, b) => lim((f - a) / (b - a));
  const suave = (t) => t * t * (3 - 2 * t);
  const sai = (t) => 1 - Math.pow(1 - t, 3);            // rápido e freia: poeira, anel, membro que segue
  const entra = (t) => t * t * t;                       // carrega e dispara: golpe
  const passa = (t) => { const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); }; // passa do ponto e volta
  const mix = (a, b, t) => a + (b - a) * t;

  function silhueta(fig, cor) {
    const c = novo(fig.width, fig.height), x = c.getContext('2d');
    x.drawImage(fig, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = cor; x.fillRect(0, 0, c.width, c.height); return c;
  }
  function novo(w, h) { if (typeof document === 'undefined') return new OffscreenCanvas(w, h); const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }

  /* Reduz uma camada a 3 tons, preservando o traço. tons = [escuro, meio, claro] em [r,g,b]. */
  function posterizar(cv, tons, c1 = 70, c2 = 135) {
    const x = cv.getContext('2d'), d = x.getImageData(0, 0, cv.width, cv.height), p = d.data;
    for (let i = 0; i < p.length; i += 4) {
      const l = .3 * p[i] + .59 * p[i + 1] + .11 * p[i + 2], t = l < c1 ? tons[0] : l < c2 ? tons[1] : tons[2];
      p[i] = t[0]; p[i + 1] = t[1]; p[i + 2] = t[2];
    }
    x.putImageData(d, 0, 0); return cv;
  }

  /* QUADRO DE IMPACTO. fundo e figuras são camadas separadas (figuras com alfa).
     k=0 (e k=1 se longo): fundo vinho, figura creme. Depois: fundo creme-amarelo, figura laranja. Por fim: 50% misturado ao normal.
     Devolve false quando acabou. A legenda e o HUD são desenhados DEPOIS, sem o efeito. variante 'noite' = fundo quase preto. */
  function impacto(ctx, fundo, figuras, k, foco, o = {}) {
    const L = o.longo ? 2 : 1, W = ctx.canvas.width, H = ctx.canvas.height;
    if (k < 0 || k > L + 1) return false;
    const claro = k === L, noite = o.variante === 'noite';
    const tF = claro ? [[244, 138, 44], [250, 212, 130], [255, 240, 205]] : noite ? [[8, 4, 18], [14, 7, 26], [20, 10, 34]] : [[62, 14, 24], [120, 34, 22], [186, 72, 24]];
    const tP = claro ? [[52, 16, 30], [226, 84, 26], [242, 100, 32]] : [[92, 26, 30], [255, 226, 176], [255, 246, 224]];
    const a = novo(W, H), ax = a.getContext('2d'); ax.drawImage(fundo, 0, 0); posterizar(a, tF);
    if (!noite) raios(ax, foco[0], foco[1], claro ? '#5A1E14' : COR.creme, 7 + k);
    const b = novo(W, H); b.getContext('2d').drawImage(figuras, 0, 0); posterizar(b, tP);
    const cont = silhueta(figuras, claro ? COR.creme : COR.brasa), e = W / 180;
    for (let i = 0; i < 8; i++) ax.drawImage(cont, Math.cos(i / 8 * TAU) * e, Math.sin(i / 8 * TAU) * e);
    ax.drawImage(b, 0, 0);
    ctx.save(); ctx.globalAlpha = k === L + 1 ? .5 : 1; ctx.drawImage(a, 0, 0); ctx.restore(); return true;
  }

  function raios(x, cx, cy, cor, semente) {             // traços radiais que nunca tocam o ponto de contato
    const W = x.canvas.width, H = x.canvas.height, R = Math.hypot(W, H); x.fillStyle = cor;
    for (let i = 0; i < 46; i++) {
      const a = (i + rnd(semente + i) * .8) / 46 * TAU, r0 = W * (.42 + .3 * rnd(semente * 3 + i)), w = .004 + .012 * rnd(semente * 5 + i);
      x.beginPath(); x.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0);
      x.lineTo(cx + Math.cos(a - w) * R, cy + Math.sin(a - w) * R); x.lineTo(cx + Math.cos(a + w) * R, cy + Math.sin(a + w) * R); x.fill();
    }
  }

  /* ESTRELA de contato: 8 a 16 espinhos losangulares desiguais, 6 quadros, creme -> pardo. dir enviesa para o lado do golpe. */
  function estrela(x, cx, cy, k, r = 170, o = {}) {
    if (k < 0 || k > 5) return; const n = o.n || 13, t = k / 5, dir = o.dir;
    x.save(); x.translate(cx, cy);
    for (let i = 0; i < n; i++) {
      const a = (i + .5 * rnd(i + 3)) / n * TAU, vies = dir == null ? 1 : .55 + .6 * Math.max(0, Math.cos(a - dir));
      const R = r * vies * (.55 + .6 * rnd(i * 7 + 1)) * (.75 + .35 * sai(t)), r0 = R * .85 * t, m = (r0 + R) / 2, w = r * .05 * (1 - t * .75);
      x.save(); x.rotate(a); x.beginPath(); x.moveTo(r0, 0); x.lineTo(m, -w); x.lineTo(R, 0); x.lineTo(m, w); x.closePath();
      x.fillStyle = k < 2 ? COR.creme : k < 4 ? '#E9C98B' : '#8A5A3C'; x.fill(); x.lineWidth = 2; x.strokeStyle = COR.brasa; x.stroke(); x.restore();
    }
    x.restore();
  }

  /* ANEL de choque no chão: elipse irregular que abre em 6 quadros e afina até sumir. */
  function anel(x, cx, cy, k, r = 300) {
    if (k < 0 || k > 6) return; const t = sai((k + 1) / 7), R = r * t;
    x.save(); x.strokeStyle = COR.creme; x.globalAlpha = 1 - Math.pow(k / 6.5, 3); x.lineWidth = mix(16, 2, k / 6); x.beginPath();
    for (let i = 0; i <= 48; i++) { const a = i / 48 * TAU, q = R * (1 + .05 * (rnd(i % 48) - .5)); x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q * .26); }
    x.stroke(); x.restore();
  }

  /* POEIRA: tufos com contorno macio; nascem rápido, freiam, sobem pouco e somem em ~26 quadros. */
  function poeira(x, cx, cy, k, o = {}) {
    const T = o.T || 26, n = o.n || 12; if (k < 0 || k > T) return; const t = k / T;
    for (let i = 0; i < n; i++) {
      const lado = i % 2 ? 1 : -1, d = (o.abre || 230) * (.25 + .75 * rnd(i + 5)) * sai(t), y = cy - (10 + 60 * rnd(i + 9)) * sai(t), r = (18 + 34 * rnd(i + 2)) * (.5 + .8 * sai(t));
      x.globalAlpha = .75 * (1 - t) * (1 - t * .3);
      x.fillStyle = o.cor || '#A5795A'; bola(x, cx + lado * d, y, r); x.fillStyle = o.luz || '#D2A67C'; bola(x, cx + lado * d - r * .2, y - r * .25, r * .62);
    }
    x.globalAlpha = 1;
  }
  const bola = (x, a, b, r) => { x.beginPath(); x.arc(a, b, r, 0, TAU); x.fill(); };

  /* BRASAS contínuas: losangos alongados na direção do movimento, sobem com balanço; poucas grandes, muitas pequenas. */
  function brasas(x, f, area, n = 26, o = {}) {
    for (let i = 0; i < n; i++) {
      const vida = 38 + 40 * rnd(i), id = Math.floor((f + rnd(i + 50) * vida) / vida), t = ((f + rnd(i + 50) * vida) % vida) / vida, s = i * 13 + id * 7;
      const px = area[0] + area[2] * rnd(s) + 26 * Math.sin(t * 5 + s), py = area[1] + area[3] * (1 - t) - 30 * t, tam = (i % 9 === 0 ? 9 : 3.5) * (1 - t * .6);
      x.save(); x.translate(px, py); x.rotate(-Math.PI / 2 + .5 * Math.cos(t * 5 + s)); x.globalAlpha = Math.sin(Math.PI * lim(t * 1.05)) * (o.alfa || 1);
      x.fillStyle = t < .35 ? COR.amarelo : t < .7 ? COR.laranja : COR.vermelho; x.beginPath(); x.moveTo(tam * 2.4, 0); x.lineTo(0, tam * .7); x.lineTo(-tam * 1.6, 0); x.lineTo(0, -tam * .7); x.fill(); x.restore();
    }
    x.globalAlpha = 1;
  }

  /* CHAMA desenhada: 3 camadas concêntricas (vermelho, laranja, creme), línguas pontudas, forma nova a cada quadro.
     vx inclina para trás de quem corre. */
  function chama(x, cx, cy, larg, alt, f, vx = 0) {
    [[1, COR.vermelho], [.78, COR.laranja], [.52, COR.amarelo], [.28, COR.creme]].forEach(([e, cor], c) => {
      const n = 5; x.fillStyle = cor; x.beginPath(); x.moveTo(cx - larg / 2 * e, cy);
      for (let i = 0; i < n; i++) {
        const u = (i + .5) / n - .5, h = alt * e * (1 - Math.abs(u) * 1.1) * (.72 + .38 * Math.sin(f * .55 + i * 2.1 + c * .4) * Math.cos(f * .23 + i)), px = cx + u * larg * e;
        x.quadraticCurveTo(px - larg * e * .13, cy - h * .45, px - vx * h * .7 + 8 * Math.sin(f * .4 + i), cy - h);
        x.quadraticCurveTo(px + larg * e * .06, cy - h * .5, px + larg * e / n * .5, cy - alt * e * .12);
      }
      x.lineTo(cx + larg / 2 * e, cy); x.quadraticCurveTo(cx, cy + alt * .12 * e, cx - larg / 2 * e, cy); x.fill();
    });
  }
  /* Luz da chama: nunca constante. Some com 'screen'/'lighter' sobre chão, tronco e pele. */
  const tremeluz = (f) => .86 + .09 * Math.sin(f * .7) + .05 * Math.sin(f * 1.9 + 1);
  function luz(x, cx, cy, r, f, cor = '255,132,44', forca = .55) {
    const q = x.createRadialGradient(cx, cy, 0, cx, cy, r), a = forca * tremeluz(f); q.addColorStop(0, `rgba(${cor},${a})`); q.addColorStop(1, `rgba(${cor},0)`);
    x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = q; x.fillRect(cx - r, cy - r, 2 * r, 2 * r); x.restore();
  }

  /* TREMOR: 1 quadro inteiro borrado no contato, depois oscilação que morre em ~7 quadros. */
  const tremor = (k, forca = 16) => k < 0 || k > 7 ? [0, 0, 0] : [forca * Math.cos(k * 2.6) * Math.pow(.6, k), forca * .7 * Math.sin(k * 3.1) * Math.pow(.6, k), k === 0 ? 6 : 0];

  /* PAINEL que abre: 5 quadros de linha, 4 de altura, 4 de texto. Para fechar, passe k ao contrário. */
  function painel(x, px, py, w, h, k, conteudo) {
    if (k <= 0) return; const a = suave(rampa(k, 0, 5)), b = suave(rampa(k, 5, 9)), t = rampa(k, 9, 13), H = Math.max(3, h * b), y = py + (h - H) / 2, X = px + w * (1 - a) / 2;
    x.save(); x.fillStyle = b ? 'rgba(20,26,46,.82)' : COR.creme; ret(x, X, y, w * a, H, Math.min(12, H / 2)); x.fill();
    x.lineWidth = 2; x.strokeStyle = t < 1 ? 'rgba(255,236,190,.9)' : 'rgba(150,170,210,.6)'; x.stroke(); if (t > 0) { x.globalAlpha = t; conteudo && conteudo(x, px, py, w, h); } x.restore();
  }
  function ret(x, a, b, w, h, r) { x.beginPath(); x.moveTo(a + r, b); x.arcTo(a + w, b, a + w, b + h, r); x.arcTo(a + w, b + h, a, b + h, r); x.arcTo(a, b + h, a, b, r); x.arcTo(a, b, a + w, b, r); x.closePath(); }

  /* BARRA de vida: branco no quadro do dano, o fantasma claro desce em 12 quadros. */
  function barra(x, px, py, w, h, de, para, k, cor = '#E8485A') {
    x.fillStyle = '#10131F'; ret(x, px, py, w, h, h / 2); x.fill(); const v = k < 0 ? de : para, fan = k < 0 ? de : mix(de, para, suave(rampa(k, 6, 18)));
    if (fan > .02) { x.fillStyle = '#FFE9E0'; ret(x, px, py, w * fan, h, h / 2); x.fill(); } if (v > .02) { x.fillStyle = k >= 0 && k < 2 ? '#FFF' : cor; ret(x, px, py, w * v, h, h / 2); x.fill(); }
  }

  /* LEGENDA: caixa alta condensada, 1 linha, palavra-chave âmbar entre *asteriscos*, some e entra em 1 a 2 quadros, sem quique. */
  function legenda(x, txt, k, y, o = {}) {
    if (k < 0) return; const W = x.canvas.width, tam = o.tam || W * .078; x.save(); x.globalAlpha = lim((k + 1) / 2);
    x.font = `700 ${tam}px "Roboto Condensed","Oswald","Arial Narrow",sans-serif`; x.textBaseline = 'middle'; x.lineJoin = 'round';
    const ps = txt.toUpperCase().split('*').map((s, i) => [s, i % 2]), tot = ps.reduce((a, [s]) => a + x.measureText(s).width, 0), esc = Math.min(1, W * .86 / tot);
    x.translate(W / 2 - tot * esc / 2, y); x.scale(esc, esc); let p = 0;
    for (const passo of [0, 1]) { p = 0; for (const [s, amb] of ps) { if (!passo) { x.strokeStyle = 'rgba(20,14,18,.92)'; x.lineWidth = tam * .2; x.strokeText(s, p, tam * .04); } else { x.fillStyle = amb ? COR.legenda : '#FFF'; x.fillText(s, p, 0); } p += x.measureText(s).width; } }
    x.restore();
  }

  g.FX = { COR, rnd, lim, rampa, suave, sai, entra, passa, mix, novo, posterizar, impacto, raios, estrela, anel, poeira, brasas, chama, luz, tremeluz, tremor, painel, ret, barra, legenda, TAU };
})(typeof globalThis !== 'undefined' ? globalThis : this);
