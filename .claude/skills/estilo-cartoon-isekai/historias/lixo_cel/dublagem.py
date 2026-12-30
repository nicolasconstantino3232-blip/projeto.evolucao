"""DUBLAGEM: quem fala, com que voz, em que segundo, e a boca que mexe junto. Pedido do usuário (30/12/2026): narrador homem e cada personagem com a própria voz.
VOZES DO ELENCO (ElevenLabs, eleven_v4):
  narrador  Miguel  CnEjAO8AoeKlqOCv9Ink   grave, 82 a 87 Hz, seco. Sempre com [deep low voice]: pedir "energetic" faz ele subir para 180 Hz e afinar.
  Nina      Bianca  HReOQZPV9tH5iTEnSbGo   perto de 200 Hz, debochada
  Valente   Thiago  Xe4F5v1n6BCIxcAlTJww   exibido; em pânico a voz quebra e sobe
  guarda    Sergio  RGbeQtiShYRDVCrd9b9w   velho atrapalhado
Uma fala = (quem, gravação, de, até, segundo do filme em que começa, 'palavra hora palavra hora…'). A hora é a da gravação; * = palavra em âmbar; / = troca de legenda."""
import os, subprocess, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); COR = dict(nar=0, nina='#8df2d2', valente='#a6d8ff', guarda='#ffc8a2')   # a legenda do narrador é branca; a de cada personagem tem a cor dele
ABERTURA = [
 ('nar', 'nar_abertura', .06, 1.28, .06, 'Essa .08 é .44 a .52 Nina,* .64'),
 ('nar', 'nar_abertura', 1.42, 3.34, 1.30, 'escovando 1.44 o 2.04 dente 2.16 / de 2.52 um 2.60 DRAGÃO.* 2.72'),
 ('nina', 'nina', .06, .92, 3.34, 'Calma. .08'), ('nina', 'nina', 1.02, 2.20, 4.10, 'Ele 1.04 tá 1.28 MORTO.* 1.52'),
 ('nar', 'nar_abertura', 4.34, 5.82, 5.44, 'Por 4.37 mais 4.48 um 4.88 MINUTO.* 5.04'),
 ('nar', 'nar_luta', .40, .98, 6.86, 'Masmorra .416'), ('nar', 'nar_luta', 1.02, 1.70, 7.40, 'é 1.04 assim. 1.24'),
 ('nar', 'nar_luta', 2.37, 3.78, 8.00, 'O 2.40 herói 2.48 DESVIA.* 2.88'), ('valente', 'valente', 2.30, 2.92, 9.40, 'AI!* 2.40'),
 ('nar', 'nar_luta', 4.09, 5.02, 9.96, 'APANHA.* 4.112'), ('nar', 'nar_luta', 5.18, 6.02, 10.92, 'PULA.* 5.20'),
 ('valente', 'valente', 3.80, 5.24, 12.06, 'QUENTE!* 3.84 QUENTE!* 4.64'), ('nar', 'nar_luta', 6.22, 8.02, 13.50, 'Quase 6.24 vira 6.72 / CHURRASCO.* 6.96'),
 ('valente', 'valente', 6.92, 8.10, 15.46, 'HAAAA!* 6.96'), ('nar', 'nar_luta', 8.21, 9.62, 16.56, 'E 8.233 MATA* 8.40 o 8.72 chefão. 8.80'),
 ('nar', 'nar_luta', 9.96, 10.98, 17.76, 'Pega 9.993 o 10.20 PRÊMIO.* 10.32'), ('valente', 'valente', 9.36, 10.24, 18.64, 'Foi 9.56 FÁCIL.* 9.68'),
 ('nar', 'nar_abertura', 16.06, 17.72, 19.52, 'Só 16.15 que 16.24 o 16.32 chefão 16.40 VOLTA.* 16.92'),
 ('nar', 'nar_abertura', 17.74, 20.0, 21.04, 'Todo 18.016 dia, 18.16 / na 18.80 mesma 19.0 HORA.* 19.36'),
 ('nar', 'nar_abertura', 20.02, 22.34, 23.44, 'E 20.069 alguém 20.16 / tem 20.64 que 20.76 LIMPAR* 20.88 tudo… 21.40'), ('nar', 'nar_abertura', 22.36, 23.28, 25.36, 'antes.* 22.48')]
