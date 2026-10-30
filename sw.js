/* Service worker: funcionamento offline do Projeto Evolução */
const CACHE = 'projeto-evolucao-v1';
const ASSETS = [
"./",
"index.html",
"manifest.webmanifest",
"css/app.css",
"js/data.js",
"js/app.js",
"icons/apple-touch-icon.png",
"icons/favicon.png",
"icons/icon-192.png",
"icons/icon-512.png",
"icons/icon-maskable-512.png",
"img/food/banana.jpg",
"img/food/cafe.jpg",
"img/food/cebola.jpg",
"img/food/cenoura.jpg",
"img/food/folhas.jpg",
"img/food/maca.jpg",
"img/food/pepino.jpg",
"img/food/tomate.jpg",
"img/ex/ab_crunch_machine-0.jpg",
"img/ex/ab_crunch_machine-1.jpg",
"img/ex/barbell_hip_thrust-0.jpg",
"img/ex/barbell_hip_thrust-1.jpg",
"img/ex/bench_dips-0.jpg",
"img/ex/bench_dips-1.jpg",
"img/ex/bent_over_two-dumbbell_row-0.jpg",
"img/ex/bent_over_two-dumbbell_row-1.jpg",
"img/ex/bodyweight_squat-0.jpg",
"img/ex/bodyweight_squat-1.jpg",
"img/ex/butt_lift_bridge-0.jpg",
"img/ex/butt_lift_bridge-1.jpg",
"img/ex/butterfly-0.jpg",
"img/ex/butterfly-1.jpg",
"img/ex/cable_chest_press-0.jpg",
"img/ex/cable_chest_press-1.jpg",
"img/ex/cable_crunch-0.jpg",
"img/ex/cable_crunch-1.jpg",
"img/ex/cable_seated_lateral_raise-0.jpg",
"img/ex/cable_seated_lateral_raise-1.jpg",
"img/ex/chair_squat-0.jpg",
"img/ex/chair_squat-1.jpg",
"img/ex/close-grip_front_lat_pulldown-0.jpg",
"img/ex/close-grip_front_lat_pulldown-1.jpg",
"img/ex/crunches-0.jpg",
"img/ex/crunches-1.jpg",
"img/ex/dumbbell_bench_press-0.jpg",
"img/ex/dumbbell_bench_press-1.jpg",
"img/ex/dumbbell_bicep_curl-0.jpg",
"img/ex/dumbbell_bicep_curl-1.jpg",
"img/ex/dumbbell_flyes-0.jpg",
"img/ex/dumbbell_flyes-1.jpg",
"img/ex/dumbbell_lunges-0.jpg",
"img/ex/dumbbell_lunges-1.jpg",
"img/ex/dumbbell_shoulder_press-0.jpg",
"img/ex/dumbbell_shoulder_press-1.jpg",
"img/ex/goblet_squat-0.jpg",
"img/ex/goblet_squat-1.jpg",
"img/ex/hammer_curls-0.jpg",
"img/ex/hammer_curls-1.jpg",
"img/ex/jogging_treadmill-0.jpg",
"img/ex/jogging_treadmill-1.jpg",
"img/ex/leg_extensions-0.jpg",
"img/ex/leg_extensions-1.jpg",
"img/ex/leg_press-0.jpg",
"img/ex/leg_press-1.jpg",
"img/ex/leverage_chest_press-0.jpg",
"img/ex/leverage_chest_press-1.jpg",
"img/ex/leverage_incline_chest_press-0.jpg",
"img/ex/leverage_incline_chest_press-1.jpg",
"img/ex/leverage_shoulder_press-0.jpg",
"img/ex/leverage_shoulder_press-1.jpg",
"img/ex/lying_leg_curls-0.jpg",
"img/ex/lying_leg_curls-1.jpg",
"img/ex/machine_bicep_curl-0.jpg",
"img/ex/machine_bicep_curl-1.jpg",
"img/ex/machine_preacher_curls-0.jpg",
"img/ex/machine_preacher_curls-1.jpg",
"img/ex/one-arm_dumbbell_row-0.jpg",
"img/ex/one-arm_dumbbell_row-1.jpg",
"img/ex/plank-0.jpg",
"img/ex/plank-1.jpg",
"img/ex/pushups-0.jpg",
"img/ex/pushups-1.jpg",
"img/ex/seated_cable_rows-0.jpg",
"img/ex/seated_cable_rows-1.jpg",
"img/ex/seated_calf_raise-0.jpg",
"img/ex/seated_calf_raise-1.jpg",
"img/ex/seated_leg_curl-0.jpg",
"img/ex/seated_leg_curl-1.jpg",
"img/ex/side_lateral_raise-0.jpg",
"img/ex/side_lateral_raise-1.jpg",
"img/ex/single_leg_glute_bridge-0.jpg",
"img/ex/single_leg_glute_bridge-1.jpg",
"img/ex/standing_calf_raises-0.jpg",
"img/ex/standing_calf_raises-1.jpg",
"img/ex/thigh_abductor-0.jpg",
"img/ex/thigh_abductor-1.jpg",
"img/ex/triceps_pushdown-0.jpg",
"img/ex/triceps_pushdown-1.jpg",
"img/ex/triceps_pushdown_-_rope_attachment-0.jpg",
"img/ex/triceps_pushdown_-_rope_attachment-1.jpg",
"img/ex/walking_treadmill-0.jpg",
"img/ex/walking_treadmill-1.jpg",
"img/ex/wide-grip_lat_pulldown-0.jpg",
"img/ex/wide-grip_lat_pulldown-1.jpg"
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Fontes do Google: guarda em cache na primeira vez que carregarem
  if (url.hostname.endsWith('googleapis.com') || url.hostname.endsWith('gstatic.com')) {
    e.respondWith(caches.open(CACHE).then(c => c.match(req).then(hit => hit || fetch(req).then(r => { c.put(req, r.clone()); return r; }).catch(() => hit))));
    return;
  }
  if (url.origin !== location.origin) return;
  // Páginas: rede primeiro (para receber atualizações), cache se estiver offline
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => { const cp = r.clone(); caches.open(CACHE).then(c => c.put('index.html', cp)); return r; }).catch(() => caches.match('index.html')));
    return;
  }
  // Demais arquivos: cache primeiro
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => { if (r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); } return r; })));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({ type: 'window' }).then(cs => cs.length ? cs[0].focus() : self.clients.openWindow('./')));
});
