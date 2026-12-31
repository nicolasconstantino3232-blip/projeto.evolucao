"""CAPA DO EPISÓDIO: o dragão ruge por cima da Nina, que oferece os dois poderes sem ligar para ele. python capa_plano.py pontos|fundo|gente|sombra|brasa|rascunho <pasta> (LISTA=1). A arte final é montada em capa.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import palco; from parte4_planos import *
class PlanoCapa(Plano):
    n = 3; T0 = 0.; roda = RODA3; cor_brasa = '#ffb050'; brasa = (0, 1, 2); SAI, CHEGA = -99, -50
    def monta(s):
        fi = s.n+4; Q = tuple(float(x) for x in os.environ.get('CABECA', '.18,3.0,4.15,-20,8').split(',')); q = (Q[:3], Q[3:], 46, 0, 0)
        corpo_bicho(s, (POSB[0]-.75, 8.8, POSB[2]), [(0, *q), (fi, *q)], asas=[(0, -10, 0, 'c'), (fi, -10, 0)], olhos=[(0, 1.35), (fi, 1.35)])
        NI = s.NI = nina(); luz_gente(); P = s.P = V((0, .95, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=0.); h.pes('E', ((P.x-.17, P.y), -16)); h.pes('D', ((P.x+.17, P.y+.02), 18))
        h.col('quad', (0, (0, -.02, -.02)), (fi, (0, -.02, -.02))); h.col('tronco', (0, (4, 0, 0)), (fi, (4, 0, 0))); h.col('cab', (0, (-3, -6, 0)), (fi, (-3, -6, 0)))
        for c in 'ED': b = (58, 56, 0, 44); h.col('br'+c, (0, b), (fi, b)); h.col('mu'+c, (0, (0, 0, 80 if c == 'E' else -80))); h.col('de'+c, (0, 'aberta'))
        h.rosto((-99, dict(boca='torta', sono=.36, sobry=(-.1, .5)))); h.assa(fi)
        k = ((0, .95), 2.35, 0, .62, (0, 1.2, 1.78), 21.5); s.C = girando((0, *k), (fi, *k))
    def folha(s): return [('nina', s.F)]
    orbes = PlanoPoderes.orbes; marca = PlanoPoderes.marca
    def poe(s, f): s.fq = f; s.F.pose(f); s.BI.pose(f, **G7); luz_de_fogo(s, .35); bpy.context.view_layer.update(); s.b, s.na, _ = s.D.ponta(); s.o = s.orbes(f)
    def camera(s, f): de, pa, le, _ = v_giro(s.C.em(f), 0., 0.); return de, pa, le, 0.
    def luz_brasa(s, f): return s.o[0].lerp(s.o[1], .3)+V((0, -.05, .05)), 30.
if __name__ == '__main__': palco.roda(PlanoCapa, sys.argv[1], sys.argv[2], (0, 9999, 1))
