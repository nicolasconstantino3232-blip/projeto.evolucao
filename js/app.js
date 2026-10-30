/* PROJETO EVOLUÇÃO — aplicação (HTML/CSS/JS puro, dados em LocalStorage) */
'use strict';
(function () {

const STORE_KEY = 'projeto-evolucao:v1';
const VERSION = '1.0.0';
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
const clone = o => JSON.parse(JSON.stringify(o));
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const uid = () => Math.random().toString(36).slice(2, 9);
const pad = n => String(n).padStart(2, '0');
const fmtNum = (n, d = 1) => Number(n).toLocaleString('pt-BR', { maximumFractionDigits: d });

/* Imagem alternativa local (se uma foto não carregar) */
const FALLBACK = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200"><rect width="300" height="200" fill="#1f221e"/>' +
  '<g fill="none" stroke="#c8f53c" stroke-width="8" stroke-linecap="round"><path d="M110 70v60M190 70v60M95 85v30M205 85v30M110 100h80"/></g>' +
  '<text x="150" y="170" fill="#9aa294" font-family="sans-serif" font-size="14" text-anchor="middle">Foto indisponível</text></svg>');
document.addEventListener('error', e => {
  const t = e.target;
  if (t && t.tagName === 'IMG' && !t.dataset.fb) { t.dataset.fb = '1'; t.src = FALLBACK; }
}, true);

const I = {
  check: '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
  swap: '<svg viewBox="0 0 24 24"><path d="M7 4 3 8l4 4M3 8h14M17 20l4-4-4-4M21 16H7"/></svg>',
  play: '<svg viewBox="0 0 24 24"><path d="M7 4.5v15l12-7.5z"/></svg>',
  pause: '<svg viewBox="0 0 24 24"><path d="M8 5v14M16 5v14"/></svg>',
  stop: '<svg viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="2"/></svg>',
  plus: '<svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>',
  minus: '<svg viewBox="0 0 24 24"><path d="M5 12h14"/></svg>',
  trash: '<svg viewBox="0 0 24 24"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg>',
  edit: '<svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/></svg>',
  warn: '<svg viewBox="0 0 24 24"><path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17v.5"/></svg>',
  info: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>',
  run: '<svg viewBox="0 0 24 24"><circle cx="14" cy="4.5" r="2"/><path d="M6 20l3-5 3 2v5M9 15l1.5-6 4 2 3 3M10.5 9 7 10l-2 3"/></svg>',
  drop: '<svg viewBox="0 0 24 24"><path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/></svg>',
  back: '<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>',
  down: '<svg viewBox="0 0 24 24"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg>',
  up: '<svg viewBox="0 0 24 24"><path d="M12 20V8M6 13l6-6 6 6M5 4h14"/></svg>',
  bell: '<svg viewBox="0 0 24 24"><path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/></svg>',
  copy: '<svg viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V4H4v12h4"/></svg>',
  cam: '<svg viewBox="0 0 24 24"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>'
};

/* ================= Datas ================= */
const DOW_KEYS = ['dom', 'seg', 'ter', 'qua', 'qui', 'sex', 'sab'];
const MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
const dkey = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const parseKey = k => { const [y, m, d] = k.split('-').map(Number); return new Date(y, m - 1, d); };
const today = () => dkey(new Date());
const addDays = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
const weekStart = d => { const x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); const w = (x.getDay() + 6) % 7; return addDays(x, -w); };
const weekKeys = d => Array.from({ length: 7 }, (_, i) => dkey(addDays(weekStart(d), i)));
const fmtShort = k => { const d = parseKey(k); return `${pad(d.getDate())}/${pad(d.getMonth() + 1)}`; };
const fmtLong = d => d.toLocaleDateString('pt-BR', { weekday: 'long', day: 'numeric', month: 'long' });
const fmtTop = d => d.toLocaleDateString('pt-BR', { weekday: 'short', day: 'numeric', month: 'short' }).replace(/\./g, '');
/* Dentro de uma moldura (ex.: pré-visualização), downloads podem ser bloqueados */
const EMBED = (() => { try { return window.self !== window.top; } catch (e) { return true; } })();
const fmtTime = s => { s = Math.max(0, Math.round(s)); const m = Math.floor(s / 60); return `${pad(m)}:${pad(s % 60)}`; };
const todayDow = () => DOW_KEYS[new Date().getDay()];

/* ================= Estado ================= */
function defaultState() {
  const plan = {};
  DIAS_TREINO.forEach(d => {
    plan[d] = { exs: ROTINA[d].exercicios.map(k => ({ base: k, atual: k, series: 3, reps: CATALOGO[k].repsLabel || '12' })), cardio: clone(ROTINA[d].cardio) };
  });
  return {
    v: 1,
    profile: { nome: '', idade: 20, altura: 1.80, peso: 93, nivel: 'Iniciante',
      objetivo: 'Melhorar o condicionamento físico, desenvolver força e cuidar do peso de maneira saudável.',
      academia: 'Musculação', disponibilidade: 'Segunda a sexta, até 90 minutos por dia', descanso: 75 },
    plan,
    logs: {},          // logs[data][dia] = { warm, sets:{i:[..]}, done:{i:true}, cardio, fim }
    loads: [],         // { d:data, ex:chave, kg, obs }
    meals: REFEICOES.map(m => ({ id: m.id, nome: m.nome, hora: m.hora, foto: m.foto, fotoCustom: '', opcional: !!m.opcional, alternativa: m.alternativa || '', itens: m.itens.map(i => ({ id: uid(), t: i.t, porcao: i.porcao, alts: i.alts.slice() })) })),
    mealLog: {},       // mealLog[data][idRefeicao] = true
    water: {},         // water[data] = copos
    cardio: { cfg: { aquec: 5, caminhada: 2, trote: 1, ciclos: 5, desaq: 3, soCaminhada: false }, hist: [], ativo: null },
    shop: COMPRAS.map(([nome, qtd, cat]) => ({ id: uid(), nome, qtd, cat, ok: false })),
    body: [],          // { d, peso, cintura, braco, quadril, obs }
    settings: { lembAgua: true, aguaIntervalo: 90, aguaMeta: 8, lembTreino: true, horaTreino: '18:00', notif: false, som: true }
  };
}
let S;
let storageOK = true;
function load() {
  let raw = null;
  try { raw = localStorage.getItem(STORE_KEY); } catch (e) { storageOK = false; }
  const base = defaultState();
  if (!raw) return base;
  try { return merge(base, JSON.parse(raw)); } catch (e) { return base; }
}
function merge(base, saved) {
  const out = Object.assign({}, base, saved);
  ['profile', 'cardio', 'settings'].forEach(k => { out[k] = Object.assign({}, base[k], saved[k] || {}); });
  out.cardio.cfg = Object.assign({}, base.cardio.cfg, (saved.cardio || {}).cfg || {});
  DIAS_TREINO.forEach(d => { if (!out.plan || !out.plan[d]) { out.plan = out.plan || {}; out.plan[d] = base.plan[d]; } });
  return out;
}
let saveTimer = null;
function save(now) {
  clearTimeout(saveTimer);
  const run = () => { try { localStorage.setItem(STORE_KEY, JSON.stringify(S)); storageOK = true; } catch (e) { storageOK = false; } };
  if (now) run(); else saveTimer = setTimeout(run, 150);
}
S = load();
window.addEventListener('pagehide', () => save(true));
document.addEventListener('visibilitychange', () => { if (document.hidden) save(true); });

/* ================= Utilidades de UI ================= */
let toastTimer;
function toast(msg, info) {
  const t = $('#toast'); t.textContent = msg; t.className = 'toast' + (info ? ' info' : ''); t.hidden = false;
  clearTimeout(toastTimer); toastTimer = setTimeout(() => { t.hidden = true; }, 2600);
}
function openSheet(html) { $('#sheetBody').innerHTML = html; $('#sheet').hidden = false; document.body.style.overflow = 'hidden'; }
function closeSheet() { $('#sheet').hidden = true; $('#sheetBody').innerHTML = ''; document.body.style.overflow = ''; }

