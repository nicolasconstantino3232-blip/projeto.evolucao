"""Mede o que o olho cansa de procurar. python mede.py <video> [saida.json]
Aponta SUSPEITAS, não erros: cada linha precisa ser conferida com recorte.py antes de virar crítica."""
import cv2, numpy as np, sys, json, subprocess, re
v = sys.argv[1]; c = cv2.VideoCapture(v); fps = c.get(5) or 30; W, H = int(c.get(3)), int(c.get(4)); e = 320/max(W, H); w, h = int(W*e)//8*8, int(H*e)//8*8; G = []; C = []
while True:
    ok, i = c.read()
    if not ok: break
    s = cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA); C.append(cv2.GaussianBlur(s, (3, 3), 0)); G.append(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY))
n = len(G); t = lambda q: round(q/fps, 2); R = dict(arquivo=v, largura=W, altura=H, fps=round(fps, 2), quadros=n, segundos=round(n/fps, 2)); D = np.array([0.]+[float(np.abs(C[k].astype(np.int16)-C[k-1]).mean()) for k in range(1, n)]); hi = [cv2.calcHist([x], [0, 1, 2], None, [6, 6, 6], [0, 256]*3).ravel()/x[..., 0].size for x in C]
dh = np.array([0.]+[float(np.abs(hi[k]-hi[k-1]).sum()/2) for k in range(1, n)]); loc = lambda k, r=8: float(np.median(np.r_[D[max(1, k-r):k], D[k+1:k+1+r], 1e-6])); par = lambda k: float(np.corrcoef(cv2.Laplacian(cv2.GaussianBlur(G[k-1], (5, 5), 0), cv2.CV_32F).ravel(), cv2.Laplacian(cv2.GaussianBlur(G[k], (5, 5), 0), cv2.CV_32F).ravel())[0, 1])   # clarão muda a luz mas não o desenho
cortes = [k for k in range(1, n) if D[k] > 9 and D[k] > 3.2*loc(k) and dh[k] > .22 and not par(k) > .45]
gr = []; [gr[-1].append(k) if gr and k-gr[-1][-1] <= 5 else gr.append([k]) for k in cortes]; R['quadros_de_impacto_s'] = [t(g[0]) for g in gr if len(g) > 1]; pl_ = [g[0] for g in gr if len(g) == 1 or np.nan_to_num(np.corrcoef(G[max(0, g[0]-1)].ravel(), G[min(n-1, g[-1]+1)].ravel())[0, 1]) < .6]   # trocas coladas = quadro de impacto; só conta como corte se o desenho de depois for outro
R['cortes_s'] = [t(k) for k in pl_]; pl = np.diff([0]+pl_+[n])/fps; R['planos'] = dict(quantos=len(pl), media_s=round(float(pl.mean()), 2), menor_s=round(float(pl.min()), 2), maior_s=round(float(pl.max()), 2))
# quadros repetidos: movimento aos saltos
rep = [k for k in range(1, n) if D[k] < .06]; R['quadros_repetidos'] = len(rep); R['desenhos_por_segundo'] = round((n-len(rep))/(n/fps), 1)
# câmera (escala e deslocamento do quadro inteiro) e o que se mexe além dela
cam, vivo, novo = np.zeros(n), np.zeros(n), np.zeros(n); onde = [None]*n; bw, bh = w//8, h//16 if h > w else h//8; ny, nx = h//bh, w//bw
def alinha(a, b):
    p = cv2.goodFeaturesToTrack(a, 160, .01, 7)
    if p is None or len(p) < 12: return None
    r, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(21, 21), maxLevel=3); ok = st.ravel() == 1
    if ok.sum() < 12: return None
    M, _ = cv2.estimateAffinePartial2D(p[ok], r[ok], ransacReprojThreshold=1.5); return M
corte = set(cortes)
for k in range(1, n):
    if k in corte or k in rep: continue
    M = alinha(G[k-1], G[k])
    if M is None: M = np.eye(2, 3)
    ce = M@np.array([w/2, h/2, 1])-np.array([w/2, h/2]); cam[k] = np.hypot(*ce)/h*100*fps+abs(np.hypot(M[0, 0], M[1, 0])-1)*50*fps*.5
    q = cv2.warpAffine(C[k-1], M, (w, h), borderMode=cv2.BORDER_REPLICATE); d = np.abs(q.astype(np.int16)-C[k]).max(2).astype(np.float32); d[:4] = d[-4:] = 0; d[:, :4] = d[:, -4:] = 0; b = cv2.resize(d[:ny*bh, :nx*bw], (nx, ny), interpolation=cv2.INTER_AREA); vivo[k] = float((d > 14).mean())*100; novo[k] = float(b.max()); onde[k] = np.unravel_index(int(b.argmax()), b.shape)
