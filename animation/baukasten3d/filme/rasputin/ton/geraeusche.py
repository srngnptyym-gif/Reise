# alle Geraeusche des Films, jedes an der genauen Stelle der Handlung
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
O=Bus();put=O.put
amb=lambda a,b,lo,hi,g:raum(O,a,b,lo,hi,g)
# rooms
amb(0,2.87,60,420,-38);put(crowd(3.0),0,-39);put(wind(1.95),2.8,-33);amb(4.7,7.1,50,300,-38);put(wind(1.2),5.85,-38);amb(7.1,13.05,50,300,-39)
put(wind(.6),13.0,-35);put(wind(1.4),14.95,-41);amb(16.3,17.95,60,420,-40);put(crowd(1.6,8),16.32,-42);put(crowd(2.1),24.1,-39);put(crowd(1.9),26.87,-43);amb(24.13,28.7,60,420,-40)
# whips between pictures
for t in(2.87,7.10,9.10,13.47,22.90,24.13,31.47): put(sweep(.4,350,3000),t-.2,-18)
# 1-2 press photographers, sign turns over
for t in(.33,1.32): put(click(3200),t-.02,-13,.3);put(sweep(.22,2500,9000),t,-22,.3)
t=W(1,1)-.08;put(swish(.3,400,1500),t-.02,-20);put(thump(170,.14,.8),t+.27,-13);put(click(900),t+.27,-17)
# 3 the cellar window lights up
put(room(thump(60,.5,.15),.8,.4,1800),W(2,1)-.02,-15);put(swish(.3,300,900),W(2,1)-.05,-25)
# 4 name plate
put(swish(.32,500,1900),4.74,-22,-.3);put(thump(190,.1,.7),5.02,-18);put(ting(2700,14,.3),4.9,-29,-.5)
# 5 door creaks, plate arrives
t=T(.5);f=95+60*np.sin(np.pi*t/.5)+18*np.sin(2*np.pi*11*t);put(fade(flt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*23*t)),500,2400),.05,.12),5.76,-29,-.4)
put(swish(.3,500,1700),W(3,4)-.14,-24,-.4);put(ting(2500,10),W(3,4)+.2,-23,-.2)
# 6 poison drips
t=T(.3);put(fade(np.sin(2*np.pi*np.cumsum(260+120*np.sin(2*np.pi*13*t))/SR)*np.sin(np.pi*t/.3),.02,.05),7.12,-26,.3)
for i in(0,1,2): put(pop(620+90*i,.08),7.10+.44+i*.17,-15,.1)
put(fade(flt(nz(.42),3500,10000),.08,.15),7.5,-36)
# 7 sheet, big cross
put(paper(.2),7.9,-17);t=W(4,3)+.12;put(sweep(.16,600,2500),t-.15,-20);put(stamp(),t-.01,-11)
# 8 he eats: bites and plates
for n in range(1,7):
    t=9.10-.12+.31*n
    for j in range(5): put(paper(.035)*rg.uniform(.5,1),t+.012*j*rg.uniform(.6,1.4),-20,rg.uniform(-.2,.2))
    put(ting(1500+90*n,16,.25),t+.13,-23,-.45)
# 9 watch ticks
for i in range(4): put(click(3400 if i%2 else 2700,.04,.4),11.04+i*.2,-14,.15)
# 10 drawer, grip
put(fade(flt(nz(.42),180,1300)*(1+.5*np.sin(2*np.pi*31*T(.42))),.03,.05)*.5,11.82,-19);put(thump(120,.16,.8),12.2,-13);put(click(1500),12.22,-18,.3)
t=W(6,4)+.1;put(click(1900,.07),t,-13);put(ting(3100,26,.2),t+.01,-26);put(swish(.3,400,1200),t+.08,-26)
# 11 far, muffled bang behind the wall
x=np.concatenate([thump(48,.9,.0),np.zeros(SR)]);x=x+.6*np.concatenate([flt(nz(.5),40,420)*np.exp(-T(.5)*11),np.zeros(len(x)-int(.5*SR))]);put(room(flt(norm(x),None,750),1.6,.55,1100),13.15,-3.5)
# 12-13 the tsar and his stamp
put(swish(.3,300,900),13.52,-25);put(sweep(.2,400,2200),W(7,2)-.18,-19);t=W(7,2)-.02;put(stamp(),t,-7);put(paper(.12),t+.12,-24)
# 14 coat
put(fade(flt(nz(.46),300,2600)*np.sin(np.pi*T(.46)/.46)**.7,.05,.1)*.3,15.12,-22);put(paper(.12),15.5,-30,.4)
for i in range(6): put(ting(3300+(i%2)*240,18,.2),15.0+i*.21,-37,rg.uniform(-.5,.5))
# 15 pen
for i in range(9):
    d=rg.uniform(.07,.13);put(fade(flt(nz(d),2200,7500)*np.sin(np.pi*T(d)/d),.01,.02)*.4,16.4+i*.155+rg.uniform(0,.03),-29,.2)