let audioCtx = null;
function beep(freq = 880, dur = 0.18, times = 1) {
  if (!S.settings.som) return;
  try {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    for (let i = 0; i < times; i++) {
      const o = audioCtx.createOscillator(), g = audioCtx.createGain();
      const t0 = audioCtx.currentTime + i * (dur + 0.08);
      o.frequency.value = freq; o.connect(g); g.connect(audioCtx.destination);
      g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(0.25, t0 + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
      o.start(t0); o.stop(t0 + dur + 0.02);
    }
  } catch (e) { /* sem áudio */ }
}
function buzz(p) { try { navigator.vibrate && navigator.vibrate(p); } catch (e) { } }
function notify(title, body) {
  toast(body ? `${title} — ${body}` : title, true);
  if (!S.settings.notif || !('Notification' in window) || Notification.permission !== 'granted') return;
  try {
    if (navigator.serviceWorker && navigator.serviceWorker.controller) {
      navigator.serviceWorker.ready.then(r => r.showNotification(title, { body, icon: 'icons/icon-192.png', badge: 'icons/icon-192.png' })).catch(() => { });
    } else { new Notification(title, { body, icon: 'icons/icon-192.png' }); }
  } catch (e) { }
}
let wakeLock = null;
async function keepAwake(on) {
  try {
    if (on && 'wakeLock' in navigator && !wakeLock) { wakeLock = await navigator.wakeLock.request('screen'); wakeLock.addEventListener('release', () => { wakeLock = null; }); }
    if (!on && wakeLock) { await wakeLock.release(); wakeLock = null; }
  } catch (e) { wakeLock = null; }
}

/* ================= Treino: lógica ================= */
const exOf = (day, i) => { const e = S.plan[day].exs[i]; return Object.assign({ key: e.atual }, CATALOGO[e.atual] || CATALOGO[e.base], { series: e.series, reps: e.reps, base: e.base }); };
function dayLog(day, date = today(), create) {
  S.logs[date] = S.logs[date] || {};
  if (!S.logs[date][day] && create) S.logs[date][day] = { warm: false, sets: {}, done: {}, cardio: false, fim: null };
  return S.logs[date][day] || { warm: false, sets: {}, done: {}, cardio: false, fim: null };
}
function dayProgress(day, date = today()) {
  const L = dayLog(day, date); const n = S.plan[day].exs.length;
  const doneEx = S.plan[day].exs.filter((_, i) => L.done[i]).length;
  const total = n + 2; const got = doneEx + (L.warm ? 1 : 0) + (L.cardio ? 1 : 0);
  return { pct: Math.round(got / total * 100), doneEx, n, cardio: L.cardio, warm: L.warm, fim: L.fim };
}
function workoutDoneOn(date) {
  const L = S.logs[date]; if (!L) return null;
  for (const d of Object.keys(L)) {
    const p = L[d]; const n = S.plan[d] ? S.plan[d].exs.length : 0;
    const doneEx = Object.values(p.done || {}).filter(Boolean).length;
    if (p.fim || (n && doneEx >= n)) return 'full';
  }
  for (const d of Object.keys(L)) { const p = L[d]; if (Object.values(p.done || {}).some(Boolean) || p.warm) return 'partial'; }
  return null;
}
const cardioOn = date => S.cardio.hist.some(h => h.d === date) || Object.values(S.logs[date] || {}).some(p => p.cardio);
const mealsOn = date => Object.values(S.mealLog[date] || {}).filter(Boolean).length;
function lastLoad(ex, beforeDate) {
  const list = S.loads.filter(l => l.ex === ex && l.kg !== '' && l.kg != null && (!beforeDate || l.d < beforeDate)).sort((a, b) => a.d < b.d ? 1 : -1);
  return list[0] || null;
}
function getLoad(ex, date = today()) { return S.loads.find(l => l.ex === ex && l.d === date) || null; }
function setLoad(ex, field, val) {
  let l = getLoad(ex);
  if (!l) { l = { d: today(), ex, kg: '', obs: '' }; S.loads.push(l); }
  l[field] = field === 'kg' ? (val === '' ? '' : Math.max(0, parseFloat(String(val).replace(',', '.')) || 0)) : val;
  if ((l.kg === '' || l.kg == null) && !l.obs) S.loads = S.loads.filter(x => x !== l);
  save();
}

/* ================= Descanso entre séries ================= */
let rest = null; // { end }
function startRest(sec) {
  rest = { end: Date.now() + (sec || S.profile.descanso || 75) * 1000 };
  $('#restbar').hidden = false; $('#view').classList.add('with-rest'); tickRest();
}
function stopRest(done) {
  rest = null; $('#restbar').hidden = true; $('#view').classList.remove('with-rest');
  if (done) { beep(988, 0.2, 2); buzz([200, 100, 200]); toast('Descanso finalizado. Próxima série!'); }
}
function tickRest() {
  if (!rest) return;
  const left = (rest.end - Date.now()) / 1000;
  if (left <= 0) return stopRest(true);
  $('#restTime').textContent = fmtTime(left);
}

/* ================= Cardio: lógica ================= */
function buildPhases(cfg) {
  const ph = [];
  if (cfg.aquec > 0) ph.push({ tipo: 'aquecimento', nome: 'Aquecimento', min: +cfg.aquec, ritmo: 'caminhada' });
  for (let c = 1; c <= cfg.ciclos; c++) {
    if (cfg.caminhada > 0) ph.push({ tipo: 'caminhada', nome: 'Caminhada', min: +cfg.caminhada, ritmo: 'caminhada', ciclo: c });
    if (cfg.trote > 0) ph.push(cfg.soCaminhada
      ? { tipo: 'caminhada', nome: 'Caminhada rápida', min: +cfg.trote, ritmo: 'caminhada', ciclo: c }
      : { tipo: 'trote', nome: 'Trote leve', min: +cfg.trote, ritmo: 'trote', ciclo: c });
  }
  if (cfg.desaq > 0) ph.push({ tipo: 'desaquecimento', nome: 'Desaquecimento', min: +cfg.desaq, ritmo: 'caminhada' });
  let acc = 0; ph.forEach(p => { p.ini = acc; acc += p.min * 60; p.fim = acc; });
  return ph;
}
const totalSec = ph => ph.length ? ph[ph.length - 1].fim : 0;
const MET = { caminhada: 3.5, trote: 6.0 };
function kcalFor(phases, elapsed) {
  const kg = +S.profile.peso || 70; let k = 0;
  phases.forEach(p => { const s = Math.max(0, Math.min(elapsed, p.fim) - p.ini); k += MET[p.ritmo] * 3.5 * kg / 200 * (s / 60); });
  if (elapsed > totalSec(phases)) k += MET.caminhada * 3.5 * kg / 200 * ((elapsed - totalSec(phases)) / 60);
  return Math.round(k);
}
function cardioElapsed() {
  const a = S.cardio.ativo; if (!a) return 0;
  const now = a.pausadoEm || Date.now();
  return Math.max(0, (now - a.inicio - a.pausaTotal) / 1000);
}
function cardioStart() {
  beep(660, 0.05); // libera o áudio no iPhone
  S.cardio.ativo = { inicio: Date.now(), pausaTotal: 0, pausadoEm: null, fases: buildPhases(S.cardio.cfg), faseIdx: 0, ctx: currentRoute.day || null };
  keepAwake(true); save(true); render(); toast('Cardio iniciado. Bom treino!');
}
function cardioPause() { const a = S.cardio.ativo; if (!a || a.pausadoEm) return; a.pausadoEm = Date.now(); keepAwake(false); save(true); render(); }
function cardioResume() { const a = S.cardio.ativo; if (!a || !a.pausadoEm) return; a.pausaTotal += Date.now() - a.pausadoEm; a.pausadoEm = null; keepAwake(true); save(true); render(); }
function cardioFinish() {
  const a = S.cardio.ativo; if (!a) return;
  const el = cardioElapsed();
  if (el < 30) { S.cardio.ativo = null; keepAwake(false); save(true); render(); toast('Cardio cancelado (menos de 30 s).', true); return; }
  const trote = a.fases.filter(p => p.ritmo === 'trote').reduce((s, p) => s + Math.max(0, Math.min(el, p.fim) - p.ini), 0);
  const entry = { id: uid(), d: today(), ts: Date.now(), dur: Math.round(el), kcal: kcalFor(a.fases, el), trote: Math.round(trote), plano: Math.round(totalSec(a.fases)), completo: el >= totalSec(a.fases) - 5 };
  S.cardio.hist.unshift(entry);
  const day = DIAS_TREINO.includes(todayDow()) ? todayDow() : a.ctx;
  if (day && S.plan[day]) { dayLog(day, today(), true).cardio = true; }
  S.cardio.ativo = null; keepAwake(false); save(true);
  beep(784, 0.15, 3); buzz([150, 80, 150]);
  render(); toast(`Cardio registrado: ${fmtTime(entry.dur)} min`);
}
let lastPhase = -1;
function tickCardio() {
  const a = S.cardio.ativo; if (!a) return;
  const el = cardioElapsed(); const T = totalSec(a.fases);
  let idx = a.fases.findIndex(p => el < p.fim); if (idx < 0) idx = a.fases.length;
  if (idx !== a.faseIdx) {
    a.faseIdx = idx; save();
    if (idx < a.fases.length) { const p = a.fases[idx]; beep(p.ritmo === 'trote' ? 1046 : 740, 0.18, 2); buzz([250]); toast(`Agora: ${p.nome} (${p.min} min)`); }
    else { beep(880, 0.3, 3); buzz([300, 120, 300]); toast('Plano concluído! Toque em Finalizar para salvar.'); }
    if (currentRoute.tab === 'cardio') render();
    return;
  }
  if (currentRoute.tab !== 'cardio') return;
  const ph = a.fases[idx];
  const set = (id, v) => { const e = document.getElementById(id); if (e) e.textContent = v; };
  set('cdPhaseLeft', ph ? fmtTime(ph.fim - el) : '00:00');
  set('cdElapsed', fmtTime(el)); set('cdLeft', fmtTime(Math.max(0, T - el))); set('cdKcal', '≈ ' + kcalFor(a.fases, el));
  $$('#cdTimeline i').forEach((n, i) => { const p = a.fases[i]; const f = Math.max(0, Math.min(1, (el - p.ini) / (p.fim - p.ini))); n.firstChild.style.width = (f * 100) + '%'; });
}

/* ================= Rotas ================= */
let currentRoute = { tab: 'inicio' };
let viewDay = DIAS_TREINO.includes(todayDow()) ? todayDow() : 'seg';
let foodTab = 'refeicoes';
let calMonth = new Date(); calMonth.setDate(1);
let loadEx = null;
const ROUTES = ['inicio', 'treinos', 'cardio', 'alimentacao', 'compras', 'progresso', 'perfil'];
function go(tab, opts = {}) {
  if (tab === 'compras') { foodTab = 'compras'; tab = 'alimentacao'; }
  else if (tab === 'alimentacao' && !opts.keepFood) foodTab = foodTab || 'refeicoes';
  currentRoute = Object.assign({ tab }, opts);
  try { const h = '#' + (tab === 'alimentacao' && foodTab === 'compras' ? 'compras' : tab); if (location.hash !== h) history.replaceState(null, '', h); } catch (e) { }
  render(); window.scrollTo(0, 0);
}
function render() {
  const t = currentRoute.tab;
  $$('.tab').forEach(b => b.classList.toggle('on', b.dataset.tab === t || (t === 'cardio' && b.dataset.tab === 'treinos')));
  const v = $('#view');
  v.innerHTML = ({ inicio: vInicio, treinos: vTreinos, cardio: vCardio, alimentacao: vAlimentacao, progresso: vProgresso, perfil: vPerfil }[t] || vInicio)();
  $('#topDate').textContent = fmtTop(new Date());
  if (t === 'cardio') tickCardio();
}

/* ================= Componentes ================= */
function ring(pct, label) {
  const r = 27, c = 2 * Math.PI * r;
  return `<div class="ring"><svg viewBox="0 0 64 64"><circle class="bg" cx="32" cy="32" r="${r}"/><circle class="fg" cx="32" cy="32" r="${r}" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - pct / 100)}"/></svg><span>${label != null ? label : pct + '%'}</span></div>`;
}
function weekStats() {
  const keys = weekKeys(new Date());
  const treinos = keys.filter(k => workoutDoneOn(k) === 'full').length;
  const presenca = keys.filter(k => workoutDoneOn(k)).length;
  const cardios = S.cardio.hist.filter(h => keys.includes(h.d)).length + keys.filter(k => !S.cardio.hist.some(h => h.d === k) && Object.values(S.logs[k] || {}).some(p => p.cardio)).length;
  const refeicoes = keys.reduce((s, k) => s + mealsOn(k), 0);
  return { treinos, presenca, cardios, refeicoes, keys };
}

/* ================= Tela: Início ================= */
function vInicio() {
  const nome = (S.profile.nome || '').trim();
  const dow = todayDow(); const isTrain = DIAS_TREINO.includes(dow);
  const day = isTrain ? dow : null;
  const ws = weekStats();
  const water = S.water[today()] || 0; const meta = S.settings.aguaMeta || 8;
  const mealsToday = mealsOn(today()); const mealsTotal = S.meals.filter(m => !m.opcional).length;
  const tip = DICAS[new Date().getDate() % DICAS.length];
  const hour = new Date().getHours(); const [hh] = (S.settings.horaTreino || '18:00').split(':').map(Number);
  let hero;
  if (day) {
    const p = dayProgress(day); const ex0 = exOf(day, 0);
    const pend = S.settings.lembTreino && p.pct < 100 && hour >= hh;
    hero = `<div class="hero-workout">
      <img class="ph" src="${IMG(ex0.foto, ex0.fotoPrincipal)}" alt="${esc(ex0.nome)}">
      <div class="overlay"></div>
      <div class="content">
        <span class="eyebrow lime">Treino de hoje · ${ROTINA[day].curto}</span>
        <h2>${esc(ROTINA[day].foco)}</h2>
        <div class="row"><div class="bar grow"><i style="width:${p.pct}%"></i></div><b class="tnum">${p.pct}%</b></div>
        <p class="small muted">${p.doneEx}/${p.n} exercícios · cardio ${p.cardio ? 'feito' : 'pendente'}${pend ? ' · <span class="lime">lembrete: ainda dá tempo de treinar hoje</span>' : ''}</p>
        <button class="btn primary block" data-act="go" data-v="treinos" data-day="${day}">${p.pct ? 'Continuar treino' : 'Começar treino'}</button>
      </div></div>`;
  } else {
    hero = `<div class="card accent stack">
      <span class="eyebrow lime">Fim de semana</span>
      <h2>Dia de recuperação</h2>
      <p class="muted">Seu plano é de segunda a sexta. Descanse, durma bem e, se quiser, faça uma caminhada leve. Perdeu algum treino? Você pode fazê-lo hoje.</p>
      <div class="btn-row"><button class="btn primary" data-act="go" data-v="treinos">Ver treinos</button><button class="btn" data-act="go" data-v="cardio">Caminhada leve</button></div>
    </div>`;
  }
  const nextMeal = S.meals.find(m => !(S.mealLog[today()] || {})[m.id] && !m.opcional);
  return `
  <section class="hello stack-sm">
    <span class="eyebrow">${nome ? 'Bora, ' + esc(nome) : 'Bem-vindo de volta'}</span>
    <h1>Evolução é <span class="lime">constância</span></h1>
  </section>
  ${hero}
  <div class="section-head"><h2>Esta semana</h2><button class="chip" data-act="go" data-v="progresso">Ver progresso</button></div>
  <div class="stats">
    <div class="stat"><b>${ws.treinos}<small>/5</small></b><span>Treinos concluídos</span></div>
    <div class="stat"><b>${ws.presenca}</b><span>Dias na academia</span></div>
    <div class="stat"><b>${ws.cardios}</b><span>Cardios</span></div>
    <div class="stat"><b>${mealsToday}<small>/${mealsTotal}</small></b><span>Refeições hoje</span></div>
  </div>
  <div class="card stack">
    <div class="row between"><h3>Hidratação</h3><span class="small muted tnum">${water} de ~${meta} copos</span></div>
    <div class="water">
      <button class="icon-btn" data-act="water" data-v="-1" aria-label="Remover um copo">${I.minus}</button>
      <div class="cups">${Array.from({ length: Math.max(meta, water) }, (_, i) => `<i class="cup ${i < water ? 'full' : ''}"></i>`).join('')}</div>
      <button class="icon-btn" data-act="water" data-v="1" aria-label="Adicionar um copo" style="background:var(--lime);color:var(--lime-ink);border-color:var(--lime)">${I.plus}</button>
    </div>
    <p class="small muted">Sugestão flexível: beba ao longo do dia e mais nos dias quentes ou de treino.</p>
  </div>
  <div class="quick">
    <button class="quick-card" data-act="go" data-v="cardio"><img src="${IMG('Jogging_Treadmill')}" alt="Esteira"><span>Cardio<small>Cronômetro de intervalos</small></span></button>
    <button class="quick-card" data-act="go" data-v="alimentacao"><img src="${(nextMeal && (nextMeal.fotoCustom || nextMeal.foto)) || 'img/food/banana.jpg'}" alt="Refeição"><span>${nextMeal ? esc(nextMeal.nome) : 'Refeições'}<small>${nextMeal ? 'Próxima refeição · ' + esc(nextMeal.hora) : 'Tudo registrado hoje'}</small></span></button>
  </div>
  <div class="card tip">${I.info}<div class="stack-sm"><b>Dica do dia</b><p class="muted small">${esc(tip)}</p></div></div>
  ${!storageOK ? `<div class="notice">${I.warn}<span>Este navegador bloqueou o armazenamento local. Seus dados funcionam agora, mas podem não ficar salvos ao fechar. Abra o app no Safari ou instale-o na tela inicial.</span></div>` : ''}
  `;
}

/* ================= Tela: Treinos ================= */
function vTreinos() {
  if (currentRoute.day) { viewDay = currentRoute.day; currentRoute.day = null; }
  const day = viewDay; const R = ROTINA[day]; const P = S.plan[day];
  const L = dayLog(day); const p = dayProgress(day);
  const wk = weekKeys(new Date());
  const isToday = todayDow() === day;
  const chips = DIAS_TREINO.map(d => {
    const doneThisWeek = wk.some(k => S.logs[k] && S.logs[k][d] && (S.logs[k][d].fim || S.plan[d].exs.every((_, i) => S.logs[k][d].done[i])));
    return `<button class="${d === day ? 'on' : ''} ${todayDow() === d ? 'today' : ''} ${doneThisWeek ? 'done' : ''}" data-act="day" data-v="${d}" aria-label="${ROTINA[d].dia}"><small>${ROTINA[d].curto}</small><b>${doneThisWeek ? '✓' : ROTINA[d].foco.split(' ')[0].slice(0, 5)}</b></button>`;
  }).join('');
  const exCards = P.exs.map((_, i) => exCard(day, i, L)).join('');
  return `
  <div class="daypick">${chips}</div>
  <div class="wk-head">
    ${ring(p.pct)}
    <div class="grow stack-sm">
      <span class="eyebrow">${R.dia}${isToday ? ' · hoje' : ''}</span>
      <h1 style="font-size:30px">${esc(R.foco)}</h1>
      <span class="small muted">${p.doneEx}/${p.n} exercícios · 3 séries · descanso ${S.profile.descanso}s</span>
    </div>
  </div>
  ${!isToday ? `<div class="notice">${I.info}<span>O que você marcar aqui fica registrado em <b>hoje (${fmtShort(today())})</b>. Útil para repor um treino perdido.</span></div>` : ''}
  <div class="card stack">
    <div class="row between"><h3>Aquecimento · ~5 min</h3>
      <button class="check ${L.warm ? 'on' : ''}" data-act="warm" data-day="${day}" aria-label="Marcar aquecimento como feito">${I.check}</button></div>
    <ul class="checklist">${AQUECIMENTO.map(a => `<li>${esc(a)}</li>`).join('')}</ul>
  </div>
  ${exCards}
  <div class="ex ${L.cardio ? 'done' : ''}">
    <div class="ex-photo"><img src="${IMG('Walking_Treadmill')}" alt="Caminhada na esteira" loading="lazy"><span class="badge">CARDIO</span></div>
    <div class="ex-body">
      <h3>Cardio na esteira</h3>
      <p class="muted">${esc(P.cardio.texto)}</p>
      <div class="btn-row">
        <button class="btn primary" data-act="go" data-v="cardio" data-day="${day}">${I.run} Abrir cronômetro</button>
        <button class="btn" data-act="cardio-check" data-day="${day}">${L.cardio ? 'Desmarcar' : 'Marcar como feito'}</button>
      </div>
    </div>
  </div>
  <div class="notice">${I.warn}<span>Use cargas que permitam 12 repetições com boa técnica. Não treine com dor: dor articular ou pontada é sinal para parar. Descanse 60–90 s entre séries e respeite a recuperação entre os dias.</span></div>
  <button class="btn primary block" data-act="finish-workout" data-day="${day}">${L.fim ? 'Treino finalizado ✓ (toque para desfazer)' : 'Finalizar treino de hoje'}</button>
  `;
}
function exCard(day, i, L) {
  const e = exOf(day, i);
  const sets = (L.sets[i] || []);
  const done = !!L.done[i];
  const ld = getLoad(e.key) || {};
  const last = lastLoad(e.key, today());
  const f = e.fotoPrincipal || 0;
  const swapped = e.key !== e.base;
  return `<article class="ex ${done ? 'done' : ''}" id="ex-${i}">
    <div class="ex-photo">
      <img src="${IMG(e.foto, f)}" data-alt="${IMG(e.foto, f ? 0 : 1)}" alt="${esc(e.nome)}" loading="lazy" id="exImg-${i}">
      <span class="badge">${i + 1}/${S.plan[day].exs.length}</span>
      <button class="flip" data-act="flip" data-v="${i}">Ver ${f ? 'início' : 'final'} do movimento</button>
    </div>
    <div class="ex-body">
      <div class="stack-sm">
        <h3>${esc(e.nome)}</h3>
        <div class="ex-meta"><span class="tag l">${e.series} × ${esc(e.reps)}</span><span class="tag">${esc(e.musculos)}</span>${swapped ? '<span class="tag">substituto</span>' : ''}</div>
      </div>
      <div class="sets" role="group" aria-label="Séries">
        ${Array.from({ length: e.series }, (_, s) => `<button class="set ${sets[s] ? 'on' : ''}" data-act="set" data-day="${day}" data-i="${i}" data-s="${s}" aria-label="Série ${s + 1}">${s + 1}</button>`).join('')}
        <span class="small muted grow" style="text-align:right">toque na série ao terminar</span>
      </div>
      <details class="how"><summary>Como executar</summary><ol>${e.passos.map(t => `<li>${esc(t)}</li>`).join('')}</ol></details>
      <div class="load-row">
        <label class="field">Carga (kg)<input class="input tnum" inputmode="decimal" type="text" id="kg-${day}-${i}" data-bind="kg" data-ex="${e.key}" value="${ld.kg != null && ld.kg !== '' ? String(ld.kg).replace('.', ',') : ''}" placeholder="${last ? String(last.kg).replace('.', ',') : '0'}"></label>
        <label class="field">Observações<input class="input" type="text" id="obs-${day}-${i}" data-bind="obs" data-ex="${e.key}" value="${esc(ld.obs || '')}" placeholder="Ex.: banco na posição 4"></label>
      </div>
      ${last ? `<span class="last-load">Última carga: <b class="tnum">${fmtNum(last.kg)} kg</b> em ${fmtShort(last.d)}${last.obs ? ' · ' + esc(last.obs) : ''}</span>` : ''}
      <div class="btn-row">
        <button class="btn ${done ? '' : 'primary'}" data-act="ex-done" data-day="${day}" data-i="${i}">${done ? 'Desmarcar' : I.check + ' Concluir exercício'}</button>
        <button class="btn" data-act="swap" data-day="${day}" data-i="${i}">${I.swap} Substituir</button>
      </div>
    </div>
  </article>`;
}
function swapSheet(day, i) {
  const e = S.plan[day].exs[i]; const base = CATALOGO[e.base];
  const opts = [e.base].concat(base.subs || []);
  openSheet(`
    <h2>Substituir exercício</h2>
    <p class="muted small">Sem esse aparelho na sua academia? Escolha uma alternativa que trabalha os mesmos músculos.</p>
    <div class="stack-sm">${opts.map(k => { const c = CATALOGO[k]; return `<button class="opt ${e.atual === k ? 'on' : ''}" data-act="swap-pick" data-day="${day}" data-i="${i}" data-v="${k}"><img src="${IMG(c.foto, c.fotoPrincipal)}" alt=""><span><b>${esc(c.nome)}</b>${k === e.base ? ' <span class="lime small">(original)</span>' : ''}<br><small class="muted">${esc(c.musculos)}</small></span></button>`; }).join('')}</div>
    <h3>Séries e repetições</h3>
    <div class="grid-2">
      <label class="field">Séries<input class="input" type="number" min="1" max="6" id="swSeries" value="${e.series}"></label>
      <label class="field">Repetições<input class="input" type="text" id="swReps" value="${esc(e.reps)}"></label>
    </div>
    <div class="btn-row"><button class="btn" data-act="sheet-close">Fechar</button><button class="btn primary" data-act="swap-save" data-day="${day}" data-i="${i}">Salvar</button></div>
  `);
}

/* ================= Tela: Cardio ================= */
function vCardio() {
  const a = S.cardio.ativo; const cfg = S.cardio.cfg;
  const phases = a ? a.fases : buildPhases(cfg); const T = totalSec(phases);
  const el = cardioElapsed(); const idx = a ? Math.min(a.faseIdx, phases.length) : 0;
  const ph = phases[idx];
  const over = a && idx >= phases.length;
  const state = !a ? 'idle' : a.pausadoEm ? 'paused' : 'running';
  const hist = S.cardio.hist.slice(0, 8);
  const ctxDay = currentRoute.day || (a && a.ctx);
  const tl = phases.map(p => `<i class="${p.ritmo === 'trote' ? 'trote' : ''}" style="flex:${p.min}"><b style="width:0"></b></i>`).join('');
  return `
  <div class="row"><button class="icon-btn" data-act="go" data-v="treinos" aria-label="Voltar">${I.back}</button><div class="grow"><span class="eyebrow">Esteira</span><h1 style="font-size:28px">Cardio intervalado</h1></div></div>
  ${ctxDay && S.plan[ctxDay] ? `<p class="small muted">Plano de ${ROTINA[ctxDay].dia.toLowerCase()}: ${esc(S.plan[ctxDay].cardio.texto)}</p>` : ''}
  <div class="card timer-face">
    <span class="eyebrow">${!a ? 'Pronto para começar' : over ? 'Plano concluído' : (ph.ciclo ? `Ciclo ${ph.ciclo} de ${cfg.ciclos}` : 'Fase')}${state === 'paused' ? ' · pausado' : ''}</span>
    <div class="phase-name ${over ? 'done' : ph && ph.ritmo === 'trote' ? 'trote' : ''}">${!a ? (phases[0] ? phases[0].nome : '—') : over ? 'Desaquecido!' : esc(ph.nome)}</div>
    <div class="big-time" id="cdPhaseLeft">${!a ? fmtTime(phases[0] ? phases[0].min * 60 : 0) : over ? '00:00' : fmtTime(ph.fim - el)}</div>
    <div class="timeline" id="cdTimeline">${tl}</div>
    <div class="legend"><span>Caminhada</span><span class="t">Trote leve</span></div>
    <div class="kpis">
      <div><b id="cdElapsed">${fmtTime(el)}</b><small>Decorrido</small></div>
      <div><b id="cdLeft">${fmtTime(Math.max(0, T - el))}</b><small>Restante</small></div>
      <div><b id="cdKcal">≈ ${a ? kcalFor(phases, el) : kcalFor(phases, T)}</b><small>kcal (estim.)</small></div>
    </div>
    <div class="btn-row" style="width:100%">
      ${state === 'idle' ? `<button class="btn primary" data-act="cd-start">${I.play} Iniciar</button>` : ''}
      ${state === 'running' ? `<button class="btn" data-act="cd-pause">${I.pause} Pausar</button>` : ''}
      ${state === 'paused' ? `<button class="btn primary" data-act="cd-resume">${I.play} Continuar</button>` : ''}
      ${state !== 'idle' ? `<button class="btn ${over ? 'primary' : 'danger'}" data-act="cd-finish">${I.stop} Finalizar</button>` : ''}
    </div>
  </div>
  <div class="notice">${I.warn}<span><b>Reduza o ritmo ou pare</b> se sentir dor, tontura, falta de ar fora do normal ou mal-estar. O trote é opcional: troque por caminhada sempre que preferir.</span></div>
  <div class="card stack">
    <div class="row between"><h3>Trocar trote por caminhada</h3><label class="switch"><input type="checkbox" id="cfgSo" data-bind="cfg-so" ${cfg.soCaminhada ? 'checked' : ''} ${a ? 'disabled' : ''} aria-label="Trocar trote por caminhada"><span></span></label></div>
    <h3>Configurar intervalos (minutos)</h3>
    <div class="grid-3">
      <label class="field">Aquecimento<input class="input tnum" type="number" min="0" max="30" id="cfgAq" data-bind="cfg" data-k="aquec" value="${cfg.aquec}" ${a ? 'disabled' : ''}></label>
      <label class="field">Caminhada<input class="input tnum" type="number" min="0" max="30" step="0.5" id="cfgCa" data-bind="cfg" data-k="caminhada" value="${cfg.caminhada}" ${a ? 'disabled' : ''}></label>
      <label class="field">${cfg.soCaminhada ? 'Caminh. rápida' : 'Trote leve'}<input class="input tnum" type="number" min="0" max="30" step="0.5" id="cfgTr" data-bind="cfg" data-k="trote" value="${cfg.trote}" ${a ? 'disabled' : ''}></label>
      <label class="field">Ciclos<input class="input tnum" type="number" min="0" max="15" id="cfgCi" data-bind="cfg" data-k="ciclos" value="${cfg.ciclos}" ${a ? 'disabled' : ''}></label>
      <label class="field">Desaquecer<input class="input tnum" type="number" min="0" max="30" id="cfgDe" data-bind="cfg" data-k="desaq" value="${cfg.desaq}" ${a ? 'disabled' : ''}></label>
      <label class="field">Total<input class="input tnum" type="text" value="${fmtNum(T / 60)} min" disabled></label>
    </div>
    <div class="row wrap">
      <span class="small muted">Modelos:</span>
      <button class="chip" data-act="cd-preset" data-v="int4" ${a ? 'disabled' : ''}>Intervalado 4 ciclos</button>
      <button class="chip" data-act="cd-preset" data-v="int5" ${a ? 'disabled' : ''}>Intervalado 5 ciclos</button>
      <button class="chip" data-act="cd-preset" data-v="cam15" ${a ? 'disabled' : ''}>Caminhada 15 min</button>
      <button class="chip" data-act="cd-preset" data-v="cam10" ${a ? 'disabled' : ''}>Leve 10 min</button>
    </div>
  </div>
  <div class="card">
    <div class="row between"><h3>Histórico</h3><span class="small muted">${S.cardio.hist.length} sessões</span></div>
    ${hist.length ? hist.map(h => `<div class="hist-item"><span>${fmtShort(h.d)} · <b class="tnum">${fmtTime(h.dur)}</b> min${h.trote ? ` <span class="muted">(${Math.round(h.trote / 60)} min trote)</span>` : ''}</span><span class="muted tnum">≈ ${h.kcal} kcal</span></div>`).join('') : '<p class="muted small" style="margin-top:8px">Nenhum cardio registrado ainda. Inicie o cronômetro e finalize para salvar.</p>'}
    <p class="small muted" style="margin-top:10px">As calorias são uma <b>estimativa aproximada</b> (baseada no seu peso e no tipo de esforço). Não é meta nem garantia de gasto.</p>
  </div>`;
}

/* ================= Tela: Alimentação ================= */
function vAlimentacao() {
  return `
  <div class="stack-sm"><span class="eyebrow">Simples, caseira e flexível</span><h1>Alimentação</h1></div>
  <div class="seg" role="tablist">
    <button class="${foodTab === 'refeicoes' ? 'on' : ''}" data-act="food-tab" data-v="refeicoes">Refeições</button>
    <button class="${foodTab === 'compras' ? 'on' : ''}" data-act="food-tab" data-v="compras">Lista de compras</button>
  </div>
  ${foodTab === 'compras' ? vCompras() : vRefeicoes()}`;
}
function vRefeicoes() {
  const log = S.mealLog[today()] || {};
  const water = S.water[today()] || 0;
  return `
  <div class="card row">
    <div class="grow stack-sm"><b>Água hoje: <span class="lime tnum">${water}</span> copos</b><span class="small muted">${S.settings.lembAgua ? `Lembrete a cada ${S.settings.aguaIntervalo} min (com o app aberto)` : 'Lembretes de água desligados'}</span></div>
    <button class="icon-btn" data-act="water" data-v="-1" aria-label="Remover um copo">${I.minus}</button>
    <button class="icon-btn" data-act="water" data-v="1" aria-label="Adicionar um copo" style="background:var(--lime);color:var(--lime-ink);border-color:var(--lime)">${I.plus}</button>
  </div>
  ${S.meals.map(m => {
    const done = !!log[m.id];
    return `<article class="meal ${done ? 'done' : ''}">
      <div class="meal-top">
        <img class="meal-img" src="${m.fotoCustom || m.foto}" alt="${esc(m.nome)}" loading="lazy">
        <div class="stack-sm" style="min-width:0">
          <span class="eyebrow">${esc(m.hora)}${m.opcional ? ' · opcional' : ''}</span>
          <h3>${esc(m.nome)}</h3>
          <span class="small ${done ? 'lime' : 'muted'}">${done ? 'Registrada hoje' : 'Ainda não registrada'}</span>
        </div>
      </div>
      <ul class="meal-items">${m.itens.map(it => `<li><div class="grow"><b>${esc(it.t)}</b><small>${esc(it.porcao || '')}</small></div>${it.alts && it.alts.length ? `<button class="chip" data-act="meal-swap" data-m="${m.id}" data-it="${it.id}" aria-label="Trocar ${esc(it.t)}">${I.swap.replace('<svg', '<svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"')} Trocar</button>` : ''}</li>`).join('')}
      ${m.alternativa ? `<li><small class="muted">${esc(m.alternativa)}</small></li>` : ''}</ul>
      <div class="meal-foot">
        <button class="btn ${done ? '' : 'primary'}" data-act="meal-done" data-m="${m.id}">${done ? 'Desmarcar' : I.check + ' Marcar como feita'}</button>
        <button class="btn" data-act="meal-edit" data-m="${m.id}">${I.edit} Editar</button>
      </div>
    </article>`;
  }).join('')}
  <button class="btn block" data-act="meal-new">${I.plus} Adicionar refeição</button>
  <div class="card stack-sm">
    <h3>Para lembrar</h3>
    <ul class="checklist">
      <li>Porções são sugestões: ajuste pela fome e pela rotina, sem precisar pesar tudo.</li>
      <li>Arroz, pão, banana e batata fazem parte de uma alimentação equilibrada.</li>
      <li>Não pule refeições para "compensar". Constância é melhor que restrição.</li>
      <li>Toque em <b>Trocar</b> para alternar entre opções semelhantes.</li>
    </ul>
    <p class="small muted">Esta é uma orientação geral e não substitui o acompanhamento de um(a) nutricionista.</p>
  </div>`;
}
function mealEditSheet(id) {
  const isNew = !id; const m = isNew ? { id: '', nome: '', hora: '15:00', itens: [{ id: uid(), t: '', porcao: '', alts: [] }], fotoCustom: '', foto: 'img/food/maca.jpg' } : S.meals.find(x => x.id === id);
  openSheet(`
    <h2>${isNew ? 'Nova refeição' : 'Editar refeição'}</h2>
    <div class="row">
      <img class="meal-img" id="meFotoPrev" src="${m.fotoCustom || m.foto}" alt="">
      <div class="stack-sm grow">
        <label class="btn sm" for="meFoto">${I.cam} Usar minha foto</label>
        <input type="file" id="meFoto" accept="image/*" hidden>
        ${m.fotoCustom ? `<button class="btn sm ghost" data-act="meal-photo-reset" data-m="${m.id}">Voltar à foto padrão</button>` : ''}
      </div>
    </div>
    <div class="grid-2">
      <label class="field">Nome<input class="input" id="meNome" value="${esc(m.nome)}" placeholder="Ex.: Lanche da tarde"></label>
      <label class="field">Horário<input class="input" type="time" id="meHora" value="${esc(m.hora)}"></label>
    </div>
    <h3>Alimentos</h3>
    <div class="stack-sm" id="meItens">${m.itens.map(it => mealItemRow(it)).join('')}</div>
    <button class="btn sm" data-act="meal-item-add">${I.plus} Adicionar alimento</button>
    <div class="btn-row">
      ${!isNew ? `<button class="btn danger" data-act="meal-delete" data-m="${m.id}">${I.trash} Excluir</button>` : ''}
      <button class="btn primary" data-act="meal-save" data-m="${m.id}">Salvar</button>
    </div>
  `);
  const inp = $('#meFoto');
  inp.addEventListener('change', () => {
    const f = inp.files && inp.files[0]; if (!f) return;
    resizeImage(f, 480).then(url => { $('#meFotoPrev').src = url; $('#meFotoPrev').dataset.custom = url; }).catch(() => toast('Não foi possível ler essa imagem.', true));
  });
}
const mealItemRow = it => `<div class="card tight stack-sm" data-item="${it.id}">
  <div class="row"><input class="input grow" data-f="t" value="${esc(it.t)}" placeholder="Alimento"><button class="icon-btn" data-act="meal-item-del" aria-label="Remover alimento">${I.trash}</button></div>
  <input class="input" data-f="porcao" value="${esc(it.porcao || '')}" placeholder="Porção sugerida (opcional)">
  <input class="input" data-f="alts" value="${esc((it.alts || []).join('; '))}" placeholder="Alternativas, separadas por ;">
</div>`;
function resizeImage(file, max) {
  return new Promise((res, rej) => {
    const r = new FileReader();
    r.onload = () => { const img = new Image(); img.onload = () => { const s = Math.min(1, max / Math.max(img.width, img.height)); const c = document.createElement('canvas'); c.width = Math.round(img.width * s); c.height = Math.round(img.height * s); c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); res(c.toDataURL('image/jpeg', 0.72)); }; img.onerror = rej; img.src = r.result; };
    r.onerror = rej; r.readAsDataURL(file);
  });
}
function vCompras() {
  const total = S.shop.length, ok = S.shop.filter(i => i.ok).length;
  const cats = CATEGORIAS.filter(c => S.shop.some(i => i.cat === c)).concat([...new Set(S.shop.map(i => i.cat))].filter(c => !CATEGORIAS.includes(c)));
  const thumbs = [['banana', 'Banana'], ['maca', 'Maçã'], ['tomate', 'Tomate'], ['pepino', 'Pepino'], ['cenoura', 'Cenoura'], ['folhas', 'Folhas']];
  return `
  <div class="food-thumbs">${thumbs.map(([f, n]) => `<figure><img src="img/food/${f}.jpg" alt="${n}" loading="lazy">${n}</figure>`).join('')}</div>
  <div class="card stack-sm">
    <div class="row between"><b>${ok} de ${total} comprados</b><span class="small muted tnum">${total ? Math.round(ok / total * 100) : 0}%</span></div>
    <div class="bar"><i style="width:${total ? ok / total * 100 : 0}%"></i></div>
  </div>
  <form class="card stack-sm" id="shopForm" autocomplete="off">
    <h3>Adicionar produto</h3>
    <input class="input" id="shopNome" placeholder="Produto (ex.: Queijo branco)" required>
    <div class="grid-2">
      <input class="input" id="shopQtd" placeholder="Quantidade">
      <select class="input" id="shopCat">${CATEGORIAS.map(c => `<option>${c}</option>`).join('')}</select>
    </div>
    <button class="btn primary" type="submit">${I.plus} Adicionar</button>
  </form>
  ${cats.map(c => `<section class="shop-cat"><h3>${esc(c)}</h3>${S.shop.filter(i => i.cat === c).map(i => `
    <div class="shop-item ${i.ok ? 'bought' : ''}">
      <button class="check ${i.ok ? 'on' : ''}" data-act="shop-toggle" data-v="${i.id}" aria-label="Marcar ${esc(i.nome)} como comprado">${I.check}</button>
      <span class="name">${esc(i.nome)}</span>
      <input class="input qty" id="qty-${i.id}" data-bind="shop-qty" data-id="${i.id}" value="${esc(i.qtd)}" placeholder="qtd." aria-label="Quantidade de ${esc(i.nome)}">
      <button class="icon-btn" data-act="shop-del" data-v="${i.id}" aria-label="Remover ${esc(i.nome)}">${I.trash}</button>
    </div>`).join('')}</section>`).join('')}
  <div class="btn-row">
    <button class="btn" data-act="shop-uncheck">Desmarcar todos</button>
    <button class="btn danger" data-act="shop-clear">Remover comprados</button>
  </div>
  <button class="btn ghost block" data-act="shop-reset">Restaurar lista inicial</button>`;
}