su = np.convolve(cam, np.ones(7)/7, 'same'); R['camera_%altura_por_s'] = dict(media=round(float(su.mean()), 1), pico=round(float(su.max()), 1), pico_em_s=t(int(su.argmax())))
R['camera_rapida_s'] = [t(k) for k in range(0, n, int(fps/2)) if su[k] > 28]
# estalo: um pedaço da tela muda muito em 1 quadro só (coisa que surge, some ou pula)
es = []
for k in range(3, n-3):
    if any(abs(k-q) < 3 for q in corte) or onde[k] is None: continue
    viz = np.median([novo[j] for j in range(max(1, k-6), min(n, k+7)) if j != k and j not in corte]); fica = float(np.abs(C[k+2].astype(np.int16)-C[k-2]).max(2)[onde[k][0]*bh:(onde[k][0]+1)*bh, onde[k][1]*bw:(onde[k][1]+1)*bw].mean())
    if novo[k] > 26 and novo[k] > 2.4*viz+6 and fica > 18: es.append((round(novo[k]/(viz+4), 1), k))
es = sorted(es, reverse=True)[:14]; R['estalos'] = [dict(s=t(k), quadro=k, forca=f, onde=dict(x=round((onde[k][1]+.5)/nx, 2), y=round((onde[k][0]+.5)/ny, 2))) for f, k in sorted(es, key=lambda q: q[1])]
# parado demais: quase nada se mexe além da câmera por mais de 1,5 s
pa = np.convolve((vivo < .35).astype(float), np.ones(int(fps*.5))/int(fps*.5), 'same') > .85; T_ = []; k = 0
while k < n:
    if pa[k]:
        j = k
        while j < n and pa[j]: j += 1
        if (j-k)/fps > 1.5: T_.append([t(k), t(j)])
        k = j
    k += 1
R['trechos_quase_parados_s'] = T_
# clarão, escuro e pisca-pisca
lu = np.array([x.mean()/255 for x in G]); cla = [k for k in range(n) if lu[k] > .86]; esc = [k for k in range(n) if lu[k] < .035]
def juntos(L):
    o = []
    for k in L: (o[-1].__setitem__(1, k) if o and k-o[-1][1] <= 2 else o.append([k, k]))
    return [[t(a), t(b+1)] for a, b in o]
R['tela_branca_s'] = juntos(cla); R['tela_preta_s'] = juntos(esc); dl = np.diff(lu); pi = [k for k in range(1, n-2) if abs(dl[k-1]) > .035 and abs(dl[k]) > .035 and dl[k-1]*dl[k] < 0 and k not in corte and k+1 not in corte]; R['pisca_s'] = [t(k) for k in pi]
seg = np.bincount((np.array(pi)/fps).astype(int)) if pi else np.zeros(1, int); R['pisca_mais_de_3_por_s'] = [int(k) for k in np.where(seg > 3)[0]]
# som: volume, picos, buracos e fim cortado (medido, não ouvido)
a = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', v, '-af', 'ebur128=peak=true,silencedetect=n=-42dB:d=0.6', '-f', 'null', '-'], capture_output=True, text=True).stderr
if 'Audio:' in a:
    g = lambda p: (lambda m: float(m[-1]) if m else None)(re.findall(p, a)); som = dict(volume_LUFS=g(r'I:\s+(-?[\d.]+) LUFS'), variacao_LU=g(r'LRA:\s+(-?[\d.]+) LU'), pico_dB=g(r'Peak:\s+(-?[\d.]+) dBFS'), silencios_s=[[round(float(x), 1), round(float(y), 1)] for x, y in re.findall(r'silence_start: (-?[\d.]+)[\s\S]*?silence_end: ([\d.]+)', a)])
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout; x = np.frombuffer(p, '<i2')/32768.; som['duracao_s'] = round(len(x)/8000, 2); f_ = x[-1200:]; som['acaba_cortado'] = bool(len(f_) and np.sqrt((f_**2).mean()) > .05); R['som'] = som
else: R['som'] = None
if len(sys.argv) > 2: json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
for k, x in R.items(): print(f'{k}: {json.dumps(x, ensure_ascii=False)}')
