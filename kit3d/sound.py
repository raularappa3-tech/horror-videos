import numpy as np,subprocess,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;D=72.44;N=int(D*SR);rng=np.random.RandomState(2)
def rd(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(b,np.float32).copy()
def filt(x,lo=None,hi=None,o=3):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
def env(n,a,d): t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
IR=rng.randn(int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR/.22);IR=filt(IR,120,3200);IR/=np.sqrt((IR**2).sum())
def rev(x,w=.35): y=fftconvolve(np.pad(x,(0,len(IR))),IR)[:len(x)+len(IR)];return np.pad(x,(0,len(IR)))+w*y
bed=np.zeros(N+SR*3);mus=np.zeros(N+SR*3)
def put(x,t,v,to=None): to=bed if to is None else to;i=int(t*SR);e=min(len(to),i+len(x));to[i:e]+=x[:e-i]*v
P='sfx/';hit,thud,who,clk,pop,tick,crack,crunch=[rd(P+f+'.wav') for f in('hit','thud','whoosh','click','pop','tick','crack','crunch')]
nm=lambda x:x/(np.abs(x).max()+1e-6)
hit,thud,who,clk,pop,tick,crack,crunch=map(nm,(hit,thud,who,clk,pop,tick,crack,crunch))
def deep(f0=58,d=.55): # one clean low hit
    n=int(1.3*SR);t=np.arange(n)/SR;f=f0*(1+1.6*np.exp(-t/.035));return nm(np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,d)+.35*filt(rng.randn(n),None,420)*env(n,.001,.07))
def shot(m=0):
    n=int(.35*SR);x=filt(rng.randn(n),160,3600 if not m else 520)*env(n,.0008,.035)+.8*np.sin(2*np.pi*np.cumsum(95*(1+1.2*np.exp(-np.arange(n)/SR/.012)))/SR)*env(n,.001,.05);return nm(rev(x,.5 if not m else .8))
SHOT=[shot() for _ in range(5)];MUF=[shot(1) for _ in range(4)]
def ting():
    n=int(.35*SR);t=np.arange(n)/SR;f=rng.uniform(1500,2600);return nm(sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t/d) for k,a,d in((1,1,.05),(1.52,.6,.035),(2.31,.4,.02))))
def slam():
    n=int(1.6*SR);t=np.arange(n)/SR;x=deep(46,.6)[:n];x=np.pad(x,(0,n-len(x)));m=sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/d) for f,a,d,p in((143,.8,.30,0),(217,.6,.24,1),(391,.42,.16,2),(622,.25,.10,.5),(905,.16,.07,1.5)));return nm(rev(x*1.1+m*.6+filt(rng.randn(n),200,2600)*env(n,.001,.05)*.9,.7))
def flame(d):
    n=int(d*SR);x=filt(rng.randn(n),90,900);l=np.interp(np.arange(n),np.linspace(0,n,int(d*14)),.6+.4*rng.rand(int(d*14)));e=np.minimum(1,np.arange(n)/SR/.12)*np.minimum(1,(n-np.arange(n))/SR/.6);return nm(x*l*e)
def stones(d,k):
    o=np.zeros(int((d+.5)*SR))
    for _ in range(k):
        t=rng.rand()*d;n=int(.12*SR);x=filt(rng.randn(n),rng.uniform(150,500),rng.uniform(900,2600))*env(n,.001,rng.uniform(.012,.035));o[int(t*SR):int(t*SR)+n]+=x*rng.uniform(.3,1)
    return nm(o)
def shing():
    n=int(.55*SR);t=np.arange(n)/SR;x=filt(rng.randn(n),1200,4200)*np.minimum(1,t/.18)*np.exp(-np.maximum(0,t-.18)/.09);return nm(x)
def heart(): x=np.zeros(int(.5*SR));a=deep(50,.09)[:int(.18*SR)];x[:len(a)]+=a;i=int(.17*SR);x[i:i+len(a)]+=a*.7;return x
# music box (Brahms' Lullaby, 1868)
NT={'C':0,'D':2,'Eb':3,'F':5,'G':7,'Ab':8,'Bb':10}
MEL=[('G5',.5),('G5',.5),('Bb5',1.5),('G5',.5),('G5',.5),('Bb5',1.5),('G5',.25),('Bb5',.25),('Eb6',1),('D6',1),('C6',.75),('C6',.25),('Bb5',1),('F5',.5),('G5',.5),('Ab5',1),('F5',1),('F5',.5),('G5',.5),('Ab5',1.5)]
def note(nm_,bend=0):
    p,o=nm_[:-1],int(nm_[-1]);f=440*2**((NT[p]+12*(o+1)-69+bend)/12);n=int(1.6*SR);t=np.arange(n)/SR;return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t/d) for k,a,d in((1,1,.42),(2.0,.28,.22),(3.98,.16,.10),(6.7,.05,.04)))*np.minimum(1,t/.0015)
def box(t0,t1,v,beat=.42,start=0,bend=0,drag=0):
    t=t0;i=start
    while t<t1:
        n,b=MEL[i%len(MEL)];x=rev(note(n,bend+(-.35*rng.rand() if bend else 0)),.5);left=t1-t;put(x,t,v*min(1,left/.5+.35),mus);t+=b*beat*(1+drag*(t-t0));i+=1
