# Melodie zum Film. MELODIE_ART=thriller (Vorgabe, Wahl des Nutzers: mehr Spannung) | marsch | puls | walzer | signatur (die alte Erkennungsmelodie)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
art=os.environ.get('MELODIE_ART','thriller')
if art=='signatur':
    from signatur import signatur
    signatur(ruhig=[(W(8,0)-.1,W(9,0)-.1),(W(13,0)-.1,W(17,0)-.1),(W(22,0)-.1,DUR)],voll=[(W(17,0)-.1,W(19,0)-.1)],licht_aus=True)
    f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;a,b=WE(15)+.55,W(17,0)-.15;m*=db(-16*np.clip(np.minimum((t-a)/.15,(b-t)/.1)+1,0,1))[:,None];sf.write(f,m,SR,subtype='FLOAT')
else:
    from melodien import spiele
    spiele(art,.30,WE(15)+.10,W(17,0)-.10,WE(23)+.10,hiebe=[.31,W(2,0)-.12,W(4,0)-.12,W(6,3)-.02,W(8,4)-.08,W(10,6)+.02,W(11,0)-.10,W(13,0)-.10,W(15,0)-.10])       # Start mit dem Licht, Stopp vor der Stille, neu mit der Sonne, „dum-dum“ nach „Hand frei“
    # kurz vor dem Stopp ist die Musik am dichtesten: dort waehrend der zwei Saetze etwas zuruecknehmen, damit man die Pointe versteht
    f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;a,b=W(14,0)-.05,WE(15)+.02;m*=db(-2.5*np.clip(np.minimum((t-a)/.2,(b-t)/.08)+1,0,1))[:,None];sf.write(f,m,SR,subtype='FLOAT')
