# colour for each shot.  in: engine layers, out: bgr float 0..1
import cv2,numpy as np
from gr import G,wide,C,load,fbn
def tone(im,ex=1.):im=im*ex;return np.clip(im*(2.51*im+.03)/(im*(2.43*im+.59)+.14),0,1)**(1/2.2)
def ST(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def anc(b):return [[float(v) for v in l.split()] for l in open(b+'_a.txt').read().strip().split('\n')]
HALL=dict(k=C(.98,1.0,.98),r=C(1.55,.24,.14),f=C(.24,.42,.68),ex=1.30,fog=C(.030,.050,.070),fd=.45)
LAB=dict(k=C(.90,1.02,1.06),r=C(.42,.85,1.10),f=C(.28,.46,.62),ex=1.25,fog=C(.025,.055,.075),fd=.4)
EVIL=dict(k=C(.95,.92,.90),r=C(1.35,.18,.10),f=C(.24,.26,.38),ex=1.18,fog=C(.030,.018,.022),fd=.5)
SOFT=dict(k=C(1.12,.98,.80),r=C(.50,.75,1.10),f=C(.34,.44,.60),ex=1.30,fog=C(.040,.050,.065),fd=.4)
DOOR=dict(k=C(.62,.72,1.0),r=C(1.0,.62,.30),f=C(.24,.32,.50),ex=1.30,fog=C(.02,.03,.05),fd=.3)
P={};GEL=(23,24,25,27,4)
for k in 'v1 v2 v7 v8 v9 v10 v19 v20 v21 v22 v23 v24 v26 v31 vc'.split():P[k]=HALL
for k in 'v3 v3b v27 v30 v29'.split():P[k]=LAB
for k in 'v4 v14 v15 v25'.split():P[k]=EVIL
for k in 'v5 v6 v12 v13 v16 v17 v28 v11'.split():P[k]=SOFT
P['v18']=DOOR;P['v30']=dict(EVIL,ex=1.15);P['v27']=dict(LAB,r=C(1.2,.30,.18));P['v29']=dict(LAB,r=C(1.1,.35,.20));P['v11']=dict(SOFT,ex=1.2)
def storm(h,w,hz):
    y=np.linspace(0,1,h,dtype=np.float32)[:,None];a=cv2.resize(fbn(h//2,w//2,h*.10,21),(w,h),interpolation=cv2.INTER_CUBIC);b=cv2.resize(fbn(h//2,w//2,h*.028,8),(w,h),interpolation=cv2.INTER_CUBIC);n=np.clip(.68*a+.32*b,0,1)
    c=ST(.38,.68,n)[...,None];d=np.clip((hz-y)/.9,0,1)[...,None];s=C(.010,.011,.016)*(1-c)+C(.075,.062,.058)*c;s=s*(.55+.9*np.exp(-d*2.2))+C(.20,.115,.055)*np.exp(-d*6.5)*(.6+.6*c);return s.astype(np.float32)
def town(h,w,hz):
    y=np.linspace(0,1,h,dtype=np.float32)[:,None];d=np.clip((hz-y)/.6,0,1);n=cv2.resize(fbn(h,w//4,h*.10,5),(w,h),interpolation=cv2.INTER_CUBIC)
    s=C(.012,.022,.060)*(1-np.exp(-d*3.5))[...,None]+C(.80,.38,.13)*np.exp(-d*8)[...,None]*.55+C(.055,.048,.105)*np.exp(-d*2.6)[...,None];s=s*(.75+.55*n)[...,None]
    q=np.random.default_rng(4)
    for _ in range(120):cv2.circle(s,(int(q.random()*w*8),int(q.random()*max(hz-.12,.05)*h*8)),int((.4+.9*q.random()**3)*h/1280*8),tuple(float(v)*float(.3+.7*q.random()) for v in (.75,.68,.6)),-1,cv2.LINE_AA,3)
    for L,(hh,dk) in enumerate(((.10,.055),(.055,.022))):
        x=-10
        while x<w:
            bw=int(q.uniform(.035,.085)*w);bh=int(q.uniform(.35,1)*hh*h);y0=int(hz*h)-bh;c=tuple(float(v) for v in C(dk*.9,dk*.8,dk*1.2));cv2.rectangle(s,(x,y0),(x+bw,h),c,-1)
            st=max(5,int(h*.0075))
            for yy in range(y0+st,int(hz*h)+int(.02*h),st):
                for xx in range(x+3,x+bw-3,st):
                    if q.random()<.42:a=.55+.8*q.random();cv2.rectangle(s,(xx,yy),(xx+max(1,st//3),yy+max(1,st//3)),(float(.32*a),float(.72*a),float(1.25*a)),-1)
            x+=bw+int(q.uniform(0,.012)*w)
    return s
# film camera: what is not in focus goes soft, lamps make the air glow.  strength per shot
DOF=dict(z1=.35,z2=.9,z3=.45,z4=.75,z5=1.15,z6=.8,z7=.55,z8=.45,z9=.6,z10=.55,z11=.6,z12=1.25,z13=.45,z14=.6,z15=0,z16=.35,z17=.35,z17e=.35,z19=.5,z20=0,z21=.5,z22=.45,z23=0,z24=.55,z25=.25,z26=.4,z27=.6,z28=.5,z29=.35,z30=.45,z31=.95,z32=1.1)
FOC={}
def soft(im,w,s):a=wide(w,s);return wide(im*w[...,None],s)/np.maximum(a,1e-3)[...,None],a
def camera(im,L,sh,S):
    d=DOF.get(sh,0);z=L['z']*520;z=np.where(L['hit']>0,z,600.);h,w=z.shape
    if d>0:
        rm=np.isin(L['id'],(9,10,7,20))|(L['hit']<=0)|(L['id']==70);c=np.zeros((h,w),bool);c[int(h*.15):int(h*.75),int(w*.15):int(w*.85)]=1;q=z[c&~rm]
        fo=float(np.percentile(q,82))*1.10 if len(q)>400 else 90.
        coc=d*26*S*np.clip(1-fo/np.maximum(z,1),0,1);aw=np.clip((coc-.8*S)/(3.5*S),0,1).astype(np.float32);aw2=np.clip((coc-5*S)/(9*S),0,1).astype(np.float32)
        fm=np.maximum((aw>0).astype(np.float32),1e-4);b1,_=soft(im,fm,2.6*S);b2,_=soft(im,fm,7*S);bg=b1*(1-aw2[...,None])+b2*aw2[...,None];k=aw[...,None];o=im*(1-k)+bg*k
        im=o
    l=L['e']*(L['id']==20).astype(np.float32)[...,None]
    if l.max()>.05:
        t=cv2.resize(l,(w//8,h//8),interpolation=cv2.INTER_AREA);n=max(8,int(h/8*.55));kn=np.exp(-np.arange(n)/(n*.34)).astype(np.float32);kn/=kn.sum();kk=np.zeros((2*n-1,1),np.float32);kk[n-1:,0]=kn[::1];t=cv2.filter2D(t,-1,kk[::-1],borderType=cv2.BORDER_CONSTANT);yy=np.linspace(0,1,h//8,dtype=np.float32)[:,None,None];t=cv2.GaussianBlur(t,(0,0),max(1.,w/8*.055))*.65+cv2.GaussianBlur(t,(0,0),max(1.,w/8*.13))*.9;im=im+cv2.resize(t,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,None)*.34
    return im
def grade(sh,b,seed=0,L=None,A=None):
    L=L or load(b);A=A or anc(b);h,w=L['id'].shape;S=h/1280.;p=P[sh];im=L['k']*p['k']+L['r']*p['r']*.75+L['f']*p['f']*.62+L['e'];hit=L['hit'][...,None];z=L['z']*520
    rm=np.isin(L['id'],(9,10)).astype(np.float32)[...,None];im=im*(1-.30*rm)
    f=(1-np.exp(-np.maximum(z-60,0)/210*p['fd']))[...,None];im=im*(1-f)+p['fog']*f
    if p.get('fl'):im=im*(1-(1-p['fl'])*np.isin(L['id'],(10,70)).astype(np.float32)[...,None])
    if sh.startswith('zg'):
        t=storm(h,w,float(np.clip(A[0][1],.05,.98)));im=im*hit+t*(1-hit)
    elif sh in('z30','z31','z32') or sh=='v18':
        hz=float(np.clip(A[1][1] if len(A)>1 else .5,.05,.95)) if 0 else float(np.clip(A[0][1],.05,.95));hz=hz-(.03 if sh[0]=='z' else 0);t=town(h,w,hz);im=im*hit+t*(1-hit);im+=wide(t*(1-hit),70*S)*.25
    else:im=im*hit+p['fog']*.6*(1-hit)
    im=camera(im,L,sh,S)
    gm=np.isin(L['id'],GEL).astype(np.float32)[...,None]
    im+=wide(np.clip(im-.55,0,4),34*S)*.30+wide(L['e']*gm,60*S)*C(1.2,.62,.22)*.32+wide(L['e']*(1-gm),46*S)*C(.80,.95,1.05)*.22
    y,x=np.mgrid[0:h,0:w].astype(np.float32);v=1-.46*np.clip(((x/w-.5)**2*2.0+(y/h-.48)**2*1.4),0,1);o=tone(im*v[...,None],p['ex']);l=(o@np.float32((.11,.59,.30)))[...,None];return np.clip(l+(o-l)*1.16,0,1)
FURY=dict(k=C(1.0,.98,.94),r=C(1.75,.20,.11),f=C(.24,.38,.60),ex=1.34,fog=C(.034,.040,.055),fd=.42)
CALM=dict(k=C(.86,.96,1.10),r=C(.55,.80,1.20),f=C(.28,.42,.62),ex=1.30,fog=C(.022,.036,.055),fd=.45)
END=dict(k=C(.95,.92,.92),r=C(1.55,.16,.10),f=C(.22,.27,.42),ex=1.28,fog=C(.026,.020,.028),fd=.5)
for i in range(1,30):P[f'w{i}']=FURY
for i in(25,26):P[f'w{i}']=CALM
for i in(27,28,29):P[f'w{i}']=END
P['wc']=dict(FURY,ex=1.5,r=C(2.2,.22,.10))
P['wm']=P['ws']=dict(FURY,ex=1.5,r=C(2.2,.22,.10))
