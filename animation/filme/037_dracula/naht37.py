# naht.py <fertig-Ordner> <ganz.wav>: hängt beide Teile aneinander und vergleicht Bild und Ton an der Naht
import sys,subprocess,numpy as np,soundfile as sf
O=sys.argv[1];g=lambda f,a:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-vf','scale=270:480','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,480,270,3).astype(np.float32)
a=g(f'{O}/dracula-teil-1-mit-musik.mp4',['-ss','41']);b=g(f'{O}/dracula-teil-2-mit-musik.mp4',['-t','0.7']);z=np.concatenate([a[-6:],b[:7]]);print('Bildwechsel um die Naht (Naht ist der 6.):',np.abs(np.diff(z,axis=0)).mean((1,2,3)).round(2))
def w(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout,np.float32)
for v in('mit','ohne'):
    x,y=w(f'{O}/dracula-teil-1-{v}-musik.mp4'),w(f'{O}/dracula-teil-2-{v}-musik.mp4');s=np.concatenate([x[:round(41.6667*44100)],y]);r=lambda a,b:20*np.log10(np.sqrt((s[round(a*44100):round(b*44100)]**2).mean())+1e-9);print(v,'Laenge',len(x)/44100,len(y)/44100,'Pegel je 20 ms:',[round(float(r(41.5667+.02*i,41.5867+.02*i)),1) for i in range(10)])
    if v=='mit': sf.write(O+'/../naht.wav',s[round(38*44100):round(46*44100)],44100)
