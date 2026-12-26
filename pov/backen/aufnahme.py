"""Schneidet die Studio-Aufnahmen (ton/neu/*.mp3 von ElevenLabs, Regie in regie/) in Sätze und misst die Wortzeiten.
C = Chor (Finn, aus cabrio/), M = Mama, N = Mama ruft „Patryk!“ (nachgenommen), B = Patryk (das bist du, erwachsen; B.mp3 wird nicht mehr benutzt), Q = Patryk mit deutlichem P (nachgenommen), P = Papa, O = Oma, S = Polizist. Der Text der Familie ist Deutsch in polnischer Lautschrift. Jede Aufnahme fängt mit einem echten polnischen Satz an (macht den Akzent stärker), der wird weggeschnitten.
Aufruf: python aufnahme.py <modellordner> liste     zeigt die gesprochenen Stücke mit Zeit und erkanntem Text
        python aufnahme.py <modellordner>           schneidet nach SCHNITT -> ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo, Tonhöhe). Zeiten in Sekunden."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {'h01': ('C', [(7.71, 8.17), (8.92, 9.62)], .10, 1, 1),
 'm01': ('N', [(2.90, 3.72), (4.22, 6.0)], .08, 1.27, 1), 'm02': ('M', [(6.54, 9.31)], 0, 1.25, 1), 'm03': ('M', [(10.64, 13.38)], 0, 1.18, 1), 'm04': ('M', [(14.73, 17.21)], 0, 1.10, 1),
 'b01': ('Q', [(3.20, 4.60)], 0, 1.09, 1), 'b02': ('Q', [(8.40, 9.95)], 0, 1, 1), 'p01': ('P', [(3.95, 5.34)], 0, 1, 1), 's01': ('S', [(.08, 1.90), (4.0, 5.93)], .45, 1.05, 1), 'o01': ('O', [(2.38, 3.88), (5.15, 5.84)], .60, 1, 1)}
# Wortanfänge in der Aufnahme (Zeiten von ElevenLabs), werden auf den Schnitt umgerechnet
WORTE = {'m01': [2.92, 4.24, 4.44, 4.60, 4.70, 5.12], 'm02': [6.60, 6.95, 7.45, 7.80, 8.25], 'm03': [10.72, 11.12, 11.28, 11.63, 12.40, 12.72, 13.04], 'm04': [14.78, 14.98, 15.55, 15.90, 16.30], 'b01': [3.23, 4.08], 'b02': [8.42], 'p01': [3.98, 4.20, 4.58], 's01': [.08, .40, 1.12, 4.05, 4.40, 4.70, 4.92, 5.52], 'o01': [2.40, 2.80, 3.28, 5.18], 'h01': [7.71, 8.92]}
def wortzeit(i, t):
    n, teile, pause, tempo, _ = SCHNITT[i]; x = 0
    for k, (v, b) in enumerate(teile):
        if t <= b or k == len(teile)-1: return round(max(0, (x+max(0, t-v)+.025)/tempo), 2)
        x += (b-v)+.075+max(0, pause-.075)
# Hartes P am Satzanfang (Rückmeldung: „man hört das P nicht“): id -> (von, bis = gehauchtes P aus derselben Aufnahme, hier geht der Vokal los, Stärke gegen den Satz)
HART = {'b01': (8.405, 8.450, 3.232, .8)}
def hart(y, i, a, sr, v0, tempo):
    von, bis_, vokal, g = HART[i]; from scipy.signal import butter, sosfilt; p = sosfilt(butter(4, 150, 'high', fs=sr, output='sos'), a[int((von-.02)*sr):int(bis_*sr)])[int(.02*sr):].copy(); p[-int(.010*sr):] *= np.linspace(1, 0, int(.010*sr)); rest = y[int((vokal-(v0-.025))*sr):].copy()
    if tempo != 1: sf.write(H+'ton/neu/_t.wav', rest, sr); rest = sf.read(subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H+'ton/neu/_t.wav', '-af', f'rubberband=tempo={tempo}:pitchq=quality:transients=crisp', '-ar', str(sr), H+'ton/neu/_u.wav'], check=True) and H+'ton/neu/_u.wav')[0]      # nur der Rest wird schneller, das P bleibt scharf
    f = int(.004*sr); rest[:f] *= np.linspace(0, 1, f)
    p *= g*np.abs(rest[:int(.25*sr)]).max()/np.abs(p).max(); return np.r_[np.zeros(int(.04*sr)), p, rest]
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(x, sr):
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
quelle = {}
for n in 'CMNBQPOS':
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
    if i in HART: y = hart(y, i, a, sr, teile[0][0], tempo)
    y = y/np.abs(y).max()*.9; z = f'{H}ton/satz/{i}.wav'
    if (tempo != 1 or ton != 1) and i not in HART:
        sf.write(H+'ton/neu/_t.wav', y, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H+'ton/neu/_t.wav', '-af', f'rubberband=tempo={tempo}:pitch={ton}:pitchq=quality:window=standard:transients=crisp', '-ar', str(sr), z], check=True); y, sr = sf.read(z)
        k = np.where(np.abs(y) > .01)[0]; y = y[max(0, k[0]-int(.02*sr)):k[-1]+int(.04*sr)]
    sf.write(z, y, sr); r = hoer(y, sr); w = []
    for tok, t0 in zip(r.tokens, r.timestamps):
        if tok.startswith(' ') or not w: w.append([tok.strip(), round(max(0, t0-.25), 2)])
        else: w[-1][0] += tok
    print('   erkannt:', r.text); assert len(texte[i]) == len(WORTE[i]), i; w = [[x, wortzeit(i, t)] for x, t in zip(texte[i], WORTE[i])]
    aus[i] = {'d': round(len(y)/sr, 3), 'w': w}; print(i, f'{len(y)/sr:.2f}s', ' '.join(f'{q[0]}@{q[1]}' for q in w))
json.dump(aus, open(H+'ton/satz.json', 'w'), ensure_ascii=False, indent=0)
