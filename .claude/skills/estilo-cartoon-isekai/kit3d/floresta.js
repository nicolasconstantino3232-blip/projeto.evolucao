// FLORESTA AZUL (regras C1 a C10): coníferas que saem pelo topo, casca em placas, raízes com musgo, chão de folhas soltas, névoa em fileiras.
// O mundo é feito de trechos iguais de 24 m que se emendam: para correr, passe `rola` em metros.
import * as T from 'three';
import { rnd, V, lim, suave, mix, tela, textura, celulas } from './base.js';
export const TRECHO = 24;
const M4 = new T.Matrix4(), Q = new T.Quaternion(), EU = new T.Euler(), COR = new T.Color();

function casca() {
  const cor = celulas(512, 1024, 9, 8, (e, id, i, j) => {
    const sulco = suave(lim(e / .2)), t = .72 + .42 * rnd(id), risco = .88 + .16 * Math.sin(i * .55 + 5 * rnd(id) + 2.2 * Math.sin(j * .021 + id)) * rnd(Math.floor(i / 3) * 3.7 + Math.floor(j / 90)), luz = lim(1 - Math.abs(e - .24) / .1) * .3;
    const v = mix(.17, t * risco + luz, sulco); return [v * 168, v * 118, v * 108];
  });
  const alt = celulas(512, 1024, 9, 8, e => { const v = 255 * suave(lim(e / .2)); return [v, v, v]; });
  const a = textura(cor), b = textura(alt, false); for (const t of [a, b]) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(2, 5); } return [a, b];
}
/* Tronco: cilindro torto com raízes abertas; verdes de musgo entram por cor de vértice. */
function geoTronco(r, s, H = 26) {
  const g = new T.CylinderGeometry(1, 1, H, 40, 60, true), p = g.attributes.position, c = new Float32Array(p.count * 3), nr = 5 + Math.floor(rnd(s) * 3);
  for (let i = 0; i < p.count; i++) {
    const y = p.getY(i) + H / 2, a = Math.atan2(p.getZ(i), p.getX(i)), base = Math.exp(-y * 1.55 / (r + .35)), lob = Math.pow(.5 + .5 * Math.cos(a * nr + s * 9 + Math.sin(a * 2 + s)), 1.6);
    const R = r * (1 - y * .012) * (1 + .035 * Math.sin(a * 3 + y * .6 + s)) + r * base * (.25 + 1.75 * lob);
    p.setXYZ(i, Math.cos(a) * R + .1 * Math.sin(y * .25 + s), y - .25 * base * (1 - lob) - .12, Math.sin(a) * R + .08 * Math.cos(y * .2 + s));
    const m = lim(base * 1.5 - .12 + .34 * (rnd(i * .7) - .5)) * lim(.55 + .6 * Math.sin(a * 2 + s * 3)); c.set([mix(1, .34, m), mix(1, .74, m), mix(1, .2, m)], i * 3);
  }
  const uv = g.attributes.uv, voltas = Math.max(1, Math.round(r / .42)); for (let i = 0; i < uv.count; i++) uv.setX(i, uv.getX(i) * voltas);
  g.setAttribute('color', new T.BufferAttribute(c, 3)); g.computeVertexNormals(); return g;
}
/* Folhas com recorte de verdade e nervura por cor de vértice. */
export function geoFolha(tipo) {
  const n = 22, pt = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; let r = tipo === 0 ? .62 + .38 * Math.pow(Math.abs(Math.cos(a * 2.5)), .7) * (i % 2 ? .82 : 1.05) : tipo === 1 ? .95 : .8 + .16 * Math.cos(a * 8); const w = tipo ? .46 : .95; pt.push([Math.cos(a) * r, Math.sin(a) * r * w * (tipo ? 1 - .35 * Math.cos(a) : 1)]); }
  const P = [], C = [], z = (x, y) => .16 * Math.abs(y) + .12 * x * x; const pos = (x, y) => P.push(x, z(x, y), y);
  for (let i = 0; i < n; i++) { const a = pt[i], b = pt[(i + 1) % n], sx = .5 * (a[0] + b[0]) * .55; pos(sx, 0); pos(b[0], b[1]); pos(a[0], a[1]); C.push(.5, .5, .5, 1.06, 1.06, 1.06, .95, .95, .95); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); return g;
}
function juntar(gs) { const P = [], N = [], C = []; for (const [g, m, cor] of gs) { const q = g.clone().applyMatrix4(m), p = q.attributes.position, c = q.attributes.color, n = q.attributes.normal, ix = q.index; for (let i = 0; i < (ix ? ix.count : p.count); i++) { const k = ix ? ix.getX(i) : i; P.push(p.getX(k), p.getY(k), p.getZ(k)); N.push(n.getX(k), n.getY(k), n.getZ(k)); const f = c ? c.getX(k) : 1; C.push(cor[0] * f, cor[1] * f, cor[2] * f); } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); return g; }
const m4 = (x, y, z, rx, ry, rz, s, sy = s, sz = s) => new T.Matrix4().compose(V(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), V(s, sy, sz));
const lin = h => { COR.set(h); return [COR.r, COR.g, COR.b]; };