# o relógio de cada parte começa em zero no primeiro quadro dela
PARTE2 = [
 ('nar', 'nar_parte2', .04, 2.0, .10, 'O .08 pior .24 é .96 a 1.093 BABA.* 1.2'), ('nar', 'nar_parte2', 2.18, 3.34, 2.12, 'Água 2.24 não 2.533 tira, 2.72'), ('nar', 'nar_parte2', 3.38, 6.05, 3.34, 'porque 3.44 baba 3.76 de 4.08 dragão 4.16 / é 4.88 pura 5.16 GORDURA.* 5.48'),
 ('nina', 'nina', 3.33, 4.02, 6.14, 'Eca. 3.38'), ('nina', 'nina', 5.17, 6.30, 6.98, 'Só 5.21 sai 5.42 com 5.64 SABÃO.* 5.80'),
 ('nar', 'nar_parte2', 6.75, 9.18, 8.20, 'Uma 6.773 ponta 7.0 do 7.28 sabão 7.40 / agarra 7.84 a 8.213 GORDURA.* 8.32'), ('nar', 'nar_parte2', 9.18, 11.0, 10.66, 'A 9.20 outra 9.36 / agarra 9.92 a 10.293 ÁGUA.* 10.40'), ('nar', 'nar_parte2', 11.0, 12.62, 12.52, 'E 11.013 a 11.08 sujeira 11.2 / vai 11.627 EMBORA* 11.76 junto. 12.12'),
 ('nar', 'nar_parte2', 13.10, 15.07, 14.56, 'Ela 13.12 tava 13.36 / quase 13.76 ACABANDO,* 14.16'), ('nar', 'nar_parte2', 15.08, 17.0, 16.54, 'quando 15.093 o 15.24 Valente 15.36 / TRANCOU* 15.84 o 16.2 portão. 16.32'),
 ('valente', 'valente', 11.0, 11.88, 18.72, 'Tem 11.05 alguém 11.22 AÍ?* 11.55'), ('nina', 'nina', 7.17, 8.42, 19.74, 'EU!* 7.21 AQUI!* 7.81'), ('valente', 'valente', 12.52, 13.2, 21.16, 'Ninguém. 12.57'),
 ('nar', 'nar_parte2', 18.0, 18.32, 22.75, 'ZERO.* 18.036'), ('nina', 'nina', 9.66, 10.26, 24.86, '…Oi. 9.72')]
PARTE3 = [
 ('nar', 'nar_parte3', .04, 1.62, .12, 'Dragão .08 não .72 / cospe 1.04 fogo. 1.60'),
 ('nar', 'nar_parte3', 2.28, 5.0, 2.40, 'Cospe 2.32 GORDURA* 2.64 / pegando 3.04 FOGO.* 4.16'),
 ('nar', 'nar_parte3', 5.48, 7.1, 5.30, 'O 5.52 GUARDA* 5.60 / tentou 6.12 ajudar. 6.40'),
 ('guarda', 'guarda', .04, 1.30, 7.05, 'Calma, .08 moça! .60'), ('guarda', 'guarda', 1.32, 2.30, 8.33, 'Eu 1.36 AJUDO!* 1.60'), ('guarda', 'guarda', 3.80, 4.50, 9.72, 'TOMA!* 3.84'),
 ('nina', 'nina', 11.28, 12.44, 10.40, 'ÁGUA* 11.32 NÃO!* 11.86'),
 ('nar', 'nar_parte3', 7.62, 8.95, 11.62, 'NUNCA* 7.67 faz 8.0 isso. 8.32'),
 ('nar', 'nar_parte3', 9.0, 11.36, 13.05, 'A 9.04 água 9.20 AFUNDA,* 9.44 / vira 10.08 VAPOR* 10.32 na 10.72 hora, 10.88'), ('nar', 'nar_parte3', 11.40, 14.1, 15.45, 'e 11.44 joga 11.64 o 11.89 óleo 12.0 / pegando 12.28 FOGO* 12.64 pra 12.88 todo 13.24 lado. 13.44'),
 ('guarda', 'guarda', 6.40, 7.42, 19.77, 'Ih… 6.64'),
 ('nar', 'nar_parte3', 14.44, 16.98, 21.35, 'Fogo 14.48 de 14.76 gordura 14.88 / se 15.44 apaga 15.64 TAMPANDO.* 16.0'), ('nar', 'nar_parte3', 17.0, 19.10, 24.05, 'Sem 17.04 AR,* 17.36 / não 17.84 tem 18.04 chama. 18.24'),
 ('nar', 'nar_parte3', 19.16, 21.0, 26.55, 'E 19.20 o 19.28 que 19.40 é 19.52 que 19.60 ela 19.68 / tem 19.92 de 20.08 SOBRA?* 20.24'),
 ('nina', 'nina', 13.84, 14.9, 29.15, 'ESPUMA.* 13.90')]
