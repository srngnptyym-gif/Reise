# Melodie zu Pompeji: still bis zum Knall, dann Spannung bis zur Flucht, harter Stopp vor „Am naechsten Morgen“, neu mit der Ofentuer 1862
import os,sys,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from melodien import spiele
A={n:a for n,a,b in json.load(open(FILM+'/ton/plan.json'))['schnitt']}
spiele(os.environ.get('MELODIE_ART','thriller'),A['berg'],A['weg'],W(19,2)-.10,WE(22)+.10,hiebe=[A[k] for k in('berg','strasse','steine','kissen','zahl','nacht','wahl','zu','rennen')])
f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR
for l,w0,w1,dB in((8,0,1,2),(11,3,4,4),(12,0,4,3),(12,5,5,7),(13,0,0,5),(14,0,0,4),(14,1,1,8),(15,0,3,4),(15,4,4,8),(16,0,0,4),(16,1,1,8),(17,0,4,6),(17,5,5,8)): a,b=W(l,w0),WE(l,w1);m*=db(-dB*np.clip(np.minimum((t-a)/.08,(b-t)/.08)+1,0,1))[:,None]
sf.write(f,m,SR,subtype='FLOAT')
