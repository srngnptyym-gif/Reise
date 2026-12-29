# Erkennungsmelodie, durchgehend. Leiser wird es nur, als er stirbt und bei „Ich vergebe ihm“ (ohne Puls), voller im Stadion
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from signatur import signatur
print(signatur(ruhig=[(W(6,0)-.4,W(7,0)-.1),(W(17,0)-.2,W(18,0)-.1)],voll=[(W(15,0)-.1,W(17,0)-.2)]))