PARTE4 = [
 ('nar', 'nar_parte4', .04, 1.62, .25, 'Ele .08 puxou .32 / o .68 FOGO.* .88'), ('nar', 'nar_parte4', 1.94, 3.44, 2.55, 'E 1.98 saiu 2.08 BOLHA.* 2.48'),
 ('nar', 'nar_parte4', 3.99, 6.05, 4.50, 'Escorregou 4.03 / na 4.52 própria 4.72 BABA.* 5.12'),
 ('nar', 'nar_parte4', 6.59, 9.0, 8.35, 'E 6.63 pela 6.68 primeira 7.04 VEZ* 7.76 / na 8.0 HISTÓRIA,* 8.28'), ('nar', 'nar_parte4', 9.16, 11.2, 10.95, 'o 9.20 chefão 9.48 / NÃO* 10.0 voltou. 10.24'),
 ('nar', 'nar_parte4', 11.62, 13.56, 13.20, 'Ela 11.66 não 12.0 matou 12.28 / o 12.52 dragão. 12.68'), ('nina', 'nina', 15.68, 16.78, 15.40, 'LIMPEI.* 15.74'),
 ('nar', 'nar_parte4', 14.04, 17.74, 16.90, 'Só 14.08 que 14.28 todo 14.52 bicho 14.72 / que 15.08 a 15.16 Nina 15.24 limpa 15.52 / deixa 16.08 DOIS* 16.52 PODERES.* 16.80'), ('nar', 'nar_parte4', 17.72, 19.9, 20.70, 'E 17.76 ela 17.92 só 18.36 pode 18.60 / ficar 18.88 com 19.20 UM.* 19.44'),
 ('nar', 'nar_parte4', 20.25, 24.0, 23.10, 'O 20.29 FOGO* 20.40 derrete 20.72 / o 21.16 portão, 21.36 / mas 22.08 queima 22.20 TUDO* 22.64 / o 22.84 que 22.92 ela 23.04 juntou. 23.20'),
 ('nar', 'nar_parte4', 24.39, 28.2, 27.05, 'As 24.43 ASAS* 24.56 passam 25.04 / por 25.40 cima, 25.63 / mas 26.16 aí 26.32 TODO* 26.76 MUNDO* 26.96 / vai 27.25 ver. 27.44'),
 ('nina', 'nina', 17.56, 18.10, 31.05, 'E 17.70 aí? 17.80'), ('nina', 'nina', 18.44, 19.85, 31.90, 'FOGO…* 18.51 / ou 19.10 ASAS?* 19.18'),
 ('nar', 'nar_parte4', 28.27, 30.8, 33.55, 'COMENTA* 28.31 aí, 28.60 / que 29.08 a 29.16 parte 29.28 dois 29.60 / é 30.16 TUA.* 30.32')]
def monta(L, folga=.55):
    """→ (VOZES para o som, FALA com a hora no filme, FIM_ de cada legenda)"""
    V, F, R = [], [], []
    for quem, arq, a, b, t, tx in L:
        d = t-a; V.append((arq, a, b, d)); ls = tx.split('/')
        for i, l in enumerate(ls): q = l.split(); F.append([(w.rstrip('*'), float(h)+d, 1 if w.endswith('*') else COR[quem]) for w, h in zip(q[::2], q[1::2])]); R.append(None if i < len(ls)-1 else b+d+folga)
    ini = [p[0][1]-.05 for p in F]+[1e9]; return V, F, tuple(min(ini[i+1]-.01, R[i] or 1e9) for i in range(len(F)))
_C = {}
def onda(arq, R=16000):
    if arq not in _C: _C[arq] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{AQ}/voz/fonte/{arq}.mp3', '-ac', '1', '-ar', str(R), '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)/32768
    return _C[arq]
def bocas(quem, L, t0, n=1e9, larga='riso', fecha='traco'):
    """[(quadro, boca)] das falas de quem no plano que começa no segundo t0: fechada no silêncio e entre sílabas, 'o' nas vogais escuras, larga nas fortes. troca no máximo a cada 2 quadros"""
    S, R = [], 16000
    for q, arq, a, b, t, _ in L:
        if q != quem or not (t0-.05 < t and t < t0+n/30): continue
        x = onda(arq)[int(a*R):int(b*R)]; nf = int((b-a)*30)+1; e = np.array([np.sqrt((x[max(0, int((i-.6)*R/30)):int((i+.9)*R/30)]**2).mean()+1e-12) for i in range(nf)]); e /= np.percentile(e, 92); vivo = np.where(e > .16)[0]; ant = None; i = vivo[0]
        while i <= vivo[-1]:
            s = x[max(0, int((i-.5)*R/30)):int((i+1.8)*R/30)]; sp = np.abs(np.fft.rfft(s*np.hanning(len(s)), 2048))**2; h = np.arange(len(sp))*R/2048; cl = sp[(h > 900) & (h < 3000)].sum()/(sp[(h > 180) & (h < 900)].sum()+1e-9); m = fecha if e[i] < .24 else 'o' if cl < .10 else larga if e[i] > .80 else 'fala'
            if m == ant and m != fecha: m = 'fala' if m == 'o' else 'o'
            S.append((round((t-t0)*30+i), m)); ant = m; i += 2
        S.append((round((t-t0)*30+vivo[-1]+2), None))
    return S
if __name__ == '__main__':
    V, F, R = monta(ABERTURA)
    for p, b in zip(F, R): print(round(p[0][1], 2), round(b, 2), ' '.join(w for w, _, _ in p))
