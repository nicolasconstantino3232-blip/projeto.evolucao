"""ACABAMENTO do episódio 1 em 2K. python3 ep_fim.py <pasta exr> <pasta jpg> [cena:quadro,... | cena,...]
Mesma imagem de prova_fim.py; aqui ficam o relógio, as legendas, os nomes, as barras e a escolha. Quadro que ainda não existe é pulado."""
import sys, os, math, json; B_ = sys.argv[:]; sys.argv = ['prova_fim.py']; import prova_fim as PF, roteiro2 as R2; from prova_fim import *
PF.ORDEM = ORDEM = R2.ORDEM; INI = R2.INI; AQ = os.path.dirname(os.path.abspath(__file__))
EXPO = dict(boca=1.7, bicho=1.7, balde=1.7, espada=1.7, cel=1.7, portao=1.55, olha=1.7, ninguem=1.55, clang=1.7, viu=1.8, grade=1.75, saco=1.75, conserto=1.75, zero=1.75, patada=2.05, sabao=1.75, saida=1.95, patina=1.9, junta=1.7, bote=1.75, varrida=1.75, luz=1.75, poder=1.55, credito=1.55, escolha=1.6)
CORTE = dict(conserto=(.62, 1.22, 1.82, 2.40), bote=(1.02,), luz=(1.62,))   # cortes dentro da cena: o desfoque não olha para o outro lado
TX = dict(e_nove='Esse dragão *morreu* | faz nove minutos. | Em *um minuto…* | ele *volta.*', e_ganho='Herói ganha | pra *matar.* | Eu ganho | pra *limpar.*', e_lixo='*Lixo* de herói. | Cinquenta centavos | o quilo.', e_faltam='Só faltam… | *quarenta mil quilos.*', e_guarda='Tem alguém | lá dentro?', e_ninguem='Não. | *Ninguém.*', e_viu='…Ele *me viu.*', e_sem='Tá. | Sem *porta.* | Sem *espada.* | Sem *herói.*', e_disso='…*Lixo.* | Disso eu *entendo.*', e_nao='Não, não, | não, *não!*', e_limpo='…*Limpo.*', e_poder='Lixo de *dragão…* | vira *poder?*', e_luz='Viram essa *luz?!* | Fui *eu!*', e_quer='Qual dos dois… | ele vai *odiar* mais?')
RELOGIO = dict(boca=60., bicho=53.8, balde=46.2, espada=41.8, cel=35.7, portao=30.4, olha=27.3, ninguem=25.8, clang=21.7, viu=19.5, grade=17., saco=12.5, conserto=6.8, zero=1.3)   # quanto falta no primeiro quadro de cada cena; dentro dela o tempo é o de verdade, e só pula no corte
_T = json.load(open(AQ+'/voz/tempos2.json'))
def _cartoes():
    C = {}
    for k, n, ini, _ in R2.FALAS:
        if k not in TX: continue
        pal = _T[k]['p']; dur = _T[k]['dur']; j = 0; B = []
        for seg in TX[k].split('|'): w = seg.split(); B.append([(x, ini+pal[j+m][1]) for m, x in enumerate(w)]); j += len(w)
        assert j == len(pal), (k, j, len(pal)); fim = dict(ORDEM)[n]/30
        for m, L in enumerate(B): C.setdefault(n, []).append((L[0][1]-.06, min(fim+1, B[m+1][0][1]-.06 if m+1 < len(B) else ini+dur+.30), L))
    C.setdefault('zero', []).append((3.04, 3.80, [('…Oi.', 3.10)])); C.setdefault('saida', []).append((1.50, 2.36, [('*Sabão.*', 1.55)])); return C
CART = _cartoes()
def legenda(C, n, t, MT, y=2010, tam=112):
    for a, b, L in CART.get(n, ()):
        if not a <= t < b: continue
        dentro = False; E = []
        for w, s in L: am = '*' in w or dentro; E.append((w.replace('*', ''), s, am)); dentro = (not dentro) if w.count('*') == 1 else dentro
        tm = tam; lg = MT.larg; esp = lg(' ', tm)
        while sum(lg(w, tm) for w, _, _ in E)+esp*(len(E)-1) > 1240: tm -= 4; esp = lg(' ', tm)
        x = W/2-(sum(lg(w, tm) for w, _, _ in E)+esp*(len(E)-1))/2; sa = lim((b-t)/.10)
        for w, s, am in E:
            u = lim((t-s+.06)/.11); q = 1+.05*math.sin(math.pi*u); u > 0 and C.texto(x+lg(w, tm)/2, y+(1-u)**2*26, w, tm*q, MT.AMB if am else (255, 255, 255), u*sa, 'mm', 'Black', 14); x += lg(w, tm)+esp
