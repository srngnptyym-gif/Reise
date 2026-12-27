"""Schneidet die Studio-Aufnahmen (ton/neu/*.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
C = Chor (Finn, aus cabrio/), M = Mama, B = Patryk (das bist du, erwachsen), E = sein Satz mit der Energie (zweite Fassung), P = Papa, S = Vorsitzender vom Gartenverein. Der Text der Familie ist Deutsch in polnischer Lautschrift. Jede Aufnahme der Familie fängt mit einem echten polnischen Satz an (macht den Akzent stärker), der wird weggeschnitten.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo, Tonhöhe). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {'h01': ('C', [(7.71, 8.17), (8.92, 9.62)], .10, 1, 1),
 'm01': ('M', [(2.93, 3.74), (4.51, 6.38)], .20, 1.30, 1), 'm02': ('M', [(7.79, 8.62), (9.37, 10.67)], .14, 1.22, 1), 'm03': ('M', [(12.0, 13.62)], 0, 1.24, 1), 'm04': ('M', [(16.79, 18.24)], 0, 1, 1),
 'b01': ('B', [(2.41, 4.35)], 0, 1.14, 1), 'b02': ('B', [(5.36, 6.18)], 0, 1, 1), 'b03': ('E', [(2.36, 4.12), (4.25, 5.62)], .08, 1.28, 1), 'p01': ('P', [(4.04, 5.52)], 0, 1, 1),
 's01': ('S', [(.02, 1.73), (2.91, 4.64)], .42, 1.06, 1), 's02': ('S', [(5.71, 6.66)], 0, 1, 1), 's03': ('S', [(7.53, 8.82)], 0, 1, 1), 's04': ('S', [(9.59, 10.62)], 0, 1, 1)}
# Wortanfänge in der Aufnahme (Zeiten von ElevenLabs), werden auf den Schnitt umgerechnet
WORTE = {'m01': [2.96, 4.72, 5.0, 5.17, 5.52, 5.92], 'm02': [7.92, 9.63, 9.76, 10.16], 'm03': [12.08, 12.40, 12.64, 12.96], 'm04': [17.12, 17.44], 'b01': [2.56, 2.80, 3.20, 3.76], 'b02': [5.40], 'b03': [2.41, 2.61, 2.81, 3.09, 3.37, 4.28, 4.46, 4.81], 'p01': [4.30], 's01': [.08, .40, .88, 3.24, 3.36, 3.64, 3.84, 4.32], 's02': [5.76, 6.08], 's03': [7.98, 8.04, 8.24, 8.40], 's04': [9.68], 'h01': [7.71, 8.92]}
def wortzeit(i, t):
    n, teile, pause, tempo, _ = SCHNITT[i]; x = 0
    for k, (v, b) in enumerate(teile):
        if t <= b or k == len(teile)-1: return round(max(0, (x+max(0, t-v)+.025)/tempo), 2)
        x += (b-v)+.075+max(0, pause-.075)
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'CMBPSE':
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
