"""Schneidet die Studio-Aufnahmen (ton/neu/*.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
C = Chor (Finn, aus cabrio/), G = Mamas Frage nach der Nase (aus garten/), M = Mamas „Nix springen!“ (aus sofa/), B = Patryks „Ich bin SO wach! Ich muss springen!“ (aus bett/), K = Patryks Kaffeeweißer, W = Mamas „Du trinkst doch Tee! Wir fliegen!“. Nur K und W sind neu bezahlt (111 Credits).
Der Text der Familie ist Deutsch in polnischer Lautschrift. Die alten Aufnahmen fangen mit einem echten polnischen Satz an, der weggeschnitten wird; in K und W fehlt er, das spart Credits.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis[, andere Aufnahme]), ...], Pause zwischen den Stücken, Tempo, Tonhöhe). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {'h01': ('C', [(7.71, 8.17), (8.92, 9.62)], .10, 1, 1),
 'm01': ('G', [(2.93, 3.74), (4.51, 6.38)], .12, 1.30, 1), 'm02': ('W', [(.08, 1.55)], 0, 1.16, 1), 'm03': ('M', [(7.93, 9.12), (2.22, 3.32, 'W')], .10, 1.24, 1),
 'b01': ('K', [(.16, 2.02), (2.14, 3.10)], .09, 1.15, 1), 'b03': ('B', [(5.29, 6.66), (7.18, 8.40)], .09, 1.24, 1)}
# Wortanfänge in der Aufnahme (Zeiten von ElevenLabs), werden auf den Schnitt umgerechnet. (Stück, Zeit) nur dort, wo ein Satz aus zwei Aufnahmen besteht
WORTE = {'m01': [2.96, 4.72, 5.0, 5.17, 5.52, 5.92], 'm02': [.08, .32, .84, 1.04], 'm03': [(0, 8.0), (0, 8.40), (1, 2.24), (1, 2.56)], 'b01': [.16, .40, .64, .99, 2.16, 2.40, 2.56], 'b03': [5.36, 5.68, 5.92, 6.24, 7.33, 7.44, 7.72], 'h01': [7.71, 8.92]}
def wortzeit(i, t):
    n, teile, pause, tempo, _ = SCHNITT[i]; x = 0; wo, t = t if isinstance(t, tuple) else (None, t)
    for k, (v, b, *_) in enumerate(teile):
        if (t <= b if wo is None else k == wo) or k == len(teile)-1: return round(max(0, (x+max(0, t-v)+.025)/tempo), 2)
        x += (b-v)+.075+max(0, pause-.075)
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'CGMBKW':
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
    st = []
    for v, b, *q in teile:
        a, sr = quelle[q[0] if q else n]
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
