"""Schneidet die Studio-Aufnahmen (ton/neu/A,F,T,O.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
A = Finn, übertriebener Anfang und Schimpfwörter, F = Finn als Erzähler und als "du" (samt Refrain), T = Thomas, O = Opa.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {
 'n01': ('A', [(0.12, 3.42)], 0, 1.12), 'n02': ('A', [(4.29, 7.18)], 0, 1.15), 'f01': ('A', [(7.86, 9.52)], 0, 1.08), 'f02': ('A', [(10.13, 10.77)], 0, 1),
 'n03': ('F', [(4.35, 6.84)], 0, 1.12), 'n04': ('F', [(7.44, 9.15)], 0, 1.08), 't01': ('T', [(0.06, 0.67), (0.90, 2.16)], .16, 1.1), 'd01': ('F', [(10.34, 11.35)], 0, 1),
 'n05': ('F', [(11.88, 13.97)], 0, 1.08), 'n06': ('F', [(15.01, 16.26)], 0, 1), 'n06b': ('F', [(2.37, 3.80)], 0, 1), 'n07': ('F', [(16.88, 18.30)], 0, 1.05), 'n08': ('F', [(18.99, 20.91)], 0, 1.08), 'd02': ('F', [(21.46, 22.26)], 0, 1),
 'n09': ('F', [(22.78, 23.95)], 0, 1.05), 'n09b': ('F', [(24.34, 25.93)], 0, 1.05), 'n10': ('F', [(26.38, 27.69), (28.03, 28.93)], .24, 1.08), 'n11': ('F', [(29.48, 31.41)], 0, 1.05), 'n12': ('F', [(31.85, 33.07)], 0, 1),
 'n13': ('F', [(33.54, 34.68), (35.11, 35.51), (35.75, 36.26), (36.55, 37.18)], .24, 1.05), 'n14': ('F', [(37.73, 38.38), (38.65, 39.78)], .2, 1.05), 'n15': ('F', [(40.10, 41.58), (41.94, 43.66)], .26, 1.08), 'd03': ('F', [(44.09, 45.24)], 0, 1),
 'n16': ('F', [(45.61, 47.77)], 0, 1.05), 'n17': ('F', [(48.16, 49.57), (49.95, 50.91), (51.27, 52.67)], .28, 1.07), 'd04': ('F', [(53.12, 54.27)], 0, 1), 'n18': ('F', [(54.70, 55.63)], 0, 1), 'o01': ('O', [(0.17, 1.64), (1.83, 3.06)], .17, 1.05),
 'n19': ('F', [(56.08, 58.08)], 0, 1.05), 'n20': ('F', [(58.59, 60.05)], 0, 1.05), 'n21': ('F', [(60.40, 61.99)], 0, 1.05), 'n22': ('F', [(62.25, 64.69)], 0, 1.08), 't02': ('T', [(3.39, 5.97)], 0, 1.05),
 'n23': ('F', [(65.12, 66.14), (66.34, 67.14)], .18, 1.05), 'n24': ('F', [(67.63, 68.52)], 0, 1), 'n25': ('F', [(68.90, 70.20)], 0, 1.0), 'h01': ('F', [(71.34, 71.90)], 0, 1), 'h02': ('F', [(72.02, 72.86)], 0, 1), 'h03': ('F', [(73.24, 74.05)], 0, 1)}
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'AFTO':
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