/* Ramo: leque chato e caído de folhinhas verde-limão (C4). */
function geoRamo(s) { const L = [], f = geoFolha(1), v = ['#3f6a2a', '#5f8a30', '#86a83a', '#a9bf48'].map(lin); const g = new T.CylinderGeometry(.008, .022, 1.9, 5); L.push([g, m4(.95, -.09, 0, 0, 0, -1.66, 1), lin('#3a2a26')]);
  for (let i = 0; i < 13; i++) for (const l of [-1, 1]) { const u = .22 + i / 13 * 1.7, c = .62 * Math.sin(Math.min(1, (i + 2) / 8) * 1.57) * (1 - i / 17); for (let k = 0; k < 6; k++) { const d = c * (k + .7) / 6; L.push([f, m4(u + d * .55, -.05 * u * u - d * .28 + .03 * rnd(i + k + s), l * d, 1.1 * (rnd(k * i + s) - .5), -l * (.2 + 1.1 * rnd(i * 3 + k)), -.25 - .7 * rnd(k + s + i), .07 + .06 * rnd(i + k * 5 + s)), v[Math.floor(rnd(i * 7 + k + l + s) * 4)]]); } }
  return juntar(L); }
function geoSamambaia() { const L = [], f = geoFolha(1), v = ['#23502c', '#356b30', '#558a35'].map(lin); for (let r = 0; r < 9; r++) { const a = r / 9 * 6.28 + .3 * rnd(r), W = new T.Matrix4().makeRotationY(a); for (let i = 1; i < 15; i++) for (const l of [-1, 1]) { const u = i / 15, x = .85 * u, y = .75 * Math.sin(u * 2.1) * (.8 + .3 * rnd(r)), w = .17 * Math.sin(Math.min(1, u * 4) * 1.57) * (1.1 - u); L.push([f, W.clone().multiply(m4(x, y, l * w * .8, .15 * l, -l * 1.25, .2 - u * .7, Math.max(.02, w * .75), .05, Math.max(.02, w * .5))), v[(r + i) % 3]]); } } return juntar(L); }

