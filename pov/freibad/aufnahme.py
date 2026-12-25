"""Schneidet die Studio-Aufnahmen (ton/neu/*.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
F = Finn, C = Chor (Finn, aus cabrio/), M = Mama, P = Papa, K = Kuba (höher gestimmt, damit er nach Kind klingt). Der Text der Familie ist Deutsch in polnischer Lautschrift.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo, Tonhöhe). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {'n01': ('F', [(.11, 1.70)], 0, 1.14, 1), 'n02': ('F', [(2.67, 5.48)], 0, 1.18, 1), 'n03': ('F', [(6.10, 8.08)], 0, 1.18, 1), 'h01': ('C', [(7.71, 9.62)], 0, 1, 1),
 'm01': ('M', [(.05, .59)], 0, 1, 1), 'm02': ('M', [(1.25, 3.46)], 0, 1.07, 1), 'm03': ('M', [(5.00, 6.92)], 0, 1.05, 1), 'm04': ('M', [(8.45, 10.54)], 0, 1.05, 1),
 'p01': ('P', [(.05, .67), (1.07, 1.97)], .08, 1.10, 1), 'p02': ('P', [(3.77, 4.95)], 0, 1.05, 1), 'p03': ('P', [(5.94, 7.00)], 0, 1.05, 1), 'p04': ('P', [(8.10, 8.66), (9.12, 10.06)], .30, 1.0, 1),
 'k01': ('K', [(.12, 1.25)], 0, 1.16, 1.30), 'k02': ('K', [(2.38, 2.94), (3.37, 4.40)], .34, 1.03, 1.22)}
# Wortzeiten von Hand, wo die Erkennung Wörter zusammenzieht oder trennt
FEST = {'p04': [0, .42, .90, 1.24]}
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'FCMPK':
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
    if i[0] == 'h': w = [[texte[i][0], 0]]
    w = [q for q in w if q[0] not in ('-', '–')]; w = [[a, z] for a, z in zip(texte[i], FEST[i])] if i in FEST else w
    if i in texte and i[0] != 'h' and len(w) != len(texte[i]): print('  !! andere Wortzahl:', i, texte[i], w)
    aus[i] = {'d': round(len(y)/sr, 3), 'w': w}; print(i, f'{len(y)/sr:.2f}s', ' '.join(f'{q[0]}@{q[1]}' for q in w))
json.dump(aus, open(H+'ton/satz.json', 'w'), ensure_ascii=False, indent=0)