from edit import SH,hits
at={}
# --- sounds, placed on the picture
put(deep(52,.5),.62,.55);put(hit,1.02,.50);put(deep(44,.6),1.02,.6)
box(3.35,6.9,.115);put(deep(60,.3),4.36,.42);put(who,5.94,.10)
for h in hits(.8,2.0,16,(0,0,1,1),5): put(SHOT[rng.randint(5)],7.22+h[0],.26)
put(deep(48,.5),7.5,.5)
put(flame(1.5),9.52,.34);put(deep(55,.3),9.55,.35)
for t,v in((10.34,.40),(10.62,.32),(10.95,.36)): put(crack,t,v)
for h in hits(.02,1.25,22,(0,0,1,1),9): put(SHOT[rng.randint(5)],11.74+h[0],.23);put(ting(),11.74+h[0]+.02,.05+.05*rng.rand())
put(crunch,12.4,.22);put(deep(46,.6),13.60,.70);put(thud,14.2,.45)
put(who,15.72,.16);put(tick,16.47,.35);put(thud,16.98,.62);put(clk,16.98,.3)
box(17.75,22.2,.125)
put(filt(rng.randn(int(1.3*SR)),90,420)*np.hanning(int(1.3*SR)),22.42,.55)
put(slam(),23.95,.90);put(clk,24.36,.6);put(clk,24.50,.5)
put(deep(48,.45),25.75,.45)
put(deep(40,.7),27.62,.55)
put(shing(),29.25,.10);put(who,29.05,.22);put(deep(50,.35),29.80,.42)
put(pop,30.60,.40);put(clk,31.50,.75)
box(32.40,34.65,.15,.36,6);put(pop,33.92,.20)
put(heart(),34.84,.62);put(heart(),35.42,.50)
put(stones(1.3,46),37.28,.34);put(crack,37.24,.36);put(crunch,37.7,.18);put(thud,38.2,.32);put(thud,38.52,.22)
put(who[::-1],38.95,.12)
box(40.35,43.0,.12,.42,2)
put(deep(48,.6),43.12,.5)
for i in range(14): put(tick,44.76+((.05+.10*i) if i<6 else .85+.055*(i-6)),.30)
put(hit,46.16,.42);put(deep(50,.4),46.16,.5)
for i,t in enumerate((46.95,47.02,47.10,47.19,47.29,47.40)): put(clk,t,.50)
for h in hits(.10,2.35,52,(0,0,1,1),21): put(SHOT[rng.randint(5)],48.22+h[0],.20);(rng.rand()<.4) and put(ting(),48.24+h[0],.05)
for h in hits(0,1.9,40,(0,0,1,1),33): put(MUF[rng.randint(4)],50.64+h[0],.17)
for t in(52.75,53.55): put(heart(),t,.42)
for i,t in enumerate((54.2,54.75,55.2,55.55,55.85,56.12)): put(heart(),t,.45+.07*i)
put(crunch,55.1,.26);put(crack,55.35,.34);put(crunch,55.75,.28)
put(hit,56.84,.5);put(deep(42,.8),56.84,.85);put(thud,57.7,.4)
r=np.random.RandomState(7)
for i in range(19): put(SHOT[r.randint(5)],59.18+i*.050+.02*r.rand(),.24*(1-i/30))
put(slam(),60.18,.36);put(hit,60.68,.60);put(deep(38,.9),60.68,.95)
box(61.45,62.7,.10,.46,0)
for i,t in enumerate((63.32,64.02,64.60)): put(deep(52-4*i,.4+.1*i),t,.60+.13*i);put(thud,t,.35+.08*i)
put(clk,65.50,.45);put(deep(56,.3),65.5,.35)
put(tick,69.92,.5);put(tick,70.4,.35)
box(69.75,71.25,.11,.50,0,-.6,.25)
put(deep(38,.9),71.36,.95);put(hit,71.36,.40)
# --- voice
v=rd('vo.wav');v=np.pad(v,(0,max(0,len(bed)-len(v))))[:len(bed)]
def pitch(x,st):
    k=2**(st/12);open('/tmp/a.f32','wb').write(x.astype(np.float32).tobytes());b=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/a.f32','-af',f'asetrate={int(SR*k)},aresample={SR},atempo={max(.5,1/k):.5f}' if 1/k<=2 else f'asetrate={int(SR*k)},aresample={SR},atempo=2,atempo={1/k/2:.5f}','-f','f32le','-'],capture_output=True).stdout;y=np.frombuffer(b,np.float32).copy();return np.pad(y,(0,max(0,len(x)-len(y))))[:len(x)]
a,b=int(27.56*SR),int(28.80*SR);s=v[a:b].copy();lo=pitch(s,-6)*1.15+pitch(s,-11)*.8;gr=1+.35*np.sign(np.sin(2*np.pi*31*np.arange(len(lo))/SR));lo=.75*lo+.35*filt(lo*gr,60,1800);fa=int(.02*SR);w_=np.ones(len(lo));w_[:fa]=np.linspace(0,1,fa);w_[-fa:]=np.linspace(1,0,fa);v[a:b]=lo*w_*1.35;tail=fftconvolve(lo*w_,IR)[:len(lo)+SR//2]*.35;v[a:a+len(tail)]+=tail
a,b=int(44.70*SR),int(46.62*SR);s=v[a:b].copy();v[a:b]=.45*s+1.15*np.tanh(filt(s,380,3300)*2.2)/2.0
v=filt(v,75);e=np.sqrt(filt(v*v,None,12,1).clip(1e-9));g=np.minimum(1,(.10/np.maximum(e,1e-4))**.42)*1.0;v=v*g;v/=np.abs(v).max()
# duck effects a little under speech
sp=np.clip(np.sqrt(filt(v*v,None,6,1).clip(0))*5,0,1);x=v*.92+bed*(1-.42*sp)*.62+mus*(1-.35*sp)*1.0
x=x[:N];x[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR));x=np.tanh(x*1.05)
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x/np.abs(x).max()*.97*32767).astype(np.int16).tobytes());w.close()