export function criarFloresta(cena, { semente = 1, troncos = [], limpo = 2.1 } = {}) {
  const [mapa, relevo] = casca(), mt = new T.MeshStandardMaterial({ map: mapa, bumpMap: relevo, bumpScale: 5, roughness: .95, vertexColors: true });
  const folhaM = new T.MeshStandardMaterial({ vertexColors: true, side: T.DoubleSide, roughness: .75 }), verde = new T.MeshStandardMaterial({ vertexColors: true, side: T.DoubleSide, roughness: .8, emissive: '#1d3a12', emissiveIntensity: .5 });
  const T1 = [0, 1, 2, 3, 4].map(i => geoTronco(.42 + .1 * i, i * 3.1 + semente)), ramos = [0, 1, 2].map(geoRamo), sam = geoSamambaia(), gF = [0, 1, 2].map(geoFolha), pedraG = new T.IcosahedronGeometry(1, 3), galhoG = new T.CylinderGeometry(.012, .05, 1, 6);
  { const p = pedraG.attributes.position; for (let i = 0; i < p.count; i++) { const v = V().fromBufferAttribute(p, i), k = 1 + .16 * Math.sin(v.x * 4 + 1) * Math.cos(v.z * 3 + v.y * 5); p.setXYZ(i, v.x * k, v.y * k * .62, v.z * k); } pedraG.computeVertexNormals(); }
  const pedraM = new T.MeshStandardMaterial({ color: '#4c5570', roughness: .9 }), galhoM = new T.MeshStandardMaterial({ color: '#4a3530', roughness: 1 });
  // chão pintado por baixo das folhas soltas
  const chaoT = textura(tela(1024, 1024, (x, w) => { x.fillStyle = '#2a1814'; x.fillRect(0, 0, w, w); const c = ['#6e2f18', '#8f431d', '#4a2a1a', '#7d5526', '#5c3a20', '#a35a24']; for (let i = 0; i < 5200; i++) { const a = rnd(i) * w, b = rnd(i + .37) * w, t = 9 + 13 * rnd(i + 3); for (const ox of [-w, 0, w]) for (const oy of [-w, 0, w]) { if (a + ox < -30 || a + ox > w + 30 || b + oy < -30 || b + oy > w + 30) continue; x.save(); x.translate(a + ox, b + oy); x.rotate(rnd(i + 9) * 7); x.globalAlpha = .55 + .45 * i / 5200; x.fillStyle = c[i % 6]; x.beginPath(); x.moveTo(-t, 0); x.quadraticCurveTo(0, -t * .8, t, 0); x.quadraticCurveTo(0, t * .8, -t, 0); x.fill(); x.strokeStyle = 'rgba(20,8,8,.6)'; x.lineWidth = 1.5; x.stroke(); x.restore(); } } })); chaoT.wrapS = chaoT.wrapT = T.RepeatWrapping; chaoT.repeat.set(12, 6);
  const trecho = new T.Group(), alvo = (o) => { o.castShadow = o.receiveShadow = true; trecho.add(o); return o; };
  const chaoG = new T.PlaneGeometry(48, TRECHO, 96, 48); chaoG.rotateX(-Math.PI / 2); const alturaChao = (x, z) => { const l = Math.max(0, Math.abs(x) - 1.8); return .05 * l + .11 * Math.sin(x * .9 + 2) * Math.cos(z * Math.PI * 2 / TRECHO * 3) * lim(l) + .03 * l * Math.sin(z * Math.PI * 2 / TRECHO * 2 + x * .4); };
  { const p = chaoG.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, alturaChao(p.getX(i), p.getZ(i))); chaoG.computeVertexNormals(); }
  const chao = new T.Mesh(chaoG, new T.MeshStandardMaterial({ map: chaoT, roughness: 1 })); chao.receiveShadow = true; trecho.add(chao);
  // troncos em fileiras irregulares, corredor livre no meio
  const pos = []; for (let i = 0; i < 46; i++) { const x = (rnd(i * 2.3 + semente) - .5) * 30, z = (rnd(i * 5.1 + semente) - .5) * TRECHO; if (Math.abs(x) < limpo + .3 || pos.some(p => Math.hypot(p[0] - x, p[1] - z) < 2.1)) continue; pos.push([x, z, i]); }
  for (const [x, z, i] of pos) { const m = alvo(new T.Mesh(T1[i % 5], mt)); m.position.set(x, alturaChao(x, z), z); m.rotation.y = rnd(i) * 6; m.rotation.z = .05 * (rnd(i + 7) - .5);
    for (let k = 0; k < 3; k++) { const a = rnd(i * 9 + k) * 6.28, y = 1.6 + 6 * rnd(i + k * 3), g = alvo(new T.Mesh(galhoG, galhoM)); g.position.set(x + Math.cos(a) * .65, y, z + Math.sin(a) * .65); g.rotation.set(0, -a, -1.1 - .4 * rnd(k)); g.scale.set(1, .5 + .7 * rnd(i + k), 1); } }
  const inst = (geo, mat, n, f) => { const m = new T.InstancedMesh(geo, mat, n); let k = 0; for (let i = 0; i < n; i++) { const o = f(i); if (!o) continue; Q.setFromEuler(EU.set(o.r[0], o.r[1], o.r[2])); m.setMatrixAt(k, M4.compose(V(...o.p), Q, V(o.s, o.sy || o.s, o.s))); if (o.c) m.setColorAt(k, COR.set(o.c)); k++; } m.count = k; m.frustumCulled = false; m.receiveShadow = true; trecho.add(m); return m; };
  const outono = ['#a8481c', '#c9682a', '#7a3318', '#d9973c', '#8a5a2c', '#5b2a1c', '#b5532a', '#9a7a3a', '#6a4630', '#c27a3a'];
  gF.forEach((g, t) => inst(g, folhaM, 5200, i => { const s = i * 3 + t, x = (rnd(s) + rnd(s + .5) - 1) * 11, z = (rnd(s + .21) - .5) * TRECHO; return { p: [x, alturaChao(x, z) + .012 + .035 * rnd(s + 4), z], r: [.5 * (rnd(s + 1) - .5), rnd(s + 2) * 6.28, .5 * (rnd(s + 3) - .5)], s: .045 + .075 * Math.pow(rnd(s + 6), 1.6), c: outono[Math.floor(rnd(s + 7) * 10)] }; }));
  ramos.forEach((g, t) => { const m = inst(g, verde, 90, i => { const p = pos[(i * 3 + t) % pos.length], a = rnd(i + t * 40) * 6.28; if (Math.abs(p[0]) > 9) return null; return { p: [p[0] + Math.cos(a) * .4, 2.1 + 3.6 * rnd(i * 2 + t), p[1] + Math.sin(a) * .4], r: [0, -a, -.1 - .25 * rnd(i)], s: .85 + .8 * rnd(i + 8) }; }); m.castShadow = true; });
  inst(sam, verde, 70, i => { const p = pos[i % pos.length], x = i < 40 ? p[0] + 1.2 * (rnd(i) - .5) * 2 : (rnd(i) > .5 ? 1 : -1) * (limpo + .2 + 4 * rnd(i + 2)), z = i < 40 ? p[1] + .9 + .4 * rnd(i) : (rnd(i + 4) - .5) * TRECHO; return Math.abs(x) < limpo ? null : { p: [x, alturaChao(x, z), z], r: [0, rnd(i) * 6, 0], s: .55 + .55 * rnd(i + 5) }; });
  inst(pedraG, pedraM, 26, i => { const x = (rnd(i + 60) > .5 ? 1 : -1) * (limpo - .2 + 6 * rnd(i + 61)), z = (rnd(i + 62) - .5) * TRECHO; return { p: [x, alturaChao(x, z) + .02, z], r: [0, rnd(i) * 6, 0], s: .08 + .3 * Math.pow(rnd(i + 64), 2), c: ['#8c96b8', '#6d7f6a', '#77738f'][i % 3] }; });
  const mundo = new T.Group(), copias = [0, 1, 2, 3].map(k => { const c = k ? trecho.clone() : trecho; mundo.add(c); return c; }); cena.add(mundo);
  const extras = troncos.map(([x, z, r, s]) => { const m = new T.Mesh(geoTronco(r, s), mt); m.position.set(x, 0, z); m.castShadow = m.receiveShadow = true; cena.add(m); return m; });
  // céu de névoa e fachos
  cena.fog = new T.Fog('#4a679c', 7, 40); const ceu = new T.Mesh(new T.PlaneGeometry(120, 60), new T.MeshBasicMaterial({ fog: false, depthWrite: false, map: textura(tela(8, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#6d92cc'); g.addColorStop(.5, '#587ab4'); g.addColorStop(.8, '#41598c'); g.addColorStop(1, '#2c3a62'); x.fillStyle = g; x.fillRect(0, 0, w, h); })) })); ceu.position.set(0, 10, -52); ceu.renderOrder = -5; cena.add(ceu);
  const fT = textura(tela(64, 256, (x, w, h) => { for (let i = 0; i < w; i++) { const g = x.createLinearGradient(0, 0, 0, h), a = Math.pow(Math.sin(i / (w - 1) * Math.PI), 1.4); g.addColorStop(0, `rgba(190,215,255,${a})`); g.addColorStop(1, 'rgba(190,215,255,0)'); x.fillStyle = g; x.fillRect(i, 0, 1, h); } }));
  const fachos = [0, 1, 2, 3, 4, 5, 6].map(i => { const m = new T.Mesh(new T.PlaneGeometry(1.1 + 1.6 * rnd(i), 17), new T.MeshBasicMaterial({ map: fT, transparent: true, opacity: .2, depthWrite: false, fog: false, blending: T.AdditiveBlending })); m.position.set((i - 3) * 2.6, 6, -8 - 9 * rnd(i + 3)); m.rotation.z = -.3; cena.add(m); return m; });
  return { extras, mundo, altura: alturaChao, mover(rola, f = 0) { copias.forEach((c, k) => c.position.z = ((rola % TRECHO) + TRECHO) % TRECHO + TRECHO * (.25 - k)); fachos.forEach((m, i) => m.material.opacity = .15 + .05 * Math.sin(f * .02 + i * 2)); } };
}