/* ================= Tela: Progresso ================= */
function barChart(values, labels, opts = {}) {
  const W = 340, H = opts.h || 150, padB = 22, padT = 18;
  const max = Math.max(opts.max || 0, ...values, 1);
  const bw = (W - 8) / values.length;
  return `<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(opts.label || 'Gráfico')}">
    ${[0.5, 1].map(f => `<line x1="0" x2="${W}" y1="${padT + (H - padB - padT) * (1 - f)}" y2="${padT + (H - padB - padT) * (1 - f)}" stroke="#2c302a" stroke-dasharray="3 4"/>`).join('')}
    ${values.map((v, i) => { const h = (H - padB - padT) * v / max; const x = 4 + i * bw + bw * 0.18; const w = bw * 0.64; const hi = opts.hi === i;
      return `<g data-act="tip" data-tip="${esc(opts.tips ? opts.tips[i] : labels[i] + ': ' + v)}" style="cursor:pointer"><rect x="${x - bw * 0.18}" y="0" width="${bw}" height="${H}" fill="transparent"/>
      <rect x="${x}" y="${H - padB - Math.max(h, v ? 3 : 0)}" width="${w}" height="${Math.max(h, v ? 3 : 0)}" rx="4" fill="${hi ? '#c8f53c' : v ? '#7a9a2c' : '#2c302a'}"/>
      ${v ? `<text class="val" x="${x + w / 2}" y="${H - padB - h - 5}" text-anchor="middle">${v}</text>` : ''}
      <text x="${x + w / 2}" y="${H - 6}" text-anchor="middle">${esc(labels[i])}</text></g>`; }).join('')}
  </svg>`;
}
function lineChart(points, opts = {}) {
  const W = 340, H = 170, pl = 34, pr = 12, pt = 16, pb = 24;
  if (!points.length) return '<p class="muted small">Sem registros ainda.</p>';
  const ys = points.map(p => p.y); let min = Math.min(...ys), max = Math.max(...ys);
  if (min === max) { min -= 2; max += 2; } const span = max - min; min -= span * 0.15; max += span * 0.15;
  const X = i => points.length === 1 ? (pl + W - pr) / 2 : pl + (W - pl - pr) * i / (points.length - 1);
  const Y = v => pt + (H - pt - pb) * (1 - (v - min) / (max - min));
  const path = points.map((p, i) => `${i ? 'L' : 'M'}${X(i).toFixed(1)},${Y(p.y).toFixed(1)}`).join(' ');
  const area = path + ` L${X(points.length - 1).toFixed(1)},${H - pb} L${X(0).toFixed(1)},${H - pb} Z`;
  const ticks = [min + (max - min) * 0.2, min + (max - min) * 0.8];
  return `<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(opts.label || 'Evolução')}">
    ${ticks.map(t => `<line x1="${pl}" x2="${W - pr}" y1="${Y(t)}" y2="${Y(t)}" stroke="#2c302a" stroke-dasharray="3 4"/><text x="${pl - 6}" y="${Y(t) + 4}" text-anchor="end">${fmtNum(t, 0)}</text>`).join('')}
    <path d="${area}" fill="rgba(200,245,60,.10)"/>
    <path d="${path}" fill="none" stroke="#c8f53c" stroke-width="2.5" stroke-linejoin="round"/>
    ${points.map((p, i) => `<g data-act="tip" data-tip="${esc(p.tip)}" style="cursor:pointer"><circle cx="${X(i)}" cy="${Y(p.y)}" r="14" fill="transparent"/><circle cx="${X(i)}" cy="${Y(p.y)}" r="${i === points.length - 1 ? 5 : 3.5}" fill="${i === points.length - 1 ? '#c8f53c' : '#0e0f0d'}" stroke="#c8f53c" stroke-width="2"/></g>`).join('')}
    <text x="${X(0)}" y="${H - 6}" text-anchor="${points.length === 1 ? 'middle' : 'start'}">${esc(points[0].label)}</text>
    ${points.length > 1 ? `<text x="${X(points.length - 1)}" y="${H - 6}" text-anchor="end">${esc(points[points.length - 1].label)}</text>` : ''}
  </svg>`;
}
function vProgresso() {
  const ws = weekStats();
  const dlabels = ['S', 'T', 'Q', 'Q', 'S', 'S', 'D'];
  const wkVals = ws.keys.map(k => (workoutDoneOn(k) ? 1 : 0) + (cardioOn(k) ? 1 : 0) + mealsOn(k));
  const wkTips = ws.keys.map(k => `${fmtShort(k)}: ${workoutDoneOn(k) === 'full' ? 'treino concluído' : workoutDoneOn(k) ? 'treino parcial' : 'sem treino'} · ${cardioOn(k) ? 'cardio feito' : 'sem cardio'} · ${mealsOn(k)} refeições`);
  // últimas 8 semanas
  const weeks = Array.from({ length: 8 }, (_, i) => weekStart(addDays(new Date(), -7 * (7 - i))));
  const wVals = weeks.map(w => weekKeys(w).filter(k => workoutDoneOn(k)).length);
  const wLabels = weeks.map(w => `${pad(w.getDate())}/${pad(w.getMonth() + 1)}`);
  // calendário
  const y = calMonth.getFullYear(), mo = calMonth.getMonth();
  const first = new Date(y, mo, 1); const offset = (first.getDay() + 6) % 7; const days = new Date(y, mo + 1, 0).getDate();
  const cells = [];
  for (let i = 0; i < offset; i++) cells.push('<div class="d out"></div>');
  for (let d = 1; d <= days; d++) {
    const k = dkey(new Date(y, mo, d)); const w = workoutDoneOn(k);
    cells.push(`<div class="d ${w === 'full' ? 'w' : w ? 'p' : ''} ${cardioOn(k) ? 'c' : ''} ${k === today() ? 'today' : ''}" data-act="tip" data-tip="${fmtShort(k)}: ${w === 'full' ? 'treino concluído' : w ? 'treino parcial' : 'sem treino'}${cardioOn(k) ? ', cardio' : ''}, ${mealsOn(k)} refeições">${d}</div>`);
  }
  // cargas
  const exWithLoads = [...new Set(S.loads.filter(l => l.kg !== '' && l.kg != null).map(l => l.ex))];
  if (!loadEx || !exWithLoads.includes(loadEx)) loadEx = exWithLoads[0] || null;
  const loadPts = loadEx ? S.loads.filter(l => l.ex === loadEx && l.kg !== '' && l.kg != null).sort((a, b) => a.d < b.d ? -1 : 1).map(l => ({ y: +l.kg, label: fmtShort(l.d), tip: `${fmtShort(l.d)}: ${fmtNum(l.kg)} kg${l.obs ? ' · ' + l.obs : ''}` })) : [];
  // histórico por dia
  const hist = Array.from({ length: 14 }, (_, i) => dkey(addDays(new Date(), -i)));
  const bodySorted = S.body.slice().sort((a, b) => a.d < b.d ? -1 : 1);
  const pesoPts = bodySorted.filter(b => b.peso).map(b => ({ y: +b.peso, label: fmtShort(b.d), tip: `${fmtShort(b.d)}: ${fmtNum(b.peso)} kg` }));
  return `
  <div class="stack-sm"><span class="eyebrow">Semana de ${fmtShort(ws.keys[0])} a ${fmtShort(ws.keys[6])}</span><h1>Progresso</h1></div>
  <div class="stats">
    <div class="stat"><b>${ws.treinos}<small>/5</small></b><span>Treinos concluídos</span></div>
    <div class="stat"><b>${ws.presenca}<small> dias</small></b><span>Frequência</span></div>
    <div class="stat"><b>${ws.cardios}</b><span>Cardios</span></div>
    <div class="stat"><b>${ws.refeicoes}</b><span>Refeições registradas</span></div>
  </div>
  <div class="card stack-sm">
    <h3>Atividade da semana</h3>
    <p class="small muted">Soma de treino, cardio e refeições por dia. Toque numa barra para ver detalhes.</p>
    ${barChart(wkVals, dlabels, { tips: wkTips, hi: (new Date().getDay() + 6) % 7, label: 'Atividade da semana' })}
    <p class="small lime" id="tipOut" aria-live="polite">&nbsp;</p>
  </div>
  <div class="card stack-sm">
    <h3>Frequência · últimas 8 semanas</h3>
    ${barChart(wVals, wLabels, { max: 5, hi: 7, tips: wVals.map((v, i) => `Semana de ${wLabels[i]}: ${v} dia(s) de treino`), label: 'Frequência semanal' })}
    <p class="small lime" id="tipOut2" aria-live="polite">&nbsp;</p>
  </div>
  <div class="card stack">
    <div class="row between">
      <button class="icon-btn" data-act="cal" data-v="-1" aria-label="Mês anterior">${I.back}</button>
      <h3 style="text-transform:capitalize">${MESES[mo]} ${y}</h3>
      <button class="icon-btn" data-act="cal" data-v="1" aria-label="Próximo mês" style="transform:scaleX(-1)">${I.back}</button>
    </div>
    <div class="cal">${['S', 'T', 'Q', 'Q', 'S', 'S', 'D'].map(h => `<div class="h">${h}</div>`).join('')}${cells.join('')}</div>
    <div class="cal-legend"><span><i style="background:var(--lime)"></i>Treino concluído</span><span><i style="background:#3b4a22"></i>Parcial</span><span><i style="background:#5cc8ff;border-radius:50%"></i>Cardio</span></div>
    <p class="small lime" id="tipOut3" aria-live="polite">&nbsp;</p>
  </div>
  <div class="card stack-sm">
    <h3>Evolução das cargas</h3>
    ${exWithLoads.length ? `<select class="input" id="loadSel" data-bind="load-ex">${exWithLoads.map(k => `<option value="${k}" ${k === loadEx ? 'selected' : ''}>${esc(CATALOGO[k].nome)}</option>`).join('')}</select>
    ${lineChart(loadPts, { label: 'Evolução da carga' })}
    <p class="small lime" id="tipOut4" aria-live="polite">&nbsp;</p>
    <div class="tbl-wrap"><table class="tbl"><thead><tr><th>Data</th><th>Carga</th><th>Obs.</th></tr></thead><tbody>${loadPts.slice().reverse().slice(0, 8).map((p, i) => { const l = S.loads.filter(x => x.ex === loadEx && x.kg !== '' && x.kg != null).sort((a, b) => a.d < b.d ? 1 : -1)[i]; return `<tr><td>${p.label}</td><td>${fmtNum(p.y)} kg</td><td>${esc(l && l.obs || '—')}</td></tr>`; }).join('')}</tbody></table></div>`
    : '<p class="muted small">Registre a carga nos exercícios (aba Treinos) e a evolução aparece aqui.</p>'}
  </div>
  <div class="card">
    <h3>Histórico por dia</h3>
    ${hist.map(k => { const w = workoutDoneOn(k); const days = Object.keys(S.logs[k] || {}).filter(d => ROTINA[d]); const c = S.cardio.hist.filter(h => h.d === k);
      return `<div class="week-row"><span><b>${fmtShort(k)}</b> <span class="muted small">${parseKey(k).toLocaleDateString('pt-BR', { weekday: 'short' })}</span><br><small class="muted">${w ? (days.map(d => ROTINA[d].foco).join(', ') + (w === 'full' ? ' · concluído' : ' · parcial')) : 'Sem treino'}${c.length ? ` · cardio ${fmtTime(c.reduce((s, x) => s + x.dur, 0))}` : ''} · água ${S.water[k] || 0}</small></span>
      <span class="dots" title="treino, cardio, refeições"><i class="${w ? 'on' : ''}"></i><i class="${cardioOn(k) ? 'on' : ''}"></i>${S.meals.filter(m => !m.opcional).map(m => `<i class="${(S.mealLog[k] || {})[m.id] ? 'on' : ''}"></i>`).join('')}</span></div>`; }).join('')}
    <p class="small muted" style="margin-top:8px">Quadradinhos: treino · cardio · refeições.</p>
  </div>
  <div class="card stack">
    <h3>Peso e medidas (opcional)</h3>
    <p class="small muted">Sem pressão por resultados diários. Uma boa frequência é a cada 2 a 4 semanas, sempre nas mesmas condições.</p>
    <form id="bodyForm" class="stack-sm" autocomplete="off">
      <div class="grid-2">
        <label class="field">Data<input class="input" type="date" id="bdD" value="${today()}" required></label>
        <label class="field">Peso (kg)<input class="input" inputmode="decimal" id="bdPeso" placeholder="${fmtNum(S.profile.peso)}"></label>
        <label class="field">Cintura (cm)<input class="input" inputmode="decimal" id="bdCintura"></label>
        <label class="field">Braço (cm)<input class="input" inputmode="decimal" id="bdBraco"></label>
      </div>
      <button class="btn primary" type="submit">Salvar registro</button>
    </form>
    ${pesoPts.length ? lineChart(pesoPts, { label: 'Peso' }) + '<p class="small lime" id="tipOut5" aria-live="polite">&nbsp;</p>' : ''}
    ${bodySorted.length ? `<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Data</th><th>Peso</th><th>Cintura</th><th>Braço</th><th></th></tr></thead><tbody>${bodySorted.slice().reverse().map(b => `<tr><td>${fmtShort(b.d)}</td><td>${b.peso ? fmtNum(b.peso) + ' kg' : '—'}</td><td>${b.cintura ? fmtNum(b.cintura) : '—'}</td><td>${b.braco ? fmtNum(b.braco) : '—'}</td><td><button class="chip" data-act="body-del" data-v="${b.id}" aria-label="Excluir registro">${I.trash.replace('<svg', '<svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"')}</button></td></tr>`).join('')}</tbody></table></div>` : ''}
  </div>`;
}

