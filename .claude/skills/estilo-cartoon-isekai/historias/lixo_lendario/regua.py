"""python regua.py cena:t1,t2,... [cena:...] → onde caem na tela (0 a 1; 0,0 = canto de cima à esquerda) cabeça, pés e mãos de cada um e a cabeça do dragão. Sem render."""
import sys; _s = sys.argv[:]; sys.argv = [_s[0], '/tmp', 'x', '162', '2']; exec(open(__import__('os').path.dirname(__import__('os').path.abspath(_s[0]))+'/filme.py').read().split("if __name__ == '__main__':\n    r.use")[0])
def na(p): v = wcv(sc, cam, V(p)); return '%5.2f,%5.2f%s' % (v.x, 1-v.y, '' if v.z > 0 else '(atrás)')
def solta(cs):
    for a in cs:
        n, ts = a.split(':')
        for t in ts.split(','):
            t = float(t); I = monta_quadro(n, t); L = [f"{n} {t:.2f}"]
            for k, h in GENTE.items():
                if h.raiz.location.z > -99: L.append(f"{k} cab {na(h.cb.matrix_world.translation+V((0, 0, .12)))} pe {na(h.raiz.location)} mE {na(mao(h, 'E'))} mD {na(mao(h, 'D'))}")
            if not DG.raiz.hide_render if hasattr(DG, 'raiz') else True: q = DG.ponta('cab'); L.append(f"DRAGAO {na(q)} em ({q.x:.2f},{q.y:.2f},{q.z:.2f})")
            print(' | '.join(L), flush=True)
if __name__ == '__main__': solta(_s[1:])
