# pruefe37.py <film.mp4> <film.json>: Bildzahl, doppelte Bilder, Sprünge innerhalb von Einstellungen, Lautheit
import sys,json,subprocess,re,numpy as np
f,j=sys.argv[1:3];F=json.load(open(j));ab=F.get('ab',0);d=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=108:192','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
x=np.frombuffer(d,np.uint8).reshape(-1,192,108).astype(np.float32);n=len(x);print('Bilder',n,'Soll',round(F['dauer']*24));D=np.abs(np.diff(x,axis=0)).mean((1,2));cut={round((a-ab)*24) for _,a,*_ in F['schnitt']}
def sz(i): return [s[0] for s in F['schnitt'] if round((s[1]-ab)*24)<=i][-1]
print('fast gleich:',[(i+1,sz(i+1),round(float(v),2)) for i,v in enumerate(D) if v<.12][:40])
med=np.array([np.median(D[max(0,i-5):i+6]) for i in range(len(D))]);print('Sprung ohne Schnitt:',[(i+1,sz(i+1),round(float(v),1),round(float(med[i]),1)) for i,v in enumerate(D) if v>6 and v>3.2*med[i] and (i+1) not in cut])
m=x.mean((1,2));print('Helligkeit min/max',m.min().round(),m.max().round(),'dunkelste',sz(int(m.argmin())))
o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rindex('Summary'):];print('Lautheit',re.search(r'I:\s+(-?[\d.]+)',o)[1],'Spitze',re.search(r'Peak:\s+(-?[\d.]+)',o)[1]);print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size','-of','compact',f],capture_output=True,text=True).stdout)