/* ================= Tela: Perfil ================= */
function vPerfil() {
  const p = S.profile; const st = S.settings;
  const notifState = !('Notification' in window) ? 'indisponível neste navegador' : Notification.permission === 'granted' ? 'permitidas' : Notification.permission === 'denied' ? 'bloqueadas nas configurações' : 'ainda não permitidas';
  return `
  <div class="profile-head">
    <div class="avatar">${esc((p.nome || 'PE').trim().slice(0, 2).toUpperCase())}</div>
    <div class="stack-sm grow"><span class="eyebrow">Perfil · ${esc(p.nivel)}</span><h1 style="font-size:30px">${esc(p.nome || 'Seu perfil')}</h1></div>
  </div>
  <div class="card stack">
    <h3>Dados pessoais</h3>
    <label class="field">Nome (opcional)<input class="input" id="pfNome" data-bind="pf" data-k="nome" value="${esc(p.nome)}" placeholder="Como quer ser chamado?"></label>
    <div class="grid-3">
      <label class="field">Idade<input class="input tnum" type="number" min="10" max="99" id="pfIdade" data-bind="pf" data-k="idade" value="${esc(p.idade)}"></label>
      <label class="field">Altura (m)<input class="input tnum" inputmode="decimal" id="pfAltura" data-bind="pf" data-k="altura" value="${esc(String(p.altura).replace('.', ','))}"></label>
      <label class="field">Peso (kg)<input class="input tnum" inputmode="decimal" id="pfPeso" data-bind="pf" data-k="peso" value="${esc(String(p.peso).replace('.', ','))}"></label>
    </div>
    <label class="field">Nível<select class="input" id="pfNivel" data-bind="pf" data-k="nivel">${['Iniciante', 'Intermediário', 'Avançado'].map(n => `<option ${p.nivel === n ? 'selected' : ''}>${n}</option>`).join('')}</select></label>
    <label class="field">Objetivo<textarea class="input" id="pfObj" data-bind="pf" data-k="objetivo">${esc(p.objetivo)}</textarea></label>
    <div class="grid-2">
      <label class="field">Academia<input class="input" id="pfAcad" data-bind="pf" data-k="academia" value="${esc(p.academia)}"></label>
      <label class="field">Descanso entre séries<select class="input" id="pfDesc" data-bind="pf" data-k="descanso">${[45, 60, 75, 90, 105, 120].map(s => `<option value="${s}" ${+p.descanso === s ? 'selected' : ''}>${s} segundos</option>`).join('')}</select></label>
    </div>
    <label class="field">Disponibilidade<input class="input" id="pfDisp" data-bind="pf" data-k="disponibilidade" value="${esc(p.disponibilidade)}"></label>
    <p class="small muted">Alterações são salvas automaticamente.</p>
  </div>
  <div class="card stack">
    <h3>Lembretes</h3>
    <div class="list-row"><span>Lembrete de água<br><small class="muted">enquanto o app estiver aberto</small></span><label class="switch"><input type="checkbox" id="stAgua" data-bind="st" data-k="lembAgua" ${st.lembAgua ? 'checked' : ''} aria-label="Lembrete de água"><span></span></label></div>
    <div class="grid-2">
      <label class="field">Intervalo<select class="input" id="stInt" data-bind="st" data-k="aguaIntervalo">${[45, 60, 90, 120].map(m => `<option value="${m}" ${+st.aguaIntervalo === m ? 'selected' : ''}>a cada ${m} min</option>`).join('')}</select></label>
      <label class="field">Copos sugeridos<input class="input tnum" type="number" min="4" max="16" id="stMeta" data-bind="st" data-k="aguaMeta" value="${st.aguaMeta}"></label>
    </div>
    <div class="list-row"><span>Aviso de treino pendente<br><small class="muted">na tela Início, a partir do horário</small></span><label class="switch"><input type="checkbox" id="stTreino" data-bind="st" data-k="lembTreino" ${st.lembTreino ? 'checked' : ''} aria-label="Aviso de treino"><span></span></label></div>
    <label class="field">Horário do treino<input class="input" type="time" id="stHora" data-bind="st" data-k="horaTreino" value="${esc(st.horaTreino)}"></label>
    <div class="list-row"><span>Sons e vibração nos timers</span><label class="switch"><input type="checkbox" id="stSom" data-bind="st" data-k="som" ${st.som ? 'checked' : ''} aria-label="Sons"><span></span></label></div>
    <div class="list-row"><span>Notificações do sistema<br><small class="muted">${notifState}</small></span><button class="btn sm" data-act="notif">${I.bell} Ativar</button></div>
    <button class="btn block" data-act="ics">${I.down} Adicionar treinos ao calendário (.ics)</button>
    <p class="small muted">No iPhone, lembretes com o app fechado funcionam melhor pelo calendário: o arquivo .ics cria os treinos de segunda a sexta no horário escolhido, com alarme 15 min antes.</p>
  </div>
  <div class="card stack">
    <h3>Backup dos dados</h3>
    <p class="small muted">Seus dados ficam salvos só neste aparelho e navegador. Faça um backup de vez em quando.</p>
    <div class="btn-row">
      <button class="btn primary" data-act="export">${I.down} Exportar backup</button>
      <label class="btn" for="importFile">${I.up} Importar arquivo</label>
    </div>
    <input type="file" id="importFile" accept="application/json,.json" hidden>
    <button class="btn ghost block" data-act="export-text">${I.copy} Copiar backup como texto / colar backup</button>
  </div>
  <div class="card stack">
    <h3>Zerar registros</h3>
    <p class="small muted">Apaga históricos de treino, cargas, cardio, refeições, água e medidas. Perfil, rotina e lista de compras são mantidos.</p>
    <button class="btn danger block" data-act="reset">${I.trash} Zerar registros…</button>
  </div>
  <div class="card stack-sm">
    <h3>Sobre</h3>
    <p class="small muted">Projeto Evolução v${VERSION}. As orientações de treino e alimentação são gerais e não substituem profissionais de educação física, nutrição ou medicina. Procure um médico antes de iniciar atividades se tiver alguma condição de saúde.</p>
    <div class="credits">${CREDITOS.map(c => `<span><b>${esc(c.item)}:</b> ${esc(c.fonte)} — ${esc(c.licenca)}.</span>`).join('')}</div>
  </div>`;
}

