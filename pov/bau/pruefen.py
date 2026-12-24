"""Prüft einen fertigen Film: python bau/pruefen.py <film> <modellordner>
Format und Bildzahl, Lautheit, schwarze oder stehende Stellen, Blitze (höchstens 3 je Sekunde), Spracherkennung jedes Satzes in der Mischung."""
import sys, os, json, re, difflib, subprocess as sp, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
F = sys.argv[1].rstrip('/')+'/'; A = sys.argv[2].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'; V = F+'film.mp4'; P = json.load(open(F+'ablauf.json')); BT = 60/P['bpm']; VOR = P.get('vor', 0)      # so viele Bilder lässt der Film vorn weg
def bild():
    o = sp.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,duration', '-of', 'csv=p=0', V], capture_output=True, text=True).stdout.split(); r = sp.run(['ffmpeg', '-v', 'error', '-i', V, '-vf', 'scale=54:96,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    a = np.frombuffer(r, np.uint8).reshape(-1, 96, 54).astype(float)/255; d = np.diff(a, axis=0); g = np.array([(x > .1).mean() if x.mean() > 0 else -(x < -.1).mean() for x in d]); s = np.where(np.abs(g) > .25, np.sign(g), 0); w = []; l = 0
    for i, v in enumerate(s):
        if v and v != l: w.append(i); l = v
    w = np.array(w); m = max((((w >= i) & (w < i+30)).sum(), i) for i in range(len(s))) if len(w) else (0, 0)
    e = sp.run(['ffmpeg', '-hide_banner', '-i', V, '-an', '-vf', 'scale=108:-1,blackdetect=d=0.15:pic_th=0.97,freezedetect=n=-55dB:d=1.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return o+[f'Bilder {len(a)}, erwartet {int(P["ende"]*BT*30)-VOR}', f'Blitze höchstens {m[0]/2} je Sekunde bei {m[1]/30:.1f} s'+(' ZU VIEL' if m[0] > 6 else '')]+([z for z in e.splitlines() if 'black_start' in z or 'freeze_' in z] or ['keine schwarzen oder stehenden Stellen'])
def laut(n): e = sp.run(['ffmpeg', '-hide_banner', '-i', F+n, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary')[-1]; return [n+' '+' '.join(z.strip() for z in e.splitlines() if 'I:' in z or 'Peak:' in z)]
def ohr():
    import librosa, sherpa_onnx as so
    r = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=2); T = {s['id']: s['t'] for s in json.load(open(F+'skript.json'))['saetze']}; D = json.load(open(F+'ton/satz.json')); x, s = sf.read(F+'ton/mischung.wav'); x = librosa.resample(x.mean(1), orig_sr=s, target_sr=16000).astype('float32'); n = lambda t: re.sub('[^a-zäöüß0-9 ]', '', t.lower()); o = []
    for i, b in P['stimme'].items():
        q = r.create_stream(); q.accept_waveform(16000, np.r_[np.zeros(4000, 'f'), x[max(0, int((b*BT-VOR/30-.25)*16000)):int((b*BT-VOR/30+D[i]['d']+.3)*16000)], np.zeros(8000, 'f')]); r.decode_stream(q); h = q.result.text; g = difflib.SequenceMatcher(None, n(T.get(i, '')), n(h)).ratio(); o.append(f'{i:5s}{g:5.2f} {"  " if g > .75 else "??"} {T.get(i, "")[:46]:46s} | {h}')
    return o
with ThreadPoolExecutor(4) as ex:
    for f in [ex.submit(bild), ex.submit(laut, 'film.mp4'), ex.submit(laut, 'film-ohne-musik.mp4'), ex.submit(ohr)]: print('\n'.join(f.result()))
