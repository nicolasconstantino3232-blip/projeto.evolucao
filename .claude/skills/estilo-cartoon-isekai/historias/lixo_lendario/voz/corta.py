"""Corta as gravações do ElevenLabs (eleven_v4) em falas e guarda a hora de cada palavra. Vozes: Nina = "Bianca", Valente = "Thiago", homem de terno = "Rannox Elion". uso: python corta.py"""
import os, json, subprocess, wave, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); R = 44100
# palavra, começo, fim: tempos devolvidos pelo ElevenLabs para cada gravação
W = dict(
 nina=dict(n1='Eles .16 matam .56 o .987 dragão… 1.04 eu 2.64 limpo. 3.0 / 3.56', n2='Em 4.88 dez 5.04 minutos, 5.28 o 5.92 dragão 6.12 renasce. 6.4 Quem 7.28 ainda 7.44 estiver 7.76 aqui 8.08 dentro… 8.32 vira 9.04 lixo 9.36 também. 9.72 / 10.35', n3='Espada 11.554 quebrada. 11.92 Cinquenta 12.88 centavos. 13.52 Que 14.48 luxo. 14.72 / 15.75',
  n4='A 16.56 minha 16.64 oficina 16.8 vai 17.36 a 17.547 leilão 17.6 em 18.0 dez 18.24 dias. 18.48 Faltam 19.2 vinte 19.64 mil 20.0 reais. 20.16 Ou 20.933 seja… 21.16 quarenta 21.76 mil 22.4 espadas. 22.56 / 24.0', n5='Ué… 24.54 desde 25.04 quando 25.44 lixo 25.76 se 26.08 mexe? 26.373 / 27.3', n6='Ei! 27.84 EI! 28.4 Tem 28.96 gente 29.16 aqui 29.44 dentro! 29.76 / 30.7', n7='Eu 31.573 não 31.627 ouvi 31.76 isso… 32.08 eu 32.8 não 33.0 ouvi 33.2 isso… 33.6 / 34.7',
  n8='Lixo… 35.12 com 36.107 lixo… 36.24 / 37.4', n9='Eu 37.84 só… 38.08 varri. 38.96 / 40.1', n10='Como 40.366 você 40.44 sabe 40.76 quanto 41.08 eu 41.32 preciso? 41.44 / 42.7', n11='E 42.8 agora? 43.0 O 43.68 que 43.76 eu 43.867 faço? 44.0 / 44.51'),
 valente=dict(h1='Mais .16 um .48 pro .72 Valente! .92 Quem 1.76 é 1.96 o 2.04 maior? 2.16 Quem 2.72 é?! 2.96 / 4.4', h2='Fecha 4.72 logo, 5.04 fecha 5.52 logo! 5.84 Eu 6.48 tenho 6.6 entrevista 6.72 em 7.24 cinco 7.44 minutos! 7.68 / 8.43'),
 abertura=dict(n0='Toda .08 semana, .4 uma 1.12 masmorra 1.4 brota 1.92 no 2.32 meio 2.56 da 2.8 cidade. 3.12 E 3.989 os 4.08 heróis… 4.36 entram 5.2 pela 5.573 frente. 5.84 / 6.4'),
 terno=dict(t1='Uma .16 masmorra .4 apagada… 1.04 Isso 2.4 nunca 2.8 aconteceu. 3.12 / 4.2', t2='Vinte 5.2 mil 5.52 reais. 5.76 Pela 6.88 vassoura. 7.08 Agora. 8.72 / 9.4'))
J = {}
for v, L in W.items():
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{AQ}/fonte/{v}.mp3', '-ac', '1', '-ar', str(R), '-f', 's16le', '-'], capture_output=True).stdout, '<i2').astype(np.float32)/32768; en = np.convolve(np.abs(x), np.ones(441)/441, 'same')
    for k, tx in L.items():
        a, b = tx.split(' / '); t = a.split(); P = list(zip(t[::2], map(float, t[1::2]))); i0, i1 = int(max(0, P[0][1]-.06)*R), min(len(x), int(float(b)*R)); e = en[i0:i1]; q = np.where(e > e.max()*.02)[0]; j0, j1 = i0+max(0, q[0]-500), i0+min(len(e), q[-1]+2600); s = x[j0:j1].copy(); ho = [max(0, h-j0/R) for _, h in P]
        # pausa maior que 0,55 s dentro da fala encolhe para 0,45 s, para o ritmo não morrer
        qu = (en[j0:j1] < e.max()*.02).astype(int); d = np.flatnonzero(np.diff(np.r_[0, qu, 0])); C = [(c, f) for c, f in zip(d[::2], d[1::2]) if (f-c)/R > .55 and c > 0 and f < len(s)]
        for c, f in C[::-1]: g = int(f-.18*R); h = int(c+.27*R); s = np.concatenate([s[:h], s[g:]]); ho = [o if o*R <= h else o-(g-h)/R for o in ho]
        s[:200] *= np.linspace(0, 1, 200); s[-2000:] *= np.linspace(1, 0, 2000); s = s/np.abs(s).max()*.94; w = wave.open(f'{AQ}/{k}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((s*32767).astype('<i2').tobytes()); w.close(); J[k] = dict(dur=round(len(s)/R, 3), p=[[a, round(o, 3)] for (a, _), o in zip(P, ho)]); print(k, J[k]['dur'], len(C))
json.dump(J, open(AQ+'/tempos.json', 'w'), ensure_ascii=False)
