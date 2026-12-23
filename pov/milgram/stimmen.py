"""Freie Stimme Supertonic 3 (läuft lokal, kostet nichts). Nur noch für den Refrain: python stimmen.py <modellordner> h01 h02
Alle anderen Sätze kommen aus aufnahme.py; ohne h01 h02 würde dieses Skript sie überschreiben.
Aufruf: python stimmen.py <modellordner> [id ...]   Ergebnis: ton/satz/<id>.wav + ton/satz.json
Je Satz werden mehrere Fassungen erzeugt; genommen wird die, deren Text die Spracherkennung richtig versteht."""
import sys, json, re, os, difflib
import numpy as np, soundfile as sf, sherpa_onnx as so, librosa
hier = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1].rstrip('/') + '/'; nur = sys.argv[2:]
T = [d for d in os.listdir(W) if d.startswith('sherpa-onnx-supertonic')][0]; T = W + T + '/'
A = W + 'sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=4, supertonic=so.OfflineTtsSupertonicModelConfig(
    duration_predictor=T+'duration_predictor.int8.onnx', text_encoder=T+'text_encoder.int8.onnx', vector_estimator=T+'vector_estimator.int8.onnx',
    vocoder=T+'vocoder.int8.onnx', tts_json=T+'tts.json', unicode_indexer=T+'unicode_indexer.bin', voice_style=T+'voice.bin'))))
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
def hoer(a, sr):
    s = asr.create_stream(); b = librosa.resample(a.astype('float32'), orig_sr=sr, target_sr=16000); s.accept_waveform(16000, np.r_[np.zeros(4000), b, np.zeros(6000)].astype('float32')); asr.decode_stream(s); return s.result
Z = {'30':'dreißig','450':'vierhundertfünfzig','15':'fünfzehn','75':'fünfundsiebzig','150':'hundertfünfzig','345':'dreihundertfünfundvierzig','26':'sechsundzwanzig','40':'vierzig','4':'vier','1000':'tausend','1':'einer'}
def norm(t):
    t = re.sub(r'\d+', lambda m: Z.get(m[0], m[0]), t); return re.sub(r'[^a-zäöüß]', '', t.lower())
def schneid(a, sr):
    e = np.sqrt(np.convolve(a*a, np.ones(441)/441, 'same')); i = np.where(e > e.max()*.02)[0]; return a[max(0, i[0]-int(.01*sr)):i[-1]+int(.06*sr)]
sk = json.load(open(hier+'/skript.json')); os.makedirs(hier+'/ton/satz', exist_ok=True)
aus = json.load(open(hier+'/ton/satz.json')) if os.path.exists(hier+'/ton/satz.json') else {}
for z in sk['saetze']:
    if nur and z['id'] not in nur: continue
    p = {'N': {'sid': 5, 'speed': 1.12}, 'E': {'sid': 7, 'speed': 1.0}, 'W': {'sid': 8, 'speed': 1.0}}[z['s']]; best = None
    for v in range(4):
        g = so.GenerationConfig(); g.sid = p['sid']; g.speed = z.get('speed', p['speed']); g.num_steps = 20; g.extra = {'lang': 'de'}
        r = tts.generate(z['t'], g); a = schneid(np.array(r.samples), r.sample_rate); h = hoer(a, r.sample_rate)
        q = difflib.SequenceMatcher(None, norm(z['t']), norm(h.text)).ratio()
        if best is None or q > best[0] + .005: best = (q, a, r.sample_rate, h)
        if q > .985: break
    q, a, sr, h = best; sf.write(f"{hier}/ton/satz/{z['id']}.wav", a/np.abs(a).max()*.9, sr)
    # Wörter mit Startzeit aus den Tokens
    w = []
    for tok, t0 in zip(h.tokens, h.timestamps):
        if tok.startswith(' ') or not w: w.append([tok.strip(), round(max(0, t0-.25), 2)])
        else: w[-1][0] += tok
    aus[z['id']] = {'d': round(len(a)/sr, 3), 'w': w}
    print(z['id'], z['s'], f"{len(a)/sr:.2f}s q={q:.2f}", h.text, flush=True)
json.dump(aus, open(hier+'/ton/satz.json', 'w'), ensure_ascii=False, indent=0); print('zusammen', round(sum(v['d'] for v in aus.values()), 1))