def barra(C, MT, a, vida, dano, y=300): # vida do chefão, no alto
    w = 1080; x0 = W/2-w/2; C.texto(x0+4, y-52, 'DRAGÃO DE BRASA', 66, MT.CREME, a, 'lm', 'Black', 9); C.texto(x0+w-4, y-52, 'NV 40', 66, MT.AMB, a, 'rm', 'Black', 9); C.caixa(x0-8, y-14, x0+w+8, y+34, 26, (20, 8, 16), .86*a, (255, 226, 170), 5); dano > vida+.004 and C.caixa(x0, y-6, x0+w*dano, y+26, 16, (255, 240, 200), a); vida > .004 and C.caixa(x0, y-6, x0+w*vida, y+26, 16, (226, 44, 44), a)
def telas(C, n, t, MT, x):
    cx = W/2
    if n in RELOGIO:
        v = RELOGIO[n]-t; s = max(0, math.ceil(v-1e-6)); vi = s <= 10; p = math.exp(-((-v) % 1)*8); some = sua((t-1.95)/.30) if n == 'zero' else 0; g = 190 if n in ('zero', 'conserto') else 156; rua = n in ('portao', 'ninguem'); MT.relogio(C, s, 1-some, cx=W-330 if rua else cx, y=330 if g == 190 else 282, tam=(g-20*rua)*(1+(.10 if vi else .035)*p*(t > .04)), alerta=vi, rotulo='O DRAGÃO VOLTA EM' if n == 'boca' and t < 5.6 else '')
    if n == 'bicho' and t > 3.32: # título
        u = lim((t-3.32)/.13); z = 1.55-.55*u+.03*sua((t-3.45)/1.1); C.texto(cx, 1120, 'LIXO', 330*z, (255, 255, 255), u, 'mm', 'Black', 26); u2 = lim((t-3.50)/.13); C.texto(cx, 1436, 'LENDÁRIO', 268*(1.5-.5*u2+.03*sua((t-3.6)/1.)), MT.OURO, u2, 'mm', 'Black', 26)
    if n == 'balde': MT.nome(C, (t-.10)/1., sua((t-2.15)/.2), 'NINA', 'FAXINEIRA  ·  NÍVEL 0', MT.AZUL, y=1720)
    if n == 'espada' and 2.0 < t < 3.75: MT.cartao(C, t-2.0, sua((t-3.5)/.2), [('ESPADA QUEBRADA', 62, MT.CREME), ('LIXO  ·  R$ 0,50 O QUILO', 72, MT.AMB)], cx, 480, 1010, (196, 186, 214))
    if n in ('portao', 'ninguem', 'credito'): selo(C, MT, t)
    if n == 'portao': MT.nome(C, (t-.10)/1., sua((t-1.22)/.18), 'VALENTE', 'HERÓI Nº 1  ·  NÍVEL 87', MT.OURO, y=1720)
    if n == 'clang' and 1.0 < t < 1.98: u = lim((t-1.0)/.12); C.texto(cx, 760, 'TRANCADO', 220*(1.5-.5*u), MT.VERM, u*(1-sua((t-1.82)/.15)), 'mm', 'Black', 18)
    if n in ('patada', 'sabao', 'saida', 'patina', 'junta', 'bote', 'varrida'):
        d = lim((t-.76)/.18) if n == 'varrida' else 0; barra(C, MT, sua((t-.1)/.3) if n == 'patada' else 1-sua((t-1.75)/.3) if n == 'varrida' else 1., 1-sai9(d), 1-sua((t-1.05)/.35) if n == 'varrida' else 1.)
        if n == 'varrida': MT.ganho(C, (t-.80)/1.15, '999.999', 800, 960, (255, 240, 150), 220)
    if n == 'junta' and .40 < t < 1.60: u = lim((t-.40)/.2); C.texto(cx, 560, 'LIXO + LIXO = ?', 130*(.7+.3*MT.quica(u)), MT.AZUL, u*(1-sua((t-1.50)/.10)), 'mm', 'Black', 14)
    if n == 'junta' and t > 1.95: MT.cartao(C, t-1.95, 0, [('ITEM LENDÁRIO', 66, MT.OURO), ('VASSOURA DO FIM', 118, (255, 255, 255)), ('lixo + lixo', 58, MT.AZUL)], cx, 1900, 1210, MT.OURO, .88)
    if n == 'poder' and .10 < t < 1.72: MT.cartao(C, t-.10, sua((t-1.50)/.2), [('DRAGÃO APAGADO', 108, MT.OURO), ('PRIMEIRA VEZ NA HISTÓRIA', 70, MT.CREME)], cx, 380, 1290, MT.OURO)
    if n == 'poder':
        for a, tx, px, cor in ((2.35, 'FOGO', 300, (255, 140, 50)), (3.35, 'ASAS', W-300, MT.AZUL)): u = lim((t-a)/.25); u > 0 and C.texto(px, 690, tx, 128*(.7+.3*MT.quica(u)), cor, u, 'mm', 'Black', 15)
        if t > 3.95: u = lim((t-3.95)/.2); C.texto(cx, 400, 'ESCOLHA UM PODER', 118*(1.25-.25*u), (255, 255, 255), u, 'mm', 'Black', 15)
    if n == 'escolha' and t < 4.75: MT.cartao(C, t+.6 if t < .1 else t+.5, sua((t-4.45)/.25), [('VOCÊ SÓ FICA COM UM', 92, (255, 255, 255)), ('O OUTRO SOME PARA SEMPRE', 66, MT.AMB)], cx, 330, 1250, MT.AMB)
    if n == 'escolha' and t > 4.62:
        v = t-4.62; f = sua(v/.25); yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; x *= 1-f*(.62*np.clip((yy-.50)/.10, 0, 1)); pa = sua((t-5.0)/.2)*(1-sua((t-5.65)/.2)); pb = sua((t-5.82)/.2)*(1-sua((t-6.45)/.2)); FO = (255, 140, 50); C.texto(cx, 420, 'QUAL PODER', 128, (255, 255, 255), sua((v-.05)/.2), 'mm', 'Black', 15); C.texto(cx, 560, 'ELA PEGA?', 128, MT.AMB, sua((v-.12)/.2), 'mm', 'Black', 15)
        for q_, x_, c_, L_, no, su, at in ((pa, 382, FO, 'A', 'FOGO', ('derreter', 'o portão'), .18), (pb, 1058, MT.AZUL, 'B', 'ASAS', ('sair voando', 'por cima dele'), .40)): q_ > .02 and C.forma(x_-305-18*q_, 1430-18*q_, x_+305+18*q_, 2050+18*q_, 66, c_, .75*q_); MT.carta(C, x, x_, 1430-9*q_, 610+18*q_, 620+18*q_, L_, no, su, c_, (v-at)/.55)
        a = sua((v-.85)/.3); C.texto(cx, 2150, 'COMENTE  A  OU  B', 104*(1+.02*math.sin(v*7)), MT.AMB, a, 'mm', 'Black', 13); C.texto(cx, 2244, 'o mais votado vira o poder da Nina', 60, MT.CREME, a, 'mm', 'Bold', 9)
    legenda(C, n, t, MT, y=2010)