/* ================= Backup ================= */
function backupJSON() { return JSON.stringify({ app: 'projeto-evolucao', versao: VERSION, exportadoEm: new Date().toISOString(), dados: S }, null, 1); }
function download(name, text, type) {
  try {
    const blob = new Blob([text], { type }); const url = URL.createObjectURL(blob);
    const a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 4000); return true;
  } catch (e) { return false; }
}
function importBackup(text) {
  let obj; try { obj = JSON.parse(text); } catch (e) { toast('Arquivo inválido: não é um backup JSON.', true); return; }
  const data = obj && obj.dados ? obj.dados : obj;
  if (!data || !data.profile || !data.plan) { toast('Esse arquivo não é um backup do Projeto Evolução.', true); return; }
  openSheet(`<h2>Restaurar backup?</h2><p class="muted">Os dados atuais deste aparelho serão substituídos pelos do backup${obj.exportadoEm ? ' de ' + new Date(obj.exportadoEm).toLocaleString('pt-BR') : ''}.</p>
    <div class="btn-row"><button class="btn" data-act="sheet-close">Cancelar</button><button class="btn primary" data-act="import-confirm">Restaurar</button></div>`);
  pendingImport = data;
}
let pendingImport = null;
function icsFile() {
  const [h, m] = (S.settings.horaTreino || '18:00').split(':').map(Number);
  const start = weekStart(new Date()); const lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Projeto Evolucao//PT-BR', 'CALSCALE:GREGORIAN'];
  DIAS_TREINO.forEach((d, i) => {
    const dt = addDays(start, i); let first = new Date(dt.getFullYear(), dt.getMonth(), dt.getDate(), h, m);
    if (first < new Date()) first = addDays(first, 7);
    const f = x => `${x.getFullYear()}${pad(x.getMonth() + 1)}${pad(x.getDate())}T${pad(x.getHours())}${pad(x.getMinutes())}00`;
    const end = new Date(first.getTime() + 75 * 60000);
    lines.push('BEGIN:VEVENT', `UID:pe-${d}-${Date.now()}@projeto-evolucao`, `DTSTAMP:${f(new Date())}`, `DTSTART:${f(first)}`, `DTEND:${f(end)}`,
      `RRULE:FREQ=WEEKLY;BYDAY=${['MO', 'TU', 'WE', 'TH', 'FR'][i]}`, `SUMMARY:Treino - ${ROTINA[d].foco}`, `DESCRIPTION:Projeto Evolução: aquecimento\\, ${S.plan[d].exs.length} exercícios e cardio.`,
      'BEGIN:VALARM', 'TRIGGER:-PT15M', 'ACTION:DISPLAY', 'DESCRIPTION:Hora do treino!', 'END:VALARM', 'END:VEVENT');
  });
  lines.push('END:VCALENDAR'); return lines.join('\r\n');
}

