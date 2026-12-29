# Erkennungsmelodie, durchgehend. Leiser wird es nur, als er stirbt und bei „Ich vergebe ihm“ (ohne Puls), voller im Stadion
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from signatur import signatur
print(signatur(ruhig=[(W(6,0)-.1,W(8,0)-.1),(W(17,0)-.2,W(18,0)-.1)],voll=[(W(15,0)-.1,W(17,0)-.2)]))
# die Zeit bleibt stehen: die Melodie taucht kurz ab, bis das Dach kommt
f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;a,b=W(5,5)-.02,W(6,0)-.1;m*=db(-10*np.clip(np.minimum((t-a)/.15,(b-t)/.12)+1,0,1))[:,None];sf.write(f,m,SR,subtype='FLOAT')
