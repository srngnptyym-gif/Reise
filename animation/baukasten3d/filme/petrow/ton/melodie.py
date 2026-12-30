# Melodie zum Film. MELODIE_ART=marsch (Vorgabe) | puls | walzer | signatur (die alte Erkennungsmelodie)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
art=os.environ.get('MELODIE_ART','marsch')
if art=='signatur':
    from signatur import signatur
    signatur(ruhig=[(W(8,0)-.1,W(9,0)-.1),(W(13,0)-.1,W(17,0)-.1),(W(22,0)-.1,DUR)],voll=[(W(17,0)-.1,W(19,0)-.1)],licht_aus=True)
    f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;a,b=WE(15)+.55,W(17,0)-.15;m*=db(-16*np.clip(np.minimum((t-a)/.15,(b-t)/.1)+1,0,1))[:,None];sf.write(f,m,SR,subtype='FLOAT')
else:
    from melodien import spiele
    spiele(art,.30,WE(15)+.10,W(17,0)-.10,WE(23)+.10)       # Start mit dem Licht, Stopp vor der Stille, neu mit der Sonne, „dum-dum“ nach „Hand frei“