/* ================= Eventos ================= */
function onClick(e) {
  const el = e.target.closest('[data-act], [data-tab]'); if (!el) return;
  if (el.dataset.tab) { go(el.dataset.tab); return; }
  const a = el.dataset.act; const d = el.dataset;
  switch (a) {
    case 'go': go(d.v, d.day ? { day: d.day } : {}); break;
    case 'day': viewDay = d.v; render(); break;
    case 'warm': { const L = dayLog(d.day, today(), true); L.warm = !L.warm; save(); render(); if (L.warm) toast('Aquecimento feito. Bora!'); break; }
    case 'flip': { const img = $('#exImg-' + d.v); if (img) { const cur = img.getAttribute('src'); img.src = img.dataset.alt; img.dataset.alt = cur; el.textContent = el.textContent.includes('final') ? 'Ver início do movimento' : 'Ver final do movimento'; } break; }
    case 'set': {
      const L = dayLog(d.day, today(), true); const i = +d.i, s = +d.s; const n = S.plan[d.day].exs[i].series;
      L.sets[i] = L.sets[i] || []; L.sets[i][s] = !L.sets[i][s];
      const all = Array.from({ length: n }, (_, k) => !!L.sets[i][k]).every(Boolean);
      if (L.sets[i][s] && !all) startRest();
      if (all && !L.done[i]) { L.done[i] = true; stopRest(); toast(`${exOf(d.day, i).nome}: concluído!`); checkWorkoutComplete(d.day); }
      if (!all && L.done[i]) L.done[i] = false;
      save(); render(); break;
    }
    case 'ex-done': {
      const L = dayLog(d.day, today(), true); const i = +d.i; const n = S.plan[d.day].exs[i].series;
      L.done[i] = !L.done[i]; L.sets[i] = Array.from({ length: n }, () => L.done[i]);
      if (L.done[i]) { stopRest(); toast(`${exOf(d.day, i).nome}: concluído!`); checkWorkoutComplete(d.day); }
      save(); render(); break;
    }
    case 'cardio-check': { const L = dayLog(d.day, today(), true); L.cardio = !L.cardio; save(); render(); if (L.cardio) toast('Cardio marcado como feito.'); break; }
    case 'finish-workout': {
      const L = dayLog(d.day, today(), true);
      if (L.fim) { L.fim = null; save(); render(); toast('Finalização desfeita.', true); break; }
      const p = dayProgress(d.day);
      if (!p.doneEx && !L.warm) { toast('Marque pelo menos um exercício antes de finalizar.', true); break; }
      L.fim = Date.now(); save(); render();
      toast(p.doneEx === p.n ? 'Treino concluído! Agora é recuperar.' : `Treino registrado (${p.doneEx}/${p.n}). Cada passo conta!`); buzz([100, 60, 100]); break;
    }
    case 'swap': swapSheet(d.day, +d.i); break;
    case 'swap-pick': { $$('.opt', $('#sheetBody')).forEach(o => o.classList.toggle('on', o === el)); break; }
    case 'swap-save': {
      const pick = $('.opt.on', $('#sheetBody')); const e2 = S.plan[d.day].exs[+d.i];
      if (pick) e2.atual = pick.dataset.v;
      e2.series = Math.min(6, Math.max(1, parseInt($('#swSeries').value, 10) || 3)); e2.reps = ($('#swReps').value || '12').trim();
      save(); closeSheet(); render(); toast('Exercício atualizado.'); break;
    }
    case 'rest-add': if (rest) { rest.end += (+d.v) * 1000; tickRest(); } break;
    case 'rest-stop': stopRest(); break;
    case 'cd-start': cardioStart(); break;
    case 'cd-pause': cardioPause(); break;
    case 'cd-resume': cardioResume(); break;
    case 'cd-finish': cardioFinish(); break;
    case 'cd-preset': {
      const P = { int4: { aquec: 5, caminhada: 2, trote: 1, ciclos: 4, desaq: 3, soCaminhada: false }, int5: { aquec: 5, caminhada: 2, trote: 1, ciclos: 5, desaq: 3, soCaminhada: false }, cam15: { aquec: 3, caminhada: 9, trote: 0, ciclos: 1, desaq: 3, soCaminhada: true }, cam10: { aquec: 2, caminhada: 6, trote: 0, ciclos: 1, desaq: 2, soCaminhada: true } }[d.v];
      S.cardio.cfg = Object.assign({}, P); save(); render(); toast('Modelo aplicado.', true); break;
    }
    case 'water': { const k = today(); S.water[k] = Math.max(0, (S.water[k] || 0) + (+d.v)); lastWaterAt = Date.now(); save(); render(); if (+d.v > 0) toast(`Água: ${S.water[k]} copo(s) hoje`); break; }
    case 'food-tab': foodTab = d.v; try { history.replaceState(null, '', d.v === 'compras' ? '#compras' : '#alimentacao'); } catch (e2) { } render(); break;
    case 'meal-done': { const k = today(); S.mealLog[k] = S.mealLog[k] || {}; S.mealLog[k][d.m] = !S.mealLog[k][d.m]; save(); render(); const m = S.meals.find(x => x.id === d.m); if (S.mealLog[k][d.m]) toast(`${m.nome} registrado!`); break; }
    case 'meal-swap': {
      const m = S.meals.find(x => x.id === d.m); const it = m && m.itens.find(x => x.id === d.it); if (!it || !it.alts.length) break;
      const next = it.alts.shift(); it.alts.push(it.t); it.t = next; save(); render(); toast(`Trocado por: ${next}`, true); break;
    }
    case 'meal-edit': mealEditSheet(d.m); break;
    case 'meal-new': mealEditSheet(null); break;
    case 'meal-item-add': $('#meItens').insertAdjacentHTML('beforeend', mealItemRow({ id: uid(), t: '', porcao: '', alts: [] })); $('#meItens').lastElementChild.querySelector('input').focus(); break;
    case 'meal-item-del': el.closest('[data-item]').remove(); break;
    case 'meal-photo-reset': { const m = S.meals.find(x => x.id === d.m); m.fotoCustom = ''; $('#meFotoPrev').src = m.foto; delete $('#meFotoPrev').dataset.custom; save(); el.remove(); toast('Foto padrão restaurada.', true); break; }
    case 'meal-save': {
      const nome = $('#meNome').value.trim(); if (!nome) { toast('Dê um nome para a refeição.', true); $('#meNome').focus(); break; }
      const itens = $$('[data-item]', $('#meItens')).map(r => ({ id: r.dataset.item, t: $('[data-f=t]', r).value.trim(), porcao: $('[data-f=porcao]', r).value.trim(), alts: $('[data-f=alts]', r).value.split(';').map(s => s.trim()).filter(Boolean) })).filter(i => i.t);
      let m = S.meals.find(x => x.id === d.m);
      if (!m) { m = { id: 'r' + uid(), foto: 'img/food/maca.jpg', fotoCustom: '', opcional: true, alternativa: '' }; S.meals.push(m); }
      m.nome = nome; m.hora = $('#meHora').value || m.hora; m.itens = itens;
      const custom = $('#meFotoPrev').dataset.custom; if (custom) m.fotoCustom = custom;
      S.meals.sort((x, y) => (x.hora || '') < (y.hora || '') ? -1 : 1);
      save(true); closeSheet(); render(); toast('Refeição salva.'); break;
    }
    case 'meal-delete': {
      if (el.dataset.sure) { S.meals = S.meals.filter(x => x.id !== d.m); save(); closeSheet(); render(); toast('Refeição excluída.', true); }
      else { el.dataset.sure = '1'; el.textContent = 'Toque de novo para excluir'; }
      break;
    }
    case 'shop-toggle': { const i = S.shop.find(x => x.id === d.v); i.ok = !i.ok; save(); render(); if (i.ok) toast(`${i.nome} no carrinho`, true); break; }
    case 'shop-del': { const i = S.shop.find(x => x.id === d.v); S.shop = S.shop.filter(x => x.id !== d.v); save(); render(); toast(`${i.nome} removido.`, true); break; }
    case 'shop-uncheck': S.shop.forEach(i => { i.ok = false; }); save(); render(); toast('Lista pronta para a próxima compra.', true); break;
    case 'shop-clear': { const n = S.shop.filter(i => i.ok).length; if (!n) { toast('Nenhum item comprado para remover.', true); break; } S.shop = S.shop.filter(i => !i.ok); save(); render(); toast(`${n} item(ns) removido(s).`, true); break; }
    case 'shop-reset': {
      if (el.dataset.sure) { S.shop = defaultState().shop; save(); render(); toast('Lista inicial restaurada.'); }
      else { el.dataset.sure = '1'; el.textContent = 'Toque de novo para confirmar'; }
      break;
    }
    case 'tip': {
      const card = el.closest('.card'); const out = card && card.querySelector('[id^=tipOut]');
      if (out) out.textContent = d.tip; break;
    }
    case 'cal': calMonth = new Date(calMonth.getFullYear(), calMonth.getMonth() + (+d.v), 1); render(); break;
    case 'body-del': S.body = S.body.filter(b => b.id !== d.v); save(); render(); toast('Registro excluído.', true); break;
    case 'notif': {
      if (!('Notification' in window)) { toast('Este navegador não oferece notificações. No iPhone, instale o app na tela inicial (iOS 16.4+).', true); break; }
      Notification.requestPermission().then(r => { S.settings.notif = r === 'granted'; save(); render(); toast(r === 'granted' ? 'Notificações ativadas.' : 'Permissão não concedida.', r !== 'granted'); }).catch(() => toast('Não foi possível pedir permissão aqui.', true));
      break;
    }
    case 'ics': if (EMBED) { toast('Abra o app publicado (GitHub Pages/Netlify) para baixar o arquivo do calendário.', true); break; } download('projeto-evolucao-treinos.ics', icsFile(), 'text/calendar') ? toast('Arquivo do calendário gerado. Abra-o para adicionar.') : toast('Não foi possível gerar o arquivo neste navegador.', true); break;
    case 'export': {
      if (EMBED) {
        const name = `projeto-evolucao-backup-${today()}.json`;
        const fallback = () => { onClick({ target: Object.assign(document.createElement('button'), { dataset: { act: 'export-text' } }) }); toast('Copie o backup como texto.', true); };
        const dl = window.claude && window.claude.use ? window.claude.use('downloads') : Promise.resolve(null);
        dl.then(api => {
          if (!api) return fallback();
          api.save({ filename: name, data: backupJSON() }).then(() => toast('Backup exportado. Guarde o arquivo em Arquivos/iCloud.'))
            .catch(err => { if (err && err.code === 'declined') toast('Exportação cancelada.', true); else fallback(); });
        }).catch(fallback);
        break;
      }
      const ok = download(`projeto-evolucao-backup-${today()}.json`, backupJSON(), 'application/json');
      toast(ok ? 'Backup exportado. Guarde o arquivo em Arquivos/iCloud.' : 'Use "Copiar backup como texto".', !ok); break;
    }
    case 'export-text': {
      openSheet(`<h2>Backup em texto</h2><p class="small muted">Copie todo o texto e guarde em um lugar seguro (Notas, e-mail). Para restaurar, cole um backup no campo e toque em Restaurar.</p>
        <textarea class="input" id="bkText" style="min-height:180px;font-size:12px">${esc(backupJSON())}</textarea>
        <div class="btn-row"><button class="btn primary" data-act="copy-backup">${I.copy} Copiar</button><button class="btn" data-act="paste-restore">Restaurar do texto</button></div>
        <button class="btn ghost" data-act="sheet-close">Fechar</button>`); break;
    }
    case 'copy-backup': {
      const ta = $('#bkText');
      const fb = () => { ta.focus(); ta.select(); toast('Texto selecionado: use Copiar do teclado.', true); };
      try { navigator.clipboard.writeText(ta.value).then(() => toast('Backup copiado!'), fb); } catch (e2) { fb(); }
      break;
    }
    case 'paste-restore': importBackup($('#bkText').value); break;
    case 'import-confirm': if (pendingImport) { S = merge(defaultState(), pendingImport); pendingImport = null; save(true); closeSheet(); go('inicio'); toast('Backup restaurado com sucesso!'); } break;
    case 'reset':
      openSheet(`<h2>Zerar registros?</h2><p class="muted">Isso apaga treinos registrados, cargas, cardios, refeições marcadas, água e medidas. Não dá para desfazer (a não ser que você tenha um backup).</p>
        <div class="stack-sm"><button class="btn danger block" data-act="reset-logs">Zerar registros (mantém perfil, rotina e listas)</button>
        <button class="btn danger block" data-act="reset-all">Restaurar tudo ao padrão de fábrica</button>
        <button class="btn block" data-act="sheet-close">Cancelar</button></div>`); break;
    case 'reset-logs': S.logs = {}; S.loads = []; S.mealLog = {}; S.water = {}; S.cardio.hist = []; S.cardio.ativo = null; S.body = []; save(true); closeSheet(); stopRest(); go('inicio'); toast('Registros zerados.'); break;
    case 'reset-all': S = defaultState(); save(true); closeSheet(); stopRest(); go('inicio'); toast('App restaurado ao padrão.'); break;
    case 'sheet-close': closeSheet(); break;
  }
}
function checkWorkoutComplete(day) {
  const p = dayProgress(day);
  if (p.doneEx === p.n) { setTimeout(() => { toast(`Todos os exercícios de ${ROTINA[day].foco.toLowerCase()} feitos! Falta o cardio?`); beep(880, 0.15, 2); }, 900); }
}
function onInput(e) {
  const el = e.target; const b = el.dataset.bind; if (!b) return;
  if (b === 'kg' || b === 'obs') setLoad(el.dataset.ex, b, el.value);
  else if (b === 'shop-qty') { const i = S.shop.find(x => x.id === el.dataset.id); if (i) { i.qtd = el.value; save(); } }
  else if (b === 'pf') {
    const k = el.dataset.k; let v = el.value;
    if (['idade', 'descanso'].includes(k)) v = parseInt(v, 10) || S.profile[k];
    if (['altura', 'peso'].includes(k)) { const n = parseFloat(String(v).replace(',', '.')); if (!n) return; v = n; }
    S.profile[k] = v; save();
  }
}
function onChange(e) {
  const el = e.target; const b = el.dataset.bind;
  if (b === 'kg' && el.value) toast('Carga salva.', true);
  if (b === 'cfg') { const v = Math.max(0, parseFloat(el.value) || 0); S.cardio.cfg[el.dataset.k] = el.dataset.k === 'ciclos' ? Math.round(v) : v; save(); render(); }
  if (b === 'cfg-so') { S.cardio.cfg.soCaminhada = el.checked; save(); render(); toast(el.checked ? 'Trote trocado por caminhada rápida.' : 'Trote leve reativado.', true); }
  if (b === 'st') { const k = el.dataset.k; S.settings[k] = el.type === 'checkbox' ? el.checked : (['aguaIntervalo', 'aguaMeta'].includes(k) ? parseInt(el.value, 10) || S.settings[k] : el.value); save(); toast('Configuração salva.', true); }
  if (b === 'pf') { save(); if (el.dataset.k === 'nome' || el.dataset.k === 'nivel') render(); }
  if (b === 'load-ex') { loadEx = el.value; render(); }
  if (el.id === 'importFile' && el.files && el.files[0]) { const r = new FileReader(); r.onload = () => importBackup(r.result); r.readAsText(el.files[0]); el.value = ''; }
}
function onSubmit(e) {
  e.preventDefault();
  if (e.target.id === 'shopForm') {
    const nome = $('#shopNome').value.trim(); if (!nome) return;
    S.shop.push({ id: uid(), nome, qtd: $('#shopQtd').value.trim(), cat: $('#shopCat').value, ok: false }); save(); render(); toast(`${nome} adicionado à lista.`);
    setTimeout(() => { const n = $('#shopNome'); n && n.focus(); }, 50);
  }
  if (e.target.id === 'bodyForm') {
    const num = id => { const v = parseFloat(($(id).value || '').replace(',', '.')); return v > 0 ? v : null; };
    const rec = { id: uid(), d: $('#bdD').value || today(), peso: num('#bdPeso'), cintura: num('#bdCintura'), braco: num('#bdBraco') };
    if (!rec.peso && !rec.cintura && !rec.braco) { toast('Preencha ao menos um valor.', true); return; }
    S.body = S.body.filter(b => b.d !== rec.d).concat(rec);
    if (rec.peso && rec.d >= (S.body.filter(b => b.peso).map(b => b.d).sort().pop() || '')) S.profile.peso = rec.peso;
    save(); render(); toast('Registro salvo. Sem pressa: o importante é a tendência.');
  }
}

