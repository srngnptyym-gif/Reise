"""Schneidet die Studio-Aufnahmen (ton/neu/N,E,W.mp3 von ElevenLabs, Regie in regie/) in einzelne Sätze.
Aufruf: python aufnahme.py <modellordner>   Ergebnis: ton/satz/<id>.wav + ton/satz.json
SCHNITT: id -> (Aufnahme, [(von, bis), ...], Pause zwischen den Stücken, Tempo). Zeiten in Sekunden, siehe pruefe_aufnahme.py."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__))+'/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
SCHNITT = {
 'n01': ('N', [(0.05, 1.96)], 0, 1.07), 'n02': ('N', [(2.51, 3.84)], 0, 1), 'n03': ('N', [(4.36, 7.11)], 0, 1), 'n04': ('N', [(7.52, 9.04), (9.40, 10.48)], .22, 1),
 'n05': ('N', [(10.93, 11.65), (11.96, 13.67)], .22, 1), 'n06': ('N', [(14.13, 15.73)], 0, 1), 'n07': ('N', [(16.11, 19.50)], 0, 1.06), 'e01': ('E', [(0.04, 2.40)], 0, 1.12),
 'n08': ('N', [(19.97, 21.76)], 0, 1.06), 'n09': ('N', [(22.11, 24.43)], 0, 1), 'n10': ('N', [(24.85, 26.54)], 0, 1), 'n11': ('N', [(26.95, 27.82)], 0, 1), 'w01': ('W', [(0.09, 0.72)], 0, 1),
 'n12': ('N', [(28.16, 29.23)], 0, 1), 'w02': ('W', [(1.80, 3.21), (3.73, 4.43)], .16, 1.03), 'n13': ('N', [(29.66, 30.44)], 0, 1), 'e02': ('E', [(3.94, 4.90)], 0, 1.04),
 'n14': ('N', [(30.87, 31.70), (32.03, 32.66)], .13, 1), 'w03': ('W', [(5.31, 6.23)], 0, .74), 'n15': ('N', [(33.08, 33.97)], 0, 1), 'e03': ('E', [(6.28, 8.98)], 0, 1.08), 'w04': ('W', [(7.13, 8.61)], 0, 1),
 'n16': ('N', [(34.45, 36.19)], 0, 1), 'n17': ('N', [(36.69, 37.13)], 0, 1), 'n18': ('N', [(37.64, 38.65)], 0, 1), 'e04': ('E', [(10.16, 12.23)], 0, 1.12), 'n19': ('N', [(39.14, 40.43)], 0, 1),
 'n20': ('N', [(40.86, 42.00)], 0, 1), 'w05': ('W', [(9.25, 9.92)], 0, 1), 'n21': ('N', [(42.45, 43.75), (44.03, 45.44)], .12, 1.1), 'n22': ('N', [(45.77, 47.25)], 0, 1.05),
 'n23': ('N', [(47.53, 49.67)], 0, 1.1), 'n24': ('N', [(49.94, 52.12)], 0, 1.1), 'n25': ('N', [(52.49, 55.84)], 0, 1.07), 'n26': ('N', [(56.15, 58.40)], 0, 1), 'n27': ('N', [(58.79, 59.19), (59.67, 60.85)], .40, 1)}
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
quelle = {}
for n in 'NEW':
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{H}ton/neu/{n}.mp3', '-ac', '1', '-ar', '44100', f'{H}ton/neu/{n}.wav'], check=True); quelle[n] = sf.read(f'{H}ton/neu/{n}.wav')
eff = lambda x: np.sqrt((x[np.abs(x) > np.abs(x).max()*.08]**2).mean())
sk = json.load(open(H+'skript.json')); soll = {z['id']: z['t'] for z in sk['saetze']}; aus = {}
for i, (n, teile, pause, tempo) in SCHNITT.items():
    a, sr = quelle[n]; st = []
    for v, b in teile:
        x = a[max(0, int((v-.025)*sr)):int((b+.05)*sr)].copy(); f = int(.012*sr); x[:f] *= np.linspace(0, 1, f); x[-2*f:] *= np.linspace(1, 0, 2*f); st.append(x)
    m = max(eff(x) for x in st); st = [x*(m/eff(x))**.7 for x in st]                       # leise (geflüsterte) Stücke angleichen
    y = st[0]
    for x in st[1:]: y = np.r_[y, np.zeros(max(0, int((pause-.075)*sr))), x]
    y = y/np.abs(y).max()*.9; z = f'{H}ton/satz/{i}.wav'
    if tempo != 1:
        sf.write(H+'ton/neu/_t.wav', y, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H+'ton/neu/_t.wav', '-af', f'rubberband=tempo={tempo}:pitchq=quality:window=standard:transients=crisp', '-ar', str(sr), z], check=True); y, sr = sf.read(z)
        k = np.where(np.abs(y) > .01)[0]; y = y[max(0, k[0]-int(.02*sr)):k[-1]+int(.04*sr)]
    sf.write(z, y, sr)
    s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(y, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s); h = s.result; w = []
    for tok, t0 in zip(h.tokens, h.timestamps):
        if tok.startswith(' ') or not w: w.append([tok.strip(), round(max(0, t0-.25), 2)])
        else: w[-1][0] += tok
    for q in w: q[0] = q[0].replace('Mr.', 'Mister').replace('leerer', 'Lehrer')
    aus[i] = {'d': round(len(y)/sr, 3), 'w': w}; print(i, f'{len(y)/sr:.2f}s', ' '.join(f'{q[0]}@{q[1]}' for q in w))
alt = json.load(open(H+'ton/satz.json')); aus.update({k: alt[k] for k in ('h01', 'h02') if k in alt})   # Refrain bleibt
json.dump(aus, open(H+'ton/satz.json', 'w'), ensure_ascii=False, indent=0)