put(paper(.25),17.45,-25)
# 16-18 cinema
put(swish(.62,300,1400),18.02,-23);put(projector(4.0),18.05,-31,.35);put(projector(1.86)*.9,20.16,-31,-.2)
for i in(0,1,2): put(fade(np.sin(2*np.pi*(700 if i<2 else 940)*T(.09)),.004,.02),18.18+i*.42,-28)
for t in(19.70,19.76,20.02): put(paper(.04),t,-23,-.2)
for i in range(22): put(click(1500+3000*rg.random(),.012),20.2+1.8*rg.random(),-33,rg.uniform(-.5,.5))
# 19 popcorn flies
put(thump(130,.16,.6),22.05,-19);t=W(11,6)-.1;put(sweep(.35,400,2600),t-.16,-18)
for i in range(40): put(pop(500+500*rg.random(),.05)+0*T(.05)[0] if i%2 else paper(.03),t+.02+.6*rg.random()**1.4,-24,rg.uniform(-.8,.8))
# 20 the complaint lands on the desk
t=W(12,1)+.02;put(sweep(.22,2200,500),t-.2,-20,.3);put(room(thump(56,.5,.7),.6,.25),t,-7,.2)
for i in range(9): put(paper(.14),t+.08+i*.085,-25,rg.uniform(-.3,.8))
for i in range(6): put(ting(1900,20,.2),t+.02+i*.045,-28,-.5)
# 21 she points, the room gasps
t=W(13,4)-.12;put(swish(.24,600,2300),t-.02,-21,.2);x=crowd(.7,12,400,2600);put(x*np.sin(np.pi*np.linspace(0,1,len(x)))[:,None]**2,t+.12,-33)
# 22 spotlight
put(thump(150,.18,.9),26.17,-12);put(click(1200),26.17,-15);put(fade(np.sin(2*np.pi*100*T(.6))+.4*np.sin(2*np.pi*200*T(.6)),.03,.1),26.2,-36)
for i in range(3): put(swish(.18,700,1700),26.3+i*.21,-32,.4)
# 23 exhibit 1
put(swish(.3,500,1900),26.88,-23,.3);put(ting(2300,8),27.12,-21,.3);put(paper(.1),27.2,-26,.4)
# 24 outburst
put(room(thump(62,.45,.4),.8,.35),28.73,-10);put(sweep(.4,2600,500),28.73,-24);put(room(thump(74,.3,.5),.4,.2),W(15,5)-.02,-14)
# 25 verdict
put(paper(.18),31.5,-20);t=W(16,1)+.09;put(sweep(.14,600,2500),t-.14,-20);put(stamp(),t,-7);put(clap(1.75),t+.1,-25);put(crowd(1.6,10,400,2400),t+.12,-40)
# 26 money
a,b=32.2,WE(16,2);
for i in range(26): put(click(2100+20*i,.02,.5),a+.03+(b-a)*(1-(1-i/25)**.45)*.97,-27,.1)
for i in range(30): put(ting(2900+2600*rg.random(),26,.16),a+1.35*rg.random(),-34,rg.uniform(-.8,.8))
put(ting(2100,5,1.2),b,-21);put(ting(3150,5,1.2),b+.05,-23,.2);put(click(1000),b,-23)
# 27 credits
put(projector(1.5),33.78,-34,.3)
for i in range(4): put(thump(95,.1,.4),34.02+i*.27,-28,.2+.2*i)
# 28 the shadow walks in, the stamp
for i in(0,1,3): put(pop(330+40*i,.07),W(18,i),-26)
for i in range(3): put(thump(80,.13,.35),35.9+i*.285,-22,.7-.2*i)
t=W(18,4)+.09;put(sweep(.14,600,2500),t-.14,-20);put(stamp(),t,-7);put(click(1700,.07),t+.30,-17,.2);put(ting(3000,30,.15),t+.31,-31,.2)
# 29 cake?
put(swish(.4,400,1500),38.2,-26);put(ting(2300,5,1.),38.5,-24);put(ting(1150,4,1.1),39.36,-30)
y=O.y[:N];f=np.ones(N);a=int(39.7*SR);f[a:]=np.linspace(1,0,N-a);y=y*f[:,None]
speichern('geraeusche.wav',y);print('sfx peak dB',round(20*np.log10(np.abs(y).max()),1),'nan',np.isnan(y).any())
