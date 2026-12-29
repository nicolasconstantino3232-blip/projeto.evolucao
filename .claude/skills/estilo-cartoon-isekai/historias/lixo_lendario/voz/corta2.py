"""Corta as falas do roteiro "Sessenta segundos" (ElevenLabs eleven_v4) e guarda a hora de cada palavra em tempos2.json. Nina = "Bianca", Valente = "Thiago", guarda = "Marcelo". uso: python corta2.py"""
import os, json, subprocess, wave, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); R = 44100
# chave = começo / palavra hora ... / fim (segundos na gravação)
W = dict(
 v2_nina=dict(e_nove='.03 / Esse .06 dragão .34 morreu .70 faz 1.09 nove 1.40 minutos. 1.68 Em 3.0 um 3.18 minuto… 3.30 ele 4.38 volta. 4.62 / 5.14', e_ganho='5.62 / Herói 5.66 ganha 5.99 pra 6.25 matar. 6.40 Eu 7.29 ganho 7.68 pra 7.98 limpar. 8.16 / 8.55', e_lixo='9.66 / Lixo 9.70 de 10.18 herói. 10.32 Cinquenta 10.98 centavos 11.55 o 12.05 quilo. 12.20 / 12.52', e_faltam='13.08 / Só 13.54 faltam… 13.80 quarenta 14.68 mil 15.22 quilos. 15.42 / 16.12',
  e_viu='16.90 / …Ele 17.60 me 17.88 viu. 18.05 / 18.52', e_sem='19.38 / Tá. 19.42 Sem 20.08 porta. 20.32 Sem 21.0 espada. 21.18 Sem 21.95 herói. 22.12 / 22.62', e_disso='23.42 / …Lixo. 23.46 Disso 24.56 eu 24.90 entendo. 25.05 / 25.52', e_nao='26.06 / Não, 26.10 não, 26.40 não, 26.66 não! 26.92 / 27.34', e_ha='27.78 / Haaá! 27.84 / 28.86', e_sopro='29.18 /  / 29.70', e_limpo='31.20 / …Limpo. 31.25 / 32.0'),
 v2_valente=dict(e_ninguem='.46 / Não. .50 Ninguém. 1.48 / 2.08', e_voltei='3.38 / Eu 3.44 voltei 3.70 e 4.14 acabei 4.24 com 4.92 ele! 5.08 De 5.62 novo! 5.82 / 6.34', e_vinte='7.28 / Vinte 7.36 mil. 7.95 Agora. 9.10 Apaga 10.22 isso. 10.60 / 10.98'),
 v3_poder=dict(e_poder='.02 / Lixo .24 de .72 dragão… 1.0 vira 2.16 poder? 2.44 / 3.06'),
 v3_quer=dict(e_quer='.0 / Qual .16 dos .48 dois… .80 ele 1.68 vai 1.97 odiar 2.16 mais? 2.64 / 3.34'),
 v3_luz=dict(e_luz='.04 / Viram .24 essa .60 luz?! .80 Fui 1.67 eu! 2.0 / 2.54'),
 v2_guarda=dict(e_guarda='.09 / Tem .13 alguém .29 lá .57 dentro? .77 / 1.12'))
J = {}
for v, L in W.items():
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{AQ}/fonte/{v}.mp3', '-ac', '1', '-ar', str(R), '-f', 's16le', '-'], capture_output=True).stdout, '<i2').astype(np.float32)/32768
    for k, tx in L.items():
        a, m, b = [q.strip() for q in tx.split('/')]; a, b = float(a), float(b); m = m.split(); s = x[int(a*R):int(b*R)].copy(); s[:260] *= np.linspace(0, 1, 260); s[-1800:] *= np.linspace(1, 0, 1800); s = s/np.abs(s).max()*.94
        w = wave.open(f'{AQ}/{k}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((s*32767).astype('<i2').tobytes()); w.close(); J[k] = dict(dur=round(b-a, 3), p=[[p, round(max(0, float(h)-a), 3)] for p, h in zip(m[::2], m[1::2])]); print(k, J[k]['dur'], len(J[k]['p']))
json.dump(J, open(AQ+'/tempos2.json', 'w'), ensure_ascii=False)
