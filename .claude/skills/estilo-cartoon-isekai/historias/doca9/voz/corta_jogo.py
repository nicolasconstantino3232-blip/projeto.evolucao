"""Voz da parte em que a série vira jogo: corta fonte/jogo-elevenlabs.mp3 (eleven_v4, "Marcelo - Deep & Immersive Narrator") em j1..j5.wav e escreve tempos_jogo.json (palavras medidas pelo próprio gerador, conferidas com o silêncio do áudio)."""
import os, json, subprocess, numpy as np, wave
AQ = os.path.dirname(os.path.abspath(__file__)); R = 44100; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', AQ+'/fonte/jogo-elevenlabs.mp3', '-ac', '1', '-ar', str(R), '-f', 's16le', '-'], capture_output=True).stdout, '<i2').astype(np.float32)/32768
F = dict(j1=(.28, 4.30, [('Oitenta', .32), ('anos', 1.0), ('ouvindo', 1.76), ('que', 2.24), ('lá', 2.44), ('fora', 2.68), ('só', 2.96), ('tinha', 3.2), ('veneno…', 3.52)]), j2=(5.08, 7.50, [('E', 5.16), ('lá', 5.22), ('fora…', 5.44), ('estava', 6.5), ('vivo.', 6.9)]), j3=(8.42, 10.28, [('E', 8.5), ('agora,', 8.64), ('jogador?', 9.5)]), j4=(11.38, 14.14, [('O', 11.46), ('Téo', 11.6), ('sai…', 11.92), ('ou', 13.28), ('volta?', 13.44)]), j5=(15.02, 17.45, [('Quem', 15.1), ('decide…', 15.28), ('é', 16.62), ('VOCÊ.', 16.72)]))
J = {}
for k, (a, b, W) in F.items():
    s = x[int(a*R):int(b*R)].copy(); s[:300] *= np.linspace(0, 1, 300); s[-3000:] *= np.linspace(1, 0, 3000); w = wave.open(f'{AQ}/{k}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((s*32767).astype('<i2').tobytes()); J[k] = [[p, round(t-a, 3)] for p, t in W]+[['', round(b-a, 3)]]
json.dump(J, open(AQ+'/tempos_jogo.json', 'w'), ensure_ascii=False); print({k: v[-1][1] for k, v in J.items()})