/* ================= Lembrete de água ================= */
let lastWaterAt = Date.now();
function tickReminders() {
  const st = S.settings; const h = new Date().getHours();
  if (st.lembAgua && h >= 7 && h < 22 && Date.now() - lastWaterAt >= (st.aguaIntervalo || 90) * 60000) {
    lastWaterAt = Date.now(); notify('Hora de beber água', 'Um copo agora ajuda no treino e na disposição.');
  }
}

/* ================= Inicialização ================= */
function init() {
  const app = $('#app');
  app.addEventListener('click', onClick);
  app.addEventListener('input', onInput);
  app.addEventListener('change', onChange);
  app.addEventListener('submit', onSubmit);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !$('#sheet').hidden) closeSheet(); });
  const fromHash = () => { const h = (location.hash || '').replace('#', ''); return ROUTES.includes(h) ? h : null; };
  window.addEventListener('hashchange', () => { const h = fromHash(); if (h && h !== currentRoute.tab) go(h); });
  if (S.cardio.ativo) { go('cardio'); toast('Cardio em andamento retomado.', true); }
  else go(fromHash() || 'inicio');
  setInterval(() => { tickRest(); tickCardio(); }, 250);
  setInterval(tickReminders, 30000);
  document.addEventListener('visibilitychange', () => { if (!document.hidden && S.cardio.ativo && !S.cardio.ativo.pausadoEm) keepAwake(true); });
  if ('serviceWorker' in navigator && /^https:|^http:\/\/(localhost|127\.0\.0\.1)/.test(location.href)) {
    navigator.serviceWorker.register('sw.js').catch(() => { /* ambiente sem suporte (ex.: pré-visualização) */ });
  }
}
window.__PE__ = { get state() { return S; }, go, render };
init();
})();
