"""NARRAÇÃO DO EPISÓDIO 1: corta a gravação inteira do ElevenLabs (fonte/narracao-elevenlabs.mp3, modelo eleven_v4, voz "Marcelo - Deep & Immersive Narrator") frase por frase e junta com a pausa que a cena pede.
fonte/palavras.json = [palavra, começo, fim] medidos por transcrição do áudio. Saída: a1.wav … h1.wav e tempos.json = [começo, fim, frase, [começo de cada palavra]]. uso: python corta_voz.py
Para regravar: gere de novo com o mesmo texto e voz, transcreva o áudio (não o texto) e troque os dois arquivos de fonte/."""
import os, json, subprocess, numpy as np, wave
AQ = os.path.dirname(os.path.abspath(__file__)); R = 44100
F = {'a1': ['Antes de tudo isso,', .32, 'aqui tinha mar.'], 'a2': ['Era o maior porto do mundo.', .22, 'Nove docas, e navio chegando de todo lugar.'],
     'b1': ['Até a noite em que o céu acendeu…', .62, 'nove vezes.'], 'c1': ['O mar ferveu até sumir.', .55, 'O ar virou veneno.'],
     'd1': ['Quem sobrou não tinha tijolo, nem madeira.', .45, 'Só sucata.'], 'd2': ['Então ergueu uma cidade com ela.', .45, 'E, por cima, fechou o céu.'],
     'e1': ['Mas a radiação já estava dentro da gente.', .55, 'E virou poder.'], 'f1': ['Só que o poder cobra.', .50, 'Quem usa demais, enferruja…', .60, 'até virar parede.'],
     'g1': ['Isso faz oitenta anos.', .62, 'Ninguém nunca saiu.'], 'g2': ['E aqui só existe uma lei:', .50, 'apareceu um buraco no teto…', .60, 'você fecha.'], 'h1': ['Esse é o Téo.', .55, 'É ele quem fecha.']}
if __name__ == '__main__':
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', AQ+'/fonte/narracao-elevenlabs.mp3', '-ac', '1', '-ar', str(R), '-f', 's16le', '-'], capture_output=True).stdout, '<i2').astype(np.float32)/32768
    P = json.load(open(AQ+'/fonte/palavras.json')); lp = lambda s: ''.join(c for c in s.lower() if c.isalnum()); J = {}; n = 0; en = np.convolve(np.abs(x), np.ones(441)/441, 'same')
    for k, L in F.items():
        o = [np.zeros(int(.05*R), np.float32)]; J[k] = []
        for fr in L:
            if isinstance(fr, float): o.append(np.zeros(int(fr*R), np.float32)); continue
            m = len(fr.split()); W = P[n:n+m]; assert all(lp(a)[:4] == lp(w[0])[:4] for a, w in zip(fr.split(), W)), (fr, W); prox = P[n+m][1] if n+m < len(P) else len(x)/R; n += m
            a, b = max(0, W[0][1]-.07), min(W[-1][2]+.42, prox-.09); s = x[int(a*R):int(b*R)].copy(); e = en[int(a*R):int(b*R)]; q = np.where(e > e.max()*.018)[0]; i0, i1 = max(0, q[0]-int(.012*R)), min(len(s), q[-1]+int(.05*R)); s = s[i0:i1]; a += i0/R
            s[:220] *= np.linspace(0, 1, 220); s[-2200:] *= np.linspace(1, 0, 2200); i = sum(map(len, o))/R; J[k].append([round(i, 3), round(i+len(s)/R-.04, 3), fr, [round(i+max(0, w[1]-a), 3) for w in W]]); o.append(s)
        o = np.concatenate(o+[np.zeros(int(.05*R), np.float32)]); o = o/max(1e-6, np.abs(o).max())*.95; w = wave.open(f'{AQ}/{k}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close(); print(k, round(len(o)/R, 2), [(q[0], q[1]) for q in J[k]])
    json.dump(J, open(AQ+'/tempos.json', 'w'), ensure_ascii=False, indent=0)
