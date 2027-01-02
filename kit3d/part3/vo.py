import json,numpy as np,subprocess,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100
def rd(f,q,p=1.):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-af',(f'asetrate={int(44100*p)},aresample=44100,atempo={q/p:.5f}' if p!=1 else f'atempo={q}'),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
def mixn(*a):n=min(len(x) for x,_ in a);return sum(x[:n]*g for x,g in a)
qs=(1.13,1.0,.94,1.0)
src=[rd('a/n.mp3',qs[0]),mixn((rd('a/mon.mp3',qs[1],.80),1),(rd('a/mon.mp3',qs[1],.56),.60)),mixn((rd('a/mon.mp3',qs[2],.90),1),(rd('a/mon.mp3',qs[2],.58),.42)),rd('a/mon.mp3',qs[3],.97)]
Wn=json.load(open('w_n.json'));Wm=json.load(open('w_mon.json'))
GAP=dict(A=.03,B=.18,C=.14,D=.20,E=.18,F=.24,G=.20,H=.32,I=.22,J=.24,K=.22,L=.42,M=.30,N=.34,O=.22,P=.34,Q=.32,R=.18,S=.20,T=.34,U=.36)
KT=[l.split('|')[:2] for l in open('script.txt')];TAIL=.85
def filt(x,lo=None,hi=None,o=3):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
rng=np.random.RandomState(4)
def ir(d,t,hi):x=rng.randn(int(d*SR))*np.exp(-np.arange(int(d*SR))/SR/t);x=filt(x,160,hi);return x/np.sqrt((x**2).sum())
IR=ir(.5,.10,3200);IK=ir(1.8,.55,1800)
room=lambda y,w,I:y+w*fftconvolve(np.pad(y,(0,6000)),I)[:len(y)]
r=lambda x:np.sqrt((x[np.abs(x)>.02]**2).mean());ref=r(src[0]);T=0;out=np.zeros(int(90*SR));ww=[];B={}
for nme,who in KT:
    k='NMWO'.index(who);q=qs[k];L=[w for w in (Wn if k==0 else Wm) if w[3][0]==nme]
# cut into phrases and squeeze the long silences between them
    P=[[L[0]]]
    for u,w in zip(L,L[1:]):
        if who=='N' and (w[0]-u[1])/q>.20:P.append([w])
        else:P[-1].append(w)
    T+=GAP[nme];x=np.zeros(0);pos=0.;t0=T
    for j,ph in enumerate(P):
        a=max(0,(ph[0][0]-.05)/q);b=(ph[-1][1]+.06)/q;y=src[k][int(a*SR):int(b*SR)].copy();en=np.sqrt(np.convolve(y*y,np.ones(882)/882,'same'));on=np.nonzero(en>(.010 if k in(0,3) else .006))[0];i0=max(0,on[0]-int(.03*SR));i1=min(len(y),on[-1]+int(.05*SR));b=a+i1/SR;a+=i0/SR;y=y[i0:i1];f=int(.014*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
        if j:g=.10;x=np.concatenate([x,np.zeros(int(g*SR))]);pos+=g
        for p,e,w,l in ph:ww.append((round(t0+pos+p/q-a,3),round(t0+pos+min(e/q,b)-a,3),w,nme))
        x=np.concatenate([x,y]);pos+=b-a
    x=np.pad(x,(0,9000 if k!=2 else 52000));x=room(x,(.0,.42,.75,.22)[k],(IR,IR,IK,IR)[k]);x*=(ref/r(x))**.86 if not k else ref/r(x)*(1.,1.10,1.02,1.05)[k]
    i=int(T*SR);out[i:i+len(x)]+=x;B[nme]=(round(T,3),round(T+pos,3));T+=pos
D=round(T+TAIL,2);out=out[:int(D*SR)];out/=np.abs(out).max()/.89
json.dump({'D':D,'B':B,'w':ww},open('tl.json','w'));o=wave.open('vo.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((out*32767).astype(np.int16).tobytes());o.close()
print(D,len(ww))
for k,v in B.items():print(k,v,' '.join(f'{w[2]}@{w[0]:.2f}' for w in ww if w[3]==k))
