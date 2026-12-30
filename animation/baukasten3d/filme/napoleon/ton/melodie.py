# Erkennungsmelodie des Kanals. Fast weg bei „Stille“, leise bei Waterloo, voll beim Jubel und auf dem Thron
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from signatur import signatur
print(signatur(ruhig=[(W(13,0)-.4,W(14,0)-.06),(W(21,0)-.1,W(23,0)-.3)],voll=[(W(14,0)-.06,W(16,0)-.1),(W(19,0)-.1,W(21,0)-.1)]))
f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;a,b=W(13,0)-.35,W(14,0)-.1;m*=db(-13*np.clip(np.minimum((t-a)/.15,(b-t)/.1)+1,0,1))[:,None];sf.write(f,m,SR,subtype='FLOAT')
