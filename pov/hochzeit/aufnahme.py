"""Schneidet die Studio-Aufnahmen (ton/neu/*.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
F = Finn, C = Chor (Finn, aus cabrio/), M = Mama, B = Bartek (das bist du, erwachsen), P = Papa, O = Oma. Der Text der Familie ist Deutsch in polnischer Lautschrift. Jede Aufnahme fängt mit einem echten polnischen Satz an (macht den Akzent stärker), der wird weggeschnitten.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo, Tonhöhe). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {'n01': ('F', [(.11, 3.27)], 0, 1.36, 1), 'n02': ('F', [(5.10, 6.62)], 0, 1.18, 1), 'n03': ('F', [(7.33, 9.36)], 0, 1.34, 1), 'n04': ('F', [(10.33, 11.07), (12.02, 14.06)], .34, 1.15, 1), 'h01': ('C', [(7.71, 8.17), (8.92, 9.62)], .10, 1, 1),
 'm01': ('M', [(2.66, 3.83), (4.10, 5.60)], .06, 1.30, 1), 'm02': ('M', [(7.13, 8.71), (8.92, 10.54)], .05, 1.28, 1), 'm03': ('M', [(11.92, 13.69)], 0, 1.08, 1), 'm04': ('M', [(15.05, 16.43)], 0, 1.04, 1),
 'b01': ('B', [(2.09, 3.40)], 0, 1.18, 1), 'b02': ('B', [(4.42, 5.76)], 0, 1.06, 1), 'b03': ('B', [(6.89, 7.22), (7.62, 8.16)], .30, 1, 1), 'p01': ('P', [(.97, 2.60), (4.13, 5.21)], .45, 1.08, 1), 'o01': ('O', [(2.20, 4.53)], 0, 1.04, 1)}
# Wortanfänge in der Aufnahme (Zeiten von ElevenLabs), werden auf den Schnitt umgerechnet
WORTE = {'n01': [.11, .32, .56, .72, .88, 1.28, 2.08, 2.24, 2.60], 'n02': [5.12, 5.52, 5.84, 6.00, 6.16], 'n03': [7.36, 7.68, 8.08, 8.32, 8.56, 9.04], 'n04': [10.40, 10.72, 12.08, 12.48, 12.76, 12.92, 13.60], 'm01': [2.72, 3.04, 3.20, 4.16, 4.44, 4.68, 4.96, 5.12], 'm02': [7.20, 7.60, 7.76, 8.08, 9.04, 9.36, 9.60, 9.92],
 'm03': [12.00, 12.32, 12.56, 13.04], 'm04': [15.10, 15.36, 15.60, 15.92], 'b01': [2.11, 2.88], 'b02': [4.50, 5.04], 'b03': [6.89, 7.62], 'p01': [1.04, 1.36, 1.76, 2.08, 4.20, 4.48], 'o01': [2.24, 2.72, 3.00], 'h01': [7.71, 8.92]}
def wortzeit(i, t):
    n, teile, pause, tempo, _ = SCHNITT[i]; x = 0
    for k, (v, b) in enumerate(teile):
        if t <= b or k == len(teile)-1: return round(max(0, (x+max(0, t-v)+.025)/tempo), 2)
        x += (b-v)+.075+max(0, pause-.075)
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'FCMBPO':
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
for i, (n, teile, pause, tempo, ton) in SCHNITT.items():
    a, sr = quelle[n]; st = []
    for v, b in teile:
        x = a[max(0, int((v-.025)*sr)):int((b+.05)*sr)].copy(); f = int(.012*sr); x[:f] *= np.linspace(0, 1, f); x[-2*f:] *= np.linspace(1, 0, 2*f); st.append(x)
    m = max(eff(x) for x in st); y = st[0]*(m/eff(st[0]))**.7
    for x in st[1:]: y = np.r_[y, np.zeros(max(0, int((pause-.075)*sr))), x*(m/eff(x))**.7]
    y = y/np.abs(y).max()*.9; z = f'{H}ton/satz/{i}.wav'
    if tempo != 1 or ton != 1:
        sf.write(H+'ton/neu/_t.wav', y, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H+'ton/neu/_t.wav', '-af', f'rubberband=tempo={tempo}:pitch={ton}:pitchq=quality:window=standard:transients=crisp', '-ar', str(sr), z], check=True); y, sr = sf.read(z)
        k = np.where(np.abs(y) > .01)[0]; y = y[max(0, k[0]-int(.02*sr)):k[-1]+int(.04*sr)]
    sf.write(z, y, sr); r = hoer(y, sr); w = []
    for tok, t0 in zip(r.tokens, r.timestamps):
        if tok.startswith(' ') or not w: w.append([tok.strip(), round(max(0, t0-.25), 2)])
        else: w[-1][0] += tok
    print('   erkannt:', r.text); assert len(texte[i]) == len(WORTE[i]), i; w = [[x, wortzeit(i, t)] for x, t in zip(texte[i], WORTE[i])]
    aus[i] = {'d': round(len(y)/sr, 3), 'w': w}; print(i, f'{len(y)/sr:.2f}s', ' '.join(f'{q[0]}@{q[1]}' for q in w))
json.dump(aus, open(H+'ton/satz.json', 'w'), ensure_ascii=False, indent=0)
