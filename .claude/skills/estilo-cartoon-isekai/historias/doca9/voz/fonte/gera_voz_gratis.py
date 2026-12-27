"""NARRAÇÃO: grava cada fala frase por frase, apara o silêncio, junta com pausa de verdade e guarda onde cada frase começa e acaba (tempos.json).
Voz sintética local Kokoro-82M (Apache-2.0), português do Brasil, voz pm_alex. Precisa de: pip install onnxruntime soundfile phonemizer espeakng-loader kokoro-onnx
uso: MODELO=<pasta com kokoro-q8.onnx e voices/pm_alex.bin> python gera_voz.py <pasta de saída>
O modelo sai do npm (kokoro-js e kokoro-q8-shards); as vozes ficam em package/voices do kokoro-js."""
import sys, os, json, numpy as np, onnxruntime as ort, soundfile as sf, espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
from kokoro_onnx.config import DEFAULT_VOCAB as VO
M = os.environ['MODELO']; VOZ, VEL = 'pm_alex', .88; op = ort.SessionOptions(); op.intra_op_num_threads = 2; SE = ort.InferenceSession(os.path.join(M, 'kokoro-q8.onnx'), op)
BK = EspeakBackend(language='pt-br', preserve_punctuation=True, with_stress=True, tie='^', language_switch='remove-flags')
E2M = sorted({'a^ɪ': 'I', 'a^ʊ': 'W', 'd^z': 'ʣ', 'd^ʒ': 'ʤ', 'e^ɪ': 'A', 'o^ʊ': 'O', 'ə^ʊ': 'Q', 's^s': 'S', 't^s': 'ʦ', 't^ʃ': 'ʧ', 'ɔ^ɪ': 'Y'}.items())
def fon(t):
    p = BK.phonemize([t])[0].strip()
    for a, b in E2M: p = p.replace(a, b)
    return p.replace('^', '').replace('-', '').replace('  ', ' ')
def fala(t):
    tk = [VO[c] for c in fon(t) if c in VO]; st = np.fromfile(os.path.join(M, 'voices', VOZ+'.bin'), np.float32).reshape(-1, 1, 256)[len(tk)]; nm = [i.name for i in SE.get_inputs()]
    return SE.run(None, {nm[0]: np.array([[0, *tk, 0]], np.int64), nm[1]: st, nm[2]: np.array([VEL], np.float32)})[0].ravel()
# número entre as frases = pausa em segundos
F = {'a1': ['Antes de tudo isso,', .22, 'aqui tinha mar.'], 'a2': ['Era o maior porto do mundo.', .30, 'Nove docas, e navio chegando de todo lugar.'],
     'b1': ['Até a noite em que o céu acendeu…', .62, 'nove vezes.'], 'c1': ['O mar ferveu até sumir.', .55, 'O ar virou veneno.'],
     'd1': ['Quem sobrou não tinha tijolo, nem madeira.', .40, 'Só sucata.'], 'd2': ['Então ergueu uma cidade com ela.', .45, 'E, por cima, fechou o céu.'],
     'e1': ['Mas a radiação já estava dentro da gente.', .48, 'E virou poder.'], 'f1': ['Só que o poder cobra.', .42, 'Quem usa demais, enferruja…', .50, 'até virar parede.'],
     'g1': ['Isso faz oitenta anos.', .55, 'Ninguém nunca saiu.'], 'g2': ['E aqui só existe uma lei:', .45, 'apareceu um buraco no teto…', .50, 'você fecha.'], 'h1': ['Esse é o Téo.', .48, 'É ele quem fecha.']}
if __name__ == '__main__':
    P = sys.argv[1]; J = {}
    for k, L in F.items():
        o = [np.zeros(1200, np.float32)]; J[k] = []
        for x in L:
            if isinstance(x, float): o.append(np.zeros(int(x*24000), np.float32)); continue
            w = fala(x); e = np.convolve(np.abs(w), np.ones(240)/240, 'same'); q = np.where(e > e.max()*.02)[0]; w = w[max(0, q[0]-240):q[-1]+1200].copy(); w[:120] *= np.linspace(0, 1, 120); w[-600:] *= np.linspace(1, 0, 600)
            i = sum(map(len, o)); J[k].append((round(i/24000, 3), round((i+len(w))/24000-.04, 3), x)); o.append(w)
        o = np.concatenate(o+[np.zeros(1200, np.float32)]); sf.write(f'{P}/{k}.wav', o/max(1, np.abs(o).max()), 24000, subtype='PCM_16'); print(k, round(len(o)/24000, 2))
    json.dump(J, open(P+'/tempos.json', 'w'), ensure_ascii=False, indent=0)
