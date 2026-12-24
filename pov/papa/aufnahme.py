"""Schneidet die Studio-Aufnahmen (ton/neu/A,F,P,B,O,M.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
A = Finn, übertriebener Anfang und Schimpfwörter, F = Finn als Erzähler und als "du" (samt Refrain), P = Papa, B = Busfahrer, O = Nachbar, M = Mama.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {
 'n01': ('A', [(0.12, 3.27)], 0, 1.14), 'n02': ('A', [(4.07, 7.41)], 0, 1.17), 'n03': ('A', [(8.09, 9.63)], 0, 1.08), 'f01': ('A', [(10.18, 11.81)], 0, 1), 'f02': ('A', [(12.34, 14.43)], 0, 1.05),
 'n04': ('F', [(0.06, 1.26), (1.37, 2.72)], .12, 1.1), 'n05': ('F', [(5.93, 7.65)], 0, 1), 'n06': ('F', [(8.57, 9.53)], 0, 1), 'n07': ('F', [(10.52, 13.79)], 0, 1.1),
 'd01': ('F', [(14.66, 16.29)], 0, 1), 'p01': ('P', [(0.04, 1.17)], 0, 1), 'd02': ('F', [(17.04, 17.36)], 0, 1), 'p02': ('P', [(1.82, 3.25)], 0, 1.05), 'd03': ('F', [(18.07, 18.82)], 0, 1), 'p03': ('P', [(4.10, 5.45)], 0, 1), 'd04': ('F', [(19.51, 19.91)], 0, 1),
 'n08': ('F', [(20.58, 21.99)], 0, 1.05), 'p04': ('P', [(6.13, 7.78)], 0, 1.05), 'd05': ('F', [(22.68, 23.95)], 0, 1), 'p05': ('P', [(8.41, 9.55)], 0, 1), 'b01': ('B', [(0.09, 1.00), (1.25, 2.51)], .2, 1.03), 'p06': ('P', [(10.17, 11.31)], 0, 1.03), 'b02': ('B', [(4.19, 5.16)], 0, 1),
 'n09': ('F', [(24.76, 26.77)], 0, 1.03), 'n10': ('F', [(27.33, 28.02)], 0, 1), 'n11': ('F', [(28.06, 28.90)], 0, 1), 'n12': ('F', [(28.99, 30.25)], 0, 1), 'd06': ('F', [(30.78, 32.29)], 0, 1), 'o01': ('O', [(0.20, 1.61)], 0, 1),
 'n13': ('F', [(32.76, 35.54)], 0, 1.05), 'n14': ('F', [(36.00, 36.98)], 0, 1), 'n15': ('F', [(37.65, 38.85)], 0, 1), 'd07': ('F', [(39.46, 39.89), (40.31, 41.70)], .24, 1), 'p07': ('P', [(12.79, 15.32)], 0, 1.05),
 'n16': ('F', [(42.40, 43.67)], 0, 1), 'n17': ('F', [(44.42, 44.89)], 0, 1), 'n18': ('F', [(45.53, 45.70), (45.87, 46.77)], .13, 1), 'm01': ('M', [(0.12, 2.41)], 0, 1),
 'h01': ('F', [(3.11, 3.43)], 0, 1), 'h02': ('F', [(4.21, 5.11)], 0, 1.05), 'h03': ('F', [(47.47, 48.16)], 0, 1), 'h04': ('F', [(48.86, 49.62)], 0, 1)}
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'AFPBOM':
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{H}ton/neu/{n}.mp3', '-ac', '1', '-ar', '44100', f'{H}ton/neu/{n}.wav'], check=True); quelle[n] = sf.read(f'{H}ton/neu/{n}.wav')
if 'liste' in sys.argv:
    for n, (a, sr) in quelle.items():
        h = int(.01*sr); e = np.sqrt([(a[i:i+h]**2).mean() for i in range(0, len(a)-h, h)]); an = 20*np.log10(e+1e-6) > -46; st = []; i = 0
        while i < len(an):
            if an[i]:
                j = i
                while j < len(an) and an[j:j+18].any(): j += 1
                st.append((i, j)); i = j
            else: i += 1
        print('=====', n, f'{len(a)/sr:.1f}s')
        for k, (i, j) in enumerate(st):
            x = a[max(0, i-3)*h:(j+3)*h]; p = (st[k+1][0]-j)*.01 if k+1 < len(st) else 0
            print(f'{i*.01:6.2f}-{j*.01:6.2f} d={(j-i)*.01:.2f} pause={p:.2f} {20*np.log10(np.sqrt((x**2).mean())+1e-9):5.1f}dB | {hoer(x, sr).text}')
    sys.exit()
eff = lambda x: np.sqrt((x[np.abs(x) > np.abs(x).max()*.08]**2).mean()); aus = {}; os.makedirs(H+'ton/satz', exist_ok=True)
texte = {z['id']: [q for q in z['t'].split() if q != '...'] for z in json.load(open(H+'skript.json'))['saetze']}; ids = set(texte); assert ids <= set(SCHNITT), f'fehlt: {sorted(ids-set(SCHNITT))}'
for i, (n, teile, pause, tempo) in SCHNITT.items():
    a, sr = quelle[n]; st = []
    for v, b in teile:
        x = a[max(0, int((v-.025)*sr)):int((b+.05)*sr)].copy(); f = int(.012*sr); x[:f] *= np.linspace(0, 1, f); x[-2*f:] *= np.linspace(1, 0, 2*f); st.append(x)
    m = max(eff(x) for x in st); y = st[0]*(m/eff(st[0]))**.7
    for x in st[1:]: y = np.r_[y, np.zeros(max(0, int((pause-.075)*sr))), x*(m/eff(x))**.7]
    y = y/np.abs(y).max()*.9; z = f'{H}ton/satz/{i}.wav'
    if tempo != 1:
        sf.write(H+'ton/neu/_t.wav', y, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H+'ton/neu/_t.wav', '-af', f'rubberband=tempo={tempo}:pitchq=quality:window=standard:transients=crisp', '-ar', str(sr), z], check=True); y, sr = sf.read(z)
        k = np.where(np.abs(y) > .01)[0]; y = y[max(0, k[0]-int(.02*sr)):k[-1]+int(.04*sr)]
    sf.write(z, y, sr); r = hoer(y, sr); w = []
    for tok, t0 in zip(r.tokens, r.timestamps):
        if tok.startswith(' ') or not w: w.append([tok.strip(), round(max(0, t0-.25), 2)])
        else: w[-1][0] += tok
    if i[0] == 'h': w = [[texte[i][0], 0]]
    if i in texte and i[0] != 'h' and len(w) != len(texte[i]): print('  !! andere Wortzahl:', i, texte[i], w)
    aus[i] = {'d': round(len(y)/sr, 3), 'w': w}; print(i, f'{len(y)/sr:.2f}s', ' '.join(f'{q[0]}@{q[1]}' for q in w))
json.dump(aus, open(H+'ton/satz.json', 'w'), ensure_ascii=False, indent=0)
