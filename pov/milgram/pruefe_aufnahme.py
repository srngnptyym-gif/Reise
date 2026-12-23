"""Zeigt je Aufnahme (ton/neu/N,E,W.wav) die gesprochenen Stücke mit Zeit, Pause danach, Lautstärke, Tonhöhe und erkanntem Text.
Aufruf: python pruefe_aufnahme.py <modellordner>"""
import sys, os, numpy as np, soundfile as sf, librosa, sherpa_onnx as so, parselmouth
hier = os.path.dirname(os.path.abspath(__file__))+'/ton/neu/'; A = sys.argv[1].rstrip('/')+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
asr = so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx', decoder=A+'decoder.int8.onnx', joiner=A+'joiner.int8.onnx', tokens=A+'tokens.txt', model_type='nemo_transducer', num_threads=4)
for n in 'NEW':
    a, sr = sf.read(hier+n+'.wav'); h = int(.01*sr); e = np.sqrt([(a[i:i+h]**2).mean() for i in range(0, len(a)-h, h)]); an = 20*np.log10(e+1e-6) > -44
    st = []; i = 0
    while i < len(an):
        if an[i]:
            j = i
            while j < len(an) and an[j:j+20].any(): j += 1
            st.append([i, j]); i = j
        else: i += 1
    print('=====', n, f'{len(a)/sr:.1f}s')
    for k, (i, j) in enumerate(st):
        x = a[max(0, i-3)*h:(j+3)*h]; s = asr.create_stream(); s.accept_waveform(16000, np.r_[np.zeros(4000), librosa.resample(x, orig_sr=sr, target_sr=16000), np.zeros(6000)].astype('float32')); asr.decode_stream(s)
        p = parselmouth.Sound(x, sr).to_pitch(None, 70, 600).selected_array['frequency'] if len(x) > .1*sr else np.zeros(1); p = p[p > 0]; pa = (st[k+1][0]-j)*.01 if k+1 < len(st) else 0
        print(f"{i*.01:6.2f}-{j*.01:6.2f} d={(j-i)*.01:.2f} pause={pa:.2f} {20*np.log10(np.sqrt((x**2).mean())+1e-9):5.1f}dB {np.median(p) if len(p) else 0:4.0f}Hz | {s.result.text}")