def sai9(u): u = lim(u); return 1-(1-u)**3
def selo(C, MT, t): l1 = 118+MT.larg('AO VIVO', 60); C.caixa(70, 270, 70+l1, 378, 26, (214, 34, 44), .96); C.forma(98, 305, 136, 343, 99, (255, 255, 255), .55+.45*math.sin(t*6)); C.texto(156, 325, 'AO VIVO', 60, anc='lm', cont=0)
def um(a):
    D, S, n, i, k = a; cv2.setNumThreads(1); f = le(D, n, i)
    if f is None: return None
    sys.argv = ['monta.py']; import monta as MT; t = i/30; q = [math.ceil(c*30-1e-6) for c in CORTE.get(n, ())]; x = borra(f, None if i in q else le(D, n, i-1), None if i+1 in q else le(D, n, i+1)); ex = EXPO[n]*(1+.35*sua((t-1.3)/.6) if n == 'zero' else 1); x = lente(amplia(filme(x, ex, k)), k).astype(np.float32); C = MT.Camada(); telas(C, n, t, MT, x); x = x if C.nada else C.junta(x); cv2.imwrite(f'{S}/{k:05d}.jpg', (np.clip(x, 0, 1)[..., ::-1]*255+.5).astype(np.uint8), [1, 96]); return k
if __name__ == '__main__':
    D, S = B_[1:3]; os.makedirs(S, exist_ok=True); so = {tuple(q.split(':')) for q in B_[3].split(',')} if len(B_) > 3 else None; L = []; k = 0
    for n, q in ORDEM: L += [(D, S, n, i, k+i) for i in range(q)]; k += q
    L = [a for a in L if so is None or (a[2],) in so or (a[2], str(a[3])) in so]
    with Pool(int(os.environ.get('NP', '4'))) as p: r = [x for x in p.imap_unordered(um, L, 2) if x is not None]
    print('prontos', len(r), 'de', len(L))
