"""Personagens originais de exemplo. Copie e troque cores, cabelo, roupa e proporção."""
from base import *; from personagem import *
def _remendo(d, w, h):
    u, v = w, h
    d.rectangle((0, h*.80, w, h), fill='#a86c22'); d.line((0, h*.80, w, h*.80), '#7b4a18', 8)
    d.polygon([(w*.60, h*.42), (w*.72, h*.40), (w*.73, h*.56), (w*.61, h*.57)], fill='#5f7d4c')
    for i in range(6): d.line((w*(.605+.02*i), h*.405, w*(.61+.02*i), h*.43), '#f2dcae', 5); d.line((w*(.615+.02*i), h*.555, w*(.61+.02*i), h*.58), '#f2dcae', 5)
    d.arc((w*.70, h*.02, w*.80, h*.16), 0, 180, '#8a5a1c', 7)
def _cachecol(s, C, E):
    m = desenho('cachecol', '#b8322f'); p = desenho('cachecolb', '#8f2230'); a = Tabua('cach', m, s.mt, 36, 14, 2.6, .006, E); b = Tabua('ponta', p, s.mt, 18, 14, 3, .006, E); s.cach = a, b
    velho = s.pose
    def pose(**q):
        velho(**q); d = {**PADRAO, **q}; Q = Matrix.Rotation(d['torce'], 3, 'Z')@Matrix.Rotation(d['tomba'], 3, 'Y')@Matrix.Rotation(d['inclina'], 3, 'X'); h = V(d['quadril']); L = lambda x, y, z: h+Q@V((x, y, z)); pn = V(d['pano'])
        a.mover([L(.098*math.sin(t), -.085*math.cos(t)-.004, .492+.012*math.sin(t*2+1)) for t in np.linspace(0, 2*math.pi, 17)], [(.030, .034), (.036, .036), (.030, .034), (.036, .036), (.030, .034)], (0, 0, 1), 1); o = L(.055, -.105, .475); b.mover([o, o+Q@V((.022, -.022, -.09))+pn*.3, o+Q@V((.030, -.016, -.20))+pn*.9], [(.030, .014), (.042, .012), (.050, .010)], Q@V((0, -1, 0)), .8); return s
    s.pose = pose
def teo():
    return Personagem('teo', pele='#9a5f3f', sombra='#a07a98', cabelo='#3a1a24', bolas=cabelo_cacheado(1.12, .055, 5, 0, .40), roupa='#d59a3a', calca='#4a5478', desenho_tronco=_remendo, extra=_cachecol, brilho='#8a4f5c',
        saia=dict(cores=['#c98c30', '#b87a28'], comp=.13, larg=.052, n=11, cinto='#5a3426'))
def _camisa(d, w, h):
    for i in range(0, w, 128): d.rectangle((i, 0, i+44, h), fill='#2f5a48')
    for j in range(0, h, 150): d.rectangle((0, j, w, j+40), fill='#24473c')
    d.rectangle((0, h*.97, w, h), fill='#caa06a')
def bras():
    L = [(V((0, .035, .03)), R*1.01)]+[(p, r) for p, r in cabelo_cacheado(.86, .0, 9, .1, .52, .82)[1:]]
    return Personagem('bras', pele='#e3ab84', sombra='#a78ba0', cabelo='#a1481f', bolas=L, roupa='#3c7058', calca='#5c4636', bota='#3b2a2a', manga=.56, desenho_tronco=_camisa, altura=1.0, largura=1.34, barba='#a1481f', iris='#3f6a58', brilho='#d9803f')
