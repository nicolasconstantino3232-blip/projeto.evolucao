"""Texturas pintadas da pasta texturas/pintadas. mat = textura('casa_tijolo', 0, escala=.6): projeta em caixa, sem precisar de UV. escala = metros por repetição."""
import os, glob
from base import *
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'texturas', 'pintadas')
def lista(grupo): return sorted(glob.glob(f'{PASTA}/{grupo}/*'))
def textura(grupo, qual=0, escala=1., cor=None, nevoa=False):
    L = lista(grupo); f = L[qual % len(L)] if isinstance(qual, int) else next(x for x in L if qual in x); s = No(f'{grupo}_{qual}'); im = bpy.data.images.load(f, check_existing=True); im.alpha_mode = 'CHANNEL_PACKED'
    p = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeNewGeometry').outputs['Position'], 1: (1/escala,)*3}, operation='MULTIPLY').outputs[0]; t = s.n('ShaderNodeTexImage', {0: p}, image=im, projection='BOX', projection_blend=.15); c = t.outputs[0]
    if cor: c = s.mistura(1., c, srgb(cor), 'MULTIPLY')
    sh = s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]
    if nevoa: from floresta import com_nevoa; sh = com_nevoa(s, sh)
    if f.endswith('.png'): sh = s.n('ShaderNodeMixShader', {0: t.outputs[1], 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: sh}).outputs[0]   # folha, grade, faixa: recorte
    return s.fim(sh)
