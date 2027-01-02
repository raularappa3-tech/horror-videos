import json
tl=json.load(open('tl.json'));D=tl['D'];WL=tl['w'];WL[0][0]=max(0.,WL[0][0])
VO=[('vo.wav',0,D,0,1.,0)]
exec(open('/home/claude/batch/sndkit.py').read())
from shl import SH
A={n:a for _,a,b,n in SH};Z={n:b for _,a,b,n in SH};at=lambda n,p:A[n]+p*(Z[n]-A[n]);W_=lambda k,x,n=0:[q[0] for q in WL if q[3]==k and q[2]==x][n]
SCR=W_('A','shy')-.05;RIP=at('zp5',.33);RIP2=at('zp7',.33);ST=[at('zp15',x) for x in(.28,.58,.90)];HIT=at('zg6',.80);EYE=W_('P','opens')-.06;TELL=W_('U','tell')-.05
def smash(t,v=1.,f=40):put(deep(f,.42),t,.95*v);put(hit,t,.40*v);put(low(crunch,1700),t+.01,.36*v);put(low(thud,900),t+.02,.40*v)
def debris(t,n=10,v=.16,d=.7):
    for i in range(n):put(low(tick if i%2 else crack,2400),t+.08+d*rng.rand()**1.4,v*(.4+.8*rng.rand()))
G=lambda d,f0,f1,r,op,sd,t,v:put(growl(d,f0,f1,r,op,sd),t,v)
pop=lambda t,v=.3:(put(low(tick,2600),t,v),put(deep(120,.07),t,v*.9))
def cards_(a,b,r,v):
    for i in range(int((b-a)*r)):put(low(tick,2200),a+i/r+.01*rng.rand(),v*(.6+.7*rng.rand()))
