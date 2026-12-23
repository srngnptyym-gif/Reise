"""Schneidet die Studio-Aufnahmen (ton/neu/F,T.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
F = Erzähler Finn (samt HALLO und Refrain), T = Taucher am Funk.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {
 'n01': ('F', [(0.07, 1.40)], 0, 1), 'n02': ('F', [(1.92, 3.40)], 0, 1), 'n03': ('F', [(3.95, 6.11)], 0, 1), 'n04': ('F', [(6.53, 9.13)], 0, 1.06), 'n05': ('F', [(9.69, 11.48)], 0, 1),
 'n06': ('F', [(12.04, 13.53)], 0, 1), 'n07': ('F', [(14.02, 15.35)], 0, 1), 'n08a': ('F', [(15.81, 16.38)], 0, 1), 'n08b': ('F', [(16.80, 17.39)], 0, 1), 'n08c': ('F', [(17.76, 18.35)], 0, 1), 'n08d': ('F', [(18.77, 19.35)], 0, 1),
 'japs': ('F', [(19.92, 20.16)], 0, 1), 'n10': ('F', [(20.92, 21.77), (22.02, 23.05)], .24, 1), 'n11': ('F', [(23.58, 24.16), (24.39, 26.56)], .22, 1), 'n12a': ('F', [(27.02, 27.92)], 0, 1), 'ruf': ('F', [(28.27, 28.79)], 0, .92),
 'n12b': ('F', [(29.32, 30.28)], 0, 1), 'n13': ('F', [(30.78, 33.03)], 0, 1), 'n14': ('F', [(33.40, 35.41)], 0, 1), 'n15a': ('F', [(35.90, 37.54)], 0, 1), 'n15b': ('F', [(38.07, 39.24)], 0, 1), 'n16': ('F', [(39.83, 41.48)], 0, 1),
 'n17': ('F', [(41.93, 42.78)], 0, 1), 'n18a': ('F', [(43.11, 43.94)], 0, 1), 'n18b': ('F', [(44.18, 45.76)], 0, 1), 'n19a': ('F', [(46.14, 46.94)], 0, 1), 'n19b': ('F', [(47.25, 47.90)], 0, 1), 'n20': ('F', [(48.37, 50.29)], 0, 1),
 't01': ('T', [(0.13, 1.32)], 0, 1), 'n21': ('F', [(50.69, 52.65)], 0, 1), 't02': ('T', [(2.95, 3.63), (4.06, 4.93)], .16, 1), 'n22': ('F', [(53.02, 53.50), (53.68, 56.07)], .18, 1), 'n23': ('F', [(56.46, 59.09)], 0, 1),
 'n24': ('F', [(59.48, 60.86), (61.18, 62.50)], .19, 1.06), 'n25': ('F', [(63.02, 64.12), (64.56, 65.65), (66.05, 67.03)], .23, 1), 'n26': ('F', [(67.57, 69.43)], 0, 1), 'n27': ('F', [(69.89, 70.98), (71.20, 72.53)], .22, 1),
 'n28': ('F', [(72.87, 75.22)], 0, 1), 'n29': ('F', [(75.58, 75.95), (76.42, 77.65)], .42, 1), 'h01': ('F', [(78.74, 79.26)], 0, 1), 'h02': ('F', [(80.32, 81.24)], 0, 1)}
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'FT':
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
    for k in range(len(w)-1, 0, -1):
        if w[k][0].lower().startswith('mal') and w[k-1][0].lower() == 'noch': w[k-1][0] += w.pop(k)[0]
    if i in texte and len(w) != len(texte[i]): print('  !! andere Wortzahl:', i, texte[i], w)
    aus[i] = {'d': round(len(y)/sr, 3), 'w': w}; print(i, f'{len(y)/sr:.2f}s', ' '.join(f'{q[0]}@{q[1]}' for q in w))
json.dump(aus, open(H+'ton/satz.json', 'w'), ensure_ascii=False, indent=0)
