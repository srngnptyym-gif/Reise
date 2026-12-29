# zu jeder Handlung ein Geraeusch, Zeiten wie im Film ueber W(satz,wort)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
O=Bus();put=O.put
raum(O,0,DUR,60,400,-42)                                   # leises Raumrauschen
t=W(2)-.12;put(sweep(.4,350,3000),t-.2,-18);put(wind(W(3)-t),t,-34)     # Schwenk, Wind
for i in range(3): put(room(thump(110,.2,.6),.5,.25),W(3,2)+i*.17,-11)      # Klopfen
put(room(thump(62,.45,.4),.8,.35),W(4)-.08,-11)            # roter Hintergrund
put(paper(.2),W(5)+.02,-19);t=W(5,3)+.11;put(sweep(.14,600,2500),t-.14,-20);put(stamp(),t,-7)   # Bescheid, Stempel
speichern('geraeusche.wav',O.y[:N])