# 1 the wall, Shy Guy
big(0,1.15,34,.5);cards_(.12,2.7,9,.10);put(breath(.9,(160,1100)),.9,.16);put(rev(deep(40,.5),.5),SCR-.5,.5);smash(SCR,1.25,32);G(.75,150,96,.9,(700,1900),3,SCR+.02,.40)
put(heart(),A['w2']+.10,.5);put(breath(.6,(200,1300)),A['w2']+.25,.18)
stomp(A['w4'],Z['w4']-.05,4.6,.50);G(1.4,120,150,.8,(600,1700),5,A['w4']+.05,.30)
put(deep(30,.5),A['w1'],.8);G(1.4,38,44,.3,(200,420),8,A['w1']+.3,.26)
put(deep(28,.6),A['zp4']-.02,.55)
# he is torn apart, he grows back, twice
put(rev(low(thud,300),.3),A['zp5'],.25);smash(RIP,1.55,34);put(wet(),RIP+.02,.6);put(wet(),RIP+.22,.35);debris(RIP,8,.12);G(.9,86,52,.9,(560,1500),5,RIP+.05,.46)
for i in range(7):put(low(crack,1700),A['zp6']+.05+.11*i,.20);put(low(crunch,900),A['zp6']+.08+.11*i,.14)
put(wet(),A['zp6']+.1,.3);put(deep(40,.2),at('zp6',.85),.4)
smash(RIP2,1.7,30);put(wet(),RIP2+.02,.65);put(wet(),RIP2+.20,.4);debris(RIP2,8,.13);G(.7,92,54,.9,(560,1500),6,RIP2+.04,.46)
for i in range(6):put(low(crack,1700),A['zp8']+.04+.085*i,.20)
G(.7,50,66,.8,(400,1200),9,at('zp8',.50),.42)
stomp(A['zp9'],Z['zp9']-.1,3.4,.26);G(1.1,120,130,.8,(600,1500),11,A['zp9']+.05,.20);G(1.2,46,42,.7,(300,900),12,A['zp9']+.95,.26)
# the new face
for i in range(9):put(low(crunch,1000+60*i),A['zp10']+.25+.16*i,.20+.02*i);put(wet(),A['zp10']+.33+.32*i if i<5 else A['zp10']+1.9,.26)
put(rev(deep(44,.6),.6),at('zp10',.74)-.6,.55);big(at('zp10',.74),1.25,30,.6);G(.8,140,90,.9,(650,1800),14,at('zp10',.74)+.03,.34)
for i in range(3):put(heart(),A['zp11']+.2+.75*i,.42)
put(breath(.7,(260,1500)),A['zp11']+.55,.18);put(breath(.5,(260,1500)),A['zp11']+1.5,.16)
# her slipper
pop(A['zp12']+.02,.3);cards_(A['zp12'],Z['zp12']-1.0,8,.07);put(low(thud,1100),W_('H','slipper'),.55);put(low(hit,1500),W_('H','slipper'),.30)
put(deep(34,.4),at('zp13',.30),.55);put(low(thud,300),at('zp13',.30),.4)
for i in range(4):put(low(crunch,700),A['zp14']+.45+.34*i,.15)
for i in range(3):put(heart(),A['zp14']+.9+.52*i,.5)
# the other one: slap, slap, slap
for k,t in enumerate(ST):v=(.62,.95,1.5)[k];put(low(hit,1900),t,.62*v);put(low(thud,700),t+.01,.60*v);put(deep((40,35,28)[k],.34),t,.75*v);debris(t,(2,4,8)[k],.10*v,.4);put(low(crunch,500),t-.22,.10*v)
put(deep(24,.8),A['zp16'],.9);put(breath(1.0,(90,380)),at('zp16',.05),.16)
put(breath(.5,(180,1000)),A['zp17']+.15,.16);put(deep(30,.35),A['zp17'],.55);put(clunk(),A['zp17']+.55,.18)
# the gate
big(A['zg5'],.9,36,.5);pop(A['zg5']+.10,.3);put(fire(1.7),A['zg5'],.20);put(fire(1.7),A['zg1'],.24);stomp(A['zg1']+.1,Z['zg1']-.1,2.2,.16)
put(rev(deep(46,.6),.6),HIT-.6,.85);put(rev(low(hit,1200),.5),HIT-.5,.3);smash(A['zg7'],2.0,24);put(deep(20,1.0),A['zg7'],1.0);debris(A['zg7'],10,.12,1.0)
for i in range(7):put(low(tick,1500),A['zg7']+.9+.3*i+.1*rng.rand(),.10)
put(fire(1.5),A['zg8'],.22);put(rev(deep(36,.7),.7),EYE-.7,.6);big(EYE,1.25,28,.6);G(1.0,38,58,.8,(260,1000),21,EYE+.08,.42)
# the old man
pop(A['zp18']+.02,.28);cards_(A['zp18'],Z['zp18']-.9,8,.06);put(deep(52,.6),W_('Q','god'),.5)
t=A['zp19']+.06
while t<A['zp19']+2.2:put(low(thud,800),t,.22);t+=.555
put(deep(60,.9),at('zp20',.35),.30);put(rev(glassy(.5),.4),at('zp20',.30),.07)
put(fire(1.7),A['zp21'],.30);put(deep(28,.6),A['zp21'],.7);G(1.2,36,40,.3,(190,420),23,A['zp21']+.35,.26)
put(fire(1.2),A['zp22'],.24)
for i in range(3):put(low(thud,800),A['zp22']+.10+.36*i,.24)
put(fire(1.8),A['zp23'],.14);put(deep(26,.8),A['zp23']-.02,.6)
put(fire(2.6),A['end'],.30);big(A['end']+.02,1.1,30,.6);G(1.1,40,64,.85,(280,1200),25,A['end']+.30,.40);pop(W_('U','who',1)-.02,.32);smash(W_('U','next')-.20,.9,34);cards_(TELL,D-.5,14,.06);put(deep(28,.45),D-.42,.5)
exec(open('/home/claude/batch/sndend.py').read())
