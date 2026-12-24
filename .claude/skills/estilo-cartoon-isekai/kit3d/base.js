// Peças comuns: ruído com semente, materiais de traço, tubo que dobra, texturas pintadas por código.
import * as T from 'three';
export const rnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
export const { lim, rampa, suave, sai, entra, passa, mix } = window.FX;
export const mixV = (a, b, t) => a.map((v, i) => mix(v, b[i], t));

export function tela(w, h, pinta) { const c = document.createElement('canvas'); c.width = w; c.height = h; pinta && pinta(c.getContext('2d'), w, h); return c; }
export function textura(c, cor = true) { const t = new T.CanvasTexture(c); if (cor) t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t; }

/* Degraus de luz: sombra, meio-tom e luz com borda curta. É o que deixa o personagem "pintado" sem virar plástico. */
const deg = (() => { const d = new Uint8Array(64 * 4); for (let i = 0; i < 64; i++) { const u = i / 63, s = a => suave(lim((u - a) / .06)); const v = 118 + 62 * s(.36) + 75 * s(.6); d.set([v, v, v, 255], i * 4); }
  const t = new T.DataTexture(d, 64, 1); t.magFilter = t.minFilter = T.LinearFilter; t.needsUpdate = true; return t; })();
export const toon = (cor, o = {}) => new T.MeshToonMaterial({ color: cor, gradientMap: deg, ...o });

/* Contorno: casco invertido. A espessura cresce com a distância para o traço não sumir longe nem engrossar perto. */
export function contorno(cor = '#2a1a2e', esp = .009) {
  const m = new T.MeshBasicMaterial({ color: cor, side: T.BackSide });
  m.onBeforeCompile = s => { s.uniforms.esp = { value: esp }; s.vertexShader = 'uniform float esp;\n' + s.vertexShader.replace('#include <begin_vertex>',
    'vec4 mvp0 = modelViewMatrix*vec4(position,1.); vec3 transformed = position + normalize(normal)*esp*clamp(-mvp0.z*.36,.35,3.);'); };
  return m;
}
export const TINTA = contorno();
export function comTraco(geo, mat, traco = TINTA) { const g = new T.Group(), a = new T.Mesh(geo, mat); a.castShadow = a.receiveShadow = true; g.add(a); if (traco) g.add(new T.Mesh(geo, traco)); g.malha = a; return g; }

/* TUBO que dobra: braço, perna, rabo, corpo de bicho. pontos = [[x,y,z]...], raios = [r ou [largura, altura]...]. Refaz a malha a cada quadro. */
export class Tubo {
  constructor(mat, { seg = 22, lados = 14, traco = TINTA } = {}) {
    this.S = seg; this.L = lados; const n = (seg + 1) * (lados + 1), g = this.geo = new T.BufferGeometry();
    for (const [k, d] of [['position', 3], ['normal', 3], ['uv', 2]]) g.setAttribute(k, new T.BufferAttribute(new Float32Array(n * d), d));
    const ix = []; for (let i = 0; i < seg; i++) for (let j = 0; j < lados; j++) { const a = i * (lados + 1) + j, b = a + lados + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); } g.setIndex(ix);
    this.obj = comTraco(g, mat, traco); this.obj.children.forEach(m => m.frustumCulled = false);
  }
  mover(pts, raios, cima = V(0, 0, 1), arred = 1) {
    const { S, L, geo } = this, P = geo.attributes.position, N = geo.attributes.normal, U = geo.attributes.uv, c = new T.CatmullRomCurve3(pts.map(p => p.isVector3 ? p : V(...p)), false, 'catmullrom', .5), t = V(), a = V(), b = V(), p = V(), n = V();
    for (let i = 0; i <= S; i++) {
      const u = i / S; c.getPoint(u, p); c.getTangent(u, t); b.crossVectors(t, cima).normalize(); a.crossVectors(b, t).normalize();
      const q = u * (raios.length - 1), k = Math.min(raios.length - 2, Math.floor(q)), w = suave(q - k), r0 = raios[k], r1 = raios[k + 1], e = r => Array.isArray(r) ? r : [r, r];
      const ponta = arred ? Math.sqrt(Math.max(.0004, 1 - Math.pow(lim(1 - Math.min(u, 1 - u) * S / 2.2), 2))) : 1; const rx = mix(e(r0)[0], e(r1)[0], w) * ponta, ry = mix(e(r0)[1], e(r1)[1], w) * ponta;
      const inc = u < .5 ? -1 : 1, pn = arred ? (1 - ponta) * inc * 1.6 : 0;
      for (let j = 0; j <= L; j++) { const h = j / L * Math.PI * 2, x = Math.cos(h), y = Math.sin(h), o = i * (L + 1) + j;
        P.setXYZ(o, p.x + b.x * x * rx + a.x * y * ry, p.y + b.y * x * rx + a.y * y * ry, p.z + b.z * x * rx + a.z * y * ry);
        n.set(b.x * x / rx + a.x * y / ry, b.y * x / rx + a.y * y / ry, b.z * x / rx + a.z * y / ry).normalize().addScaledVector(t, pn).normalize(); N.setXYZ(o, n.x, n.y, n.z); U.setXY(o, j / L, u); }
    }
    P.needsUpdate = N.needsUpdate = U.needsUpdate = true; return this;
  }
}
/* Dois ossos: devolve a junta do meio (cotovelo, joelho). polo = para onde ela dobra. */
export function junta(a, c, l1, l2, polo) {
  const d = V().subVectors(c, a); let D = d.length(); const M = (l1 + l2) * .999; if (D > M) { c.copy(a).addScaledVector(d, M / D); D = M; d.subVectors(c, a); } d.normalize();
  const x = (l1 * l1 - l2 * l2 + D * D) / (2 * D), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)), p = polo.clone().addScaledVector(d, -polo.dot(d)).normalize(); return a.clone().addScaledVector(d, x).addScaledVector(p, h);
}

/* Células esticadas: base da casca de árvore e das rachaduras de brasa. Repete nas bordas. */
export function celulas(w, h, nx, ny, fn, warp = .35) {
  const c = tela(w, h), x = c.getContext('2d'), im = x.createImageData(w, h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    let u = i / w * nx, v = j / h * ny; u += warp * Math.sin(v * Math.PI * 2 / ny * 4 + 1.2 * Math.sin(u * Math.PI * 2 / nx * 2)); let a = 9, b = 9, id = 0; const U = Math.floor(u), W = Math.floor(v);
    for (let q = -1; q < 2; q++) for (let p = -1; p < 2; p++) { const m = (((U + p) % nx) + nx) % nx, n = (((W + q) % ny) + ny) % ny, s = m * 17.3 + n * 91.7, dx = U + p + .15 + .7 * rnd(s) - u, dy = W + q + .15 + .7 * rnd(s + 5) - v, d = dx * dx + dy * dy; if (d < a) { b = a; a = d; id = s; } else if (d < b) b = d; }
    const o = fn(Math.sqrt(b) - Math.sqrt(a), id, i, j), k = (j * w + i) * 4; im.data[k] = o[0]; im.data[k + 1] = o[1]; im.data[k + 2] = o[2]; im.data[k + 3] = 255;
  }
  x.putImageData(im, 0, 0); return c;
}
